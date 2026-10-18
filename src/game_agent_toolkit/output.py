"""Managed output transactions. Never delete an unowned directory."""
from contextlib import contextmanager
import json
from pathlib import Path
import shutil
import tempfile
import uuid


class BuildError(ValueError):
    pass


MARKER = ".gat-managed.json"


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def safe_destination(project, source, output, kind, fixture_mode):
    raw = Path(output).absolute()
    for parent in (raw, *raw.parents):
        if parent.is_symlink() or parent.is_junction():
            raise BuildError(f"Output path contains a symlink/junction: {parent}")
    output, project, source = raw.resolve(), project.resolve(), source.resolve()
    if output == project or project.is_relative_to(output) or output.is_relative_to(source) or source.is_relative_to(output):
        raise BuildError("Output overlaps project or skill source")
    if output.is_relative_to(project) and not any(output.is_relative_to(project / name) for name in ("dist", "artifacts")):
        raise BuildError("Project outputs must be inside dist/ or artifacts/")
    if fixture_mode and output.is_relative_to(project / "dist"):
        raise BuildError("Fixture outputs must not use production dist/")
    if ".git" in output.parts:
        raise BuildError("Output must not be inside Git metadata")
    identity = {"tool": "game-agent-toolkit", "format": 1, "kind": kind, "fixture_mode": fixture_mode, "project": str(project)}
    if output.exists():
        try:
            if not output.is_dir() or json.loads((output / MARKER).read_text(encoding="utf-8")) != identity:
                raise BuildError("Refusing to replace unmanaged or differently owned output")
            if (output / ".git").exists():
                raise BuildError("Refusing to replace a Git working tree")
        except (OSError, ValueError) as error:
            raise BuildError(f"Refusing to replace unmanaged output: {output}") from error
    return output, identity


@contextmanager
def transaction(project, source, output, kind, fixture_mode):
    output, identity = safe_destination(project, source, output, kind, fixture_mode)
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".gat-stage-", dir=output.parent))
    backup = None
    try:
        write_json(staging / MARKER, identity)
        yield staging
        # Recheck after rendering before replacing any existing result.
        safe_destination(project, source, output, kind, fixture_mode)
        if output.exists():
            backup = output.with_name(f".gat-backup-{uuid.uuid4().hex}")
            output.rename(backup)
        try:
            staging.rename(output)
        except OSError:
            if backup:
                backup.rename(output)
                backup = None
            raise
        if backup:
            shutil.rmtree(backup)
    finally:
        if staging.exists():
            shutil.rmtree(staging)
