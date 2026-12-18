#!/usr/bin/env python3
"""Read-only fail-closed test impact plan. This module never executes or skips tests."""

import argparse
import hashlib
import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "ci/test-impact-map.json"

# Existing text-only coordination policies. Do not extend this to entire
# directories: executable/configuration changes outside these paths stay FULL.
HARNESS_TEXT = frozenset({
    ".ai/workflow.yaml",
    ".agents/skills/decompose/SKILL.md",
    ".agents/skills/execute-task/SKILL.md",
})

# Exact relocations from PR #188. The legacy paths have no general docs rule.
LEGACY_DOC_RENAMES = {
    (f"engineering/{name}", f"docs/engineering/{name}")
    for name in (
        "README.md",
        "contracts/capability-map.md",
        "contracts/product-vision.md",
        "research/capability-map.md",
        "research/engineering-activity-model.md",
        "research/product-vision.md",
    )
}


@dataclass(frozen=True)
class Change:
    status: str
    paths: tuple[str, ...]


def safe_path(value):
    if (not value or value.startswith("/") or "\\" in value
        or any(part in {"", ".", ".."} for part in value.split("/"))
        or any(ord(c) < 32 or ord(c) == 127 for c in value)):
        raise ValueError("unsafe repository path")
    return value


def parse_diff(raw):
    """Read git diff --name-status -z; two names for rename/copy statuses."""
    if not raw or not raw.endswith(b"\0"):
        raise ValueError("missing or unterminated diff")
    fields = raw[:-1].split(b"\0")
    entries, i = [], 0
    while i < len(fields):
        status = fields[i].decode("ascii")
        i += 1
        if not re.fullmatch(r"[ACDMRTUX](?:[0-9]{1,3})?", status):
            raise ValueError("unknown status")
        count = 2 if status[0] in "RC" else 1
        if i + count > len(fields):
            raise ValueError("incomplete file record")
        names = tuple(safe_path(x.decode("utf-8")) for x in fields[i:i + count])
        entries.append(Change(status, names))
        i += count
    if not entries:
        raise ValueError("empty change list")
    return tuple(entries)


def docs_path(path):
    if path == "README.md":
        return True
    if path.startswith("docs/"):
        return path.endswith(".md")
    if path.startswith(("openspec/changes/", "openspec/specs/")):
        return path.endswith(".md") or path.endswith("/.openspec.yaml")
    return False


def docs_change(change):
    if change.status == "R100":
        return change.paths in LEGACY_DOC_RENAMES
    if len(change.paths) != 1:
        return False
    path = change.paths[0]
    if path in HARNESS_TEXT:
        return change.status == "M"
    if path == "AGENTS.md":
        # Verify still checks the bootstrap file; application and web do not use it.
        return change.status == "M"
    return change.status in {"M", "A"} and docs_path(path)


def verify_doc_renames(changes, base, head):
    """Git's R100 score alone guarantees neither identical blobs nor mode."""
    renames = [change.paths for change in changes if change.status == "R100" and docs_change(change)]
    if not renames:
        return
    blobs_by_revision = []
    for revision, paths in zip((base, head), zip(*renames)):
        entries = subprocess.check_output(
            ["git", "ls-tree", "-z", revision, "--", *paths], cwd=ROOT, stderr=subprocess.PIPE,
        )
        blobs = {}
        for entry in entries.split(b"\0"):
            metadata, _, path = entry.partition(b"\t")
            if metadata.startswith(b"100644 blob "):
                blobs[path.decode("utf-8")] = metadata.split()[2]
        if blobs.keys() != set(paths):
            raise ValueError("documentation rename must keep regular non-executable files")
        blobs_by_revision.append(blobs)
    old_blobs, new_blobs = blobs_by_revision
    if any(old_blobs[old] != new_blobs[new] for old, new in renames):
        raise ValueError("documentation rename must keep identical content")


