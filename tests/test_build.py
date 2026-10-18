import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import zipfile
import pytest

from game_agent_toolkit.build import build, distribution, BuildError


def test_packages_have_matching_source_bytes_and_archives(project, skill_root, tmp_path):
    output = tmp_path / "output"
    report = build(project, skill_root, output, "all", fixture_mode=True)
    original = (skill_root / "toolkit-probe/SKILL.md").read_bytes()
    for target, manifest in [("codex", "plugin.json"), ("claude", ".claude-plugin/plugin.json"), ("gemini", "gemini-extension.json")]:
        assert (output / target / "skills/toolkit-probe/SKILL.md").read_bytes() == original
        assert json.loads((output / target / manifest).read_text())["name"] == "game-agent-toolkit-fixture"
        with zipfile.ZipFile(output / f"{target}.zip") as archive:
            assert archive.read("skills/toolkit-probe/SKILL.md") == original
    assert report["fixture_mode"] is True
    assert report["skill_count"] == 1


def test_dynamic_discovery_and_rebuild_removes_stale_files(project, skill_root, tmp_path):
    out = tmp_path / "out"
    build(project, skill_root, out, "all", fixture_mode=True)
    (out / "codex/stale.txt").write_text("old")
    folder = skill_root / "second-probe"
    folder.mkdir()
    (folder / "SKILL.md").write_text("---\nname: second-probe\ndescription: Another probe\n---\nReturn SECOND.")
    build(project, skill_root, out, "all", fixture_mode=True)
    assert not (out / "codex/stale.txt").exists()
    for target in ("codex", "claude", "gemini"):
        assert (out / target / "skills/second-probe/SKILL.md").is_file()


def test_reproducible_zip_bytes(project, skill_root, tmp_path):
    out = tmp_path / "out"
    build(project, skill_root, out, "all", fixture_mode=True)
    before = (out / "codex.zip").read_bytes()
    build(project, skill_root, out, "all", fixture_mode=True)
    assert (out / "codex.zip").read_bytes() == before


def test_production_refuses_empty_and_fixture_sources(project, skill_root, tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    with pytest.raises(BuildError, match="No skills"):
        build(project, empty, tmp_path / "out", "all")
    with pytest.raises(BuildError, match="fixture"):
        build(project, skill_root, tmp_path / "out", "all")


@pytest.mark.parametrize("destination", ["root", "skills", "parent", "unmanaged"])
def test_refuses_unsafe_output_without_modifying_it(project, skill_root, tmp_path, destination):
    unmanaged = tmp_path / "unmanaged"
    unmanaged.mkdir()
    (unmanaged / "keep.txt").write_text("keep")
    output = {"root": project, "skills": skill_root, "parent": skill_root.parent, "unmanaged": unmanaged}[destination]
    with pytest.raises(BuildError):
        build(project, skill_root, output, "codex", fixture_mode=True)
    assert (unmanaged / "keep.txt").read_text() == "keep"


def test_distribution_catalogs_and_git_checkout(project, skill_root, tmp_path):
    output = tmp_path / "distribution"
    report = distribution(project, skill_root, output, fixture_mode=True)
    assert (output / "gemini-extension.json").is_file()
    codex = json.loads((output / ".agents/plugins/marketplace.json").read_text())
    claude = json.loads((output / ".claude-plugin/marketplace.json").read_text())
    assert (output / codex["plugins"][0]["source"]["path"]).is_dir()
    assert (output / claude["plugins"][0]["source"]).is_dir()
    expected = hashlib.sha256((skill_root / "toolkit-probe/SKILL.md").read_bytes()).hexdigest()
    assert report["checksums"]["toolkit-probe/SKILL.md"] == expected
    subprocess.run(["git", "init", "-b", "distribution", str(output)], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(output), "add", "."], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(output), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-m", "Fixture"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(output), "tag", "dist-v0.1.0"], check=True, capture_output=True)
    checkout = tmp_path / "checkout"
    subprocess.run(["git", "clone", "--branch", "dist-v0.1.0", str(output), str(checkout)], check=True, capture_output=True)
    assert (checkout / "plugins/codex/skills/toolkit-probe/SKILL.md").read_bytes() == (skill_root / "toolkit-probe/SKILL.md").read_bytes()
    assert (checkout / "gemini-extension.json").is_file()


@pytest.mark.parametrize("operation", [build, distribution])
@pytest.mark.parametrize("nested", [False, True])
def test_source_root_symlink_is_not_hidden_by_resolution(project, skill_root, tmp_path, operation, nested):
    alias = tmp_path / "alias"
    try:
        alias.symlink_to(skill_root.parent if nested else skill_root, target_is_directory=True)
    except OSError:
        pytest.skip("Symlink creation is unavailable on this host")
    with pytest.raises(BuildError, match="real directory"):
        operation(project, alias / "skills" if nested else alias, tmp_path / "out", fixture_mode=True)


def test_production_packages_and_marketplace_use_actual_identity(production_project):
    project = production_project
    packages = project / "dist/packages"
    published = project / "dist/distribution"
    report = build(project, project / "skills", packages, "all")
    distribution(project, project / "skills", published, publisher="Actual test owner")
    assert report["fixture_mode"] is False
    for runtime in ("codex", "claude", "gemini"):
        assert not (packages / runtime / "FIXTURE-ONLY.txt").exists()
    assert json.loads((published / "gemini-extension.json").read_text())["name"] == "game-agent-toolkit"
    catalog = json.loads((published / ".claude-plugin/marketplace.json").read_text())
    assert catalog["owner"]["name"] == "Actual test owner"
    assert catalog["plugins"][0]["name"] == "game-agent-toolkit"


def test_production_distribution_requires_real_publisher(production_project):
    project = production_project
    with pytest.raises(BuildError, match="publisher"):
        distribution(project, project / "skills", project / "dist/distribution")
    assert not (project / "dist/distribution").exists()


def test_failed_rebuild_preserves_previous_output(production_project):
    project = production_project
    output = project / "dist/packages"
    build(project, project / "skills", output, "all")
    before = {p.relative_to(output).as_posix(): p.read_bytes() for p in output.rglob("*") if p.is_file()}
    # Fail after the first runtime has been rendered into staging.
    (project / "adapters/claude/plugin.json").write_text("{}", encoding="utf-8")
    with pytest.raises(BuildError, match="manifest"):
        build(project, project / "skills", output, "all")
    after = {p.relative_to(output).as_posix(): p.read_bytes() for p in output.rglob("*") if p.is_file()}
    assert after == before
    assert not list(output.parent.glob(".gat-stage-*"))
