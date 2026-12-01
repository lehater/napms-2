# Engineering Activity Model v0.1

**Status: RESEARCH / PROPOSED**

This document records the current working hypothesis for organizing NAPMS-2 engineering activity. It is not an accepted project policy, a normative mapping of standards, or a product specification. Its adequacy must be assessed through practical application and iterative refinement.

## 1. Context and intended outcome

NAPMS-2 develops a previously implemented product, NAPMS-1, which already provides some of the necessary functionality. The immediate problem is premature elaboration of implementation details, particularly frontend design, before the target functional scope and priorities are sufficiently understood.

The intended outcome is a product that works end to end, initially at least through its backend and API. To achieve it:

- Establish the intended product state and goals.
- Identify necessary capabilities and functions.
- Inventory the existing implementation of NAPMS-1 and NAPMS-2 using evidence.
- Identify functional gaps and prioritize them.
- Deliver and verify a minimal useful functional slice before broadening it.

NAPMS-1 is a knowledge source; reuse of its code, history or Harness is outside this proposal and remains subject to AGENTS.md.

## 2. Methodological foundations

The following sources provide the reference material. The right-hand column records the proposed project use, not a normative allocation of processes or artifacts.

| Source | Published subject / scope | Proposed use in NAPMS-2 |
| --- | --- | --- |
| SEBoK: [System Concept Definition](https://sebokwiki.org/wiki/System_Concept_Definition), [System Definition](https://sebokwiki.org/wiki/System_Definition_%28glossary%29), [table of contents](https://sebokwiki.org/wiki/SEBoK_Table_of_Contents) | Concept definition addresses the problem and stakeholder needs; system definition covers requirements, architecture and analysis. | Primary organizing structure for the current model. |
| [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html) | Software life cycle processes; the standard does not prescribe a particular development methodology or life cycle model. | Reference for checking completeness of software life cycle activities. |
| [ISO/IEC/IEEE 15288:2023](https://www.iso.org/standard/81702.html) | System life cycle processes. | Complementary systems engineering process reference. |
| [IIBA BABOK Guide](https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/) | Business analysis body of knowledge. | Stakeholder needs, scope and analysis techniques. |
| [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) | Requirements engineering. | Requirements development, quality and traceability. |
| [Eric Evans, DDD Reference](https://www.domainlanguage.com/ddd/reference/) | Domain-driven design definitions and patterns. | Domain modeling and its relationship to software implementation. |
| [IEEE Computer Society SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | Software engineering body of knowledge. | Detailed software engineering practices. |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Architecture description. | Architecture description and its adequacy for relevant concerns. |
| [ISO/IEC/IEEE 15289:2019](https://www.iso.org/standard/74909.html) | Life cycle information items (documentation). | Reference for deciding useful information content rather than multiplying documents. |
| [SFIA framework](https://sfia-online.org/en/the-sfia-framework) | Professional skills and levels of responsibility. | Competencies and role profiles where needed. |

The distinction between the two SEBoK knowledge areas is the starting point. ISO 12207 is a completeness reference, not a superior or subordinate classification of SEBoK. Other sources refine particular aspects of engineering activity. The grouping below is a project adaptation.

Evidence boundary: publicly available source descriptions and SEBoK pages support the high-level characterization above. Detailed clause-by-clause comparison, verification against full normative ISO texts and a formal conformity assessment are outside this research slice. The editions listed identify the references used; they do not imply certification or adoption of every requirement.

## 3. Proposed activity structure

| SEBoK organizing area (adapted) | Activity grouping | Proposed artifacts / content |
| --- | --- | --- |
| System Concept Definition | Product Management | Product Vision; Product Goals |
| System Concept Definition | Business Analysis | Stakeholder Needs & Requirements; Solution Scope; Capability Map |
| System Definition | Systems Analysis | System Context & Scope; Functional Model; Domain Model; Use Cases & Scenarios; System Requirements |
| System Definition | Software Architecture & Design | Architecture; Detailed Design |

The roles are responsibility groupings, not mandatory staffing assignments. Activities overlap and models evolve in parallel. The logical dependencies guide elaboration from general to specific; they do not prescribe a waterfall life cycle.

This is a product-definition-focused view, not an exhaustive life cycle process catalog. Implementation, integration, verification, validation, operation and other life cycle concerns remain necessary as applicable; their detailed organization is outside this proposal.

## 4. Artifact responsibilities and provisional dependencies

The table describes working responsibilities, inputs, outputs and immediate consumers. It does not mandate a separate file for each information item.

| Artifact | Main question / responsibility | Typical inputs | Result and consumer |
| --- | --- | --- | --- |
| Product Vision | Why does the product exist? | Product context, stakeholder problems | Intended purpose and direction; Product Goals and scope |
| Product Goals | What outcomes should be achieved? | Vision, needs | Desired outcomes; scope and prioritization |
| Stakeholder Needs & Requirements | What problems, needs and stakeholder expectations must be addressed? | Stakeholder information, operational context | Needs and stakeholder-level expectations; scope, capabilities and system requirements |
| Solution Scope | Which needs and opportunities does the proposed solution cover? | Vision, goals, needs | Intended coverage and exclusions; capability selection and system context |
| Capability Map | What must the product be able to do? | Goals, needs, solution scope | Target abilities and provisional functional breakdown; functional elaboration and inventory |
| System Context & Scope | What is the system boundary and external environment? | Solution scope, stakeholder and operational context | System-of-interest boundary and external parties/systems; models and requirements |
| Functional Model | What behavior enables the capabilities? | Capabilities, context, scenarios | Functions, behavior and relationships; specifications and verification |
| Domain Model | Which domain concepts, relationships and rules govern the product? | Domain knowledge, needs, functions and scenarios | Shared domain understanding, states and invariants; requirements and design |
| Use Cases & Scenarios | How do stakeholders achieve goals through the system? | Needs, functions, domain model and context | Interaction and behavioral examples; model and requirement refinement |
| System Requirements | What obligations, qualities and constraints must the system satisfy? | Needs, models, scenarios, risks, operating conditions, external constraints | Verifiable system obligations; architecture, implementation and verification |
| Architecture & Detailed Design | How is the system realized technically? | System obligations, functional and domain models, constraints | Technical realization decisions; implementation and verification |

### Logical dependency view

```mermaid
flowchart TD
    V[Product Vision] --> G[Product Goals]
    G --> N[Stakeholder Needs and Requirements]
    N --> S[Solution Scope]
    N --> C[Capability Map]
    S --> C
    S --> X[System Context and Scope]
    C --> F[Functional Model]
    X --> F
    X --> D[Domain Model]
    F --- D
    F --- U[Use Cases and Scenarios]
    D --- U
    N --> R[System Requirements]
    F --> R
    D --> R
    U --> R
    R --> A[Architecture and Detailed Design]
    A --> I[Implementation and Verification]
```

Arrows show selected information dependencies, not exhaustive precedence constraints. Stakeholder insights, evidence from implementation and verification, and evolving models may revise earlier artifacts. The division between Solution Scope and System Context & Scope remains provisional.

## 5. Functional modeling principles

- The Capability Map may contain a functional breakdown expressed as Capability → Function → Subfunction. The exact boundary of the map and Functional Model is unresolved; avoid maintaining duplicate definitions.
- Functions may have stable identifiers and be reused across capabilities and scenarios. Cross-links turn a simple hierarchical view into a graph. This does not imply a graph database or a new artifact management mechanism.
- The Functional Model expresses expected product behavior independently of implementation choices.
- Elaborate priority functions first. A functional specification may contain purpose, inputs and outputs, expected behavior, rules, exceptional situations and acceptance criteria.
- Verify implementation against observable behavior and appropriate evidence rather than treating a named capability or a code module as proof of completion.

## 6. Domain modeling principles

Functional and domain models are complementary views developed iteratively in parallel. The former describes actions and behavior; the latter describes domain concepts, relationships, states, rules and invariants.

DDD connects domain understanding to software implementation. System Context describes the system's external environment and boundaries; Bounded Context describes the boundary within which a particular domain model and language apply. These are distinct concepts, even where boundaries happen to align.

The placement of strategic and tactical DDD activities and the exact relationships between conceptual domain models and implementation models require further investigation.

## 7. Requirements engineering principles

System requirements are discovered and refined during modeling and analysis. Their sources include stakeholder needs, functional and domain models, scenarios, operating conditions, risks and external constraints.

Functional requirements may be recorded directly in functional specifications when their obligations and verification criteria remain clear and traceable. Separate copies of the same requirement are unnecessary. This does not remove the need to identify cross-cutting qualities, constraints, or other obligations that do not belong to one function.

The proposed content placement is a project hypothesis, not a claim that the referenced standards prescribe this document structure.

## 8. Organizing engineering work and sufficiency

- Work iteratively from general understanding to detail, developing related models in parallel.
- Elaborate only the functional branches needed for the prioritized outcome.
- Use evidence from behavior, code and tests to establish actual implementation coverage.
- Start with a minimal working end-to-end slice, initially backend/API where sufficient to validate the product behavior.
- Reuse existing artifacts and repositories of information. Create additional artifacts only when an identifiable consumer needs their information.

For each activity or artifact, establish its purpose, input, result, consumer and sufficiency criterion. An artifact is sufficiently elaborated for the current iteration when its consumer has enough information to make the next decision or perform and verify the next bounded activity. Material uncertainty affecting that activity must be visible.

Keep target intent distinct from observed implementation coverage. A gap requires comparison of intended behavior against actual evidence; missing or inconclusive evidence is not proof of implementation or non-implementation.

The existing GitHub workflow and OpenSpec practice remain authoritative for task preparation, specification changes, execution and acceptance. This research document introduces no additional workflow, status, service or automation.

## 9. Open research and cross-contract questions

The identifiers below are local references within this proposal, not new GitHub tasks or globally assigned artifact identifiers.

| ID | Question requiring investigation or agreement |
| --- | --- |
| EM-01 | Precise SEBoK knowledge-area boundaries and their correspondence to ISO 12207 processes. |
| EM-02 | Minimal useful set of NAPMS-2 engineering artifacts, including when information can share an artifact. |
| EM-03 | Artifact contracts: purpose, content, inputs, outputs, relationships and sufficiency criteria. |
| EM-04 | Whether Solution Scope and System Context & Scope warrant distinct artifacts, and where each boundary is defined. |
| EM-05 | Definitions and distinctions between capability, function, feature and functional requirement. |
| EM-06 | Functional decomposition and composition; ownership of definitions and relationships across Capability Map and Functional Model. |
| EM-07 | Relationships between functional specifications, domain models, scenarios and system requirements, avoiding duplication. |
| EM-08 | Appropriate placement of strategic and tactical DDD. |
| EM-09 | Representation and evidence criteria for target and actual functional coverage. |
| EM-10 | Prioritization of gaps and derivation of the Product Backlog under the existing GitHub workflow. |
| EM-11 | Minimal repository storage, identifiers and traceability for engineering information. |

Resolve questions on practical demand. In particular, EM-03, EM-04, EM-05, EM-06 and EM-09 must be considered when reconciling the two current artifact proposals; their exact resolution is not established by this document.

## 10. Next practical cycle

Related independent research proposals:

- [Capability Map contract v0.1 — PR #180](https://github.com/lehater/napms-2/pull/180), proposed document `engineering/research/capability-map.md`.
- [Product Vision contract v0.1 — PR #181](https://github.com/lehater/napms-2/pull/181), proposed document `engineering/research/product-vision.md`.

These links identify the parallel proposals; this document does not accept or supersede them.

1. Jointly review the three research proposals and reconcile the necessary minimal artifact contracts.
2. Update the product vision and target capability map through separately authorized product/specification changes.
3. Inventory the actual capabilities and functions of NAPMS-1 and NAPMS-2 with evidence.
4. Compare target and actual coverage; identify gaps and uncertainties.
5. Prioritize a useful functional slice and prepare the necessary work through the existing GitHub workflow.
6. Elaborate the required behavior, domain concepts, obligations and design, then implement and verify an end-to-end result.
7. Revise this working model only where practical use demonstrates a need.

This proposal should be judged by its ability to support these decisions and delivery outcomes, not by the number or completeness of documents produced.