def verify_harness_edits(changes, base, head, *, root=None):
    """Check committed text, or base/index/worktree for local edits (head=None)."""
    root = ROOT if root is None else root
    paths = {c.paths[0] for c in changes if c.status == "M" and len(c.paths) == 1
             and c.paths[0] in HARNESS_TEXT}

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=root, stderr=subprocess.PIPE)

    def verify_text(content):
        if b"\0" in content:
            raise ValueError("Harness exception requires text")
        content.decode("utf-8")

    for path in sorted(paths):
        for revision in (base, head) if head is not None else (base,):
            entry = git("ls-tree", "-z", revision, "--", path)
            if not entry.startswith(b"100644 blob ") or not entry.endswith(b"\t" + path.encode() + b"\0"):
                raise ValueError("Harness exception requires regular non-executable files")
            verify_text(git("show", f"{revision}:{path}"))
        if head is None:
            entry = git("ls-files", "--stage", "-z", "--", path)
            if (entry.count(b"\0") != 1 or not entry.startswith(b"100644 ")
                    or not entry.endswith(b" 0\t" + path.encode() + b"\0")):
                raise ValueError("Harness exception requires a regular stage-0 index entry")
            verify_text(git("show", f":{path}"))
            file = root / path
            if (file.is_symlink() or any((root / parent).is_symlink() for parent in Path(path).parents)
                    or not file.is_file() or file.stat().st_mode & 0o111):
                raise ValueError("Harness exception requires a regular non-executable working file")
            verify_text(file.read_bytes())


def targeted_web_e2e(change):
    """Only modified existing top-level specs are safe for local targeted E2E."""
    return (change.status == "M" and len(change.paths) == 1
            and re.fullmatch(r"web/e2e/[^/]+\.spec\.ts", change.paths[0]) is not None)


@dataclass(frozen=True)
class ChangeScope:
    """One classification contract for PR routing and local fast checks."""

    docs_only: bool
    web: bool
    fallback: bool
    opencode_test: bool
    local_profile: str
    local_reason: str


def classify_changes(changes):
    """Classify the same normalized change records for every caller.

    CI retains its existing conservative M-only rule for executable files;
    local fast checks retain an additional policy for selecting quick commands.
    Both decisions derive from the same path and status interpretation.
    """
    if not changes:
        return ChangeScope(False, False, True, False, "full", "empty diff")

    for change in changes:
        if not change.paths:
            raise ValueError("change without path")
        for path in change.paths:
            safe_path(path)

    docs_only = all(docs_change(change) for change in changes)
    fallback = False
    web = False
    opencode_test = False
    paths = set()

    for change in changes:
        documentary = docs_change(change)
        for path in change.paths:
            paths.add(path)
            if path == "tests/test_opencode_role_catalog.py":
                opencode_test = True
            if documentary:
                continue
            if change.status != "M" or len(change.paths) != 1:
                fallback = True
            if path.startswith("web/"):
                web = True
            elif path.startswith(("src/", "tests/")):
                pass
            else:
                fallback = True

    if any(c.status not in {"M", "A", "??"} or len(c.paths) != 1 for c in changes):
        profile, reason = "full", "rename/delete/unknown change status"
    elif paths & HARNESS_TEXT:
        if docs_only:
            profile = "docs-spec" if any(p.startswith("openspec/") for p in paths) else "docs"
            reason = "documentation and Harness policy"
        else:
            profile, reason = "full", "mixed or unsafe Harness scope"
    elif any(
        p.startswith((".github/", "ci/", "scripts/", "web/e2e-harness/", "web/dev/"))
        or p.startswith("web/playwright")
        or p in {"pyproject.toml", "web/package.json", "web/package-lock.json"}
        for p in paths
    ) or any(
        path.startswith("web/e2e/") and not targeted_web_e2e(change)
        for change in changes for path in change.paths
    ):
        profile, reason = "full", "CI, test infrastructure or dependencies"
    elif any(
        not (p.startswith(("src/", "tests/", "web/"))
             or docs_path(p)
             or p.startswith("openspec/") and p.endswith((".md", ".yaml"))
             or p == "AGENTS.md")
        for p in paths
    ):
        profile, reason = "full", "unknown change scope"
    else:
        python_changed = any(p.startswith(("src/", "tests/")) for p in paths)
        web_changed = any(p.startswith("web/") for p in paths)
        spec_changed = any(p.startswith("openspec/") for p in paths)
        if python_changed and web_changed:
            profile, reason = "mixed", "Python and Web"
        elif python_changed:
            profile, reason = "python", "Python"
        elif web_changed:
            profile, reason = "web", "Web"
        else:
            profile, reason = ("docs-spec" if spec_changed else "docs"), "documentation"

    return ChangeScope(docs_only, web, fallback, opencode_test, profile, reason)


