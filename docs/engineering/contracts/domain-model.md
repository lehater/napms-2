# Domain Model — contract v0.1

Status: PROPOSED — effective after owner acceptance and integration.

## Responsibility

Describe the target domain of NAPMS-2 at conceptual analysis level: the shared meaning of connectivity-relevant concepts, their identity or value semantics, relationships, business rules and material changes over time. The model makes the subject of system work understandable and supports consistent decisions about valid domain states and behavior. It includes relevant external realities and knowledge about them without implying that NAPMS-2 owns or controls those realities.

Inputs: Product Vision (including needs and scope), relevant Product Goals, Capability Map, Operational Scenarios, System Context, Functional Model, the existing domain baseline, accepted OpenSpec and owner/domain evidence, including relevant NAPMS-1 sources. Consumers: functional refinement, Use Cases, system requirements, architecture and design, verification and validation. These artifacts evolve together. An AS-IS assessment is optional, not a prerequisite.

The Functional Model owns system work and results; this model owns domain meaning and business rules. Use Cases describe goal-directed interactions; accepted specifications own their normative system obligations. Model findings can reveal needed changes to those artifacts but cannot amend them implicitly.

## Required content

Identify the modeled scope, purpose, source baseline and intended next consumer. Use the existing canonical domain document with the following information (sections or equivalent readable representations):

| Information | Minimum content |
|---|---|
| Concepts and language | Canonical term, meaning and semantic responsibility, identity or value/equality semantics where relevant, and basis; clarify synonyms, homonyms and scope of meaning when material. |
| Relationships | Named semantic relationships between defined concepts; relevant participant roles, direction, multiplicity, optionality, temporal or other conditions where they affect meaning. |
| Business rules | Identifiable constraints, invariants and applicable domain rules, their conditions/scope, status and source; distinguish valid states from permitted changes and derived conclusions. |
| Material change over time | Significant states, revisions, validity, transitions and domain events where needed to explain identity, history, decisions, consequences or evidence. |
| Alignment and open questions | Traceable basis and coverage, material gaps, conflicts, assumptions and proposed changes, with consequences for dependent consumers. |

A concise concept catalog may combine the first two items using columns such as Concept, Meaning and identity, Relationships, Basis. Add a relationship table or diagram only where it improves comprehension. Keep one definition of each concept and rule; use references instead of duplicate catalogs. Include meaningful properties only when needed to distinguish concepts, define identity or express rules.

## Semantics and depth

- Model what matters to the domain and selected target responsibilities. Identify concepts through evidence, scenarios and semantic distinctions, not by mechanically turning functions, capabilities, actors, fields or API resources into entities. A concept may represent an identifiable thing, a value, a relationship, a role, an assertion, an event or another meaningful abstraction; classification is useful only when it clarifies semantics.
- Where identity matters, describe what makes instances the same or different, which changes preserve identity and which require a new identity or revision. Distinguish an identifiable subject from its changing attributes, versions and representations; for value-like concepts explain relevant equivalence rather than inventing identity. Do not prescribe UUIDs, database keys or implementation classes.
- Express relationships in domain language. Distinguish actual domain relationships from knowledge, candidate associations and derived relationships. State material cardinalities and their scope (including direction and time where relevant); leave unresolved multiplicities explicitly unknown rather than assuming a default. No general tree constraint: the domain may contain many-to-many and cyclic relationships.
- State invariants as conditions of valid domain states at their applicable scope/time. State rules governing admissible changes, authority, decisions and derived facts separately where needed; explain material exceptions, preconditions and consequences. Add examples or counterexamples for ambiguous or high-impact rules. Do not duplicate technical enforcement mechanisms or promote a proposed rule to an accepted obligation.
- Describe lifecycle states and transitions only where their distinction affects rules or consumers; identify transition conditions, relevant authority, semantic effects, terminality/reversibility and retained history where material. Distinguish business state, evidence/readiness and technical realization. Describe significant past domain occurrences and their subjects, timing and meaning where needed for causality, provenance or history; distinguish intent, decision, occurrence, observation and record of the occurrence. No exhaustive state machine, event catalog, event sourcing or messaging design is required.
- Preserve distinct assertion meanings, epistemic status (known, unknown, candidate, conflicting or derived as applicable), attribution and temporal context where meaningful. Absence of evidence is not evidence of absence. Do not conflate business justification, action authority, authorization of traffic, required policy, configured coverage, observed traffic or evidence of actual connectivity.
- Start with a shallow coherent model and deepen selectively by consumer need. Semantic groupings aid navigation; they do not establish Bounded Contexts, aggregate boundaries, service boundaries or persistence ownership. Specify the context in which terms and rules apply; acknowledge genuinely different meanings without forcing one global vocabulary. Strategic and tactical DDD design may later use this analysis and refine it. Logical data modeling adds information structure and integrity constraints for data consumers; physical schemas, API shapes, repositories, transaction mechanisms and architecture are separate design decisions.

