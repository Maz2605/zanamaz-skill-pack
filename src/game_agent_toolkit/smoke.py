"""Non-mutating runtime preflight. Never install, authenticate or invoke a model."""
from pathlib import Path
import json
import os
import shutil
import subprocess

from .build import TARGETS, MANIFESTS, _verify, BuildError


def smoke(target, package=None):
    if target not in TARGETS:
        raise ValueError(f"Unknown target: {target}")
    steps = {key: {"status": "not-run"} for key in ("manifest", "package", "discovery", "invocation")}
    report = {"target": target, "status": "not-run", "steps": steps, "runtime": None, "note": "Preflight only. Runtime acceptance, installation, discovery and invocation require separate evidence."}
    if package:
        try:
            package = Path(package)
            data = json.loads((package / "gat-package.json").read_text(encoding="utf-8"))
            _verify(package, data, target)
            steps["manifest"] = {"status": "static-validated", "note": "Local shape/content checks only; not runtime acceptance."}
        except (OSError, ValueError, KeyError) as error:
            steps["manifest"] = {"status": "failed", "error": str(error)}
            report["status"] = "failed"
    executable = shutil.which(target)
    if not executable:
        report["status"] = "failed" if report["status"] == "failed" else "blocked"
        report["reason"] = "Runtime executable not found in PATH"
        return report
    command = [executable, "--version"]
    if os.name == "nt" and Path(executable).suffix.lower() == ".ps1":
        host = shutil.which("pwsh") or shutil.which("powershell")
        if not host:
            report.update(status="blocked", reason="PowerShell host not found")
            return report
        command = [host, "-NoProfile", "-NonInteractive", "-File", executable, "--version"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=30)
        report["runtime"] = {"executable": executable, "version": result.stdout.strip(), "exit_code": result.returncode, "diagnostics": result.stderr.strip()}
        if result.returncode:
            if report["status"] != "failed":
                report["status"] = "blocked"
            report["reason"] = "Runtime version probe failed"
    except (OSError, subprocess.SubprocessError) as error:
        if report["status"] != "failed":
            report["status"] = "blocked"
        report["reason"] = str(error)
    return report
