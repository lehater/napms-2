# NAPMS-2 Engineering Profile v0.1

Status: PROPOSED — effective only after owner acceptance and integration.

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
| System Definition | Systems analysis | Selected capabilities, needs, relevant operational scenarios, constraints | System Context, Functional Model, Use Cases, System Requirements |
| System Definition | Domain modeling | Domain evidence, needs, behavior | Domain Model, Business Rules |
| System Definition | Architecture and design | Requirements, functions, domain model | Architecture, design, interface contracts |
| System Realization | Implementation and integration | Accepted obligations, design, prepared work | Working increment, code, configuration |
| System Realization | Verification and validation | Needs, requirements, relevant operational scenarios, behavior, increment | Tests and evidence of conformity and fitness |
| Deployment and Operations | Delivery, use, feedback | Verified increment, operating context | Deployment, operational evidence and feedback |

Stakeholder needs and goals inform one another; requirements can constrain and be refined by modeling. Functional, domain and scenario models evolve together. Product Scope defines product responsibility; System Context defines the system boundary and external environment. A separate document is warranted only where it serves a consumer.

[Operational Scenarios](../product/operational-scenarios.md) preserve operational problems, actors, context, intended use and outcomes at concept-definition level. They inform needs, goals, capabilities, selected-slice analysis and validation iteratively; a scenario may span multiple actors, external activities and many Use Cases. They are not system requirements or a new mandatory stage. Use the minimal scenario contract in the scenario document itself; deepen only where a consumer needs it.

Capability Map owns capabilities and sub-capabilities. Functional Model owns functions and subfunctions; functions may support multiple capabilities. Requirements are identifiable obligations, not synonyms for either. Record obligations in their canonical OpenSpec or other accepted artifact without duplication.

## Working method and next outcomes

1. Review and accept this profile and the two initial contracts.
2. Update Product Vision, including the scope and needs sufficient to form the map.
3. Update Capability Map and jointly review its alignment with Vision and Scope.
4. Elaborate the target product through relevant System Context, Functional Model, Domain Model, Use Cases and requirements. These artifacts evolve together; elaborate only to the depth needed by their consumers.
5. Select useful delivery outcomes using goals, target abilities and relevant evidence; update the Product Roadmap when appropriate. Inventory existing implementation or NAPMS-1 knowledge separately only when it informs a concrete decision. Distinguish missing evidence from demonstrated absence; a full AS-IS inventory is not a prerequisite for target definition or system analysis.
6. Through the existing GitHub/OpenSpec workflow, elaborate and deliver one bounded functional slice; verify a reproducible end-to-end result.
7. Refine the profile only in response to demonstrated gaps.

Describe the target product at shallow depth first; deepen only where the selected analysis or delivery outcome needs it. An artifact is sufficiently elaborated when its consumer can perform and verify the next bounded activity with material uncertainties visible. The immediate handoff is step 2 after acceptance of this baseline.

## Initial contracts

- [Product Vision](contracts/product-vision.md)
- [Product Capability Map](contracts/capability-map.md)

The remaining artifact types are identified, not fully specified. Use existing project artifacts in their natural locations. Keep actual state separate from normative target intent. Existing root AGENTS.md, GitHub workflow and OpenSpec remain authoritative; no new gates, skills, hooks, status machine, or Harness dependency are introduced. A new task needs only the applicable contract, inputs and bounded outcome.

## Research basis

- [Engineering Activity Model](research/engineering-activity-model.md), PR #182.
- [Product Vision research](research/product-vision.md), PR #181.
- [Capability Map research](research/capability-map.md), PR #180.

The reports preserve original independent proposals and open questions; this profile and its contracts resolve the current overlap. Source coverage is limited as disclosed in the reports; no ISO conformity claim is made. Remaining questions are addressed on practical demand.
