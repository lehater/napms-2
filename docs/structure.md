# Documentation Structure

## Organization principles

- Keep project documentation under `docs/`. Organize it by responsibility, not by author, tool, release or the order of engineering activities.
- Use one canonical source for each information item; a document may contain several related logical artifacts. Do not create parallel documents or empty placeholders.
- Use English for new and substantially revised canonical engineering and product artifacts. Preserve existing historical records and their language unless a separate task requires revision.
- Distinguish target intent, accepted obligations, proposals, historical records and implementation evidence. The [Engineering Profile](engineering/README.md) defines the logical engineering model; this document defines physical placement.

## Directory responsibilities

| Directory | Responsibility |
|---|---|
| [`docs/engineering/`](engineering/) | Engineering approach, artifact contracts (`contracts/`), methodological research (`research/`), SDLC and quality-process materials. |
| [`docs/product/`](product/) | Product definition, stakeholder needs and scope, target capabilities, assessment and delivery planning. |
| `docs/system/` (when needed) | System context, functional and domain analysis, and behavioral models or scenarios. |
| `docs/architecture/` (when needed) | Architecture descriptions, design decisions and interface descriptions not owned by an existing technical contract. |
| `docs/operations/` (when needed) | Deployment, operational procedures and support documentation. |
| [`docs/ux/`](ux/) | UI/UX behavior, conformance rules and related documentation. |
| [`docs/evidence/`](evidence/) | Evidence of implementation and verification, with necessary context and provenance. |
| [`docs/research/`](research/) | Existing product, system and cross-area investigations, historical proposals and supporting assets. New research belongs with its owning area when practical. |
| [`docs/contracts/`](contracts/) | Existing tool-consumed semantic contracts and their documentation. Keep their established paths unless a coordinated technical migration is required. |

The directories marked "when needed" are placement conventions, not mandatory directories or a request to create files. Existing documentation under `docs/` remains in place until a justified bounded migration; historical and evidence collections retain their context.

## Artifact map

Paths are repository-relative. Proposed locations are conventions for future work, not claims that an artifact exists or has been accepted.

| Logical artifact | Canonical location / placement |
|---|---|
| Documentation navigation, agent instructions, placement rules | `docs/README.md`, `docs/AGENTS.md`, `docs/structure.md` (distinct responsibilities) |
| Engineering Profile | `docs/engineering/README.md` |
| Engineering artifact contracts | `docs/engineering/contracts/` |
| Methodological research | `docs/engineering/research/` |
| Product Vision, Stakeholder Needs, Product Scope | `docs/product/vision.md` |
| Capability Map | `docs/product/capability-map.md` |
| Product Goals | `docs/product/goals.md` |
| Operational Scenarios | `docs/product/operational-scenarios.md` (concept definition; distinct from system-level Use Cases) |
| Target State, Gap Analysis, Product Roadmap | `docs/product/roadmap.md` where sufficient; split only on demonstrated need. Planning details require separate product acceptance. |
| Capability Assessment (AS-IS), optional | `docs/product/capability-assessment.md` if a canonical assessment is needed and accepted; existing research may be linked rather than copied. Not a prerequisite for target product definition. |
| System Context, Functional Model | `docs/system/` when needed; no prescribed file per logical item. |
| Domain Model, Business Rules | Existing `docs/domain.md`; later relocation requires explicit reference reconciliation. Normative obligations remain in their accepted specifications. |
| Use Cases and scenarios | Existing applicable specifications and scenario documents; new canonical system-level descriptions belong in `docs/system/` if needed. |
| System Requirements | Accepted normative obligations: `openspec/specs/`; proposed changes to those obligations: `openspec/changes/`. Bounded target requirements analysis before increment selection: `docs/system/` (e.g. `workbench-requirements.md`), explicitly distinguishing target intent from accepted OpenSpec obligations. Trace subsequent normative specifications to their target basis without maintaining competing versions of the same obligation. |
| Architecture, Design, Interface Contracts | `docs/architecture/` when a separate description is useful; existing specification, code and machine-readable contract locations remain authoritative for their own obligations. |
| Verification and implementation evidence | `docs/evidence/` or the owning investigation, with links to existing tests, commits and GitHub results. |
| Deployment and operational documentation | `docs/operations/` when needed. |

Existing [product foundation](product.md), [first slice](first-slice.md), and research remain available as historical or existing baseline material; they do not duplicate or supersede the current Vision and Capability Map. GitHub records work state, decisions and review evidence; this file is not a second roadmap or project board.

## Placement and migration rules

1. Check the existing artifact, its owner, consumers, status and applicable contract before adding a new file.
2. Update the canonical artifact in place when possible. Create a separate file only when it has a distinct responsibility or consumer.
3. Keep references relative for repository-local navigation. On a move, reconcile current links and tool references, keep original evidence and preserve SHA-pinned or explicitly historical links. Verify the resulting paths and applicable checks before integration.
4. Keep executable code, test fixtures and tool-specific configuration at their established locations. Root `README.md` and `AGENTS.md`, `openspec/`, `.github/`, `.ai/`, `.agents/`, `.codex/` and tool-associated material in experiments or pilots are exceptions where discovery, execution or context requires the existing location.
5. Do not relocate machine-consumed contracts, specifications or evidence merely for visual consistency. Coordinate any necessary migration with their consumers. Follow root agent instructions, the existing GitHub workflow and applicable OpenSpec checks.

No new workflow, gate, generator or directory creation automation is required.
