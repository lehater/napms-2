# Communication Set Workbench — engineering process retrospective

**Status:** RESEARCH / PROPOSED — evidence and recommendations for owner review, not new process policy.

**Date:** 2026-12-16. **Baseline:** [main @ f977286d](https://github.com/lehater/napms-2/commit/f977286d07df9372a9cdb8cc564608606dec07a5).

## 1. Purpose and evidence

Preserve the findings of the owner-requested retrospective of the independent Communication Set Workbench modeling iteration, and identify minimal improvements for the next domain-assisted slice. Completion means accepted target system modeling, not implementation, delivery, usability or performance validation.

The original retrospective was supplied by the owner from a separate read-only research session. Its source coverage included project instructions and artifact contracts, PR metadata, review dispositions, CI results, partial commit history and partial conversation evidence. This record consolidates the material findings, cross-checks the current repository documents and PR identities/statuses, and distinguishes reported evidence from newly checked facts. It is not a second exhaustive independent audit. Full conversations, active work time, token use and agent-cost telemetry were unavailable; no quantitative productivity or economic conclusion is justified. Independent AI review means role/session separation, not independent human expertise or uncorrelated errors.

The applicable process improvement approach is the [SDLC Improvement Roadmap](../sdlc-improvement-roadmap.md): evidence, cause, existing controls, minimal prevention, review and acceptance. Its historical Issue #10 is closed; this report does not reopen it or assign/alter Project #6 work. The roadmap's principle remains relevant. [Issue #198](https://github.com/lehater/napms-2/issues/198) concerns a distinct information-model inventory, not this retrospective.

## 2. Iteration reconstruction

The current PR metadata was rechecked on 2026-12-16. Dates are UTC.

| PR | Result | Commits | State |
|---|---|---:|---|
| [#203](https://github.com/lehater/napms-2/pull/203) | Product scope and Capability Map revision | 5 | Merged Dec 14 |
| [#204](https://github.com/lehater/napms-2/pull/204) | Product design priorities | 1 | Merged Dec 14 |
| [#205](https://github.com/lehater/napms-2/pull/205) | Communication set algebra and attributes research | 4 | Open research |
| [#206](https://github.com/lehater/napms-2/pull/206) | CAP-06/CAP-12 responsibility decomposition | 11 | Merged Dec 14 |
| [#207](https://github.com/lehater/napms-2/pull/207) | Functional Model | 3 | Merged Dec 14 |
| [#208](https://github.com/lehater/napms-2/pull/208) | Domain Model | 4 | Merged Dec 15 |
| [#209](https://github.com/lehater/napms-2/pull/209) | Interactive Data Workbench research | 2 | Merged Dec 15 |
| [#210](https://github.com/lehater/napms-2/pull/210) | Use Cases and upstream reconciliation | 22 | Merged Dec 15 |
| [#211](https://github.com/lehater/napms-2/pull/211) | System Requirements | 13 | Merged Dec 16 |

Eight of nine PRs integrated (61 commits in merged PRs); 15 detailed Use Cases and 121 target System Requirements. Counts describe recorded work, not labor or throughput. PR #209 arose during scenario analysis; PR #210 refined both FM and DM; PR #205 retained research outside the accepted model. The activity sequence was predominantly iterative and incremental despite separate PR boundaries.

PR #211 merged at 2026-12-16 00:53:02 UTC, final HEAD `5a1d3c2999d55eff4887c5a3d0786a39093ae25a`, squash merge `f977286d07df9372a9cdb8cc564608606dec07a5`. Evidence chain:

- [Independent ACCEPT](https://github.com/lehater/napms-2/pull/211#issuecomment-7747138064) at `a9e7cd89491cb494a88b27246797e587ea3de90a`, five P2 findings.
- [Correction verification](https://github.com/lehater/napms-2/pull/211#issuecomment-7747214820) at `3abfa7b1`, coordinator verification, not new independent review.
- [Final owner acceptance](https://github.com/lehater/napms-2/commit/5a1d3c2999d55eff4887c5a3d0786a39093ae25a). The original retrospective reports that the last change affected status/acceptance only; the final and independently reviewed SHA must not be conflated.
- Final Verify success was rechecked (run [49686378692](https://github.com/lehater/napms-2/actions/runs/49686378692)). The original report records validate (including OpenSpec), semantic-contract, changes and ci-required success; application/web skipped for docs-only changes. It also reports final Verify success for all eight merged PRs and expected Draft gate failure for #205 with validate/semantic-contract successful. No local or empirical implementation validation is claimed here.

## 3. What to preserve

- Clear responsibility separation: Product Vision/Capability Map, functions, domain rules, use cases, requirements, delivery and implementation evidence; stable CAP/F/UC/SR identifiers.
- Selective elaboration of CAP-06/12, reuse of canonical models and explicit deferrals; no premature technology or implementation decision.
- Distinction between accepted target intent, accepted OpenSpec obligations and observed implementation.
- Coordinator integrated self-check, independent adequacy review, disposition of findings, CI on exact final head and owner acceptance.
- Scope-specific adequacy for the next consumer, not a claim of exhaustive completeness.
- Mathematical communication semantics independent of domain recognition, source independent of derivation, mathematical compatibility independent of contextual comparability, user authority independent of traffic authorization. D-01–D-13 and accepted obligations remain intact.

## 4. Review evidence and prevention opportunities

The supplied retrospective counted 16 unique P2 findings across independent reviews (#207–211), with no independent P0/P1. The #209 three observations inform later work rather than mandatory research corrections. The finding count excludes internal reviews; the reported SR-09 internal review identified four P1 and two P2 before independent review, including minimum protocol coverage, exact observed coverage, predicate meaning and prevention of protected actions when mandatory audit is known to be unavailable. All six SR-09 findings were corrected. The external result alone is not proof of optimal process.

| Review | Findings | Potential earlier check |
|---|---|---|
| [FM #207](https://github.com/lehater/napms-2/pull/207#pullrequestreview-6334137834) | Direct normalized input without import; unjustified attribution when combining different source assertion types | Independent operand acquisition; mixed-assertion composition example |
| [DM #208](https://github.com/lehater/napms-2/pull/208#issuecomment-7727822696) | Semantic universes and empty sets; source format vs interpretation; accountability; shared address and transport semantics | Valid ranges/empty cases, source lifecycle, shared security and nearby capability reuse |
| [Research #209](https://github.com/lehater/napms-2/pull/209#issuecomment-7730267980) | Batch-operation variants; curation of references; profiling/fitness | Input/result cardinality; actor discovery and investigation goals; content vs reference organization |
| [UC #210](https://github.com/lehater/napms-2/pull/210#issuecomment-7739995371) | Explicit functional allocation; editing descriptive metadata | Reverse UC-to-function coverage and actor lifecycle goals |
| [SR #211](https://github.com/lehater/napms-2/pull/211#issuecomment-7747138064) | Unnormalizable vs valid empty result; contextual comparison/direct claims; empty-set relationships; independent retrieval failures; joint adequacy of supported formats | Alternative outcomes, incomparable contexts, mathematical boundaries, partial success and end-to-end scenarios |

The coordinator self-check is demonstrably valuable. For fixes after review, determine the need for repeat independent review by semantic impact, not merely finding priority: editorial/status changes can be diff-checked; localized clarification can have targeted coordinator verification; changes to obligations, responsibility or invariants need independent review of affected scope; significant cross-model changes need integrated adequacy review. Recheck final-head CI in all applicable cases.

## 5. Findings and recommendations

Priority below refers to process improvement importance for the next modeling iteration, not native GitHub Project priority. No P0 or reason to stop product modeling was established.

| ID | Priority | Observed condition and consequence | Proposed response |
|---|---|---|---|
| EP-01 | P1 | The owner identified repeated discussion of already established decisions during functional modeling; partial conversation evidence limits frequency estimates. | Check authoritative decisions before asking the owner. Apply established consequences autonomously; escalate new choices, conflicts or demonstrated inadequacy. |
| EP-02 | P1 | [PR #210](https://github.com/lehater/napms-2/pull/210) first integrated the 15-goal catalog after FM/DM; #209 research revealed discovery/profiling/curation. F-52–54 and Collection were added in #210. | Identify actor goals and representative black-box outcomes earlier; see [focused method research](actor-goal-driven-modeling.md). |
| EP-03 | P1 | [System Context](../../system/system-context.md) still includes proposed exceptions and direct/delegated configuration execution conflicting with [accepted Vision](../../product/vision.md). FM acknowledges the conflict. | Selectively reconcile the boundary/roles/exchanges needed by the next slice, preserving currently accepted obligations. |
| EP-04 | P1 | First-slice models are accepted; wholesale repetition risks reopening mathematical and functional decisions. | Develop the new slice as a delta of the accepted baseline; revise only on new evidence or material gaps. |
| EP-05 | P1 | Review findings disproportionately concern boundaries, alternatives, partial results and composition. | Use representative success/alternative/failure scenarios and semantic counterexamples before independent review. |
| EP-06 | P2 | #205 valuable semantic research also considered algorithms and libraries beyond immediate model decisions; universal attributes lacked a justified scenario. | Limit research depth to the nearest consequential decision; record and defer technical hypotheses with their future consumer. |
| EP-07 | P2 | Prior use-case chat slowed and had to restart; partial context was not yet fully captured. | Save coherent checkpoints in existing PRs; compact GitHub handoff rather than full chat replay. Existing workflow already supports this. |
| EP-08 | P2 | Some PRs received repeated independent review; others had coordinator verification of fixes. | Preserve explicit reviewed SHA and evidence, assess semantic impact to select review depth. |
| EP-09 | P2 | FM contract still says PROPOSED though FM cites acceptance in #193; other documents may also have stale statuses. #199–202 remain open despite #203 incorporation/supersession, and #205 retains both used and unresolved research. | Verify actual acceptance and correct stale metadata separately; disposition each research result, preserving relevant open questions and historical evidence. |
| EP-10 | P2 | No trustworthy cost or active-work-time data. | Use existing GitHub evidence for observed process losses; no new telemetry, numeric targets or dashboards. |
| EP-11 | P3 | Known Draft merge gate failure may prompt repeated diagnosis and reruns. | Interpret expected Draft gating correctly; defer CI modification absent measured material loss. |

EP-02 is a plausible prevention opportunity, not proof the #210 changes were avoidable: new goals can be discovered only while modeling scenarios and domain semantics. The resulting feedback was useful engineering, not inherently rework waste. The underlying causal hypothesis is weak early coverage of actor goals, not the existence of independent Functional and Domain Models. No counterfactual cost reduction has been measured.

The current [Engineering Profile](../README.md) already says the models evolve together and that operational scenarios inform capabilities. [Operational Scenarios](../../product/operational-scenarios.md) already existed before detailed system analysis; the omission is the early system-boundary actor-goal/use-case view, not all scenarios. The [Capability Map contract](../contracts/capability-map.md) and [Functional Model contract](../contracts/functional-model.md) largely support the desired practice. Do not invent a new methodology or repeat what the existing profile requires.

## 6. Next-iteration experiment (proposed)

1. Align the outcome of the domain-assisted Workbench with relevant product goals, OS-05, W10 and R24–R26; determine the bounded delta.
2. Check the relevant system boundary and identify candidate actor goals, desired observable outcomes and representative operational cases early, including unrecognized, partially recognized and conflicting data cases. Preserve accepted scope/status and distinguish new proposals.
3. Reuse existing capabilities/functions/domain rules and develop only affected UC/F/DM details together. Assess stakeholder value, cross-capability responsibility, semantics and unmet goals in both directions. Do not make a full product catalog or independent modeling gate a prerequisite.
4. Derive and verify new/affected target requirements; run integrated adequacy checks and independent review, owner acceptance and CI as applicable.
5. For later planning, distinguish conceptual adequacy from increment delivery and validation. No product scope, release choice or implementation authorization is made by this experiment.

For checkpoints use existing PR/Issue handoff: outcome, source SHA, bounded scope, adopted decisions (links), material open questions, current state, next concrete action. Follow [.ai/workflow.yaml](../../../.ai/workflow.yaml); no duplicate chat-state store.

## 7. Evaluate the improvement

At the next meaningful slice boundary, compare observable evidence: reopened accepted decisions without new evidence; causes of material upstream diffs (useful discovery vs preventable repetition); review finding types and severity; repeated review/check cycles and reasons; PR calendar time; loss of intermediate state. Use existing PR, review and CI records and available handoffs only. Do not optimize counts in isolation, equate calendar time with labor or infer that fewer findings prove better review. Preserve useful backtracking.

The recommended outcome is a small targeted change to the existing engineering process, reviewed and accepted separately. The [companion methodological research](actor-goal-driven-modeling.md) investigates the owner’s specific question regarding capability origin and the placement of Use Case Modeling. No current project instructions, product models, OpenSpec or workflow are modified by this report.