## Traceability and authority

Use stable concept names or local references sufficient for unambiguous linking; assign stable identifiers to independently referenced rules (preserve existing D-01–D-13 meanings and references, including explicit NAPMS-2 refinements). Introduce additional identifiers only where useful. Distinguish document reference identity from domain instance identity. Preserve references on renaming, splits, merges and retirement; retain historical meaning and provenance rather than reusing old identifiers for different rules.

Every material concept and rule needs an explainable basis, directly or through a clear related concept or rule. Link relevant F, CAP and OS identifiers, System Context and domain evidence or owner decisions where material. Check coverage in both directions at the selected depth: the domain information, semantic distinctions and constraints needed by relevant functions and scenarios must be represented or explicitly dispositioned; model additions must serve a justified domain or consumer need. Capability support may be indirect through functions or scenarios. No one-to-one mapping or exhaustive traceability matrix is required.

Distinguish accepted NAPMS-2 obligations/decisions, source-confirmed historical domain knowledge, proposed target semantics and unresolved questions. Record status at the level where these differ, with source references and scope. A merged target document is not by itself acceptance of each proposed extension or a change to an OpenSpec obligation. NAPMS-1 is knowledge evidence, not authority to introduce NAPMS-2 obligations. Use pinned sources where possible; preserve the distinction between historic source confirmation and owner adoption. Do not import NAPMS-1 architecture, storage, API or code.

For the existing baseline, reconcile material applicable domain rules and accepted OpenSpec semantics explicitly (supported, gap, conflict or justified deferral). Preserve accepted obligations until explicitly changed through the existing owner and OpenSpec process where applicable; deferring detail does not waive an obligation. Keep technical-only requirements in their canonical specifications. In particular, preserve the current mandatory ConnectivityNeed reference and provenance, source-only request admission, separate decision authority, both-scope rule export/inspection, distinct terminal requests and canonical rule identity, existing inactive-rule behavior and coherent current evaluation semantics. Treat target optional business context, broader authority and access lifecycle, and historical analytical evaluation as separate unresolved alignment topics where they differ from current obligations. CAP-10.05 and F-16 and their exception-dependent contributions remain PROPOSED. Do not resolve these questions in the contract or silently in the model.

## Quality and acceptance

| Severity | Check |
|---|---|
| P0 | Material domain distinctions, accepted invariants and obligations are preserved; proposals and evidence are not represented as accepted facts or obligations. No implicit relaxation or expansion of authority, permission or policy semantics. |
| P0 | Material contradictions or gaps are visible; the model does not assert an inconsistent or unsupported accepted rule set. References to accepted rules retain their meaning. |
| P1 | Concepts are meaningful and distinguishable; identity/value semantics and relationships, including material scope, multiplicity and time, are clear enough for the next consumer. |
| P1 | Relevant business rules and significant lifecycle/occurrence semantics are coherent, testable in domain examples where applicable, and independent of implementation. |
| P1 | Relevant functional inputs/results, capabilities, scenarios and applicable accepted obligations are supported at the modeled depth or explicit gaps, conflicts or justified deferrals are recorded with impact. |
| P1 | Model is sufficiently coherent for the identified next bounded activity; terminology and representations agree. Architecture is not predetermined. |
| P2 | Concise readable representation, stable references and no redundant catalogs or unnecessary classification. |