def index_map(mapping):
    if mapping.get("schema_version") != 1:
        raise ValueError("unsupported mapping version")
    groups, rules, always = (mapping.get(x) for x in ("groups", "rules", "always"))
    if not isinstance(groups, dict) or not groups or not isinstance(rules, list) or not isinstance(always, list):
        raise ValueError("malformed groups, rules, or always set")
    for key, value in groups.items():
        if not isinstance(key, str) or not isinstance(value, dict):
            raise ValueError("malformed group")
        if value.get("kind") not in ("job", "command", "pytest", "playwright", "node"):
            raise ValueError("unsupported group type")
        targets = value.get("targets")
        if not isinstance(targets, list) or any(not isinstance(t, str) or not t for t in targets):
            raise ValueError("invalid targets")
        if value["kind"] in ("pytest", "playwright", "node") and not targets:
            raise ValueError("test group without targets")
    if any(not isinstance(x, str) or x not in groups for x in always):
        raise ValueError("unknown mandatory group")
    by_path = {}
    for item in rules:
        if not isinstance(item, dict):
            raise ValueError("invalid mapping rule")
        paths, contracts, required = (item.get(x) for x in ("paths", "contracts", "groups"))
        if (not isinstance(paths, list) or not paths
            or not isinstance(contracts, list) or not contracts
            or not isinstance(required, list) or not required
            or any(not isinstance(c, str) or not c for c in contracts)
            or any(not isinstance(g, str) or g not in groups for g in required)):
            raise ValueError("invalid mapping references")
        for path in paths:
            if not isinstance(path, str):
                raise ValueError("invalid path type")
            safe_path(path)
            if path in by_path or docs_change(Change("M", (path,))):
                raise ValueError("duplicate or ambiguous mapping path")
            by_path[path] = item
    return groups, by_path


def describe(groups, group_ids, reasons):
    return [
        {"id": name, "kind": groups[name]["kind"],
         "targets": groups[name]["targets"],
         "reasons": sorted(set(reasons.get(name, ["No mapped changed contract"])))}
        for name in sorted(group_ids)
    ]


def select(changes, mapping, sha="unknown", mapping_sha="unknown", target_exists=lambda p: True):
    """Return deterministic selection; uncertainty implies FULL, never empty success."""
    reasons, impacted, why = set(), set(), {}
    try:
        groups, by_path = index_map(mapping)
        required = set(mapping["always"])
        for group in required:
            why.setdefault(group, []).append("Always-required invariant")
        if not changes:
            reasons.add("No change records")
        for change in changes:
            for path in change.paths:
                safe_path(path)
            if docs_change(change):
                impacted.add("harness-policy" if change.paths[0] in HARNESS_TEXT
                             else "documentation-and-specification")
                continue
            if change.status not in ("M", "A") or len(change.paths) != 1:
                reasons.add("Unknown, deleted or renamed input: " + change.status)
                continue
            path = change.paths[0]
            rule = by_path.get(path)
            if rule is None:
                reasons.add("Unmapped file: " + path)
                continue
            impacted.update(rule["contracts"])
            for group in rule["groups"]:
                required.add(group)
                why.setdefault(group, []).append("Changed: " + path)
        if not reasons:
            for name in required:
                if groups[name]["kind"] in ("pytest", "playwright", "node"):
                    for target in groups[name]["targets"]:
                        if not target_exists(target):
                            reasons.add("Missing test target: " + name + " / " + target)
    except (ValueError, TypeError, KeyError, AttributeError) as exc:
        # Malformed group definitions must not crash the fail-closed fallback.
        groups = {"ALL": {"kind": "fallback", "targets": []}}
        required = set()
        reasons.add("Invalid mapping: " + type(exc).__name__)
    mode = "SELECTED"
    if reasons:
        mode = "FULL"
        required = set(groups)
        impacted.add("all-contracts")
        for name in required:
            why.setdefault(name, []).append("Fail-closed FULL fallback")
    return {
        "schema_version": 1, "policy": "SHADOW_ONLY", "candidate_sha": sha,
        "mapping_sha256": mapping_sha, "mode": mode, "full_reasons": sorted(reasons),
        "changes": [{"status": x.status, "paths": list(x.paths)} for x in changes],
        "contracts": sorted(impacted),
        "selected_groups": describe(groups, required, why),
        "excluded_groups": describe(groups, set(groups) - required, {}),
    }


