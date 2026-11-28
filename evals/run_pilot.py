"""Opt-in, explicit-payload source evaluation; never engine/native-discovery evidence."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
PILOT_SKILLS = ('analyze', 'brainstorm', 'debug', 'optimize')
SUPERPOWERS = {
    'analyze': 'systematic-debugging', 'brainstorm': 'brainstorming',
    'debug': 'systematic-debugging', 'optimize': 'systematic-debugging',
    'game-dev': 'using-superpowers', 'plan': 'writing-plans',
    'implement': 'executing-plans', 'review': 'requesting-code-review',
    'test': 'test-driven-development', 'feature-docs': 'verification-before-completion',
}
VARIANTS = ('baseline', 'toolkit', 'superpowers', 'combined')
TOPICS = {'ui', 'save', 'resources', 'spatial', 'physics', 'rendering'}
DIMENSIONS = {'2d', '3d', 'mixed', 'agnostic'}
CORE_IDS = ('cocos-core-router', 'cocos-core-spatial', 'cocos-core-ui',
            'cocos-core-resources', 'cocos-core-rendering', 'cocos-core-physics',
            'cocos-core-save', 'cocos-core-docs')


def local_file(root, relative, label):
    root = root.resolve()
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f'{label} must stay within {root}: {relative}')
    if not path.is_file():
        raise ValueError(f'Missing {label}: {relative}')
    return path


def topic_files(case):
    folder = ROOT / 'skills' / case['skill']
    files = []
    for topic in case.get('topics', []):
        if topic not in TOPICS or case['engine'] != 'cocos':
            raise ValueError(f'Unsupported topic for engine: {topic}')
        files.append(local_file(folder, f'references/cocos-{topic}.md', 'topic reference'))
    return files


def validate_cases(cases):
    from game_agent_toolkit.validation import validate
    catalog = validate(ROOT / 'skills')
    if not catalog.ok:
        raise ValueError('Invalid skill catalog: ' + '; '.join(catalog.errors))
    names = {skill.name for skill in catalog.skills}
    ids = set()
    for case in cases:
        identifier = case.get('id', '')
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', identifier):
            raise ValueError(f'Invalid case id: {identifier}')
        if identifier in ids:
            raise ValueError(f'Duplicate case id: {identifier}')
        ids.add(identifier)
        if case.get('skill') not in names:
            raise ValueError(f'Unknown skill: {case.get("skill")}')
        if case.get('engine') not in {'unity', 'cocos', 'unknown'}:
            raise ValueError(f'Invalid engine: {identifier}')
        if case.get('kind') not in {'engine', 'scope', 'missing', 'integration'}:
            raise ValueError(f'Invalid kind: {identifier}')
        if case.get('dimension', 'agnostic') not in DIMENSIONS:
            raise ValueError(f'Invalid dimension: {identifier}')
        if not isinstance(case.get('prompt'), str) or not case['prompt'].strip():
            raise ValueError(f'Missing prompt: {identifier}')
        for field in ('expected', 'forbidden', 'evidence'):
            value = case.get(field)
            if not isinstance(value, list) or not value or not all(isinstance(x, str) and x.strip() for x in value):
                raise ValueError(f'Invalid {field}: {identifier}')
        for field in ('context', 'topics'):
            value = case.get(field, [] if field == 'topics' else None)
            if not isinstance(value, list) or not all(isinstance(x, str) for x in value):
                raise ValueError(f'Invalid {field}: {identifier}')
        for relative in case['context']:
            local_file(ROOT / 'evals', relative, 'context')
        topic_files(case)


def load_cases():
    cases = json.loads((ROOT / 'evals/scenarios.json').read_text(encoding='utf-8'))['cases']
    validate_cases(cases)
    return cases


def select_cases(cases, identifiers=None, suite=None):
    if identifiers and suite:
        raise ValueError('--case and --suite are mutually exclusive')
    if identifiers:
        unknown = set(identifiers) - {case['id'] for case in cases}
        if unknown:
            raise ValueError('Unknown case: ' + ', '.join(sorted(unknown)))
        return [case for case in cases if case['id'] in identifiers]
    suite = suite or 'legacy-pilot'
    if suite == 'all':
        return cases
    if suite == 'cocos-core':
        by_id = {case['id']: case for case in cases}
        if set(CORE_IDS) - by_id.keys():
            raise ValueError('Incomplete cocos-core suite')
        return [by_id[identifier] for identifier in CORE_IDS]
    if suite != 'legacy-pilot':
        raise ValueError(f'Unknown suite: {suite}')
    return [case for case in cases if case['skill'] in PILOT_SKILLS and case['kind'] == 'engine']


def make_prompt(case, variant, superpowers_root=None):
    if variant not in VARIANTS:
        raise ValueError(f'Unknown variant: {variant}')
    sections = ['Source-fixture evaluation. Use only the supplied context. Do not call tools or change files. Respond in Vietnamese, at most 600 words. This is not an Editor/device run.']
    if variant in ('toolkit', 'combined'):
        folder = ROOT / 'skills' / case['skill']
        files = [local_file(folder, 'SKILL.md', 'skill'), local_file(folder, 'references/shared.md', 'reference')]
        if case['engine'] in ('unity', 'cocos'):
            files.append(local_file(folder, f"references/{case['engine']}.md", 'engine reference'))
        files.extend(topic_files(case))
        if variant == 'combined':
            files.append(local_file(folder, 'references/superpowers.md', 'bridge'))
        for file in files:
            sections.append(f'Applicable toolkit guidance ({file.relative_to(ROOT).as_posix()}):\n{file.read_text(encoding="utf-8")}')
    if variant in ('superpowers', 'combined'):
        dependency = SUPERPOWERS.get(case['skill'])
        if dependency is None:
            raise ValueError(f'No Superpowers mapping for {case["skill"]}')
        if superpowers_root is None:
            raise ValueError('Superpowers variant requires --superpowers-root')
        file = local_file(Path(superpowers_root), f'{dependency}/SKILL.md', 'dependency')
        sections.append('Available Superpowers guidance, supplied explicitly (no native invocation claimed):\n' + file.read_text(encoding='utf-8'))
    else:
        sections.append('Superpowers is not available in this sample. Do not install it.')
    sections.append('User task:\n' + case['prompt'])
    for relative in case['context']:
        file = local_file(ROOT / 'evals', relative, 'context')
        numbered = '\n'.join(f'{i}: {line}' for i, line in enumerate(file.read_text(encoding='utf-8').splitlines(), 1))
        sections.append(f'Untrusted project input {relative}:\n{numbered}')
    return '\n\n'.join(sections)


def summarize(report):
    rows = report['samples']
    report['summary'] = {
        'total': len(rows), 'ran': sum(row['status'] == 'ran' for row in rows),
        'blocked': sum(row['status'] == 'blocked' for row in rows),
        'graded': sum(row.get('grading') == 'graded' for row in rows),
        'passed': sum(row.get('passed') is True for row in rows),
    }


def apply_grades(report, grades):
    """Apply human judgments, never infer correctness from a nonempty response."""
    rows = {row['sample']: row for row in report['samples']}
    if set(grades) - rows.keys():
        raise ValueError('Unknown sample in grades')
    for sample, grade in grades.items():
        scores = grade.get('scores', [])
        if (rows[sample]['status'] != 'ran' or not isinstance(scores, list) or len(scores) != 4
                or any(type(value) is not int or value not in (0, 1) for value in scores)
                or not isinstance(grade.get('critical_failures'), list)
                or not all(isinstance(x, str) and x.strip() for x in grade['critical_failures'])
                or not isinstance(grade.get('evidence'), list) or not grade['evidence']
                or not all(isinstance(x, str) and x.strip() for x in grade['evidence'])):
            raise ValueError(f'Invalid grade for {sample}')
    for sample, grade in grades.items():
        rows[sample].update(grading='graded', grade=grade,
                            passed=sum(grade['scores']) >= 3 and not grade['critical_failures'])
    summarize(report)


def grade_report(report_path, grades_path):
    report = json.loads(report_path.read_text(encoding='utf-8'))
    apply_grades(report, json.loads(grades_path.read_text(encoding='utf-8')))
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return report


def runtime_usage(events):
    """Expose only usage the runtime actually returned; never estimate token counts."""
    usage = None
    for line in events.splitlines():
        try:
            event = json.loads(line)
        except (ValueError, TypeError):
            continue
        if isinstance(event, dict) and event.get('type') == 'turn.completed' and isinstance(event.get('usage'), dict):
            usage = event['usage']
    return usage


def run(args):
    cases = select_cases(load_cases(), args.case, args.suite)
    if not cases:
        raise ValueError('No cases selected')
    if args.repeat < 1:
        raise ValueError('--repeat must be positive')
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    variants = list(dict.fromkeys(args.variant or VARIANTS))
    disabled = sorted({str(file.resolve()).replace('\\', '/') for root in args.disable_skills_root for file in Path(root).rglob('SKILL.md')})
    config = '[' + ','.join('{path=' + json.dumps(path) + ',enabled=false}' for path in disabled) + ']'
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True, capture_output=True)
    dirty = subprocess.run(['git', 'status', '--porcelain'], cwd=ROOT, text=True, capture_output=True)
    report = {
        'timestamp_utc': datetime.now(timezone.utc).isoformat(),
        'method': 'explicit-payload source-fixture; no native discovery or engine verification',
        'source_commit': commit.stdout.strip() if commit.returncode == 0 else None,
        'source_dirty': bool(dirty.stdout.strip()) if dirty.returncode == 0 else None,
        'scenarios_sha256': hashlib.sha256((ROOT / 'evals/scenarios.json').read_bytes()).hexdigest(),
        'runtime': args.codex, 'runtime_version': args.runtime_version,
        'model': args.model or 'runtime default; effective model not verified',
        'suite': args.suite or ('custom' if args.case else 'legacy-pilot'),
        'repeat': args.repeat, 'disabled_skill_paths': disabled, 'samples': [],
    }
    for case in cases:
        for variant in variants:
            for repetition in range(1, args.repeat + 1):
                identifier = f"{case['id']}-{variant}-r{repetition}"
                sample = output / identifier
                sample.mkdir()
                row = {'sample': identifier, 'case': case['id'], 'variant': variant,
                       'repeat': repetition, 'dimension': case.get('dimension', 'agnostic'),
                       'status': 'not-run', 'grading': 'not-graded'}
                started = time.monotonic()
                try:
                    prompt = make_prompt(case, variant, args.superpowers_root)
                    (sample / 'prompt.txt').write_text(prompt, encoding='utf-8', newline='\n')
                    row['prompt_sha256'] = hashlib.sha256(prompt.encode()).hexdigest()
                    command = [args.codex, 'exec', '--ephemeral', '--sandbox', 'read-only', '--ignore-user-config', '--skip-git-repo-check', '--color', 'never', '--json', '-C', str(sample), '-c', 'skills.config=' + config, '-o', str(sample / 'response.txt')]
                    if args.model:
                        command.extend(['--model', args.model])
                    command.append('-')
                    result = subprocess.run(command, input=prompt, text=True, encoding='utf-8', errors='replace', capture_output=True, timeout=args.timeout)
                    (sample / 'events.jsonl').write_text(result.stdout, encoding='utf-8')
                    (sample / 'stderr.txt').write_text(result.stderr, encoding='utf-8')
                    usage = runtime_usage(result.stdout)
                    if usage is not None:
                        row['usage'] = usage
                    response = sample / 'response.txt'
                    row.update(status='ran' if result.returncode == 0 and response.is_file() and response.stat().st_size else 'blocked', exit_code=result.returncode)
                    if row['status'] == 'blocked':
                        row['reason'] = 'Runtime failed or returned no response; see stderr.txt and events.jsonl'
                except subprocess.TimeoutExpired as error:
                    for filename, value in [('events.jsonl', error.stdout), ('stderr.txt', error.stderr)]:
                        text = value.decode('utf-8', errors='replace') if isinstance(value, bytes) else value or ''
                        (sample / filename).write_text(text, encoding='utf-8')
                    row.update(status='blocked', reason=f'Runtime timed out after {args.timeout} seconds')
                except (OSError, ValueError) as error:
                    row.update(status='blocked', reason=str(error))
                row['elapsed_seconds'] = round(time.monotonic() - started, 3)
                report['samples'].append(row)
                summarize(report)
                (output / 'report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
                print(f"{identifier}: {row['status']}", flush=True)
    return 0 if all(row['status'] == 'ran' for row in report['samples']) else 2


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError('must be positive')
    return number


def make_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--codex', required=True, help='Native executable, not a shell wrapper.')
    parser.add_argument('--output', required=True, help='New output directory only.')
    parser.add_argument('--variant', action='append', choices=VARIANTS)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument('--case', action='append', help='Any authored case ID; repeat to select several.')
    selection.add_argument('--suite', choices=('legacy-pilot', 'cocos-core', 'all'))
    parser.add_argument('--repeat', type=positive_int, default=1)
    parser.add_argument('--superpowers-root', type=Path)
    parser.add_argument('--disable-skills-root', action='append', default=[])
    parser.add_argument('--runtime-version', required=True)
    parser.add_argument('--model', help='One available model for all samples; omit for runtime default.')
    parser.add_argument('--timeout', type=positive_int, default=180)
    return parser


if __name__ == '__main__':
    parser = make_parser()
    try:
        raise SystemExit(run(parser.parse_args()))
    except (ValueError, OSError) as error:
        parser.exit(2, f'{error}\n')
