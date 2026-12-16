# Functional Model — contract v0.2

Status: ACCEPTED — owner-confirmed on 2026-12-16 for the next-slice method trial; effective upon integration of [PR #212](https://github.com/lehater/napms-2/pull/212). v0.1 was integrated in [PR #193](https://github.com/lehater/napms-2/pull/193) and used as the accepted contract in [PR #194](https://github.com/lehater/napms-2/pull/194).

## Responsibility

Describe the work performed by the target system within its boundary, the results of that work, its functional decomposition and meaningful information dependencies. Functions collectively enable product capabilities and support operational scenarios. The model describes target functional responsibility independently of implementation, architecture or release selection.

Inputs: Product Vision (including needs and scope), Capability Map, System Context, relevant Operational Scenarios, product goals, actor goals and candidate or detailed Use Cases at the available depth, and accepted OpenSpec and domain obligations. Consumers: functional and domain analysis, Use Cases, system requirements, architecture and design, verification and validation. These artifacts evolve together.

## Required content

Identify the system of interest, modeled scope and source baseline, including material distinctions between accepted and proposed intent. Use a canonical function catalog:

| ID | Parent | Name | Responsibility | Inputs | Outputs | Basis |
|---|---|---|---|---|---|---|
| Stable identifier | Primary parent ID or — | Verb and object | Distinct work and purpose | Meaningful information, state or conditions used | Meaningful result, information or state effect | Relevant upstream references or rationale |

Specify significant functional dependencies and constraints by reference or concise notes where needed. Record material uncertainties and coverage gaps. Inputs and outputs describe semantics, including material uncertainty or alternative outcomes, not schemas, protocols or implementation signatures. A function need not be independently invoked or produce a persistent artifact.

## Structure and identity

- A capability is an ability to enable a meaningful outcome; a function is work performed by the system to contribute to such an outcome. An operation is a more concrete action in a given context, not a mandatory additional modeling level. A requirement is an identifiable obligation; its canonical normative source remains OpenSpec or another accepted artifact.
- Identify a function when its work and result are meaningfully distinguishable and justified by the system's responsibility. Separate functions when different results, responsibilities, dependencies or consumer needs warrant it. Do not equate functions with domain entities, actor roles, application services, endpoints or code.
- The system of interest is the implicit root. Each function has one canonical definition and normally one primary parent; Parent is — for top-level functions. The primary hierarchy is a tree. Decomposition expresses constituent responsibility, not invocation or execution order. Coverage of a parent may include its children and explicitly identified shared constituent contributions. Additional decomposition references to existing function IDs are permitted when needed to preserve meaning; all decomposition relationships must remain acyclic. Identify gaps at the chosen depth. No duplicate IDs.
- Use flat stable identifiers (F-01, F-02, ...; extend digit count as necessary). Preserve identity when meaning is unchanged, including reparenting; do not reuse retired IDs or renumber on display-order changes. Reconcile affected references on splits, merges or retirement.
- Start at the top level and deepen selectively when it improves responsibility separation, meaningful reuse, information-flow clarity or requirements analysis. Uneven depth is acceptable. Do not mechanically mirror the Capability Map or decompose to elementary operations without a consumer need.

## Relationships and traceability

Distinguish three relationships: decomposition (Parent and additional decomposition references where needed), functional dependency (uses), and capability support (supports). A function has one canonical definition and may be used by multiple functions regardless of its position in the decomposition. A uses reference points from the consuming function to the function whose work or result it needs. A uses reference alone does not establish a constituent contribution or decomposition, and does not imply a software call or mandatory execution order. Capability support is many-to-many and does not determine the functional hierarchy.

Describe material information flows by producer, consumer and meaning of the exchanged information, including external participants at the system boundary where relevant. A flow points from producer to consumer; distinguish it from the direction of a uses reference. Represent flows and dependencies through named inputs/outputs, references and concise diagrams or notes where useful. Do not assume a single mandatory pipeline or create a separate flow catalog without a demonstrated consumer.

Every function needs an explainable basis, directly or through parent or dependent functions. Reference relevant Capability Map IDs, System Context roles/exchanges, Operational Scenario IDs and actor goals/Use Cases as applicable; relate existing obligations where material without duplicating them. Indirect traceability is sufficient where clear. Review coverage in both directions for the modeled scope: capabilities, relevant external exchanges, scenarios and material actor goals/use-case outcomes must be supported or gaps explicitly identified at the available modeling depth. Functions may be shared or justified by internal system work or obligations without a separate user-goal Use Case; do not mechanically derive one function per Use Case. Material accepted OpenSpec and domain obligations applicable to the modeled scope must be supported by functions or constraints, or explicitly recorded as gaps, conflicts or deferrals with rationale. Proposed target changes do not replace accepted obligations. No exhaustive cross-product traceability matrix is required.

## Quality and acceptance

| Severity | Check |
|---|---|
| P0 | Functions are within the system boundary; accepted and proposed intent are distinguished and existing obligations are preserved. Material semantic and authority distinctions remain intact. |
| P0 | Function identities are unique, references resolve and decomposition is acyclic. |
| P1 | Each function has distinguishable work, meaningful inputs and outputs, and an explainable basis. Decomposition is coherent, including explicit shared constituent contributions where needed for coverage; shared functions are not duplicated. |
| P1 | Material information dependencies and external exchanges are understandable; applicable capabilities, operational scenarios, material actor goals/use-case outcomes and accepted obligations are supported at the modeled depth or gaps, conflicts or justified deferrals are explicit. |
| P1 | The next bounded analysis or design activity can use the model; material unknowns and conflicting obligations are visible. An unresolved material conflict prevents acceptance for a consumer that depends on its resolution. |
| P2 | Concise, consistent terminology and readable representation; no unnecessary detail or duplicated catalogs. |

Use the existing owner review process. Resolve material P0/P1 findings within the modeled scope before accepting it for its intended consumer; record remaining uncertainties and deferred P2 notes. Sufficiency is relative to that scope and depth, not proof of exhaustive product coverage or implementation.

## Representation and sources

Use one canonical Markdown artifact under [docs/system](../../structure.md). Include diagrams when they improve understanding; keep them consistent with the function catalog. Contract version is independent of artifact revision (Git). Follow the [Engineering Profile](../README.md), [Capability Map contract](capability-map.md) and [System Context contract](system-context.md). No new workflow, gate, generator or machine-readable schema is required.

Basis: [SEBoK — Functional Architecture](https://sebokwiki.org/wiki/Functional_Architecture) for input/output transformations; [SEBoK — Logical Architecture](https://sebokwiki.org/wiki/Logical_Architecture) for functional relationships and depth; [NASA Systems Engineering Handbook, §4.3 Logical Decomposition](https://www.nasa.gov/reference/4-0-system-design-processes/) for iterative functional analysis and decomposition; [SEBoK — System Requirements Definition](https://sebokwiki.org/wiki/System_Requirements_Definition) for the relationship between modeling and requirements. The catalog, primary hierarchy with optional additional decomposition references, identifiers, relationship vocabulary and review criteria are project tailoring, not a claim of standards conformity.
