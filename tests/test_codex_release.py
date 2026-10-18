"""Codex source checkout and generated packages must expose the same plugin."""
import json
import zipfile
import pytest

from game_agent_toolkit.build import build, distribution, _verify, BuildError


def test_codex_packages_include_portable_and_compatibility_metadata(project, tmp_path):
    output = tmp_path / 'packages'
    report = build(project, project / 'skills', output)
    portable = json.loads((output / 'codex/plugin.json').read_text(encoding='utf-8'))
    compat = json.loads((output / 'codex/.codex-plugin/plugin.json').read_text(encoding='utf-8'))
    assert compat['name'] == portable['name'] == 'game-agent-toolkit'
    assert compat['version'] == portable['version'] == report['version']
    assert compat['skills'] == './skills/'
    assert compat['interface'] == portable['extensions']['com.openai']['interface']
    assert compat['interface']['developerName'] == 'Maz2605'
    assert compat['interface']['defaultPrompt']
    assert json.loads((project / '.codex-plugin/plugin.json').read_text(encoding='utf-8')) == compat
    assert json.loads((project / 'plugin.json').read_text(encoding='utf-8')) == portable
    with zipfile.ZipFile(output / 'codex.zip') as archive:
        assert json.loads(archive.read('.codex-plugin/plugin.json')) == compat
    dist = tmp_path / 'distribution'
    distribution(project, project / 'skills', dist, publisher='Maz2605')
    assert json.loads((dist / 'plugins/codex/.codex-plugin/plugin.json').read_text()) == compat


def test_source_marketplace_resolves_to_source_plugin(project):
    catalog = json.loads((project / '.agents/plugins/marketplace.json').read_text(encoding='utf-8'))
    assert catalog['interface']['displayName']
    entry = catalog['plugins'][0]
    assert entry['source']['path'] == './'
    assert entry['name'] == 'game-agent-toolkit'


def test_fixture_metadata_remains_explicitly_labeled(project, skill_root, tmp_path):
    output = tmp_path / 'packages'
    build(project, skill_root, output, fixture_mode=True)
    compat = json.loads((output / 'codex/.codex-plugin/plugin.json').read_text())
    assert compat['name'] == 'game-agent-toolkit-fixture'
    assert 'fixture' in compat['interface']['displayName'].lower()
    assert 'fixture' in compat['description'].lower()


def test_codex_overlay_tampering_is_detected(project, skill_root, tmp_path):
    output = tmp_path / 'packages'
    report = build(project, skill_root, output, fixture_mode=True)
    overlay = output / 'codex/.codex-plugin/plugin.json'
    data = json.loads(overlay.read_text())
    data['skills'] = './missing/'
    overlay.write_text(json.dumps(data))
    with pytest.raises(BuildError, match='compatibility manifest'):
        _verify(output / 'codex', report, 'codex')