Use the existing owner review process. Review coherent semantic areas together and perform independent cross-area review before integration; resolve material P0/P1 findings and record remaining uncertainties/deferred P2/P3 findings. Record PASS, FAIL or NOT ASSESSED with evidence or findings for applicable checks. A material unresolved conflict blocks acceptance for any consumer that depends on its resolution; a bounded analytical use that does not depend on it may proceed with the conflict explicit. Sufficiency is relative to scope and consumer, not exhaustive future coverage or implementation evidence.

## Representation and sources

Use [docs/domain.md](../../domain.md) as the canonical Domain Model and Business Rules location, following [Documentation Structure](../../structure.md). Its current REVIEW READY minimal model combines NAPMS-1-confirmed knowledge with explicit NAPMS-2 decisions; neither label nor language establishes blanket normative status. The next modeling change should evolve it in place, in English for substantial revision, retaining provenance, existing rule references and explicit accepted decisions, and separating target proposals from current obligations. Link to the historical baseline when needed. A later move under docs/system requires justified, explicit reference reconciliation under the existing placement rules; no competing target-domain document or relocation is proposed now. This contract does not modify the existing model.

Use Markdown with optional consistent conceptual UML-style diagrams or state tables when useful. A diagram is a view of the same model, not an independent specification. No mandatory UML conformance, formal OCL, YAML/JSON schema, generator, new gate, workflow or Harness dependency. Contract version is independent of model revision (Git). Follow the [Engineering Profile](../README.md), [Functional Model contract](functional-model.md) and [System Context contract](system-context.md).

Methodological basis and applicability:

- [Eric Evans, Domain-Driven Design Reference (2015)](https://www.domainlanguage.com/ddd/reference/): Definitions, Ubiquitous Language, Refactoring Toward Deeper Insight, Entities, Value Objects, Domain Events and Assertions. Informs shared language, semantic identity, relevant changes and rules. Context matters for meaning; the full strategic/tactical design patterns are not prescribed at conceptual depth. Publisher landing page located; relevant text consulted via [a readable reproduction](https://studylib.net/doc/26315235/ddd-reference-2015-03) because the author-hosted download was inaccessible in this session.
- [SEBoK — System Modeling Concepts](https://sebokwiki.org/wiki/System_Modeling_Concepts), Conceptual Model and View/Viewpoint, and [System Requirements Definition](https://sebokwiki.org/wiki/System_Requirements_Definition): support explicit concepts/relationships, complementary models and their use in requirements development. SEBoK's broader system conceptual model is not a mandated standalone domain artifact.
- [OMG UML 2.5.1](https://www.omg.org/spec/UML/2.5.1), clauses 7 (constraints and multiplicity), 11 (associations), 13 (events) and 14 (state machines): vocabulary for optional precise representations, not a prescribed process or design. Official specification index and indexed excerpts consulted; full PDF was inaccessible.
- [Craig Larman, Applying UML and Patterns, 2nd ed., §10.1 Domain Models](https://www.oreilly.com/library/view/applying-uml-and/0130925691/0130925691_ch10lev1sec2.html): accessible publisher excerpt supports the conceptual perspective distinct from database design. No claim to full-text review.

The required information set, reference conventions, source-status distinctions, preservation of existing obligations, traceability depth, canonical placement and review checks are NAPMS-2 tailoring, not a normative mapping or a claim of standards conformity. KISS and YAGNI govern elaboration; SOLID and Clean Architecture guide later solution design rather than impose conceptual object structure.
