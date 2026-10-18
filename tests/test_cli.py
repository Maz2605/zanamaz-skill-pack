import json
import os
import subprocess
import sys


def invoke(project, *args):
    return subprocess.run([sys.executable, "-m", "game_agent_toolkit", "--project", str(project), *args], capture_output=True, text=True)


def test_empty_validation_and_build_failure(project, tmp_path):
    # Exercise the empty-source contract independently of authored skills.
    import shutil
    empty_project = tmp_path / "empty-project"
    (empty_project / "skills").mkdir(parents=True)
    shutil.copyfile(project / "pyproject.toml", empty_project / "pyproject.toml")
    result = invoke(empty_project, "validate")
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["skill_count"] == 0
    assert invoke(empty_project, "build").returncode == 1


def test_fixture_options_are_required_and_json_report(project, tmp_path):
    assert invoke(project, "build", "--fixture-mode").returncode == 2
    result = invoke(project, "build", "--fixture-mode", "--skills-root", str(project / "tests/fixtures/valid"), "--output", str(tmp_path / "out"))
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["skill_count"] == 1


def test_smoke_missing_runtime_never_claims_pass(project, monkeypatch):
    from game_agent_toolkit.smoke import smoke
    monkeypatch.setenv("PATH", "")
    report = smoke("claude")
    assert report["status"] == "blocked"
    assert report["steps"]["invocation"]["status"] == "not-run"
    assert report["steps"]["manifest"]["status"] == "not-run"


def test_smoke_detects_tampered_packaged_skill(project, skill_root, tmp_path, monkeypatch):
    from game_agent_toolkit.build import build
    from game_agent_toolkit.smoke import smoke
    output = tmp_path / "packages"
    build(project, skill_root, output, "codex", fixture_mode=True)
    (output / "codex/skills/toolkit-probe/SKILL.md").write_text("tampered", encoding="utf-8")
    monkeypatch.setenv("PATH", "")
    report = smoke("codex", output / "codex")
    assert report["status"] == "failed"
    assert report["steps"]["manifest"]["status"] == "failed"
    assert report["steps"]["invocation"]["status"] == "not-run"
