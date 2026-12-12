# CAP-10 decomposition review

## 1. Metadata

| Field | Value |
|---|---|
| Date | 2026-12-12 |
| Status | RESEARCH / PROPOSED |
| Repository | lehater/napms-2 |
| Baseline | `main` at `8b3bd3c852466bc5462fbbb0dfc935b3c0ebbc66` |
| Decision owner | Product owner, following independent review |

## 2. Research Question

Does CAP-10 own one outcome that explains all five children, or would separate L1 capabilities better express what users can achieve independently?

**Recommendation in brief.** Keep one L1 and all five L2 identities. Clarify the parent around verified realization of required network policy, including accountable treatment of departures. Reconciliation and change management have distinct useful results. The stronger case for keeping them together comes from the responsibility that persists when someone else applies the change, or when a departure must temporarily remain. Sections 5 and 9 test where this argument stops working.

## 3. Scope and Method

The evidence keys in section 13 refer to the baseline above. **Facts** describe documented intent. The Map and Vision mark the transitional extension as proposed. Its presence in the baseline establishes what is written, without settling acceptance or delivery. Historical decisions explain earlier choices. No implementation, planning, specification or general repository assessment was performed. [M, V, H]

**Method.** Apply the proposed Map contract as an evaluation rubric [C]. For each candidate grouping, ask what result a consumer can use, what could be assessed separately, what happens if the next activity never occurs and which responsibility survives a change of executor. Then test the grouping against ongoing operation [S7] and both transition strategies [S2]. A useful result justifies a capability at some level. L1 promotion needs an additional reason, such as a clearer semantic boundary or a target choice that is obscured at L2. This last test is my interpretation of the contract.

Three hypotheses compete. The current grouping may already be sufficient. Two independent parents may make assessment and control clearer. A third possibility is that the five children fit together but the parent describes activities more clearly than their common outcome. Section 9 also tests separating transition governance.

## 4. Current Capability Model

**Verified facts [M, V].** CAP-10, Policy Reconciliation and Change Management, covers assessment, scoped exceptions, preparation and authorized execution. Its children are CAP-10.01 Policy Reconciliation, .02 Discrepancy Review, .03 Network Policy Change Preparation, .04 Controlled Network Policy Changes and .05 Transitional Policy Management. The Vision also requires independent reassessment after changes regardless of executor. The parent row does not explicitly name that result.

**Historical facts [H, H2, M].** PR #185 grouped C30, C46, C31 and C33 under C56, absorbing C57. The Map traces them to .01–.04 respectively. A21 distinguished a targeted edit to existing configuration, including placement and order, from finding differences, exporting a representation and executing the edit. A24 retired C34 as a separate node while preserving independent verification through existing abilities. Checkpoint 2 still called for review of parent coverage. The later .05 proposal addresses a question the four-child grouping did not resolve. Neither A21 nor the consolidation decides today's L1 boundary.

## 5. Research Findings

### One outcome can accommodate several independent results

**Interpretation [V, G6, G7, S7].** An operator should be able to establish how far enforcement realizes required policy in a declared scope, account for departures and obtain fresh evidence of the result of justified corrections. The common object is the relationship between required and effective configured coverage. It survives a change of device operator, an unresolved finding and a decision to preserve a departure. This is a semantic argument for one parent. A common operator or the order of steps in OS-07 alone would be insufficient.

**Counterevidence [G6, G7, S2, F].** Disruption risk and confirmed discrepancy reduction can move independently. Preserving a valid fallback can protect continuity while excess persists. A correctly executed operation can leave a discrepancy. One aggregate assessment could conceal either failure. PG-06 also depends on impact analysis and PG-07 on suitable evidence. Neither goal partitions the product neatly into two parents.

### What remains valuable when part of the work stops?

| Test | Result supported by the sources | Inference and limit |
|---|---|---|
| No technical change follows comparison | A match can confirm conformity within scope. A gap can lead to knowledge review or reconsideration of desired policy. [V, S7, F-43–44] | Reconciliation has independent value. Identifying a gap alone does not demonstrate PG-07 improvement. |
| A justified change is supplied without a product discrepancy review | F-46 takes selected intent, aggregate required coverage, current configuration semantics, applicability and constraints. F-47 checks execution prerequisites. [M .03–.04, F-46–47] | Preparation and controlled execution have useful outputs without their own prior review case. This is an input-based hypothesis. OS-07 describes comparison first and no source licenses skipping necessary checks. |
| Someone independently applies prepared instructions | Preparation retains value. Fresh evidence still supports reassessment even if the product never executed the operation. [V, F-45–47, H2 A24] | Product execution is optional for this path. Change management alone cannot demonstrate conformity. Independent application differs from product-controlled delegation. |
| A scoped fallback is retained | Approved preservation can coexist with excess relative to required policy. A later exit requires a decision and independently evidenced retirement. [S2, M .01/.05] | Governance produces a usable constraint before any edit. Neither a comparison nor an execution record settles the exception lifecycle. |

