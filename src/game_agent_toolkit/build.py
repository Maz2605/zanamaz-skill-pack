"""Build validated runtime packages and a Git-ready distribution tree."""
from importlib import resources
from importlib.metadata import version as installed_version
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import tomllib
import zipfile

from .output import BuildError, transaction, write_json
from .validation import validate

TARGETS = ("codex", "claude", "gemini")
MANIFESTS = {"codex": "plugin.json", "claude": ".claude-plugin/plugin.json", "gemini": "gemini-extension.json"}


def project_info(project):
    data = tomllib.loads((project / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    if data.get("name") != "game-agent-toolkit" or not re.fullmatch(r"\d+\.\d+\.\d+(?:-[a-z0-9.]+)?", data["version"]):
        raise BuildError("Invalid toolkit project identity or version")
    commit = None
    dirty = None
    try:
        def git(*args):
            return subprocess.run(["git", "-C", str(project), *args], check=True, capture_output=True, text=True, timeout=10).stdout.strip()
        if Path(git("rev-parse", "--show-toplevel")).resolve() == project.resolve():
            dirty = bool(git("status", "--porcelain", "--untracked-files=normal"))
            try:
                commit = git("rev-parse", "--verify", "HEAD")
            except subprocess.CalledProcessError:
                pass
    except (OSError, subprocess.SubprocessError):
        pass
    return {"version": data["version"], "source_commit": commit, "source_dirty": dirty}


def _inputs(project, root, fixture_mode):
    result = validate(root)
    if not result.ok:
        raise BuildError("Validation failed:\n" + "\n".join(result.errors))
    if not result.skills:
        raise BuildError("No skills available; production builds require real skills")
    if not fixture_mode and ((root / ".gat-fixture").exists() or any(s.fixture for s in result.skills)):
        raise BuildError("Refusing fixture source in a production build")
    if not fixture_mode and root.resolve() != (project / "skills").resolve():
        raise BuildError("Production builds must use the project's skills/ source")
    checksums = {f"{s.name}/{key}": hashlib.sha256(path.read_bytes()).hexdigest() for s in result.skills for key, path in sorted(s.files.items())}
    report = {"status": "passed", "verification": "static-packaging", **project_info(project), "fixture_mode": fixture_mode, "skill_count": len(result.skills), "checksums": checksums}
    return result.skills, report


def _manifest(project, target, report):
    filename = "gemini-extension.json" if target == "gemini" else "plugin.json"
    local = project / "adapters" / target / filename
    if local.is_file():
        text = local.read_text(encoding="utf-8")
    else:
        text = resources.files("game_agent_toolkit").joinpath("adapters", target, filename).read_text(encoding="utf-8")
    manifest = json.loads(text)
    values = {"${name}": "game-agent-toolkit-fixture" if report["fixture_mode"] else "game-agent-toolkit", "${version}": report["version"], "${description}": "Packaging fixture only. Do not publish." if report["fixture_mode"] else "Shared game development skills for coding agents.", "${display_name}": "Game Agent Toolkit Fixture" if report["fixture_mode"] else "Game Agent Toolkit"}
    def render(value):
        if isinstance(value, dict):
            return {key: render(item) for key, item in value.items()}
        if isinstance(value, list):
            return [render(item) for item in value]
        return values.get(value, value) if isinstance(value, str) else value
    rendered = render(manifest)
    required = {"name", "version", "description"} | ({"$schema"} if target == "codex" else set())
    optional = {"author", "homepage", "repository", "keywords", "extensions"} if target == "codex" else set()
    if not required <= set(rendered) or set(rendered) - required - optional or any(not isinstance(rendered[key], str) or not rendered[key] for key in required) or "${" in json.dumps(rendered):
        raise BuildError(f"Invalid minimal {target} manifest")
    if target == "codex" and "extensions" in rendered:
        extension = rendered["extensions"]
        if not isinstance(extension, dict) or not isinstance(extension.get("com.openai"), dict) or not isinstance(extension["com.openai"].get("interface"), dict):
            raise BuildError("Invalid Codex interface metadata")
    return rendered


def codex_compatibility(manifest):
    """Legacy Codex hosts use this overlay; portable identity stays canonical."""
    compat = {key: value for key, value in manifest.items() if key not in {"$schema", "extensions"}}
    compat["skills"] = "./skills/"
    compat.update(manifest.get("extensions", {}).get("com.openai", {}))
    return compat


def _package(project, target, destination, skills, report):
    manifest = _manifest(project, target, report)
    write_json(destination / MANIFESTS[target], manifest)
    if target == "codex":
        write_json(destination / ".codex-plugin/plugin.json", codex_compatibility(manifest))
    for skill in skills:
        for key, path in sorted(skill.files.items()):
            output = destination / "skills" / skill.name / key
            output.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, output)
    write_json(destination / "gat-package.json", report)
    if report["fixture_mode"]:
        (destination / "FIXTURE-ONLY.txt").write_text("Not production content. Never publish this package.\n", encoding="utf-8")
    _verify(destination, report, target)


def _verify(package, report, target):
    manifest = json.loads((package / MANIFESTS[target]).read_text(encoding="utf-8"))
    expected_name = "game-agent-toolkit-fixture" if report["fixture_mode"] else "game-agent-toolkit"
    if manifest.get("name") != expected_name or manifest.get("version") != report["version"]:
        raise BuildError(f"{target}: manifest identity mismatch")
    if target == "codex":
        overlay = json.loads((package / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        if overlay != codex_compatibility(manifest):
            raise BuildError("codex: compatibility manifest differs from portable metadata")
    actual = {path.relative_to(package / "skills").as_posix(): hashlib.sha256(path.read_bytes()).hexdigest() for path in sorted((package / "skills").rglob("*")) if path.is_file()}
    if actual != report["checksums"]:
        raise BuildError(f"{target}: packaged content differs from validated source")


def _archive(folder, archive_path):
    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                name = path.relative_to(folder).as_posix()
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = (0o100755 if path.suffix == ".sh" else 0o100644) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(archive_path) as archive:
        if archive.testzip() is not None:
            raise BuildError("Archive integrity check failed")
        for entry in archive.namelist():
            if archive.read(entry) != (folder / entry).read_bytes():
                raise BuildError("Archive content mismatch")


def build(project, skills_root, output, target="all", *, fixture_mode=False):
    project, skills_root = Path(project).resolve(), Path(skills_root).absolute()
    if target not in (*TARGETS, "all"):
        raise BuildError(f"Unknown target: {target}")
    skills, report = _inputs(project, skills_root, fixture_mode)
    targets = TARGETS if target == "all" else (target,)
    report["targets"] = list(targets)
    with transaction(project, skills_root, output, "packages", fixture_mode) as stage:
        for runtime in targets:
            _package(project, runtime, stage / runtime, skills, report)
            _archive(stage / runtime, stage / f"{runtime}.zip")
        report["archives"] = {f"{runtime}.zip": hashlib.sha256((stage / f"{runtime}.zip").read_bytes()).hexdigest() for runtime in targets}
        write_json(stage / "build-report.json", report)
    return report


def distribution(project, skills_root, output, *, fixture_mode=False, publisher=None):
    project, skills_root = Path(project).resolve(), Path(skills_root).absolute()
    skills, report = _inputs(project, skills_root, fixture_mode)
    if not publisher:
        if not fixture_mode:
            raise BuildError("Distribution requires --publisher with the actual marketplace owner name")
        publisher = "Fixture publisher"
    name = "game-agent-toolkit-fixture" if fixture_mode else "game-agent-toolkit"
    with transaction(project, skills_root, output, "distribution", fixture_mode) as stage:
        # Distribution is a byte-for-byte artifact; autocrlf must not alter hashes.
        (stage / ".gitattributes").write_text("* -text\n", encoding="utf-8")
        _package(project, "gemini", stage, skills, report)
        for runtime in ("codex", "claude"):
            _package(project, runtime, stage / "plugins" / runtime, skills, report)
        codex = {"name": name, "interface": {"displayName": "Game Agent Toolkit Fixture" if fixture_mode else "Game Agent Toolkit"}, "plugins": [{"name": name, "source": {"source": "local", "path": "./plugins/codex"}, "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": "Productivity"}]}
        claude = {"name": name, "owner": {"name": publisher}, "plugins": [{"name": name, "source": "./plugins/claude"}]}
        write_json(stage / ".agents/plugins/marketplace.json", codex)
        write_json(stage / ".claude-plugin/marketplace.json", claude)
        for catalog, catalog_path in ((codex, ".agents/plugins/marketplace.json"), (claude, ".claude-plugin/marketplace.json")):
            loaded = json.loads((stage / catalog_path).read_text(encoding="utf-8"))
            for plugin in loaded["plugins"]:
                relative = plugin["source"]["path"] if isinstance(plugin["source"], dict) else plugin["source"]
                path = (stage / relative).resolve()
                if not path.is_relative_to(stage.resolve()) or not path.is_dir():
                    raise BuildError("Invalid marketplace source path")
        write_json(stage / "distribution-report.json", report)
        (stage / "README.md").write_text("# Game Agent Toolkit — generated distribution\n\nDo not edit generated files. See the source repository installation guide.\n" + ("\nFIXTURE ONLY — DO NOT PUBLISH.\n" if fixture_mode else ""), encoding="utf-8")
    return report
