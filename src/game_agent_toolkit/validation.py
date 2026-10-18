"""Offline validation with a closed, portable skill-file allowlist."""
from dataclasses import dataclass, field
from pathlib import Path, PureWindowsPath
import re
from urllib.parse import unquote, urlsplit

import yaml


class UniqueLoader(yaml.SafeLoader):
    pass


def _mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str):
            raise yaml.YAMLError("mapping keys must be strings")
        if key in result:
            raise yaml.YAMLError(f"duplicate key: {key}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
EXTENSIONS = {
    "references": {".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".tsv", ".cs", ".hlsl", ".shader", ".glsl", ".ts", ".js", ".html", ".css"},
    "scripts": {".py", ".ps1", ".sh", ".js", ".ts", ".cs"},
    "assets": {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".json", ".txt", ".md", ".csv", ".ttf", ".woff", ".woff2", ".wav", ".mp3", ".pdf"},
}


@dataclass
class Skill:
    name: str
    path: Path
    files: dict[str, Path]
    fixture: bool = False


@dataclass
class ValidationReport:
    skills: list[Skill] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    @property
    def ok(self):
        return not self.errors

    def as_dict(self):
        return {"status": "passed" if self.ok else "failed", "skill_count": len(self.skills), "skills": [s.name for s in self.skills], "errors": self.errors}


def _content(text):
    """Remove fenced and inline code before interpreting Markdown links."""
    lines = []
    fence = None
    length = 0
    for line in text.splitlines():
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if fence:
            if match and match[1][0] == fence and len(match[1]) >= length:
                fence = None
            continue
        if match:
            fence, length = match[1][0], len(match[1])
            continue
        lines.append(line)
    return re.sub(r"(`+).*?\1", "", "\n".join(lines), flags=re.S)


def _links(text):
    cleaned = _content(text)
    # Inline destinations support angle-bracket paths and one nested pair of parentheses.
    for match in re.finditer(r"!?\[[^\]\n]*\]\(\s*(<[^>]+>|(?:[^\s()]|\([^()]*\))+)\s*(?:[\"'][^\n]*?[\"'])?\s*\)", cleaned):
        yield match[1].strip("<>")
    for match in re.finditer(r"^\s{0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)", cleaned, re.M):
        yield match[1].strip("<>")


def _files(folder, errors):
    files = {"SKILL.md": folder / "SKILL.md"}
    portable_names = set()
    # Never follow directory links or junctions, including loops within the skill.
    def walk(directory):
        for item in sorted(directory.iterdir()):
            relative = item.relative_to(folder)
            if item.is_symlink() or item.is_junction():
                errors.append(f"{item}: symlinks/junctions are not portable")
                continue
            if any(part.startswith(".") for part in relative.parts):
                continue
            if item.is_dir():
                if relative.parts[0] in EXTENSIONS:
                    walk(item)
                continue
            allowed = len(relative.parts) > 1 and item.suffix.lower() in EXTENSIONS.get(relative.parts[0], set())
            if allowed:
                key = relative.as_posix()
                if key.casefold() in portable_names:
                    errors.append(f"{item}: duplicate portable file path")
                portable_names.add(key.casefold())
                files[key] = item
    walk(folder)
    return files


def validate(root: Path) -> ValidationReport:
    root = Path(root).absolute()
    result = ValidationReport()
    if not root.is_dir() or any(path.is_symlink() or path.is_junction() for path in (root, *root.parents)):
        result.errors.append(f"{root}: skills root must be an existing real directory")
        return result
    names = set()
    for folder in sorted(root.iterdir()):
        if folder.name.startswith("."):
            continue
        if folder.is_symlink() or folder.is_junction():
            result.errors.append(f"{folder}: symlinks/junctions are not portable")
            continue
        if not folder.is_dir():
            continue
        source = folder / "SKILL.md"
        if folder.name.casefold() in names:
            result.errors.append(f"{folder}: duplicate skill name")
        names.add(folder.name.casefold())
        files = _files(folder, result.errors)
        if not source.is_file() or source.is_symlink():
            result.errors.append(f"{source}: missing real SKILL.md")
            continue
        try:
            text = source.read_text(encoding="utf-8-sig")
            match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)(.*)\Z", text, re.S)
            if not match:
                raise ValueError("missing YAML frontmatter")
            data = yaml.load(match[1], Loader=UniqueLoader)
            if not isinstance(data, dict):
                raise ValueError("frontmatter must be a mapping")
            if set(data) - FIELDS:
                result.errors.append(f"{source}: unsupported field(s): {', '.join(sorted(set(data) - FIELDS))}")
            name = data.get("name")
            if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name):
                result.errors.append(f"{source}: invalid name")
            if name != folder.name:
                result.errors.append(f"{source}: name must match directory")
            description = data.get("description")
            if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
                result.errors.append(f"{source}: description must contain 1-1024 characters")
            metadata = data.get("metadata", {})
            if not isinstance(metadata, dict) or any(not isinstance(v, str) for v in metadata.values()):
                raise ValueError("metadata must map strings to strings")
            for key in ("license", "compatibility", "allowed-tools"):
                if key in data and not isinstance(data[key], str):
                    result.errors.append(f"{source}: {key} must be a string")
            if "compatibility" in data and isinstance(data["compatibility"], str) and len(data["compatibility"]) > 500:
                result.errors.append(f"{source}: compatibility exceeds 500 characters")
            if not match[2].strip():
                result.errors.append(f"{source}: skill body must not be empty")
            for key, path in files.items():
                if path.suffix.lower() != ".md":
                    continue
                for link in _links(path.read_text(encoding="utf-8-sig")):
                    if link.startswith("#"):
                        continue
                    parsed = urlsplit(link)
                    decoded = unquote(parsed.path)
                    if parsed.scheme.lower() in {"http", "https", "mailto"}:
                        continue
                    if parsed.scheme or parsed.netloc or Path(decoded).is_absolute() or PureWindowsPath(decoded).is_absolute() or "\\" in decoded:
                        result.errors.append(f"{path}: nonportable reference: {link}")
                        continue
                    target = (path.parent / decoded).resolve()
                    if not target.is_relative_to(folder.resolve()):
                        result.errors.append(f"{path}: reference escapes skill: {link}")
                    elif not target.is_file() or target.relative_to(folder.resolve()).as_posix() not in files:
                        result.errors.append(f"{path}: reference missing or excluded from package: {link}")
            result.skills.append(Skill(folder.name, folder, files, metadata.get("gat-fixture") == "true"))
        except (OSError, UnicodeError, yaml.YAMLError, ValueError, RecursionError) as error:
            result.errors.append(f"{source}: YAML/content error: {error}")
    return result