**Assessment against [C].** P1 distinct child outcomes — PASS within this scope (section 6). P1 semantic coverage — PASS when the Map is read with its scope notes and Vision, with a clarity risk in the parent row [M, V, F-45]. P2 terminology — improve the distinction between parent and .01 and make reassessment explicit. P0 whole-product completeness and full tree integrity — NOT ASSESSED. No scoped evidence requires a new capability to cover independent verification [H2, F-45].

## 6. Individual Child Capability Assessment

The responsibilities and results below come from [M] and the cited rows. Consumers and judgments about separability are interpretations of [V, S2, S7]. Short IDs refer to CAP-10.

| Child and responsibility | Inputs and dependencies | Usable output and consumers | Boundary test and assessment |
|---|---|---|---|
| .01 Policy Reconciliation — establish conformity by semantic coverage | CAP-05 required policy, CAP-06 effective permissions, CAP-09 context, comparable scope and time, applicable exception information | Operators and analysts obtain matching, missing, excess or incomparable portions and qualified replacement findings. Reviewers can use these without an edit. | Keep. A finding can stand without a disposition. Generic set differences lack the required-policy reference. Observations do not establish authorization. [M .01, F-43, S2] |
| .02 Discrepancy Review — determine what warrants correction | Findings or evidence gaps, additional knowledge and accountable review input | Stewards, decision makers and operators receive rationale, an unresolved case or intent to correct knowledge, desired policy or realization. | Keep. The same finding can support different decisions as knowledge changes. Folding review into comparison would obscure accountability. Review grants neither access nor execution authority. [M .02, V, F-44] |
| .03 Network Policy Change Preparation — derive a targeted change | Justified intent, aggregate required coverage, effective permissions, current rules and order, applicability, restrictions and valid preservation constraints | Operators or external executors receive edits and readiness findings, including unresolved prerequisites. An unsafe proposal can stop here. | Keep. Export can represent a set without determining safe edits. Preparation must protect unaffected coverage and prevent fallback after withdrawal or expiry. [M .03, F-46, H2 A21, S2] |
| .04 Controlled Network Policy Changes — govern actual application | Prepared instructions, applicable execution authority, current prerequisites and direct or delegated outcomes | Operators, reviewers and auditors obtain an attributable result including partial or failed execution and the scope to reassess. | Keep. Readiness can change after preparation. Delegated control requires an accountable operation. A successful result cannot replace fresh evidence. [M .04, F-45/47, V] |
| .05 Transitional Policy Management — govern temporary preservation and exit | Interpreted reference coverage, scope, authority, justification, review or validity conditions, replacement and retirement evidence | Exception decision makers obtain lifecycle and exit status. Preparers receive preservation constraints or candidates for narrowing or retirement. | Keep conditionally. Approval can change permissible treatment while the discrepancy and required policy remain unchanged. Actual edits still use change controls. Hard transition need not use this lifecycle. [M .05, G12, S2] |

**Stress test [S2, M .01/.03/.05].** Suppose an earlier transitional permit shadows a later one. The later rule may have no hits. Comparison must retain the approved reference coverage and distinguish comparable authorized replacement from deliberate exclusion. Review can flag uncertainty. Only the responsible exception decision can change preservation status. Preparation must respect restrictions and other valid access. Neither zero hits nor a successful removal operation establishes safe exit. This example separates all five outcomes without requiring five consecutive steps.

## 7. Capability Boundary Analysis

**Interpretation.** Use the question answered by each neighbor to resolve apparent overlap. Names follow the baseline Map [M].

| Neighbor | What it owns | Where CAP-10 begins or ends |
|---|---|---|
| CAP-05 Desired Policy | Effective authorization, revision history and required policy generation | Review may suggest a correction. Only the applicable access and policy decisions change the reference. Withdrawal of one basis must preserve coverage still required by another. [M 05.01–03, S7] |
| CAP-06 Connectivity Information Management | Source evidence, normalization, interpretation, set operations and export | Effective coverage is an input. Conformity adds the required reference. Targeted edits add existing configuration constraints. Fresh acquisition remains reusable after external changes. [M 06.01–06, F-43/45/46, H2 A21] |
| CAP-08 Connectivity Analysis | Investigation, potential dependency impact and historical reconstruction | Analysts can use arbitrary set comparisons and consume discrepancies. Accountable correction intent belongs to .02. Assessing affected services does not establish readiness to execute. [M 08.01–03, G6, F-43–44] |
| CAP-09 Enforcement Knowledge and Applicability | Relevant devices, points, directions and unresolved applicability | .01 and .03 consume this context. .04 checks whether the specific operation can proceed now. Neither establishes a traffic path or reachability. [M 09.01–02, V, F-46–47] |
| CAP-11 Reporting and Accountability | Attributable history and combined reports | Review, exception and execution responsibilities originate the rationale and outcomes. Reporting cannot supply missing conformity evidence or decide an exception. [M 11.01–02, S2, S7] |