def fail_plan(reason, sha):
    return {
        "schema_version": 1, "policy": "SHADOW_ONLY", "candidate_sha": sha,
        "mapping_sha256": "unavailable", "mode": "FULL", "full_reasons": [reason],
        "changes": [], "contracts": ["all-contracts"],
        "selected_groups": [{"id": "ALL", "kind": "fallback", "targets": [], "reasons": [reason]}],
        "excluded_groups": [],
    }


def markdown(plan):
    quote = chr(96)
    esc = lambda value: str(value).replace("|", r"\|").replace("\n", " ").replace("<", "&lt;")
    lines = [
        "### Test Impact Analysis: SHADOW only",
        "",
        "Proposed plan: " + quote + plan["mode"] + quote + ". The shadow plan does not control product test selection.",
        "",
        "Candidate: " + quote + esc(plan["candidate_sha"]) + quote,
        "",
        "| Planned group | Reason |", "|---|---|",
    ]
    for item in plan["selected_groups"]:
        lines.append("| " + quote + esc(item["id"]) + quote + " | " + "; ".join(esc(x) for x in item["reasons"]) + " |")
    lines.append("")
    lines.append("Proposed exclusions: " + (
        ", ".join(quote + esc(x["id"]) + quote for x in plan["excluded_groups"]) or "none"))
    if plan["full_reasons"]:
        lines.append("FULL fallback: " + "; ".join(esc(x) for x in plan["full_reasons"]))
    lines.extend(["", "The separate docs-only classification controls the existing application/web job exception.", ""])
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", required=True)
    ap.add_argument("--head", required=True)
    ap.add_argument("--mapping", type=Path, default=MAP)
    ap.add_argument("--json-output", type=Path)
    ap.add_argument("--summary-file", type=Path)
    ap.add_argument("--scope-output", type=Path, help="GitHub Actions GITHUB_OUTPUT file")
    args = ap.parse_args()
    try:
        sha = subprocess.check_output(
            ["git", "rev-parse", "--verify", args.head + "^{commit}"],
            cwd=ROOT, stderr=subprocess.PIPE, text=True,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        sha = "unavailable"
    try:
        raw = args.mapping.read_bytes()
        mapping = json.loads(raw)
        if not isinstance(mapping, dict):
            raise ValueError("mapping must be an object")
        change_data = subprocess.check_output(
            ["git", "diff", "--name-status", "--find-renames", "-z",
             args.base, args.head, "--"], cwd=ROOT, stderr=subprocess.PIPE,
        )
        changes = parse_diff(change_data)
        verify_doc_renames(changes, args.base, args.head)
        verify_harness_edits(changes, args.base, args.head)
        scope = classify_changes(changes)
        plan = select(changes, mapping, sha=sha,
                      mapping_sha=hashlib.sha256(raw).hexdigest(),
                      target_exists=lambda p: (ROOT / p).exists())
    except (OSError, ValueError, UnicodeError, subprocess.CalledProcessError) as exc:
        plan = fail_plan("Untrusted selector input: " + type(exc).__name__, sha)
        scope = ChangeScope(False, True, True, True, "full", "invalid classifier input")
    encoded = json.dumps(plan, indent=2, sort_keys=True, ensure_ascii=True) + "\n"
    print(encoded)
    if args.json_output:
        args.json_output.write_text(encoded, encoding="utf-8")
    if args.summary_file:
        with args.summary_file.open("a", encoding="utf-8") as output:
            output.write(markdown(plan))
    if args.scope_output:
        values = {
            "docs-only": scope.docs_only,
            "web": scope.web,
            "fallback": scope.fallback,
            "opencode_test": scope.opencode_test,
        }
        with args.scope_output.open("a", encoding="utf-8") as output:
            for key, value in values.items():
                output.write(f"{key}={str(value).lower()}\n")
            output.write(f"candidate_sha={sha}\n")
            output.write(f"plan_mode={plan['mode']}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
