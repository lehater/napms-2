# Local execution guide

Scope: local checkout changes and command execution, with Codex-specific subsections for polling and delegation. Applies to approved work with or without a prepared GitHub Issue. Issue admission remains governed by [workflow.yaml](workflow.yaml); this guide is not an admission gate.

## Workspace

Use native Git or Codex branches/worktrees when isolation is needed. Use Codex `--worktree` only when supported by the installed version, or `git worktree add`; retain native locations. Do not require a custom worktree manager, fixed path or universal preflight. Confirm the selected checkout with `git status -sb` and intended base before changing code.

Reuse existing Python/Node dependencies only when their respective manifests match, using ordinary OS symlinks or native editor/worktree configuration as appropriate. Do not run `pip install` or `npm ci` through shared dependency links; use isolated installs when dependencies differ. For a compatible shared Python environment, pass `PYTHON=/absolute/path/to/primary/.venv/bin/python` to `make`; Makefile sets `PYTHONPATH` to the active checkout's `src` and `NAPMS_PYTHON` to the selected interpreter for Web E2E.

Follow the [verification policy](../docs/engineering/quality-gates-baseline.md#7-staged-verification-issue-57) for FAST/FULL. Check usable Node dependencies and loopback permissions only when actually running browser E2E. Diagnose timeouts or environmental failures rather than repeatedly running FULL.

After acceptance and integration, inspect the worktree using `git status --porcelain` and check untracked and ignored artifacts. Preserve any uncommitted or unique data. Only then remove it via native `git worktree remove <path>` without `--force`. Never remove a worktree still used by an agent or server.

## Codex background commands

When polling an already-running command with the Codex `write_stdin` tool, use empty input and `yield_time_ms: 5000`. After the first empty response from a known-quiet command that is still running, use `yield_time_ms: 20000`. Keep `5000` when progress needs to be timely or output behavior is unknown.

This rule is specific to the tested polling interface ([PR #178](https://github.com/lehater/napms-2/pull/178)); do not assume another runtime exposes the same tool. Preserve exit status and relevant error evidence. For GitHub CI waits, follow the [GitHub operations reference](github-operations.md#ci-evidence-and-bounded-waiting).

## Codex subagents

- Use one executor by default for short tasks. For substantial independent work the main agent may delegate up to three scoped tasks, subject to verified runtime capabilities and the existing [Codex configuration](../.codex/config.toml). Use only needed agents.
- Use `explorer` for fact gathering/predefined checks, `worker` for implementation under a prepared contract, and `reviewer` for independent diff review of behavior, contracts or invariants. Review implementation after changes exist.
- Supply each subagent inputs, file boundary and expected concise response; share only the relevant history. The coordinator combines results into one handoff.
- Assign one writer per file because agents may share the working directory. Do not promise file or database isolation; prompt-level role limits are not runtime isolation.
- Subagents do not decide architecture, merge or run optional expensive checks. Return unclear requirements to the coordinator. Use the existing FAST/FULL process without duplicating checks; no new mechanisms without demonstrated need.

For optional task-scoped Codex/Langfuse correlation, the Coordinator or launcher follows the separate [tracing procedure](codex-task-tracing.md) before launch or the next Stop Hook as applicable. This is not a mandatory admission step.
