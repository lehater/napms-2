# Governance Documentation and Harness Architecture Audit

**Status:** RESEARCH / PROPOSED — evidence and recommendations for owner review. No change to accepted project policy, product scope, workflow, runtime configuration, CI, or OpenSpec obligations is authorized by this report.
**Date:** 2026-12-16.
**Repository snapshot:** [main @ 74a0a28e](https://github.com/lehater/napms-2/commit/74a0a28e1172f30ca48339c619b494e005a60e3c). GitHub Ruleset separately inspected on 2026-12-16; remote state is not pinned by a repository SHA.

## 1. Purpose, method and limitations

Find residual instructions, stale status and scope, duplicate ownership, contradictory guidance, unnecessarily global context, and unverified assumptions in the agent-facing governance architecture. Preserve the accepted engineering workflow and evidence-backed safeguards while making task-specific guidance discoverable and maintainable.

The audit is a static, GitHub-connector-based review of the root and documentation instructions, documentation map, engineering profile and relevant contracts, current product/system modeling handoffs, task policy, project Skills, generated OpenSpec Skill metadata and selected instructions, Codex project configuration and role definitions, OpenCode candidate configuration/documentation, GitHub workflow, Makefile, check selector and task-admission/contract validators. It uses repository history and selected PR evidence to distinguish deliberate safeguards from accidental accretion. Ruleset #26658822 was read via GitHub API. Official OpenAI documentation was consulted on the audit date (section 2). GitHub Project #6 items/field state, the owner's local installed tools/configuration, personal instructions, runtime discovery, traces, actual child-agent behavior, full CI execution, complete historical-link graph and OpenSpec archive lifecycle were not verified. Generated Skills were inspected for trigger/ownership/guardrail overlap, not exhaustively audited line by line. No token-cost, latency or success improvement is measured by this static review.

The preceding governance sweep is consolidated in section 5. This report is research, not a second workflow specification or an active work queue. Current canonical sources and accepted decisions remain authoritative.

## 2. External guidance and applicability

| Source | Relevant guidance | Project consequence |
|---|---|---|
| [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/) | Small stable instruction entry point, structured repository knowledge, progressive disclosure, mechanically verifiable invariants and recurring cleanup. | Keep an instruction map rather than a global procedural manual. Maintain existing documentation structure; no need to copy the example directory tree or automated gardening infrastructure. |
| [OpenAI, Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Codex discovers instructions from root to working directory at startup; nearest instruction is later in the chain, with a default 32 KiB project document limit. | Do not assume a nested instruction is automatically loaded for work launched at the repository root or a GitHub-only chat. Explicitly route to relevant nested instructions. The present root file is well below the default cap; size alone is not a defect. |
| [OpenAI, Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) | Revisit accumulated constraints, use narrow Skill triggers, contextual references, explicit safe autonomy and meaningful completion criteria; avoid rigid recipes when unnecessary. | Preserve tested safeguards; remove stale duplication and unnecessary pre-reading. Adapt to the weakest intended runtime where required; do not infer that stronger models make project invariants unnecessary. |
| [OpenAI, Build skills](https://learn.chatgpt.com/docs/build-skills) | Metadata discovery and on-demand Skill loading; Codex CLI 0.176.0 omits descriptions from the initial list by default; meaningful names and explicit invocation matter. | Keep project Skills narrowly differentiated. Preserve OpenSpec-generated Skills and their upgrade lifecycle; validate behavior on the actually installed version before changing configuration. Do not equate file presence with Skill activation in all runtimes. |
| [OpenAI, Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) | Delegate appropriate independent work to specialized agents; configure runtime-specific roles. | Keep single-executor default, explicit independent-review scope and file ownership. Do not introduce mandatory role pipelines. |
| [OpenAI, A model guide for the GPT-6 family](https://openai.com/index/practical-guide-building-gpt-6/) | Match model/effort to task, define decision boundaries and done, evaluate representative outcomes and cost per success. | Keep runtime/model choice task-dependent; existing defaults are implementation settings, not product obligations. No automatic model upgrade or new evaluation framework. |

These are official recommendations and descriptions of particular products, not a normative standard or proof that OpenAI's internal architecture is optimal for NAPMS-2. The project already follows much of the approach. This audit applies it conservatively to verified local problems.

## 3. Current architecture and ownership

| Artifact / surface | Current responsibility | Proposed disposition |
|---|---|---|
| [Root AGENTS.md](../../../AGENTS.md) | Global invariants, owner decisions, routing, workflow/CI/runtime details and subagent guidance | Retain global constraints and short task-triggered routes. Remove duplicated procedural details only when their destination and discovery are verified. |
| [docs/AGENTS.md](../../AGENTS.md), [structure](../../structure.md), [navigation](../../README.md) | Scoped documentation instructions, physical placement, human entry point | Keep distinct. Add missing current model/contract routes to navigation. Explicit root route already protects root-launched tasks. |
| [Engineering Profile](../README.md), [contracts](../contracts/) | Logical artifact responsibilities, modeling adequacy, decision authority | Retain v0.2 trial and current contracts. Do not redesign the method. |
| [Product Roadmap](../../product/roadmap.md) and product/system models | Product direction and accepted/proposed model knowledge | Reconcile current continuation and scope; no new parallel status file. |
| [.ai/workflow.yaml](../../../.ai/workflow.yaml) | Canonical task policy: classification, preparation, lifecycle, admission, routing, workspace and observability responsibility | Keep policy; use existing keys and references. Avoid copying operational commands or inventing a second policy. |
| [.ai/github-operations.md](../../../.ai/github-operations.md) | Shared GitHub command/API reference | Use for exact PR/CI wait, field discovery and read-back procedure where appropriate. Preserve permissions/failure semantics. |
| [.ai/codex-task-tracing.md](../../../.ai/codex-task-tracing.md), [.ai/langfuse-read-access.md](../../../.ai/langfuse-read-access.md) | Two separate procedures: task trace export identity and authorized telemetry reads | Keep separate; use conditional routing. Do not conflate export metadata and credentials for API reads. |
| [decompose](../../../.agents/skills/decompose/SKILL.md), [execute-task](../../../.agents/skills/execute-task/SKILL.md) | Task preparation and Ready execution respectively | Keep triggers, procedure ordering and required stop conditions; reference shared policy/runbooks rather than restating them. |
| [.agents/skills](../../../.agents/skills/), [.openspec-target](../../../.agents/skills/.openspec-target) | Six generated OpenSpec Skills, target codex, version metadata generatedBy 1.16.0 | Treat as upstream-managed. No hand editing of generated content in this cleanup; check installation/upgrade separately if necessary. |
| [.codex/config.toml](../../../.codex/config.toml), [.codex/agents](../../../.codex/agents/) | Codex concurrency/default model and custom role settings | Keep configuration as authority for runtime defaults, not duplicate prose. Confirm actual support and role behavior before changing. |
| [opencode.jsonc](../../../opencode.jsonc), [OpenCode candidate](../opencode-harness.md) | Experimental alternative role harness | Isolate candidate guidance from production workflow; verify whether to continue experiment before editing/removal. |
| [quality-gates-baseline](../quality-gates-baseline.md), [quality-escape-protocol](../quality-escape-protocol.md) | Historical measurements plus current verification policy; defect response | Preserve historical evidence; reconcile current policy with actual executable controls and live Ruleset. |
| [SDLC roadmap](../sdlc-improvement-roadmap.md) | Improvement priorities and evidence-driven experiments | Keep planning role, link runtime routing policy rather than duplicate it. |
| [REAL UI conformance](../../ux/real-ui-conformance.md) | Product-specific UI structural/visual acceptance contract | Retain mandatory conditional discovery and real render evidence. |
| [.github/workflows/verify.yml](../../../.github/workflows/verify.yml), [Makefile](../../../Makefile), [scripts](../../../scripts/), [.ai/task.schema.json](../../../.ai/task.schema.json) | Executable verification, local profiles, task contract/admission checks | Keep deterministic mechanisms as operational truth; reconcile prose to them. Do not remove checks on the basis of documentation duplication. |
| GitHub Issues/Project/PR/Ruleset | Work state, owner decisions, review evidence, remote integration enforcement | Verify live state where relevant; do not duplicate operational state in Markdown. |

### Context inventory

At the audited SHA, root AGENTS.md contains 6,090 characters (33 split lines, including trailing empty line). Workflow YAML contains 15,148 characters. The two project Skill bodies total 15,230 characters; six generated OpenSpec Skill bodies total 96,327 characters (111,557 combined). These are measured text sizes, not tokens or automatically injected context: complete Skill bodies are normally selected on demand. No reliable cost savings can be inferred from these counts alone. The root file changed in 19 entries returned by its complete visible commit history (from initial PR #1 to #212); history establishes maintenance exposure, not a causal productivity loss.

## 4. Root instruction disposition (candidate)

Apply the following as a responsibility map, not an instruction to copy every sentence into another file. All material obligations must remain discoverable for their consumers. Line ranges refer to the audited root AGENTS.md.

| Lines | Topic | Action / canonical owner | Required preservation |
|---|---|---|---|
| 3 | OpenSpec | KEEP short conditional route to installed Skills | Existing obligations vs proposed changes; no specification workflow for unrelated edits. |
| 4 | Git integration | KEEP global rule | Accepted main, separate branch/PR, squash, no direct push. |
| 5 | NAPMS-1 | KEEP | Knowledge source only; no copy of code/history/Harness. |
| 6, 14 | Minimality | MERGE within root | Demonstrated need; minimal verifiable change, KISS/YAGNI. |
| 7 | Owner decisions | KEEP | Routine reversible consequences without repeat approval; escalate consequential choice/conflict/new evidence/missing authority; no inferred acceptance. |
| 8 | Docs | KEEP contextual link | Explicit docs/AGENTS.md discovery even when started at root. |
| 9 | Tool output | KEEP concise general guidance | Relevant compact output, preserve errors and evidence; no hard cap or invented effect. |
| 10, 13 | Workflow/task selection | ROUTE to workflow/decompose/execute-task and Product Roadmap | Distinguish continuation of an explicit modeling outcome from selection of an executable Issue. Keep native blockers, priorities, live read-back and admission. No forced task creation for research. |
| 11, 12 | Telemetry | ROUTE to distinct tracing/read procedures | Conditional tracing before launch/next Stop Hook, Coordinator/launcher ownership, not a gate; authorized reads only via established access procedure. |
| 15 | SDLC improvement | ROUTE to roadmap/quality escape protocol | No invented cost data, automatic Harness changes or unbounded unrelated work. |
| 16 | Runtime/model/session | CONSOLIDATE policy in workflow | Verified capabilities, task-appropriate model/effort, handoff/session boundary. |
| 17 | Workspace and checks | SPLIT: workflow workspace policy; execute-task or shared operation reference for workspace commands; quality-gates + Makefile for checks | Native isolation, dependency compatibility, active checkout import path, no custom preflight. For docs-only changes retain git diff --check and applicable OpenSpec checks; report unavailable local commands as NOT RUN. Resolve FAST/FULL ambiguity (section 6). |
| 18 | Codex polling | MOVE to a narrow Codex execution procedure with explicit discovery | Preserve proven quiet-command 5s/20s policy until revalidated; unknown/interactive output stays 5s. Do not assume other runtimes have write_stdin. |
| 19 | OpenSpec review | ROUTE to verification policy with applicable trigger | Before handoff of OpenSpec changes, run openspec validate --all --strict on final files when available; otherwise disclose NOT RUN locally and use the exact PR Verify / validate result. Documentation-only changes retain git diff --check and applicable OpenSpec checks; do not require local CLI access merely to conduct GitHub-only research. |
| 20 | Implementation handoff | ROUTE to shared workflow/verification contract, with root integration gate reminder | Exact HEAD, matching checks, blocking/advisory, applicable OpenSpec tasks, limitations, smoke evidence, owner acceptance, recheck after fixes. Applies outside Ready Skill too when implementation handoff occurs. |
| 21 | Confidentiality | KEEP | Never commit secrets/private infrastructure details. |
| 23 | REAL UI | ROUTE to existing mandatory contract | Actual desktop render, component reuse, pending/deviation status when not inspected. CI is not a substitute. |
| 27–32 | Subagents | SPLIT general delegation policy from runtime roles/config | One executor for short tasks, bounded independent work, one writer/file, no implied isolation, no architectural/merge authority, no duplicate checks; retain runtime concurrency cap in config. |

Prefer an existing shared verification policy, workflow and operation references over new files. A small runtime-specific guide (e.g. .ai/codex-execution.md) is only a candidate if polling and other Codex-specific behavior have no coherent existing owner; if created, link at the actual execution trigger, not at every task. An optional short root outline after acceptance: Global invariants; Decision boundaries and done; Task routing (product/modeling, Issue preparation/execution, documentation, OpenSpec, local verification/PR integration, REAL UI, telemetry and runtime-specific work). No target character/line count or mandatory directory tree.

## 5. Governance reconciliation findings from the first sweep

Priority is proposed severity for this audit, not the GitHub Project Priority field. Preserve historical evidence and distinguish accepted target from accepted normative obligations.

| ID | Priority | Evidence and consequence | Candidate disposition |
|---|---|---|---|
| AUD-01 | P1 | [System Context](../../system/system-context.md) lines 3, 13, 29–38, 63–74 still proposes/contains change execution and exception lifecycle; [Vision](../../product/vision.md) lines 79, 98–104, 112 and [Capability Map](../../product/capability-map.md) retire/defer them. Downstream models explicitly override old scope. | Reconcile context, actors, exchanges, diagram and references within relevant next modeling outcome as already planned in #212; no new product scope. |
| AUD-02 | P1 | Product Roadmap still directs CAP-06/12 initial analysis; #207/208/210/211 merged; SDLC roadmap identifies Domain-assisted Workbench trial. Historical pilot #74 and closeout #36/#37 are already closed. | Update product continuation/current vs historical sections; keep delivery scope undecided. |
| AUD-03 | P1 | [Issue #80](https://github.com/lehater/napms-2/issues/80) remains open with legacy Cxx/full L1–L3 plan, inconsistent with selective elaboration. | Review native relationships and Project state before revising or closing as superseded. Do not automatically close. |
| AUD-04 | P2 | Root next-task route conflates explicit product/modeling continuation with issue selection. | Resolve with AUD-15, not a duplicate plan file. |
| AUD-05/06 | P2 | docs/README lacks direct routes to current system models and three of five engineering contracts. | Add routes, preserve status distinctions. |
| AUD-07/08 | P2 | Domain introduction calls accepted Workbench proposed; open questions mix completed requirements analysis and true format/operating decisions. | Update statuses and disposition by reference to #211; do not fabricate resolved parameters. |
| AUD-09/14 | P2/P3 | Functional Model still says exception scope awaits acceptance and labels live v0.2 contract as v0.1. | Mark historical/deferred material appropriately; distinguish historical contract basis from current contract. |
| AUD-10 | P2 | UC continuation says proceed to requirements, now completed. | Link #211 and authoritative roadmap. |
| AUD-11 | P2 | Requirements introduction and SR-09/10 retain pending integration/review language despite #211 merged. | Record final accepted/merged evidence, distinguish historical checkpoints. |
| AUD-12 | P2 | Root README refers to open PR #78; [#79](https://github.com/lehater/napms-2/pull/79) merged and [#75](https://github.com/lehater/napms-2/issues/75) owns residual acceptance. | Verify actual migration limitation before revising warning; closed PR alone does not prove issue resolved. |
| AUD-13 | P3 | Product Roadmap header date November while December decisions appear. | Correct when updating content; preserve historic dates. |

Not defects: proposed Goals/Operational Scenarios; partially proposed general FM; target requirements outside accepted OpenSpec; unselected formats, algorithms, quantitative operating parameters; historical capability IDs when clearly labeled; open Issue #198 with explicit fresh-baseline rule; open #75 residual acceptance; late research #205 with explicit disposition against accepted models. Nonarchived OpenSpec changes warrant a separate evidence-based lifecycle inventory, not blanket archival.

## 6. Harness findings and evidence

| ID | Priority | Evidence and impact | Candidate disposition |
|---|---|---|---|
| AUD-15 | P1 | Root lines 10/13/16, workflow, Skills and SDLC/product roadmaps distribute task selection and runtime handoff. Root route to Project #6 may lead to stale #80 rather than accepted modeling continuation. | Product Roadmap owns current design direction; workflow owns Issue selection/admission; Skills own procedure order. Preserve explicit owner task scope. |
| AUD-16 | P1 | Root line 17 says both make check and make check-full are only for integration/diagnosis; execute-task step 6 explicitly recommends make check locally. Makefile and check-fast.py implement separate FAST and FULL, consistent with [#61](https://github.com/lehater/napms-2/pull/61). | Canonical verification policy: targeted checks/FAST for iterative feedback; FULL for justified integration/diagnosis, existing final CI authoritative. Unknown scope fallback unchanged. |
| AUD-17 | P2 | Root, workflow execution.observability, execute-task and tracing procedure restate timing/identity. [#137](https://github.com/lehater/napms-2/pull/137) documents actual missed attribution when only Worker Skill was used. | Retain short root/launcher discovery, ownership in workflow, timing/metadata details in tracing procedure, consume references from Skills. Do not remove the root trigger without demonstrating equivalent discovery for refinement. |
| AUD-18 | P2 | Runtime/model/session rules repeated in root, workflow, decompose, execute-task and SDLC roadmap; [#148](https://github.com/lehater/napms-2/pull/148) explicitly established capability-based routing. | Keep one canonical workflow policy, task-specific handoff and concise links. |
| AUD-19 | P2 | Workspace/native symlink and dependency details repeated in root, workflow and Skill. [#122](https://github.com/lehater/napms-2/pull/122) intentionally removed custom worktree manager after #120. | Preserve native-first policy and exact operational safety, avoid resurrecting custom preflight. Use one workspace procedure if current Skill is insufficient for non-Issue tasks. |
| AUD-20 | P2 | Codex-specific polling is globally loaded. [#178](https://github.com/lehater/napms-2/pull/178) records 3 runs/interval on a quiet synthetic 55s command (CLI 0.172.0), median 10 vs 6 requests and 227,678 vs 135,518 total tokens for 5s vs 20s; same exit timing. Prior late-progress test showed delays. | Scope to applicable Codex tools, retain conditional rule and verify fresh-session discovery. Not a candidate for deletion merely because newer models exist. |
| AUD-21 | P2 | Root subagent guidance mixes coordination policy and runtime role details. [#60](https://github.com/lehater/napms-2/pull/60) records initial configuration and incomplete delegation evidence. | Keep coordination boundaries, existing role config owns defaults; verify actual child events and permissions. Do not claim read-only prompt equals filesystem sandbox. |
| AUD-22 | P1 | Live [Ruleset #26658822](https://github.com/lehater/napms-2/rules/26658822) is active, strict_required_status_checks_policy=true, requires web/application/validate/semantic-contract, PR and squash. quality-gates-baseline §7 states strict=false and reasons from loose checks. ci-required aggregate is not in required contexts. | Update current policy statement after live read-back. Preserve historical #61 rationale. Separately assess whether the post-merge FULL and Draft fail-closed behavior can safely be simplified; redundancy has not been demonstrated. No CI or Ruleset changes authorized. |
| AUD-23 | P2 | Codex project config sets Luna/high default and 3 concurrent threads; custom Worker/Reviewer specify Sol medium/high. Historical #60 verified older CLI/model support, not current local installation. | Treat as deliberate defaults pending evidence. Check actual supported configuration and task-routing overrides; no automatic upgrade. |
| AUD-24 | P2 | OpenCode candidate configuration (opencode.jsonc lines 82, 234) includes conditional literal file-content acceptance fields expected_lines/expected_final_newline. The candidate documentation records earlier 36-byte pilot evidence and outstanding real-task acceptance. A pilot-derived excess is a hypothesis, not a demonstrated defect: the conditional instructions may protect exact-output correctness. | Mark candidate boundaries/discovery and determine whether the experiment is still useful. Before proposing simplification, inspect the existing structural consumer tests/test_opencode_role_catalog.py, preserve exact-output correctness, and verify applicable runtime behavior. Do not claim OpenCode generally unsupported or delete evidence. |
| AUD-25 | P2 | execute-task step 6 contains extensive CI watcher/API error/attempt logic, while shared GitHub operations exists. Normal execution consumes specialized recovery text even if no waiting/error. | Keep exact SHA/attempt verification and bounded waiting; move conditional operation detail to existing GitHub reference where it is not already owned there. Retain stop conditions and verified read-back. |
| AUD-26 | P2 | Generated OpenSpec explore trigger is broad, with own approval/write/stop rules; other generated Skills also have repeated store/root checks and substantial bodies. Root says use Skills for managing specs. | Narrow routing at project level to actual OpenSpec work; distinguish product research from editing change artifacts. No local fork of generated Skills; assess actual invocation/upstream update compatibility separately. |
| AUD-27 | P2 | CI validates OpenSpec, semantic contract, task/admission validators and application/web; task-admission script requires native GitHub data and does not prove all human/runtime decisions. No demonstrated general documentation freshness/ownership/link check in inspected workflow. | Keep deterministic checks and review responsibilities distinct. Consider a focused read-only link/status check only after recurrence/evidence, with explicit exceptions for history; no new gate in this PR. |
| AUD-28 | P2 | [#179](https://github.com/lehater/napms-2/pull/179) introduced concise targeted tool output as mitigation, explicitly without measured effect or hard limit. | Keep concise principle while useful; do not claim token reduction or impose generic hard caps. Evaluate in normal tasks with outcome quality/evidence. |

No new P0 was established. Static analysis cannot establish absence of other defects, runtime safety or instruction adherence.

## 7. Mechanical control versus instruction

| Rule | Current enforcement/evidence | Residual responsibility |
|---|---|---|
| PR/squash/integration checks | Active remote Ruleset, required contexts and strict freshness at observation time | Owner acceptance is not equivalent to required approving-review count (observed 0); retain explicit acceptance evidence. Verify bypass/actual permissions as needed. |
| Task contract | .ai/task.schema.json + scripts/validate-task | Validate semantics/sufficiency, not just syntax. |
| Ready/admission/native blockers | scripts/check-task-admission, workflow and Skill | Script cannot replace all R1–R7 judgment, runtime suitability or actual concurrent-worker knowledge; do not infer full admission from partial evidence. |
| FAST/FULL checks | Makefile, check-fast.py, CI classifier and workflow | Correct scope, exact head/merge candidate, historical vs live policy; report unknown/NOT RUN. |
| UI semantic invariants | semantic-contract and automated app/web checks | Real screen inspection and owner acceptance remain distinct. |
| Secrets, owner decisions, provenance, independent reviewer | Instructions, runtime/config permissions and review as applicable | Text is not enforcement; do not claim coverage not inspected. |
| Documentation freshness and discoverability | Canonical placement and review, no new automated system identified | Use this audit and targeted cleanup; don't enforce arbitrary dates/line counts. |

A stronger model is not a replacement for deterministic validation, access controls, or material owner decisions. Do not automatically introduce a linter for subjective governance semantics.

## 8. Minimal proposed follow-up sequence

A. **Governance reconciliation**: fix confirmed stale statuses, links, current Roadmap direction, navigation and FAST/FULL/Ruleset wording, including the docs-only exception to Ready FULL. Label the SDLC roadmap line 65 direction for completed Issue #8 and quality-escape-protocol line 3 reference to completed Issue #10 as historical context, preserving the operational protocol. Explicitly preserve historical evidence. Reconcile #80 only after native Project/blocker verification. Align System Context as part of the accepted next modeling scope (#212); not a silent broad product redesign.

B. **Instruction ownership refactor**: on accepted scope, reduce root to cross-cutting invariants plus conditional routes. Prefer existing owners (workflow, GitHub operations, tracing/read procedures, quality-gates, UI contract, Skills). Keep the original material rule inventory as review evidence, not a new operational manual. Add a runtime-specific document only where no existing coherent owner exists. Review the exact instruction delta: retained, moved, merged, deleted with rationale. Avoid mixing this bounded instruction change with changes to product behavior, CI, models, hooks, validators or upstream OpenSpec-generated Skills. Textual changes are not necessarily docs-only: scripts/ci_test_selector.py:65–84 accepts selected documentation paths and a modified root AGENTS.md; .ai/, .agents/skills/ and .codex/ do not qualify merely because their changes are textual. Use the actual cumulative-diff classifier and existing verification policy for the resulting scope; broader checks may be required. Do not alter the allowlist or gates to make this refactor cheaper.

C. **Runtime evidence follow-up only where needed**: verify current Codex version/config discovery, explicit root vs nested start behavior, actual Skill and subagent activation, telemetry/polling discoverability. Review whether OpenCode candidate and CI policy change candidates still warrant separate work. Do not alter live Ruleset or model defaults from static analysis.

D. **Ordinary-work trial**: use the refactored instructions in the next appropriate tasks, retaining #212's separate actor-goal methodology experiment. Observe task outcome, missed/duplicated instructions, unnecessary reads, clarification/review cycles and available cost/trace evidence. A smaller root or a lower token count alone is not success. No dedicated A/B campaign or new gate required unless recurring failures justify one.

### Acceptance criteria for a later refactor PR

- A per-rule crosswalk covers every existing global instruction and shows reachable canonical destination, trigger and preserved obligation; removal is justified by supersession, duplication or evidence, not arbitrary brevity.
- Root-launched documentation, product-modeling continuation, Ready Issue execution, GitHub-only research, OpenSpec change, Codex traced refinement, authorized Langfuse read, REAL UI change, and independent review each have an unambiguous applicable instruction path; unrelated paths are not mandatory.
- Owner decision boundaries, confidentiality, separate branch/PR/squash, exact verification evidence, native admission, and real UI checks remain effective. No global weakening of test, permission, review or integration requirements.
- No conflicting FAST/FULL guidance or stale pending status for integrated work in the affected files; distinguish the docs-only exception from Ready product checks and classify Harness changes through the existing selector. Historical context remains labeled; current plans and source authority are not duplicated.
- Changed-file boundary, link targets, current source baseline, applicable existing checks, independent review and required owner acceptance are recorded on exact final HEAD. Preserve git diff --check and applicable OpenSpec checks for documentation changes. If local CLI/runtime checks are unavailable, record NOT RUN rather than claiming success.
- Evaluate effectiveness on normal work and retain/revise/revert only on evidence; no invented savings, counts, or mandatory new processes.

## 9. Recommended decision

Accept the evidence-based direction of simplifying and consolidating instructions, subject to independent review of this research and explicit scope for subsequent changes. Prefer two bounded deltas (governance reconciliation and instruction ownership refactor) if their review responsibilities differ. Reuse existing roadmap, Issues, PRs and engineering process; do not create a parallel master plan or automatically amend Harness. This research introduces no operative instructions.

## 10. Research review disposition (2026-12-16)

[Same-session critical review](https://github.com/lehater/napms-2/pull/213#issuecomment-7757302397) of HEAD `508233a232ce0ab554556eb2398236b0178c5f1a`: ACCEPT for research, P0/P1/P3 zero, four nonblocking P2 findings. The owner requested review in the same chat and continuation with the targeted corrections. This is a separate critical pass by the authoring assistant, not an independent reviewer; no general exception to future independent review is established.

| Finding | Targeted correction in this revision |
|---|---|
| GH213-01 | Section 4 and acceptance criteria explicitly retain documentation git diff --check, applicable OpenSpec checks and honest unavailable-tool disclosure. |
| GH213-02 | Section 8 distinguishes docs-only exceptions, actual cumulative-diff classification and Harness paths; retain existing checks. |
| GH213-03 | AUD-24 distinguishes conditional exact-output instructions from the hypothesis of pilot-derived excess; identify structural test consumer and preserve correctness. |
| GH213-04 | Section 8 includes labeling stale #8/#10 references as historical, without reopening completed work or changing Quality Escape obligations. |

Review and CI evidence for the original HEAD remain historical. Final corrected HEAD, applicable Ready-stage checks and owner acceptance are to be recorded in PR #213; this research alone authorizes no integration, refactor or runtime change.
