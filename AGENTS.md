# Agent instructions

## Global rules

- GitHub `main` is the accepted project state. Read the current applicable sources and decisions, not chat history as authority. Use separate branches and PRs; never push directly to `main`. Squash merge only after required checks, review and recorded owner acceptance.
- Use `lehater/napms` only as a knowledge source; do not copy code, history or Harness.
- Prefer KISS, YAGNI and minimal, verifiable changes. Do not add tools, processes, dependencies, product architecture, Skills, gates, test frameworks or OpenSpec tasks without demonstrated need.
- Before asking the owner, check accepted decisions. Apply established consequences and routine reversible clarifications without repeated approval. Escalate consequential new choices, material conflicts, new evidence requiring revision or missing authority. Do not infer acceptance of proposed or historical decisions.
- Never commit secrets or confidential infrastructure details to this public repository.
- Prefer targeted tool queries and compact, task-relevant evidence. Preserve error evidence; expand output when needed for correctness within task/privacy constraints. Retain full diagnostics locally only when permitted.

## Task-specific instructions

Follow the applicable routes before acting; do not load unrelated procedures.

- Product/modeling continuation: start with the current priorities in the [Product Roadmap](docs/product/roadmap.md); then read the applicable parts of the [Engineering Profile](docs/engineering/README.md) and affected artifacts. Documentation work: follow [docs/AGENTS.md](docs/AGENTS.md), even from the repository root.
- Issue selection, preparation, assignment or updates: read the [AI workflow](.ai/workflow.yaml), verify live GitHub data, and use [decompose](.agents/skills/decompose/SKILL.md) or [execute-task](.agents/skills/execute-task/SKILL.md) as applicable. If asked what to do next, distinguish product modeling from Issue selection; do not silently substitute one for the other.
- Before assigning or transferring work, follow the [AI workflow](.ai/workflow.yaml) Coordinator routing/session policy. For ordinary continuation use the applicable canonical roadmap or existing Issue/PR; avoid a separate handoff report.
- For specifications and their changes, use the installed OpenSpec Skills; do not create an OpenSpec change for unrelated work.
- Before local checkout changes, local verification, background command polling or Codex subagent delegation, read the [local execution guide](.ai/local-execution.md). Use native facilities rather than new wrappers.
- For verification, PR review and implementation handoff, follow [Quality Gates, §§7–8](docs/engineering/quality-gates-baseline.md#7-staged-verification-issue-57); use the [GitHub operations reference](.ai/github-operations.md#ci-evidence-and-bounded-waiting) for CI reads/waits. Never claim checks not run.
- For a task-scoped Codex run with enabled Langfuse tracing (including refinement), the Coordinator/launcher follows the [tracing procedure](.ai/codex-task-tracing.md) before launch, or before the next Stop Hook if selected in a live session. Missing tracing is not a gate. For authorized telemetry reads use the separate [read-access procedure](.ai/langfuse-read-access.md).
- REAL UI changes: follow the mandatory [REAL UI conformance contract](docs/ux/real-ui-conformance.md), including shared component evidence and actual desktop render review before handoff; report PENDING if browser access is unavailable and obtain the required review before acceptance. Screenshots alone and green CI are not substitutes.
- SDLC/Harness improvement: follow the [SDLC roadmap](docs/engineering/sdlc-improvement-roadmap.md); stay within authorized scope, preserve evidence and human review of Harness changes. Do not invent cost/trace data or automatically change the Harness.
