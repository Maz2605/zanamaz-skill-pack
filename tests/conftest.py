from pathlib import Path
import shutil

import pytest


@pytest.fixture
def project():
    return Path(__file__).resolve().parents[1]


@pytest.fixture
def skill_root(tmp_path, project):
    root = tmp_path / "skills"
    shutil.copytree(project / "tests/fixtures/valid", root)
    return root


@pytest.fixture
def production_project(tmp_path, project):
    """Disposable authored source, separate from the shipped fixture and workspace."""
    root = tmp_path / "production-project"
    root.mkdir()
    shutil.copyfile(project / "pyproject.toml", root / "pyproject.toml")
    shutil.copytree(project / "adapters", root / "adapters")
    skill = root / "skills" / "authored-probe"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: authored-probe\ndescription: A disposable authored-source test\n---\nTest instructions.\n", encoding="utf-8")
    return root
