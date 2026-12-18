"""Contracts for the read-only CI impact selector, with no third-party dependencies."""

import json
import shutil
import sys
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ci_required import evaluate
from ci_test_selector import Change, MAP, classify_changes, docs_path, parse_diff, select, verify_doc_renames, verify_harness_edits


class ImpactSelectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mapping = json.loads(MAP.read_text(encoding="utf-8"))

    def plan(self, *paths, status="M", exists=lambda _: True):
        changes = tuple(Change(status, (p,)) for p in paths)
        return select(changes, self.mapping, sha="test-merge", mapping_sha="fixed", target_exists=exists)

    @staticmethod
    def selected(plan):
        return {g["id"] for g in plan["selected_groups"]}

    def test_nul_terminated_diff(self):
        self.assertEqual(
            parse_diff(b"M\0web/src/navigation.ts\0A\0README.md\0"),
            (Change("M", ("web/src/navigation.ts",)), Change("A", ("README.md",))),
        )

    def test_renames_retain_both_paths(self):
        changes = parse_diff(b"R100\0web/src/Old.tsx\0web/src/New.tsx\0")
        self.assertEqual(changes[0].paths, ("web/src/Old.tsx", "web/src/New.tsx"))
        self.assertEqual(select(changes, self.mapping)["mode"], "FULL")

    def test_truncated_or_empty_diff_is_rejected(self):
        for raw in [b"", b"M\0foo", b"R090\0old\0", b"\0"]:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_diff(raw)

    def test_traversal_and_control_characters_are_rejected(self):
        for raw in [b"M\0../unsafe\0", b"M\0/absolute\0", b"M\0docs/a\nb.md\0"]:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_diff(raw)

    def test_weird_but_valid_filename_is_data_not_shell(self):
        raw = b"M\0src/x;$(curl bad).py\0"
        plan = select(parse_diff(raw), self.mapping)
        self.assertEqual(plan["mode"], "FULL")
        self.assertTrue(any("Unmapped file" in r for r in plan["full_reasons"]))

    def test_docs_only_is_selected(self):
        plan = self.plan("README.md", "docs/architecture/intro.md",
                         "openspec/changes/foo/.openspec.yaml", status="A")
        self.assertEqual(plan["mode"], "SELECTED")
        self.assertEqual(self.selected(plan), {"checks:validate", "checks:semantic"})

    def test_harness_policy_uses_existing_aggregate_contract(self):
        plan = self.plan(".ai/workflow.yaml", ".agents/skills/execute-task/SKILL.md")
        self.assertEqual(plan["mode"], "SELECTED")
        self.assertEqual(plan["contracts"], ["harness-policy"])
        self.assertEqual(self.selected(plan), {"checks:validate", "checks:semantic"})
        env = {
            "EVENT": "pull_request", "IS_DRAFT": "false", "CHANGES": "success",
            "DOCS_ONLY": "true", "PLAN_MODE": plan["mode"],
            "CANDIDATE_SHA": "test-merge", "GITHUB_SHA": "test-merge",
            "APPLICATION": "skipped", "WEB": "skipped",
            "VALIDATE": "success", "SEMANTIC": "success",
        }
        self.assertEqual(evaluate(env), (True, []))
        for override in ({"IS_DRAFT": "true"}, {"VALIDATE": "failure"}, {"SEMANTIC": "failure"}):
            self.assertFalse(evaluate({**env, **override})[0])

    def test_pr_188_cumulative_docs_diff(self):
        changes = parse_diff(
            b"M\0AGENTS.md\0M\0README.md\0A\0docs/AGENTS.md\0A\0docs/README.md\0"
            b"R100\0engineering/README.md\0docs/engineering/README.md\0"
            b"R100\0engineering/contracts/capability-map.md\0docs/engineering/contracts/capability-map.md\0"
            b"R100\0engineering/contracts/product-vision.md\0docs/engineering/contracts/product-vision.md\0"
            b"R100\0engineering/research/capability-map.md\0docs/engineering/research/capability-map.md\0"
            b"R100\0engineering/research/engineering-activity-model.md\0"
            b"docs/engineering/research/engineering-activity-model.md\0"
            b"R100\0engineering/research/product-vision.md\0docs/engineering/research/product-vision.md\0"
            b"M\0docs/product/capability-map.md\0M\0docs/product/vision.md\0A\0docs/structure.md\0"
        )
        scope = classify_changes(changes)
        plan = select(changes, self.mapping, sha="test-candidate")
        self.assertTrue(scope.docs_only)
        self.assertFalse(scope.fallback)
        self.assertEqual(scope.local_profile, "full")  # Keep local rename behavior.
        self.assertEqual(plan["mode"], "SELECTED")
        self.assertEqual(self.selected(plan), {"checks:validate", "checks:semantic"})
        self.assertEqual(evaluate({
            "EVENT": "pull_request", "IS_DRAFT": "false", "CHANGES": "success",
            "DOCS_ONLY": str(scope.docs_only).lower(), "PLAN_MODE": plan["mode"],
            "CANDIDATE_SHA": plan["candidate_sha"], "GITHUB_SHA": "test-candidate",
            "APPLICATION": "skipped", "WEB": "skipped", "VALIDATE": "success", "SEMANTIC": "success",
        }), (True, []))

        for path in ("src/napms/http.py", "unknown.py", ".github/workflows/verify.yml"):
            with self.subTest(path=path):
                mixed = (*changes, Change("M", (path,)))
                self.assertFalse(classify_changes(mixed).docs_only)
                self.assertEqual(select(mixed, self.mapping)["mode"], "FULL")

    def test_unsafe_documentation_operations_fall_back(self):
        for raw in (
            b"R099\0engineering/README.md\0docs/engineering/README.md\0",
            b"R100\0engineering/other.md\0docs/engineering/other.md\0",
            b"R100\0engineering/README.md\0docs/engineering/other.md\0",
            b"R100\0src/old.py\0docs/new.md\0",
            b"R100\0docs/old.md\0unknown/new.md\0",
            b"R100\0docs/old.md\0docs/new.md\0",
            b"C100\0engineering/README.md\0docs/engineering/README.md\0",
            b"D\0docs/README.md\0",
            b"A\0AGENTS.md\0",
            b"T\0AGENTS.md\0",
        ):
            with self.subTest(raw=raw):
                changes = parse_diff(raw)
                scope = classify_changes(changes)
                self.assertFalse(scope.docs_only)
                self.assertTrue(scope.fallback)
                self.assertEqual(select(changes, self.mapping)["mode"], "FULL")

    def test_r100_rename_requires_identical_blob_and_regular_mode(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            def git(*args):
                return subprocess.check_output(
                    ("git", *args), cwd=root, stderr=subprocess.PIPE,
                )

            old, new = root / "engineering/README.md", root / "docs/engineering/README.md"
            git("init", "--quiet")
            old.parent.mkdir()
            lines = [f"Documentation line {i}\n" for i in range(100)]
            old.write_text("".join(lines), encoding="utf-8")
            git("add", ".")
            base = git("write-tree").decode().strip()
            new.parent.mkdir(parents=True)
            old.rename(new)
            git("add", "-A")
            head = git("write-tree").decode().strip()
            changes = parse_diff(git("diff", "--name-status", "-z", "-M", base, head))
            self.assertTrue(classify_changes(changes).docs_only)
            with patch("ci_test_selector.ROOT", root):
                verify_doc_renames(changes, base, head)
                new.write_text("".join(reversed(lines)), encoding="utf-8")
                git("add", ".")
                reordered = git("write-tree").decode().strip()
                self.assertEqual(parse_diff(git("diff", "--name-status", "-z", "-M", base, reordered)), changes)
                with self.assertRaisesRegex(ValueError, "identical content"):
                    verify_doc_renames(changes, base, reordered)
                new.write_text("".join(lines), encoding="utf-8")
                git("add", ".")
                git("update-index", "--chmod=+x", str(new.relative_to(root)))
                executable = git("write-tree").decode().strip()
                self.assertEqual(parse_diff(git("diff", "--name-status", "-z", "-M", base, executable)), changes)
                with self.assertRaises(ValueError):
                    verify_doc_renames(changes, base, executable)

    def test_non_ascii_documentation_path_is_safe(self):
        self.assertTrue(docs_path("docs/архитектура.md"))
        plan = select(parse_diff("A\0docs/архитектура.md\0".encode()), self.mapping)
        self.assertEqual(plan["mode"], "SELECTED")

    def test_unsupported_docs_executable_is_full(self):
        self.assertEqual(self.plan("docs/helpers.py")["mode"], "FULL")

    def test_isolated_opencode_config_selects_role_tests(self):
        plan = self.plan("opencode.jsonc")
        self.assertEqual(plan["mode"], "SELECTED")
        self.assertEqual(self.selected(plan), {"checks:validate", "checks:semantic", "python:opencode"})
        self.assertIn("python:all", {g["id"] for g in plan["excluded_groups"]})

    def test_changed_opencode_contract_test_is_selected(self):
        self.assertIn("python:opencode", self.selected(self.plan("tests/test_opencode_role_catalog.py")))

    def test_isolated_navigation_selects_browser_dependency(self):
        plan = self.plan("web/src/navigation.ts")
        self.assertEqual(plan["mode"], "SELECTED")
        self.assertTrue({"web:build", "web:harness"} <= self.selected(plan))
        self.assertNotIn("python:all", self.selected(plan))

    def test_union_of_two_independent_ui_changes(self):
        plan = self.plan("web/src/BusinessProcesses.tsx", "web/src/PolicyRules.tsx")
        self.assertEqual(plan["mode"], "SELECTED")
        self.assertTrue({"web:business", "web:harness", "web:build"} <= self.selected(plan))

    def test_shared_api_and_sqlite_are_full(self):
        for path in ["src/napms/http.py", "src/napms/storage.py", "src/napms/use_cases.py"]:
            with self.subTest(path=path):
                self.assertEqual(self.plan(path)["mode"], "FULL")

    def test_mixed_known_and_unknown_is_full(self):
        plan = self.plan("web/src/navigation.ts", "src/napms/http.py")
        self.assertEqual(plan["mode"], "FULL")
        self.assertIn("python:all", self.selected(plan))

    def test_ci_and_selector_changes_are_full(self):
        for path in [".github/workflows/verify.yml", "scripts/ci_test_selector.py",
                     "ci/test-impact-map.json", "pyproject.toml", "web/package-lock.json"]:
            with self.subTest(path=path):
                self.assertEqual(self.plan(path)["mode"], "FULL")

    def test_deleted_source_is_full(self):
        self.assertEqual(self.plan("web/src/navigation.ts", status="D")["mode"], "FULL")

    def test_unavailable_target_falls_back_to_full(self):
        plan = self.plan("opencode.jsonc", exists=lambda _: False)
        self.assertEqual(plan["mode"], "FULL")
        self.assertTrue(any("Missing test target" in x for x in plan["full_reasons"]))

    def test_corrupt_map_does_not_select_subset(self):
        broken = {**self.mapping, "rules": [{"paths": ["x"], "groups": ["missing"], "contracts": ["x"]}]}
        self.assertEqual(select((Change("M", ("x",)),), broken)["mode"], "FULL")

    def test_empty_changes_do_not_select_subset(self):
        self.assertEqual(select((), self.mapping)["mode"], "FULL")

    def test_repeatable_and_sorted(self):
        changes = (Change("M", ("web/src/navigation.ts",)),
                   Change("M", ("web/src/BusinessProcesses.tsx",)))
        a = select(changes, self.mapping, sha="fixed", mapping_sha="hash")
        b = select(changes, self.mapping, sha="fixed", mapping_sha="hash")
        self.assertEqual(a, b)
        self.assertEqual([g["id"] for g in a["selected_groups"]],
                         sorted(g["id"] for g in a["selected_groups"]))


class SharedClassificationTests(unittest.TestCase):
    def scope(self, *paths, status="M"):
        return classify_changes(tuple(Change(status, (path,)) for path in paths))

    def test_code_and_web_classification(self):
        py = self.scope("src/napms/use_cases.py")
        self.assertEqual((py.docs_only, py.fallback, py.web, py.local_profile),
                         (False, False, False, "python"))
        web = self.scope("web/src/BusinessProcesses.tsx")
        self.assertEqual((web.docs_only, web.fallback, web.web, web.local_profile),
                         (False, False, True, "web"))

    def test_existing_harness_policy_only_skips_product_ci(self):
        scope = self.scope(".ai/workflow.yaml", ".agents/skills/decompose/SKILL.md", "docs/guide.md")
        self.assertTrue(scope.docs_only)
        self.assertFalse(scope.fallback)
        self.assertEqual(scope.local_profile, "docs")
        for path in (".ai/workflow.yaml", ".agents/skills/execute-task/SKILL.md"):
            for status in ("A", "D", "T"):
                with self.subTest(path=path, status=status):
                    self.assertFalse(self.scope(path, status=status).docs_only)
                    self.assertTrue(self.scope(path, status=status).fallback)
                    self.assertEqual(self.scope(path, status=status).local_profile, "full")
        for path in (".ai/task.schema.json", ".agents/skills/new/SKILL.md", "scripts/validate-task"):
            self.assertTrue(self.scope(path).fallback)
        for path in ("src/napms/http.py", "web/src/App.tsx"):
            self.assertFalse(self.scope(".ai/workflow.yaml", path).docs_only)
            self.assertEqual(self.scope(".ai/workflow.yaml", path).local_profile, "full")

    def test_harness_regular_text_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=root).decode().strip()
            git("init", "-q")
            git("config", "user.name", "CI test")
            git("config", "user.email", "ci@example.invalid")
            path = root / ".ai/workflow.yaml"
            path.parent.mkdir()
            path.write_text("version: old\n", encoding="utf-8")
            git("add", ".")
            git("commit", "-qm", "base")
            base = git("rev-parse", "HEAD")
            path.write_text("version: new\n", encoding="utf-8")
            git("add", ".")
            git("commit", "-qm", "text")
            change = (Change("M", (".ai/workflow.yaml",)),)
            with patch("ci_test_selector.ROOT", root):
                verify_harness_edits(change, base, "HEAD")
                git("update-index", "--chmod=+x", ".ai/workflow.yaml")
                git("commit", "-qm", "mode")
                with self.assertRaises(ValueError):
                    verify_harness_edits(change, base, "HEAD")
                git("update-index", "--chmod=-x", ".ai/workflow.yaml")
                path.write_bytes(b"not text\0")
                git("add", ".")
                git("commit", "-qm", "binary")
                with self.assertRaises(ValueError):
                    verify_harness_edits(change, base, "HEAD")

    def test_harness_cli_and_local_git_diff(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scripts = root / "scripts"
            scripts.mkdir()
            for name in ("ci_test_selector.py", "check-fast.py"):
                shutil.copyfile(Path(__file__).with_name(name), scripts / name)
            (root / ".gitignore").write_text("__pycache__/\n", encoding="utf-8")
            (root / "ci").mkdir()
            shutil.copyfile(MAP, root / "ci/test-impact-map.json")

            def git(*args):
                return subprocess.check_output(["git", *args], cwd=root).decode().strip()

            def local_profile():
                result = subprocess.check_output(
                    [sys.executable, str(scripts / "check-fast.py"), "--dry-run"], cwd=root, text=True,
                )
                return result.split("PROFILE=", 1)[1].split()[0]

            def ci_scope(base):
                output = root / ".git/scope-output"
                output.unlink(missing_ok=True)
                subprocess.check_output(
                    [sys.executable, str(scripts / "ci_test_selector.py"),
                     "--base", base, "--head", "HEAD", "--scope-output", str(output)], cwd=root,
                )
                return dict(line.split("=", 1) for line in output.read_text().splitlines())

            git("init", "-q")
            git("config", "user.name", "CI test")
            git("config", "user.email", "ci@example.invalid")
            path = root / ".ai/workflow.yaml"
            path.parent.mkdir()
            path.write_text("version: old\n", encoding="utf-8")
            git("add", ".")
            git("commit", "-qm", "base")
            base = git("rev-parse", "HEAD")
            git("update-ref", "refs/remotes/origin/main", base)
            path.write_text("version: new\n", encoding="utf-8")
            self.assertEqual(local_profile(), "DOCS")
            git("add", ".")
            self.assertEqual(local_profile(), "DOCS")
            git("commit", "-qm", "text")
            result = ci_scope(base)
            self.assertEqual(result["docs-only"], "true")
            self.assertEqual(result["fallback"], "false")
            self.assertEqual(result["plan_mode"], "SELECTED")
            self.assertEqual(result["candidate_sha"], git("rev-parse", "HEAD"))

            path.write_bytes(b"\xff")
            self.assertEqual(local_profile(), "FULL")
            path.write_bytes(b"not text\0")
            self.assertEqual(local_profile(), "FULL")
            git("add", ".")
            path.write_text("version: restored\n", encoding="utf-8")
            self.assertEqual(local_profile(), "FULL")  # Unsafe staged content.
            git("restore", "--staged", "--worktree", ".ai/workflow.yaml")
            git("update-index", "--chmod=+x", ".ai/workflow.yaml")
            self.assertEqual(local_profile(), "FULL")
            git("commit", "-qm", "unsafe mode")
            result = ci_scope(base)
            self.assertEqual(result["docs-only"], "false")
            self.assertEqual(result["fallback"], "true")
            self.assertEqual(result["plan_mode"], "FULL")
            self.assertEqual(result["candidate_sha"], git("rev-parse", "HEAD"))

    def test_docs_only_and_openspec(self):
        docs = self.scope("README.md", "docs/architecture.md")
        self.assertTrue(docs.docs_only)
        self.assertEqual(docs.local_profile, "docs")
        spec = self.scope("openspec/changes/test/proposal.md", status="A")
        self.assertTrue(spec.docs_only)
        self.assertEqual(spec.local_profile, "docs-spec")

    def test_opencode_test_and_unknown_configuration(self):
        role = self.scope("tests/test_opencode_role_catalog.py")
        self.assertTrue(role.opencode_test)
        self.assertFalse(role.fallback)
        self.assertEqual(role.local_profile, "python")
        config = self.scope("opencode.jsonc")
        self.assertTrue(config.fallback)
        self.assertEqual(config.local_profile, "full")

    def test_ci_dependency_or_selector_files_are_full(self):
        for path in (".github/workflows/verify.yml", "pyproject.toml",
                     "ci/test-impact-map.json", "scripts/ci_test_selector.py"):
            with self.subTest(path=path):
                scope = self.scope(path)
                self.assertTrue(scope.fallback)
                self.assertEqual(scope.local_profile, "full")

    def test_addition_unknown_or_rename_fail_safe(self):
        added = self.scope("web/src/Needs.tsx", status="A")
        self.assertTrue(added.fallback)
        self.assertEqual(added.local_profile, "web")
        removed = self.scope("src/napms/http.py", status="D")
        self.assertTrue(removed.fallback)
        self.assertEqual(removed.local_profile, "full")
        renamed = classify_changes((Change("R100", ("old.py", "new.py")),))
        self.assertTrue(renamed.fallback)
        self.assertEqual(renamed.local_profile, "full")

    def test_mixed_and_test_infrastructure(self):
        mixed = self.scope("src/napms/use_cases.py", "web/src/api.ts")
        self.assertEqual(mixed.local_profile, "mixed")
        self.assertTrue(mixed.web)
        tests = self.scope("web/e2e/requests.spec.ts")
        self.assertEqual(tests.local_profile, "web")
        self.assertFalse(tests.fallback)  # Ready CI stays FULL; only local feedback changes.

    def test_modified_web_e2e_and_ui_select_targeted_local_web(self):
        for paths in [
            ("web/e2e/requests.spec.ts",),
            ("web/src/App.tsx", "web/e2e/requests.spec.ts"),
        ]:
            with self.subTest(paths=paths):
                scope = self.scope(*paths)
                self.assertEqual(scope.local_profile, "web")
                self.assertFalse(scope.fallback)

    def test_unsafe_e2e_changes_remain_full_locally(self):
        for path, status in [
            ("web/e2e/requests.spec.ts", "A"),
            ("web/e2e/requests.spec.ts", "D"),
            ("web/e2e/helpers.ts", "M"),
            ("web/e2e/nested/requests.spec.ts", "M"),
            ("web/e2e-harness/permissions.spec.ts", "M"),
            ("web/playwright.config.ts", "M"),
            ("web/package-lock.json", "M"),
        ]:
            with self.subTest(path=path, status=status):
                self.assertEqual(self.scope(path, status=status).local_profile, "full")

    def test_untracked_is_safe_locally(self):
        scope = self.scope("tests/test_new.py", status="??")
        self.assertEqual(scope.local_profile, "python")
        self.assertTrue(scope.fallback)

    def test_empty_scope_and_invalid_paths(self):
        empty = classify_changes(())
        self.assertTrue(empty.fallback)
        self.assertEqual(empty.local_profile, "full")
        for path in ("../escape.py", "/root.py", "docs/a\nb.md"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.scope(path)


if __name__ == "__main__":
    unittest.main()
