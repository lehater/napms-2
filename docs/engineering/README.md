# NAPMS-2 Engineering Profile v0.2

Status: ACCEPTED — owner-confirmed on 2026-12-16 for the next-slice method trial; effective upon integration of [PR #212](https://github.com/lehater/napms-2/pull/212). v0.1 was integrated in [PR #183](https://github.com/lehater/napms-2/pull/183) and used as the accepted baseline in [PR #184](https://github.com/lehater/napms-2/pull/184).

## Purpose

Deliver a useful working NAPMS-2 increment, initially through backend and HTTP API where sufficient. The engineering profile serves this outcome, not the creation of a universal methodology.

## Activity and artifact map

This is a tailored project view informed by SEBoK and software engineering practice, not a normative process mapping or a sequential workflow. Rows group responsibilities; artifacts are logical information items and may share documents.

| Area | Activity | Main inputs | Results |
|---|---|---|---|
| System Concept Definition | Product definition | Owner intent, stakeholder needs, evidence, operational scenarios | Product Vision, Product Scope, Product Goals |
| System Concept Definition | Business analysis | Owner and stakeholder operational knowledge, Vision, scope, needs, evidence | Operational Scenarios, Capability Map |
| Product Planning (optional, for existing systems) | Coverage assessment when useful | Capability Map, implementation evidence | Evidence-qualified AS-IS inventory and uncertainties |
| Product Planning | Select and prioritize outcome | Goals, map, relevant evidence | Target State, Gap Analysis where useful, Product Roadmap |
| System Definition | Systems analysis | Selected capabilities, needs, relevant operational scenarios, actor goals, constraints | System Context, Use Cases, Functional Model, System Requirements |
| System Definition | Domain modeling | Domain evidence, needs, behavior | Domain Model, Business Rules |
| System Definition | Architecture and design | Requirements, functions, domain model | Architecture, design, interface contracts |
| System Realization | Implementation and integration | Accepted obligations, design, prepared work | Working increment, code, configuration |
| System Realization | Verification and validation | Needs, requirements, relevant operational scenarios, behavior, increment | Tests and evidence of conformity and fitness |
| Deployment and Operations | Delivery, use, feedback | Verified increment, operating context | Deployment, operational evidence and feedback |

Stakeholder needs and goals inform one another; requirements can constrain and be refined by modeling. Functional, domain and scenario models evolve together. Product Scope defines product responsibility; System Context defines the system boundary and external environment. A separate document is warranted only where it serves a consumer.

[Operational Scenarios](../product/operational-scenarios.md) preserve operational problems, actors, context, intended use and outcomes at concept-definition level. They inform needs, goals, capabilities, selected-slice analysis and validation iteratively; a scenario may span multiple actors, external activities and many Use Cases. They are not system requirements or a new mandatory stage. Use the minimal scenario contract in the scenario document itself; deepen only where a consumer needs it.

For a bounded modeling outcome, identify candidate system-level Use Cases early at actor-goal depth: the actor or beneficiary, relevant trigger where material, desired observable outcome, basis and material open questions. Use the existing Use Case Model; these are the first level of detail of the same artifact, not a separate deliverable. Mark new or substantively changed candidate goals explicitly as proposed within the selected scope, keeping accepted cases distinct; preserve UC identity where meaning remains unchanged. Functional allocation may be unresolved at actor-goal depth and is refined with the functional analysis; identify and disposition material gaps at the appropriate adequacy check. No separate catalog, new status machine or mandatory allocation matrix is required. Explore this view before substantial new functional or domain elaboration when feasible. Existing domain knowledge and a sufficient system boundary inform the goals; earlier focused semantic analysis is appropriate where needed to understand them. Elaborate selected Use Cases into black-box success, alternative and failure outcomes together with functional, domain and requirements analysis. Do not require a complete product-wide catalog or a fully specified domain or functional model as a prerequisite for identifying goals.

Capability Map owns capabilities and sub-capabilities. Functional Model owns functions and subfunctions; functions may support multiple capabilities. Requirements are identifiable obligations, not synonyms for either. Record obligations in their canonical OpenSpec or other accepted artifact without duplication.

## Working method and bounded outcomes

The activities below describe the usual changes of focus, not mandatory stages, separate PRs or additional approval gates. Reuse the accepted baseline and existing artifact identities. For each new modeled slice, identify the intended outcome, scope, relevant accepted decisions and affected artifacts; elaborate or revise only what the outcome needs.

- **Product alignment:** clarify needed outcomes, stakeholder needs and relevant operational scenarios. Review Vision, Scope, Goals and Capability Map as needed; use actor goals and scenarios to discover and cross-check abilities, including shared/enabling responsibilities. Propose changes to established product intent only when justified by new evidence or owner direction; obtain owner acceptance for consequential changes.
- **System analysis:** establish sufficient relevant System Context and identify the selected actor goals/candidate Use Cases early. Use them to guide and cross-check the required functions, domain concepts and business rules. Refine detailed Use Cases, Functional Model, Domain Model and System Requirements together in coherent blocks. Apply representative success, alternative and failure/partial-result cases and semantic counterexamples where material. Preserve accepted obligations and review meaningful changes to prior models against actual gaps or contradictions.
- **Adequacy and handoff:** check the affected models for goal coverage, responsibilities, dependencies, domain invariants, applicable obligations, traceability and sufficiency for their next consumer. Perform a coordinator self-check before independent review. Use the existing PR checkpoints and review process. After a substantive correction, reassess affected scope; repeat independent review when the change materially affects obligations, responsibilities, invariants or cross-model adequacy. Record exact reviewed and final HEADs and which checks apply to each.
- **Delivery planning and realization:** select useful delivery outcomes using goals, target abilities and relevant evidence; update the Product Roadmap when appropriate. Inventory implementation or NAPMS-1 knowledge only when it informs a concrete decision. Distinguish missing evidence from demonstrated absence; a full AS-IS inventory is not a prerequisite for target definition or system analysis. Through the existing GitHub/OpenSpec workflow, elaborate and deliver a bounded functional increment and verify a reproducible end-to-end result.

Describe the target product at shallow depth first; deepen only where the selected analysis or delivery outcome needs it. Investigate uncertainties only to the depth needed for the nearest consequential decision; preserve evidence and defer unrelated technical hypotheses. An artifact is sufficiently elaborated when its consumer can perform and verify the next bounded activity with material uncertainties visible. Conceptual adequacy is not implementation or delivery acceptance. Refine the profile only in response to demonstrated gaps.

## Artifact contracts

- [Product Vision](contracts/product-vision.md)
- [Product Capability Map](contracts/capability-map.md)
- [System Context](contracts/system-context.md)
- [Functional Model](contracts/functional-model.md)
- [Domain Model](contracts/domain-model.md)

Other artifact types are identified, not fully specified by separate engineering contracts. Use existing project artifacts in their natural locations. Keep actual state separate from normative target intent. Existing root AGENTS.md, GitHub workflow and OpenSpec remain authoritative; no new gates, skills, hooks, status machine, or Harness dependency are introduced. A new task needs only the applicable contract, inputs and bounded outcome.

## Research basis

- [Engineering Activity Model](research/engineering-activity-model.md), PR #182.
- [Product Vision research](research/product-vision.md), PR #181.
- [Capability Map research](research/capability-map.md), PR #180.
- [Communication Set Workbench retrospective](research/communication-set-workbench-retrospective.md) and [actor-goal-driven modeling research](research/actor-goal-driven-modeling.md), PR #212.

The reports preserve original independent proposals and open questions; this profile and its contracts resolve the current overlap. Source coverage is limited as disclosed in the reports; no ISO conformity claim is made. Remaining questions are addressed on practical demand.
