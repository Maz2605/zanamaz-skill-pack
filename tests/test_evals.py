import importlib.util
import json
from pathlib import Path
from game_agent_toolkit.validation import validate

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('run_pilot', ROOT / 'evals/run_pilot.py')
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


def test_scenario_coverage_and_context_files():
    cases = json.loads((ROOT / 'evals/scenarios.json').read_text(encoding='utf-8'))['cases']
    assert len({case['id'] for case in cases}) == len(cases)
    pilot.validate_cases(cases)
    for name in (skill.name for skill in validate(ROOT / 'skills').skills):
        assert {case['kind'] for case in cases if case['skill'] == name} >= {'engine', 'scope', 'missing'}
        assert {case['engine'] for case in cases if case['skill'] == name and case['kind'] == 'engine'} == {'unity', 'cocos'}
    for case in cases:
        assert case['prompt'] and case['expected'] and case['forbidden'] and case['evidence']
        assert all((ROOT / 'evals' / path).is_file() for path in case['context'])


def test_baseline_prompt_excludes_guidance_and_grading():
    case = {'skill': 'analyze', 'engine': 'unity', 'prompt': 'Inspect Popup', 'context': ['fixtures/unity/Popup.cs'], 'expected': ['SECRET RUBRIC']}
    prompt = pilot.make_prompt(case, 'baseline')
    assert 'Applicable toolkit guidance' not in prompt
    assert 'SECRET RUBRIC' not in prompt
    assert '1: // Source-only fixture' in prompt
    assert 'Do not call tools' in prompt


def test_toolkit_payload_selects_only_requested_engine():
    case = {'skill': 'analyze', 'engine': 'cocos', 'prompt': 'Inspect Popup', 'context': []}
    prompt = pilot.make_prompt(case, 'toolkit')
    assert 'Applicable toolkit guidance (skills/analyze/references/cocos.md)' in prompt
    assert 'Applicable toolkit guidance (skills/analyze/references/unity.md)' not in prompt
    assert 'Available Superpowers guidance' not in prompt


def test_superpowers_payload_requires_explicit_dependency(tmp_path):
    import pytest
    case = {'skill': 'debug', 'engine': 'unity', 'prompt': 'Inspect only', 'context': []}
    with pytest.raises(ValueError, match='requires --superpowers-root'):
        pilot.make_prompt(case, 'superpowers')
    folder = tmp_path / 'systematic-debugging'
    folder.mkdir()
    (folder / 'SKILL.md').write_text('SUPPLIED DEPENDENCY', encoding='utf-8')
    prompt = pilot.make_prompt(case, 'superpowers', tmp_path)
    assert 'SUPPLIED DEPENDENCY' in prompt
    assert 'Applicable toolkit guidance' not in prompt
