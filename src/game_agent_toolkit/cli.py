"""Command-line interface. Reports are JSON; no agent settings are modified."""
import argparse
from importlib.metadata import version
import json
from pathlib import Path
import sys

from .build import build, distribution, TARGETS, BuildError
from .validation import validate
from .smoke import smoke


def main(argv=None):
    parser = argparse.ArgumentParser(prog="gat", description="Validate and package shared game-agent skills.")
    parser.add_argument("--version", action="version", version=version("game-agent-toolkit"))
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Toolkit source root (default: current directory)")
    commands = parser.add_subparsers(dest="command", required=True)
    validation = commands.add_parser("validate", help="Validate skills without building")
    validation.add_argument("--skills-root", type=Path)
    for name in ("build", "distribution"):
        command = commands.add_parser(name)
        command.add_argument("--skills-root", type=Path)
        command.add_argument("--output", type=Path)
        command.add_argument("--fixture-mode", action="store_true")
        if name == "build":
            command.add_argument("--target", choices=(*TARGETS, "all"), default="all")
        else:
            command.add_argument("--publisher", help="Actual marketplace owner; required for production distribution")
    probe = commands.add_parser("smoke", help="Read-only runtime preflight, not an install or invocation test")
    probe.add_argument("--target", choices=(*TARGETS, "all"), default="all")
    probe.add_argument("--package", type=Path, help="One runtime package, or packages root for target all")
    args = parser.parse_args(argv)
    project = args.project.resolve()
    if args.command in ("build", "distribution") and args.fixture_mode and (not args.skills_root or not args.output):
        parser.error("--fixture-mode requires explicit --skills-root and --output")
    if args.command in ("build", "distribution") and not (project / "pyproject.toml").is_file():
        parser.error("--project must identify the toolkit source checkout")
    try:
        if args.command == "validate":
            report = validate(args.skills_root or project / "skills")
            print(json.dumps(report.as_dict(), indent=2))
            return 0 if report.ok else 1
        if args.command == "smoke":
            targets = TARGETS if args.target == "all" else (args.target,)
            reports = [smoke(target, (args.package / target if args.target == "all" else args.package) if args.package else None) for target in targets]
            print(json.dumps(reports if args.target == "all" else reports[0], indent=2))
            return 1 if any(r["status"] == "failed" for r in reports) else 2 if any(r["status"] == "blocked" for r in reports) else 0
        source = args.skills_root or project / "skills"
        output = args.output or project / "dist" / ("packages" if args.command == "build" else "distribution")
        if args.command == "build":
            report = build(project, source, output, args.target, fixture_mode=args.fixture_mode)
        else:
            report = distribution(project, source, output, fixture_mode=args.fixture_mode, publisher=args.publisher)
        print(json.dumps(report, indent=2))
        return 0
    except (BuildError, OSError, ValueError, KeyError) as error:
        print(json.dumps({"status": "failed", "error": str(error)}, indent=2), file=sys.stderr)
        return 1
