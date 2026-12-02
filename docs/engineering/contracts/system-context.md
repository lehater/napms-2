# System Context — contract v0.1

Status: PROPOSED — effective after owner acceptance and integration.

## Responsibility

Describe the target software system as a whole in its operating environment: identify the system of interest (SoI), allocate responsibility across its boundary, identify direct external participants and describe the meaningful information exchanged. Product Scope owns conceptual product responsibility; System Context makes its external relationships explicit. Internal functions, domain structure, normative requirements and architecture belong to their respective artifacts.

Inputs: Product Vision (including needs and scope), relevant Operational Scenarios and Capability Map, goals and material operating constraints where useful. Consumers: functional and domain analysis, Use Cases, system requirements, architecture and validation. These models evolve iteratively.

## Required content

| Section | Required information |
|---|---|
| System of Interest and Boundary | System identity, purpose, responsibilities on either side of the boundary, and material exclusions |
| External Participants and Interactions | Logical human and external system roles, responsibility, meaningful inbound and outbound information and traceability where not evident |
| Context Diagram | Readable overview of the SoI and direct external relationships, consistent with the participant catalog |
| Constraints and Open Questions | Material environmental assumptions, unresolved boundary or interaction decisions and their implications |
| Basis | Links to canonical upstream artifacts, with status distinctions where material |

Use a single participant and interaction catalog; a separate flow catalog is warranted only when it has a distinct consumer. Identify roles consistently; short local identifiers are sufficient when references need them. Distinguish direct participants from managed objects and original sources from intermediaries. Multiple roles may be played by the same person or system. Specify direction and purpose of information exchange; add initiation and constraints where they materially affect interpretation. Do not prescribe protocols, endpoints, formats, component structure or a release scope. A diagram is an overview, not an independent specification.

## Quality and acceptance

| Severity | Check |
|---|---|
| P0 | SoI and boundary are unambiguous and consistent with product scope; external responsibilities are not attributed to the system. |
| P0 | Material external exchanges and distinct information meanings are preserved; unknowns and proposed product scope are not represented as accepted obligations. |
| P1 | Relevant operational scenarios are supported by the identified participants and exchanges, or gaps are explicit; direct and indirect interactions are distinguishable. |
| P1 | Diagram and catalog agree; assumptions and unresolved issues are sufficient for the next bounded analysis. |
| P2 | Concise, consistent terminology and traceability without duplicate catalogs. |

Use the existing owner review process. Resolve material findings at the depth needed by the next consumer; record remaining uncertainties. No additional gate, skill or validation mechanism is required.

## Representation and sources

Use a canonical Markdown artifact under [docs/system](../../structure.md), with a diagram embedded when useful. Contract version is independent of artifact revision (Git). Use the existing [Engineering Profile](../README.md).

Basis: [SEBoK — System Context](https://sebokwiki.org/wiki/System_Context_(glossary)), [Introduction to Systems Engineering Fundamentals](https://sebokwiki.org/wiki/Introduction_to_System_Fundamentals), [System Requirements Definition](https://sebokwiki.org/wiki/System_Requirements_Definition), and [C4 — System Context Diagram](https://c4model.com/diagrams/system-context). The fields and level of detail are project tailoring, not a normative mapping or a claim of standards conformity.
