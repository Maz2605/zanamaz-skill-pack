"""Production-source integration: real content, not the packaging probe."""
import hashlib
import json

from game_agent_toolkit.build import build, distribution, MANIFESTS
from game_agent_toolkit.validation import validate


NAMES = {'game-dev', 'brainstorm', 'analyze', 'feature-docs', 'plan', 'implement', 'debug', 'optimize', 'review', 'test'}


def test_authored_catalog_and_self_contained_references(project):
    report = validate(project / 'skills')
    assert report.ok, report.errors
    assert {skill.name for skill in report.skills} == NAMES
    for skill in report.skills:
        assert not skill.fixture
        assert {f'references/{name}.md' for name in ('shared', 'unity', 'cocos', 'superpowers')} <= skill.files.keys()


def test_authored_packages_and_distribution_preserve_source(project, tmp_path):
    packages = tmp_path / 'packages'
    report = build(project, project / 'skills', packages)
    assert report['skill_count'] == len(NAMES)
    assert report['fixture_mode'] is False
    assert report['verification'] == 'static-packaging'
    for target, manifest in MANIFESTS.items():
        assert json.loads((packages / target / manifest).read_text())['name'] == 'game-agent-toolkit'
        for relative, digest in report['checksums'].items():
            assert hashlib.sha256((packages / target / 'skills' / relative).read_bytes()).hexdigest() == digest
    output = tmp_path / 'distribution'
    dist = distribution(project, project / 'skills', output, publisher='Maz2605')
    assert dist['checksums'] == report['checksums']
    assert (output / '.agents/plugins/marketplace.json').is_file()
    assert (output / '.claude-plugin/marketplace.json').is_file()
    for prefix in ('', 'plugins/codex', 'plugins/claude'):
        for relative, digest in dist['checksums'].items():
            assert hashlib.sha256((output / prefix / 'skills' / relative).read_bytes()).hexdigest() == digest
