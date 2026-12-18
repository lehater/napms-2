#!/usr/bin/env python3
"""Run fast checks for changed areas locally; reserve full regression for integration."""

from __future__ import annotations

import argparse
import os
import shlex
import signal
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from ci_test_selector import Change, classify_changes, parse_diff, targeted_web_e2e, verify_harness_edits


@dataclass(frozen=True)
class Check:
    label: str
    argv: tuple[str, ...]
    cwd: str = "."
    advisory: bool = False


PY_FAST = (
    Check("Python syntax and names (Ruff core)", ("python", "-m", "ruff", "check", "--select", "E4,E7,E9,F", "src", "tests")),
)
WEB_FAST = (
    Check("TypeScript and production build", ("npm", "--prefix", "web", "run", "build")),
    Check("Web semantic boundary", ("npm", "--prefix", "web", "run", "test:semantic")),
)
FULL = (
    Check("Backend regression and coverage", ("python", "-m", "pytest", "-q", "--cov=napms", "--cov-report=term-missing")),
    *PY_FAST,
    Check("Ruff extended (advisory)", ("python", "-m", "ruff", "check", "src", "tests"), advisory=True),
    Check("Ruff formatting (advisory)", ("python", "-m", "ruff", "format", "--check", "src", "tests"), advisory=True),
    Check("Pyright (advisory)", ("python", "-m", "pyright"), advisory=True),
    *WEB_FAST,
    Check("Web proxy and Playwright E2E", ("npm", "--prefix", "web", "run", "test:e2e")),
    Check("OpenSpec strict", ("openspec", "validate", "--all", "--strict")),
)


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(("git", *args), cwd=root, stderr=subprocess.PIPE)


def changed_entries(root: Path, base: str) -> list[Change]:
    staged = git(root, "diff", "--cached", "--name-status", "-z", "--find-renames", base, "--")
    unstaged = git(root, "diff", "--name-status", "-z", "--find-renames", "--")
    entries = list(parse_diff(staged)) if staged else []
    entries.extend(parse_diff(unstaged) if unstaged else ())
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z")
    if untracked and not untracked.endswith(b"\0"):
        raise ValueError("untracked entries are not NUL terminated")
    entries += [Change("??", (os.fsdecode(p),)) for p in untracked.split(b"\0")[:-1]]
    return entries


def checks_for(root: Path, profile: str, entries: list[Change], base: str | None) -> tuple[Check, ...]:
    if profile == "full":
        return FULL
    checks: list[Check] = []
    if profile in {"python", "mixed"}:
        checks.extend(PY_FAST)
        targeted_tests = sorted({
            p for change in entries for p in change.paths
            if p.startswith("tests/") and p.endswith(".py") and (root / p).is_file()
        })
        if targeted_tests:
            checks.append(Check("Changed Python tests", ("python", "-m", "pytest", "-q", *targeted_tests)))
    if profile in {"web", "mixed"}:
        checks.extend(WEB_FAST)
        specs = sorted({
            change.paths[0].removeprefix("web/") for change in entries
            if targeted_web_e2e(change)
        })
        if specs:
            if not all((root / "web" / spec).is_file() for spec in specs):
                return FULL  # Never silently skip a missing or deleted test target.
            checks.append(Check(
                "Changed Playwright E2E specs",
                ("npm", "exec", "--", "playwright", "test", *specs),
                cwd="web",
            ))
    if profile in {"docs", "docs-spec"}:
        checks.append(Check("Changed documentation whitespace", ("git", "diff", "--check", base or "HEAD")))
    if profile == "docs-spec":
        checks.append(Check("OpenSpec strict", ("openspec", "validate", "--all", "--strict")))
    return tuple(checks)