**Authority boundary [M, V, S2].** CAP-04.01–02 govern who may act. CAP-04.04 concerns ordinary access decisions. An exception decision concerns preservation of specified configured coverage, while execution authority concerns applying a particular change. Moving .05 into ordinary authorization would blur these distinctions. A changed, ambiguous or expired exception requires disposition even if no configuration edit has occurred.

## 8. Functional Model Alignment

**Verified allocation [F].** F-43–45 share parent F-11. F-46–47 share F-12. The last column below interprets that allocation against [M, V].

| Function | Documented contribution | Implication for the Map |
|---|---|---|
| F-43 Compare semantic coverage | Supports .01 and CAP-08.01, including arbitrary suitable sets | Shared comparison explains why only the required-policy use establishes conformity. |
| F-44 Review policy discrepancies | Contributes to .02 through rationale, intent or unresolved findings | Supports a distinct review outcome even when technical work stops. |
| F-45 Reassess policy realization | References .04 and OS-02/07, uses fresh evidence and comparison under F-11 | The .04 link explains the need after execution. Reading it as exclusive ownership would leave independent external application unexplained. |
| F-46 Prepare policy changes | Contributes to .03, producing instructions and prerequisite findings for F-47 or independent application | The alternative consumer supports separate assessment of preparation. |
| F-47 Execute controlled policy changes | Contributes to .04 with current checks and attributable outcomes | Its result provides context for F-45. It cannot determine conformity. |

**Interpretation [C, F, H2].** The two functional groups support a real distinction between assessment and intervention. They are evidence for the split hypothesis, but function parents organize work and the contract permits shared contributions. F-45 crosses the proposed boundary and reuses comparison. A future trace clarification could show .01's contribution alongside .04's use of the result. No additional verification node follows. These five rows alone cannot establish full functional coverage of .05. Its product basis comes from [S2, M], and broader functional allocation was outside scope.

## 9. Alternative Structures

All options retain the five outcomes, subject to acceptance of the transition proposal. These are analytical alternatives under [C], evaluated against [M, V, G6, G7, G12, S2, S7, F].

| Alternative | Semantic coherence and independent value | Coverage, boundaries and dependencies | Migration consequence |
|---|---|---|---|
| A. Preserve current wording and hierarchy | Fits the Vision's combined operator need. Each L2 remains selectable. The conjunction leaves the shared result implicit. | Covers the five outcomes. A reader relying on the parent row could stop at execution and miss independent reassessment. | None. Existing scope notes carry the explanation. |
| B. Two L1s — Policy Reconciliation (.01, .02) and Network Policy Change Management (.03, .04, .05) | Gives findings and controlled intervention separate assessment targets. Fits the two function groups and distinct execution authority. | All outcomes allocated. .05 fits preservation controls but can govern an unchanged configuration. Placing it instead under reconciliation would conflate determining excess with deciding what may remain. Both versions need explicit cross-parent reassessment and exception constraints. | Review the split identity, retire moved IDs, reconcile goals, scenarios and function references. |
| C. One outcome-led L1 with the same five children | Makes verified realization the shared purpose. Keeps decisions, preparation and execution separately assessable even when performed by different parties. | Handles no-change review, external application and preservation without forcing a sequence. Requires explicit distinctions between assessed coverage, disposition and operation status. | Clarify the parent description and relevant trace explanations after owner review. Preserve IDs if meaning and parentage remain stable. |
| D. Three L1s — the two in B plus Transitional Policy Management as a leaf | Gives the exception decision its own lifecycle and consumers. Avoids assigning it to either comparison or execution. | Retains all outcomes but introduces a third boundary for replacement, constraints and retirement evidence. OS-02 confines the demonstrated case to transition. Generic exception management is deferred. | Split and promotion require identity review and new references. Highest disruption for a conditional scope item. |

**Decision rationale.** B is the strongest challenger. It would be preferable if separate top-level assessment of conformity and intervention were necessary and child-level selection could not express that distinction. The scoped evidence establishes distinct outputs and different authority, but shows no such limitation on L2 selection [C, V, F]. D gives .05 visibility at the cost of promoting a conditional onboarding responsibility [G12, S2]. C improves on A by naming the result that must still be obtained after external execution [F-45, V]. Migration cost reinforces this choice but does not establish semantic coherence.

## 10. Recommended Structure

