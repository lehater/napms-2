# NAPMS-2 — System Requirements: Communication Set Workbench

**Status:** DRAFT — target system requirements analysis; scope and working approach agreed with the owner. Not a delivery commitment, implementation inventory, architecture or amendment of accepted OpenSpec obligations.

**Source baseline:** [9d2fed64](https://github.com/lehater/napms-2/commit/9d2fed641a1e3620a0cd3a53aea266dfeb6c63a4). Functional, domain and use case foundations are integrated through [PR #207](https://github.com/lehater/napms-2/pull/207), [PR #208](https://github.com/lehater/napms-2/pull/208) and [PR #210](https://github.com/lehater/napms-2/pull/210); [PR #209](https://github.com/lehater/napms-2/pull/209) is research evidence. The [PR #210 independent ACCEPT](https://github.com/lehater/napms-2/pull/210#issuecomment-7739995371) and [targeted correction verification](https://github.com/lehater/napms-2/pull/210#issuecomment-7740685659) establish conceptual sufficiency for this bounded analysis.

## Purpose and scope

Define identifiable, necessary, verifiable target system obligations and verification criteria from the agreed product, functional, domain and behavioral models. Cover independent Communication Set Workbench responsibilities CAP-06.07–06.10, CAP-12.01–12.02, shared F-52–54, applicable F-25 and F-15, and UC-01–15. This is target system design, not an AS-IS assessment, gap analysis, comparison against completed work items, release or implementation planning. No technology, component, interface, data schema or algorithm is selected here.

Preserve mathematical semantics and material contextual distinctions; do not make recognition or authorization of represented traffic a prerequisite for technical processing. The integrated domain-assisted Workbench remains the owner-confirmed central product direction. W10 and R24–R26 require subsequent cross-capability modeling, including applicable CAP-07 and CAP-01/02 knowledge; do not merge capability responsibilities or require complete catalogues. Product Roadmap and Goals alignment belongs to separate product work before delivery selection.

## Basis and authority

- [Vision](../product/vision.md), [Capability Map](../product/capability-map.md), [Goals](../product/goals.md), [Operational Scenarios](../product/operational-scenarios.md) (especially OS-05, PG-04/10).
- [System Context](system-context.md), [Functional Model](functional-model.md), [Domain Model](../domain.md), [Use Cases](use-cases.md). The current accepted target scope prevails over superseded general target proposals.
- [Interactive Data Workbench Research](research/interactive-data-workbench.md), [Communication Set Algebra research at bca80a58](https://github.com/lehater/napms-2/blob/bca80a589712498869b12af439964e818ed8ef83/docs/system/research/communication-set-algebra.md) (open Draft PR #205; non-normative).
- [Accepted OpenSpec specifications](../../openspec/specs/) remain authoritative for their existing obligations. Identify conflicts with target intent explicitly; do not infer target constraints from experimental implementation, or silently amend existing obligations. No prototype backward compatibility or migration requirement.

## Representation and verification

Follow the [Engineering Profile](../engineering/README.md), applicable contracts and [Documentation Structure](../structure.md). Use lightweight requirements-engineering practice: an obligation expresses what the system must achieve, not how. Each requirement has a stable SR-CW-NNN identifier, a statement (SHALL or SHALL NOT for the proposed target obligation), basis references and verification criteria; add notes only for material constraints or unresolved parameters. Keep identity stable when meaning is unchanged; do not encode capability, release, priority or ordering in the identifier. Reuse shared guarantees and refer to domain invariants without replicating their definitions. Distinguish invalidity, evaluation limitations and operational failure; avoid arbitrary quantitative targets.

A block is DRAFT while being developed, PROPOSED for owner review, and ACCEPTED TARGET after explicit owner acceptance of its content. Document-wide status remains DRAFT until integrated sufficiency and acceptance. Accepted target requirements are design intent, not accepted OpenSpec obligations or commitments to deliver an increment. Subsequent OpenSpec changes, when authorized, may refine and operationalize selected target obligations. Avoid competing canonical statements: link to the applicable normative obligation once established. No OpenSpec change is introduced by this analysis.

Record immediate basis references to applicable F, UC, and named domain invariants or sections; use their existing upstream traceability where unambiguous. Check reverse coverage against CAP, PG, OS, F, UC, domain invariants, S1–S6, W1–W9 and applicable R01–R28 at integrated review. Justify gaps and deferrals, including W10. Verification criteria identify conditions and observable outcomes, not a mandatory test implementation.

## Modeling plan and checkpoint

| Block | Scope | State |
|---|---|---|
| SR-00 | Scope, artifact location, method and baseline | Accepted approach |
| SR-01 | Semantic correctness and data admission | Next |
| SR-02 | Sources, acquisition, retention and normalization | Planned |
| SR-03 | Set creation, transformations, relations and batch operations | Planned |
| SR-04 | Working values and saved-set lifecycle | Planned |
| SR-05 | Discovery, profiling, descriptions and Collection | Planned |
| SR-06 | External representation | Planned |
| SR-07 | Scoped authority and accountability | Planned; constraints apply throughout |
| SR-08 | Quality and operating conditions | Planned |
| SR-09 | Integrated adequacy and traceability review | Planned |
| SR-10 | Independent review, owner acceptance and integration | Planned |

Resolve open decisions at the dependent block: supported semantic and format/type combinations; acquisition initiation; mass-operation guarantees and bounds; naming, availability, retention and deletion; search and profiling scope; representation support; action authority and material audit events; realistic measurement conditions and quality targets. Do not select release support or quantitative thresholds by default. W9 requires later empirical validation.

For each bounded block, analyze sources, propose obligations and verification criteria, resolve material questions with the owner, record accepted content on the working branch and verify the change. Update upstream models only on demonstrated need. Do not map requirements to implementation tasks or assess completed work.

Completion requires sufficient coverage within the declared scope, unambiguous and verifiable obligations, resolved material contradictions, reverse traceability and visible remaining parameters/deferrals, preservation of accepted obligations, independent ACCEPT, owner acceptance and successful applicable checks before squash merge. No claim of implementation verification or empirical performance follows.
