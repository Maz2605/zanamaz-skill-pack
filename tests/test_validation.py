from pathlib import Path
import os
import pytest

from game_agent_toolkit.validation import validate


def write_skill(root, text, name="sample"):
    folder = root / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "SKILL.md").write_text(text, encoding="utf-8")
    return folder


def test_empty_source_and_valid_fixture(tmp_path, skill_root):
    empty = tmp_path / "empty"
    empty.mkdir()
    assert validate(empty).ok
    result = validate(skill_root)
    assert result.ok, result.errors
    assert [skill.name for skill in result.skills] == ["toolkit-probe"]


@pytest.mark.parametrize("header, fragment", [
    ("name: sample\nname: another\ndescription: hi", "duplicate"),
    ("name: sample\ndescription: []", "description"),
    ("name: SAMPLE\ndescription: hi", "name"),
    ("name: other\ndescription: hi", "directory"),
    ("name: sample\ndescription: hi\nunknown: true", "field"),
    ("name: [broken", "YAML"),
    ("name: sample\ndescription: hi", "body"),
])
def test_rejects_bad_metadata(tmp_path, header, fragment):
    body = "" if fragment == "body" else "Content."
    write_skill(tmp_path, f"---\n{header}\n---\n{body}")
    result = validate(tmp_path)
    assert not result.ok
    assert fragment.lower() in " ".join(result.errors).lower()


def test_aggregates_missing_link_errors_and_skips_code(tmp_path):
    write_skill(tmp_path, """---
name: sample
description: A probe
---
[missing](missing.md)
[other][note]
[note]: references/no.md
`[ignored](inline-missing.md)`
```md
[ignored](code-missing.md)
```
[web](https://example.com) [mail](mailto:x@example.com) [anchor](#here)
""")
    result = validate(tmp_path)
    assert len(result.errors) == 2, result.errors


@pytest.mark.parametrize("link", ["../outside.md", "/tmp/secret", "C:/secret", "file:///secret", "%2e%2e/outside.md"])
def test_rejects_nonportable_and_escaping_links(tmp_path, link):
    write_skill(tmp_path, f"---\nname: sample\ndescription: hi\n---\n[bad]({link})")
    assert not validate(tmp_path).ok


def test_checks_links_inside_references_and_excludes_unrelated_files(skill_root):
    folder = skill_root / "toolkit-probe"
    (folder / ".env").write_text("SECRET", encoding="utf-8")
    (folder / "scratch.txt").write_text("scratch", encoding="utf-8")
    result = validate(skill_root)
    assert result.ok
    assert ".env" not in result.skills[0].files
    assert "scratch.txt" not in result.skills[0].files
    (folder / "references/notes.md").write_text("[bad](gone.md)", encoding="utf-8")
    assert not validate(skill_root).ok


def test_symlink_escape_is_rejected(tmp_path):
    folder = write_skill(tmp_path / "skills", "---\nname: sample\ndescription: hi\n---\nContent")
    outside = tmp_path / "outside.txt"
    outside.write_text("secret", encoding="utf-8")
    try:
        (folder / "references").symlink_to(tmp_path, target_is_directory=True)
    except OSError:
        pytest.skip("Symlink creation is unavailable on this host")
    assert not validate(folder.parent).ok


def test_missing_root_and_unrecognized_directory_are_errors(tmp_path):
    assert not validate(tmp_path / "absent").ok
    (tmp_path / "unfinished").mkdir()
    assert not validate(tmp_path).ok


def test_percent_encoded_hash_is_part_of_filename(tmp_path):
    folder = write_skill(tmp_path, "---\nname: sample\ndescription: hi\n---\n[notes](references/notes%231.md)")
    (folder / "references").mkdir()
    (folder / "references/notes#1.md").write_text("Notes", encoding="utf-8")
    result = validate(tmp_path)
    assert result.ok, result.errors
