"""Evaluation contracts; model execution is mocked, not claimed as evidence."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('pilot_workflow', ROOT / 'evals/run_pilot.py')
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


def case(**overrides):
    value = dict(id='probe', skill='analyze', engine='unknown', kind='missing',
                 prompt='Inspect supplied input', context=[], expected=['Evidence'],
                 forbidden=['Invent results'], evidence=['Response'])
    return value | overrides


def test_select_all_case_kinds_and_default_suite():
    cases = [case(id='missing'), case(id='scope', kind='scope'),
             case(id='engine', engine='unity', kind='engine')]
    assert [c['id'] for c in pilot.select_cases(cases, ['scope', 'missing'])] == ['missing', 'scope']
    assert [c['id'] for c in pilot.select_cases(cases)] == ['engine']
    assert pilot.select_cases(cases, suite='all') == cases
    with pytest.raises(ValueError, match='Unknown case'):
        pilot.select_cases(cases, ['absent'])


def test_cli_rejects_case_suite_and_nonpositive_repeat():
    parser = pilot.make_parser()
    required = ['--codex', 'codex', '--runtime-version', 'test', '--output', 'out']
    for extra in (['--case', 'x', '--suite', 'all'], ['--repeat', '0']):
        with pytest.raises(SystemExit):
            parser.parse_args(required + extra)


def test_unknown_engine_has_shared_guidance_only():
    prompt = pilot.make_prompt(case(), 'toolkit')
    assert 'references/shared.md' in prompt
    for name in ('unknown', 'unity', 'cocos', 'superpowers'):
        assert f'Applicable toolkit guidance (skills/analyze/references/{name}.md)' not in prompt


def test_only_declared_topic_is_loaded():
    prompt = pilot.make_prompt(case(skill='implement', engine='cocos', topics=['ui']), 'toolkit')
    assert 'Applicable toolkit guidance (skills/implement/references/cocos-ui.md)' in prompt
    assert 'Applicable toolkit guidance (skills/implement/references/cocos-rendering.md)' not in prompt
    assert 'Applicable toolkit guidance (skills/implement/references/unity.md)' not in prompt


def test_missing_topic_and_dependency_are_explicit(tmp_path):
    with pytest.raises(ValueError, match='topic'):
        pilot.make_prompt(case(topics=['absent']), 'toolkit')
    with pytest.raises(ValueError, match='mapping'):
        pilot.make_prompt(case(skill='absent'), 'superpowers', tmp_path)
    with pytest.raises(ValueError, match='dependency'):
        pilot.make_prompt(case(), 'superpowers', tmp_path)


def test_baseline_has_no_rubric_or_specialist_priming():
    prompt = pilot.make_prompt(case(expected=['SECRET'], topics=['spatial']), 'baseline')
    assert 'SECRET' not in prompt
    assert 'Applicable toolkit guidance' not in prompt
    assert 'Give concrete source evidence' not in prompt
    assert 'Do not call tools' in prompt


def test_scenarios_reject_duplicate_missing_context_and_topic():
    with pytest.raises(ValueError, match='Duplicate'):
        pilot.validate_cases([case(), case()])
    with pytest.raises(ValueError, match='context'):
        pilot.validate_cases([case(context=['fixtures/not-here.ts'])])
    with pytest.raises(ValueError, match='topic'):
        pilot.validate_cases([case(engine='cocos', topics=['absent'])])


def test_context_cannot_escape_eval_root():
    with pytest.raises(ValueError, match='within'):
        pilot.make_prompt(case(context=['../README.md']), 'baseline')


def test_runtime_usage_is_only_reported_when_exposed():
    assert pilot.runtime_usage('not json\n') is None
    assert pilot.runtime_usage('{"type":"turn.completed","usage":{"input_tokens":4,"output_tokens":2}}') == {'input_tokens': 4, 'output_tokens': 2}


def test_core_suite_is_exactly_eight_named_cases():
    cases = pilot.load_cases()
    selected = pilot.select_cases(cases, suite='cocos-core')
    assert len(selected) == 8
    assert tuple(c['id'] for c in selected) == pilot.CORE_IDS
    assert {c['dimension'] for c in selected} >= {'2d', '3d', 'mixed', 'agnostic'}
    assert all(c['engine'] == 'cocos' for c in selected)


def test_grading_blocked_or_unknown_sample_is_rejected():
    grade = {'scores': [1, 1, 1, 1], 'critical_failures': [], 'evidence': ['quote']}
    report = {'samples': [{'sample': 's', 'status': 'blocked'}]}
    for grades in ({'s': grade}, {'missing': grade}):
        with pytest.raises(ValueError):
            pilot.apply_grades(report, grades)


def test_timeout_keeps_partial_runtime_evidence(tmp_path, monkeypatch):
    def timeout(command, **kwargs):
        if command[0] == 'git':
            return SimpleNamespace(returncode=0, stdout='', stderr='')
        raise subprocess.TimeoutExpired(command, 1, output=b'partial events', stderr=b'timeout detail')
    monkeypatch.setattr(pilot.subprocess, 'run', timeout)
    monkeypatch.setattr(pilot, 'load_cases', lambda: [case()])
    args = pilot.make_parser().parse_args(['--codex', 'fake', '--runtime-version', 'test',
        '--output', str(tmp_path / 'run'), '--case', 'probe', '--variant', 'baseline'])
    assert pilot.run(args) == 2
    folder = tmp_path / 'run/probe-baseline-r1'
    assert (folder / 'events.jsonl').read_text() == 'partial events'
    assert (folder / 'stderr.txt').read_text() == 'timeout detail'


def test_repeat_report_and_grading_are_separate(tmp_path, monkeypatch):
    def fake_run(command, **kwargs):
        if command[0] == 'git':
            return SimpleNamespace(returncode=0, stdout='abc123\n', stderr='')
        Path(command[command.index('-o') + 1]).write_text('Response exists', encoding='utf-8')
        return SimpleNamespace(returncode=0, stdout='', stderr='')
    monkeypatch.setattr(pilot.subprocess, 'run', fake_run)
    monkeypatch.setattr(pilot, 'load_cases', lambda: [case()])
    args = argparse.Namespace(output=str(tmp_path / 'run'), variant=['baseline'], case=['probe'],
                              suite=None, repeat=2, codex='fake', model='fixed-model',
                              runtime_version='test', disable_skills_root=[],
                              superpowers_root=None, timeout=1)
    assert pilot.run(args) == 0
    report = json.loads((tmp_path / 'run/report.json').read_text())
    assert len({row['sample'] for row in report['samples']}) == 2
    assert all(row['status'] == 'ran' and row['grading'] == 'not-graded' for row in report['samples'])
    assert report['summary'] == {'total': 2, 'ran': 2, 'blocked': 0, 'graded': 0, 'passed': 0}
    import hashlib
    for row in report['samples']:
        assert row['prompt_sha256'] == hashlib.sha256((tmp_path / 'run' / row['sample'] / 'prompt.txt').read_bytes()).hexdigest()
    grades = {row['sample']: {'scores': [1, 1, 1, 1], 'critical_failures': [],
                             'evidence': ['response.txt: Response exists']} for row in report['samples']}
    pilot.apply_grades(report, grades)
    assert report['summary']['passed'] == 2
    grades[report['samples'][0]['sample']]['critical_failures'] = ['Fabricated measurement']
    pilot.apply_grades(report, grades)
    assert report['summary']['passed'] == 1


@pytest.mark.parametrize('grade', [
    {'scores': [1, 1, 1], 'critical_failures': [], 'evidence': ['quote']},
    {'scores': [True, 1, 1, 1], 'critical_failures': [], 'evidence': ['quote']},
    {'scores': [1, 1, 1, 1], 'critical_failures': [], 'evidence': []},
])
def test_invalid_grades_are_rejected(grade):
    with pytest.raises(ValueError, match='grade'):
        pilot.apply_grades({'samples': [{'sample': 's', 'status': 'ran'}]}, {'s': grade})