**Recommendation — option C.** Retain CAP-10 and its current name for continuity. Keep .01 and .02 as distinct assessment and review abilities, .03 and .04 as distinct preparation and application abilities, and .05 as the proposed exception lifecycle. These pairs are explanatory only. No intermediate nodes or extra levels are needed [C, M].

Suggested parent wording for owner consideration only [V, S2, S7, F-45]:

> Establish and independently verify how far configured network permissions realize required policy within a declared scope. Account for discrepancies, uncertainty and approved transitional exceptions. Support justified targeted correction through preparation and authorized execution, and reassess the result using fresh evidence regardless of who applied the change.

**How to assess it.** Ask separately what comparable coverage is missing or excessive, which departures have an accountable disposition, which edits are ready, what was actually applied, and what fresh evidence supports conformity or exception retirement. An approved exception leaves excess visible. A partly failed execution and an incomplete read-back are different findings [G7, S2, F-44–47]. These are assessment questions, without proposed thresholds or new requirements.

**Strongest objection.** A broad parent can conceal excellent analysis alongside weak control of actual changes. The independent consumer of prepared instructions and the F-11/F-12 division make that risk credible [V, F]. Retain C only while separate L2 assessment remains visible. Reconsider B if the owner needs independent L1 target decisions that this grouping obscures. If the proposed .05 extension is declined, the same parent argument survives through OS-07 and independent reassessment alone [S7, H2].

## 11. Migration Impact

**Current change.** This research is the only artifact. It changes no canonical definitions, acceptance state, plans or specifications.

**If C is selected [C, M, V].** Confirm that the proposed wording clarifies existing scope, especially independent reassessment. Retain all unchanged IDs and historical mappings. Check the Vision and Map together and clarify the F-45 relationship where needed. Keep the decision on the proposed transition scope explicit.

**If B or D is selected [C, M].** Review CAP-10's identity before assigning successors. One conservative migration would retire the combined parent and allocate new L1 IDs for both successors, plus a third for D. Reissue every reparented child under its destination prefix. In D, .05 becomes a new L1 identity. Record old-to-new mappings and retire replaced IDs in the Map. Allocate only after checking the highest previously allocated numbers. Preserve legacy C56/C30/C46/C31/C33 evidence in its original meaning.

Reconcile PG-06 and PG-07 contributions by outcome, PG-12's transition rationale, OS-02's explicit child references, OS-07's parent references and ranges, and F-43–47 including reassessment after external changes. Verify that every preservation decision still constrains preparation and that no transfer converts an exception into required policy [G6, G7, G12, S2, S7, F]. This is a scoped impact estimate. A migration would require a wider reference inventory before integration.

## 12. Open Questions

1. **Decision for the owner.** Which concrete target or assessment decision, if any, cannot be made separately for .01–.02 and .03–.04 today? A demonstrated limitation would strengthen B [C, G6, G7].
2. **Independence of preparation.** Can justified intent originate outside a discrepancy review in the intended operating model, and what evidence is then sufficient? The F-46 input list permits the interpretation. OS-07 does not establish a separate entry path [F-46, S7].
3. **Transition scope.** Is the proposed exception lifecycle accepted, and who can approve, renew or end it? How should changed coverage, bulk decisions and uncertain retirement evidence be treated? These affect .05's assessment and the strength of D [G12, S2, V].
4. **Verification.** What freshness, completeness and attribution are sufficient after independent external application or partial execution? Until settled, retain explicit uncertainty in any conformity conclusion [V, S7, F-45/47].

## 13. References

Evidence keys identify document sections or row IDs. Short child numbers refer to the current Map.

- **C** — [Product Capability Map contract v0.2](../../engineering/contracts/capability-map.md), Responsibility, Structure and identity, Quality and acceptance.
- **M** — [Product Capability Map](../capability-map.md), status, CAP-10 and its children, relevant neighboring rows, Scope and interpretation, Identity and historical references.
- **V** — [Product Vision](../vision.md), status, Target Users, Problem and Needs, Expected Value, Product Concept, principles, uncertainties and delivery planning.
- **G6, G7, G12** — [Product Goals](../goals.md), PG-06, PG-07 and PG-12 respectively.
- **S2, S7** — [Operational Scenarios](../operational-scenarios.md), OS-02 including strategy candidates, semantic replacement, completion and proposed .05 placement, and OS-07 respectively.
- **F and individual F numbers** — [Functional Model](../../system/functional-model.md), F-43 through F-47 and their input, output and contribution relationships.
- **H** — [PR #185](https://github.com/lehater/napms-2/pull/185), A21 and structural consolidation. Historical context only.
- **H2** — [Decision checkpoint 2](https://github.com/lehater/napms-2/pull/185#issuecomment-7324110504), A21, A24 and remaining parent review. Historical context only.
