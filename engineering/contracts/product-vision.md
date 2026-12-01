# Product Vision — contract v0.1

Status: PROPOSED — effective after owner acceptance and integration.

## Responsibility

Define the long-term purpose, intended beneficiaries, problem, value and conceptual responsibility of NAPMS-2. The product owner approves content. The Vision describes target intent, not verified current implementation or the scope of the next release.

Inputs: owner intent, stakeholder needs and operating/domain context, available evidence and material constraints. Consumers: product scope, Capability Map, goals, product decisions and review.

## Required content

One Markdown document, with these five substantive sections (product name in title):

| Section | Required information |
|---|---|
| Vision Statement | Purpose and intended positive change |
| Target Users | Beneficiaries and context of use |
| Problem and Needs | Material problems and needs |
| Expected Value | Outcomes of use, not a feature list |
| Product Concept | Product identity and conceptual boundaries |

Explicitly identify material assumptions and unresolved questions. Record concrete inclusions/exclusions and relevant stakeholder needs sufficient to form the Capability Map here or by reference to existing canonical content. No separate Scope, Needs or Goals file is required. Goals express nearer achievable outcomes; delivery scope belongs to planning. API-first delivery does not by itself redefine the long-term Vision.

## Quality and acceptance

| Severity | Check |
|---|---|
| P0 | Required information is present, intended change is tied to a problem/need, product identity and value are clear, and facts are distinct from intentions. |
| P0 | Audience, needs, value and conceptual boundaries are consistent; material unknowns are visible. |
| P1 | Audience and boundary are usable for product decisions; the Vision is understandable without code and independent of implementation and release sequence. |
| P1 | Scope and known needs are sufficient for the next bounded mapping activity, or missing decisions are identified explicitly. |
| P1 | Capability Map alignment is assessed jointly after the map is drafted. |
| P2 | Concise, consistent terminology and no duplicated detail. |

Record PASS, FAIL or NOT ASSESSED with evidence or findings. The owner may accept Vision as input for drafting the map when its applicable P0/P1 checks pass; the joint alignment check remains NOT ASSESSED until the map is available. Do not treat this as full joint acceptance. Resolve material P0/P1 findings before accepting the pair for assessment; P2 findings may be deferred. Severity here is review severity, not GitHub scheduling priority.

## Representation and sources

Use one canonical Markdown artifact, preferably by updating the existing product document after checking its responsibility and links. Avoid parallel Vision copies. Contract version is independent of artifact revision (Git). No mandatory YAML, generator or validation engine.

Basis: [Product Vision research](../research/product-vision.md) (PR #181), including Pichler, IBM, SEBoK, NASA and Scrum Guide; the structure is a project adaptation. [Capability Map contract](capability-map.md) defines the complementary responsibility.
