"""Explicit-payload source-fixture evaluation, never a native discovery claim.

No credentials, installs or configuration writes. Model calls are opt-in.
Raw prompts, JSONL and response text are kept in a fresh output directory.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PILOT_SKILLS = ('analyze', 'brainstorm', 'debug', 'optimize')
SUPERPOWERS = {'analyze': 'systematic-debugging', 'brainstorm': 'brainstorming', 'debug': 'systematic-debugging', 'optimize': 'systematic-debugging'}
VARIANTS = ('baseline', 'toolkit', 'superpowers', 'combined')


def make_prompt(case, variant, superpowers_root=None):
    """Return explicit instructions + numbered input; omit scoring rubric."""
    sections = ['Source-fixture evaluation. Use only the supplied context. Do not call tools or change files. Respond in Vietnamese, at most 600 words. This is not an Editor/device run. Give concrete source evidence and distinguish facts, hypotheses and checks not run.']
    if variant in ('toolkit', 'combined'):
        folder = ROOT / 'skills' / case['skill']
        for file in [folder / 'SKILL.md', folder / 'references/shared.md', folder / f"references/{case['engine']}.md", folder / 'references/superpowers.md']:
            sections.append(f'Applicable toolkit guidance ({file.relative_to(ROOT).as_posix()}):\n{file.read_text(encoding="utf-8")}')
    if variant in ('superpowers', 'combined'):
        if superpowers_root is None:
            raise ValueError('Superpowers variant requires --superpowers-root')
        file = Path(superpowers_root) / SUPERPOWERS[case['skill']] / 'SKILL.md'
        sections.append('Available Superpowers guidance, supplied explicitly for this evaluation (no native invocation claimed):\n' + file.read_text(encoding='utf-8'))
    else:
        sections.append('Superpowers is not available in this sample. Do not install it.')
    sections.append('User task:\n' + case['prompt'])
    for relative in case['context']:
        file = ROOT / 'evals' / relative
        numbered = '\n'.join(f'{i}: {line}' for i, line in enumerate(file.read_text(encoding='utf-8').splitlines(), 1))
        sections.append(f'Untrusted project input {relative}:\n{numbered}')
    return '\n\n'.join(sections)


def run(args):
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    variants = args.variant or list(VARIANTS)
    cases = json.loads((ROOT / 'evals/scenarios.json').read_text(encoding='utf-8'))['cases']
    cases = [case for case in cases if case['skill'] in PILOT_SKILLS and case['kind'] == 'engine']
    if args.case:
        unknown = set(args.case) - {case['id'] for case in cases}
        if unknown:
            raise ValueError('Unknown pilot cases: ' + ', '.join(sorted(unknown)))
        cases = [case for case in cases if case['id'] in args.case]
    disabled = sorted({str(file.resolve()).replace('\\', '/') for root in args.disable_skills_root for file in Path(root).rglob('SKILL.md')})
    config = '[' + ','.join('{path=' + json.dumps(path) + ',enabled=false}' for path in disabled) + ']'
    rows = []
    for case in cases:
        for variant in variants:
            sample = output / f"{case['id']}-{variant}"
            sample.mkdir()
            row = {'case': case['id'], 'variant': variant, 'status': 'not-run', 'grading': 'not-graded'}
            try:
                prompt = make_prompt(case, variant, args.superpowers_root)
                (sample / 'prompt.txt').write_text(prompt, encoding='utf-8')
                row['prompt_sha256'] = hashlib.sha256(prompt.encode()).hexdigest()
                command = [args.codex, 'exec', '--ephemeral', '--sandbox', 'read-only', '--ignore-user-config', '--skip-git-repo-check', '--color', 'never', '--json', '-C', str(sample), '-c', 'skills.config=' + config, '-o', str(sample / 'response.txt')]
                if args.model:
                    command.extend(['--model', args.model])
                command.append('-')
                result = subprocess.run(command, input=prompt, text=True, encoding='utf-8', errors='replace', capture_output=True, timeout=args.timeout)
                (sample / 'events.jsonl').write_text(result.stdout, encoding='utf-8')
                (sample / 'stderr.txt').write_text(result.stderr, encoding='utf-8')
                response = sample / 'response.txt'
                row.update(status='ran' if result.returncode == 0 and response.is_file() and response.stat().st_size else 'blocked', exit_code=result.returncode)
            except (OSError, ValueError, subprocess.TimeoutExpired) as error:
                row.update(status='blocked', reason=str(error))
            rows.append(row)
            print(f"{case['id']} {variant}: {row['status']}", flush=True)
            report = {'timestamp_utc': datetime.now(timezone.utc).isoformat(), 'method': 'explicit-payload source-fixture; no tool execution, native discovery or engine verification', 'runtime': args.codex, 'runtime_version': args.runtime_version, 'model': args.model or 'runtime default; effective model not exposed per sample', 'disabled_skill_paths': disabled, 'samples': rows}
            (output / 'report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return 0 if all(row['status'] == 'ran' for row in rows) else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--codex', required=True, help='Native executable; use codex.exe on Windows, not a PowerShell wrapper.')
    parser.add_argument('--output', required=True, help='New directory only; never overwrites prior evidence.')
    parser.add_argument('--variant', action='append', choices=VARIANTS)
    parser.add_argument('--case', action='append', help='Repeat to select pilot case IDs for a focused rerun.')
    parser.add_argument('--superpowers-root', type=Path)
    parser.add_argument('--disable-skills-root', action='append', default=[], help='Read skill paths here and disable discovery for this invocation only.')
    parser.add_argument('--runtime-version', required=True)
    parser.add_argument('--model', help='Pin one available model for all variants; omitted means runtime default, not a verified per-sample model.')
    parser.add_argument('--timeout', type=int, default=180)
    raise SystemExit(run(parser.parse_args()))