def prerequisites(root: Path, checks: tuple[Check, ...]) -> list[str]:
    missing = []
    commands = {c.argv[0] for c in checks}
    for command in sorted(commands):
        if shutil.which(command) is None:
            missing.append(f"{command} executable")
    if "python" in commands:
        imports = sorted({
            module for check in checks for module in ("ruff", "pytest", "pytest_cov", "pyright")
            if (module == "ruff" and "ruff" in check.argv)
            or (module == "pytest" and "pytest" in check.argv)
            or (module == "pytest_cov" and "--cov=napms" in check.argv)
            or (module == "pyright" and "pyright" in check.argv)
        })
        if imports:
            test = subprocess.run(["python", "-c", "import " + ",".join(imports)], cwd=root, capture_output=True)
            if test.returncode:
                missing.append("Python tools: " + ", ".join(imports))
    if any(c.argv[:2] == ("npm", "--prefix") for c in checks):
        if not (root / "web/node_modules/.bin/vite").exists():
            missing.append("web dependencies (cd web && npm ci)")
    if any("test:e2e" in c.argv or "playwright" in c.argv for c in checks):
        if not (root / "web/node_modules/.bin/playwright").exists():
            missing.append("Playwright dependency (cd web && npm ci)")
        demo_python = os.environ.get("NAPMS_PYTHON") or str(root / ".venv/bin/python")
        if not Path(demo_python).is_file():
            missing.append("local-demo Python (.venv or NAPMS_PYTHON)")
    return missing


def run_bounded(argv: tuple[str, ...], cwd: Path, timeout: int) -> tuple[int, bool]:
    """Run a check with a hard limit; terminate its process group on POSIX."""
    proc = subprocess.Popen(argv, cwd=cwd, start_new_session=(os.name == "posix"))
    try:
        return proc.wait(timeout=timeout), False
    except subprocess.TimeoutExpired:
        try:
            if os.name == "posix":
                os.killpg(proc.pid, signal.SIGTERM)
            else:
                proc.terminate()
        except ProcessLookupError:
            pass
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            pass
        # The leader can exit after SIGTERM while descendants remain alive.
        # Always send SIGKILL to the process group on POSIX.
        try:
            if os.name == "posix":
                os.killpg(proc.pid, signal.SIGKILL)
            elif proc.poll() is None:
                proc.kill()
        except ProcessLookupError:
            pass
        proc.wait()
        return 124, True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="print profile and commands without running them")
    parser.add_argument("--full", action="store_true", help="force all regression checks")
    parser.add_argument("--timeout-seconds", type=int, default=600,
                        help="maximum seconds per check (default: 600)")
    args = parser.parse_args()
    if args.timeout_seconds <= 0:
        parser.error("--timeout-seconds must be positive")
    root = Path(__file__).resolve().parent.parent
    try:
        head = git(root, "rev-parse", "HEAD").decode().strip()
        base = git(root, "merge-base", "origin/main", "HEAD").decode().strip()
        entries = changed_entries(root, base)
        verify_harness_edits(entries, base, None, root=root)
        scope = classify_changes(entries)
        profile, reason = scope.local_profile, scope.local_reason
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        head, base, entries = "unknown", None, []
        profile, reason = "full", f"failed to classify diff: {exc}"
    if args.full:
        profile, reason = "full", "explicit --full"
    checks = checks_for(root, profile, entries, base)
    print(f"BASE={base or 'unavailable'} HEAD={head} PROFILE={profile.upper()} REASON={reason}")
    print(f"PER_CHECK_TIMEOUT={args.timeout_seconds}s")
    for change in entries:
        print("CHANGE", change.status, *change.paths)
    for check in checks:
        print("CHECK", ("(cd web && " + shlex.join(check.argv) + ")") if check.cwd == "web" else shlex.join(check.argv))
    if args.dry_run:
        return 0
    missing = prerequisites(root, checks)
    if missing:
        print("STOP: environment not ready:", *missing, sep="\n  ")
        return 2
    failures = []
    for check in checks:
        print("RUN:", check.label, flush=True)
        start = time.monotonic()
        try:
            returncode, timed_out = run_bounded(check.argv, root / check.cwd, args.timeout_seconds)
        except OSError as exc:
            print(f"START FAILURE: {check.label}: {exc}", flush=True)
            failures.append(check.label)
            break
        print(f"RESULT: {returncode} ({time.monotonic()-start:.1f}s)", flush=True)
        if timed_out:
            print(f"TIMEOUT: {check.label} exceeded {args.timeout_seconds}s; diagnose before retrying")
            failures.append(check.label)
            break
        if returncode:
            if check.advisory:
                print("ADVISORY failure:", check.label)
            else:
                failures.append(check.label)
                break
    print("BLOCKING FAILURES:", failures or "none")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
