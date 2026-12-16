# Actor goals, capabilities and iterative system modeling

**Status:** RESEARCH / PROPOSED — targeted methodology assessment and candidate changes for owner review.

**Date:** 2026-12-16. **Baseline:** [main @ f977286d](https://github.com/lehater/napms-2/commit/f977286d07df9372a9cdb8cc564608606dec07a5).

## 1. Decision to support

The owner asked whether capabilities originate in actor goals, and why the system-level Use Case catalog was developed after Functional and Domain Models when use cases describe actors achieving goals. This investigation follows the [Communication Set Workbench retrospective](communication-set-workbench-retrospective.md), especially EP-02 and EP-04/05. It tests the current practice, not a predetermined methodological replacement.

Questions:

- What justifies a product capability? Are actor goals necessary and sufficient?
- Which parts of use-case modeling can precede functional/domain elaboration? What actually depends on what?
- What minimum change to existing NAPMS-2 artifacts/instructions is justified for the next slice?

## 2. Existing practice and reference evidence

| Source consulted | Relevant finding | Limitation/application |
|---|---|---|
| SEBoK, [Stakeholder Needs Definition](https://sebokwiki.org/wiki/Stakeholder_Needs_Definition) and [System Capability](https://sebokwiki.org/wiki/System_Capability_(glossary)) | Intended abilities arise from stakeholder needs, mission/operational circumstances, constraints, risks and expected effects. A system capability concerns a repeatable ability under relevant conditions. | Supports needs-based capability analysis, not a prescribed product-map hierarchy or one-capability-per-actor-goal rule. |
| IREB, [CPRE Glossary](https://cpre.ireb.org/en/downloads-and-resources/glossary), Goal, Actor, Scenario, Use Case and Functional Requirement | Actor goals are desired results; use cases represent possible external interactions providing benefit; scenarios describe possible interaction paths. A functional requirement specifies requisite behavior/results. | Terms overlap in practice (e.g. scenario can also refer to a type of interaction). NAPMS-2 should retain its explicit OS/use-case/scenario distinctions for clarity. |
| Alistair Cockburn, *Writing Effective Use Cases*, [reminders and writing process](https://courses.cs.duke.edu/spring26/compsci308/readings/cockburn_use_cases.pdf), pp. 1–2 (excerpt hosted by Duke University) | Identify boundary, primary actors and goals first; then refine a breadth-first catalog into success paths, alternatives and guarantees. Iterate the list as understanding improves. | Direct guidance for the use-case activity itself; does not state that all functional/domain analysis must follow it. NAPMS-2 already cites Cockburn in UC modeling. |
| NASA Systems Engineering Handbook, [§4.0 System Design Processes](https://www.nasa.gov/reference/4-0-system-design-processes/) and [§4.3 Logical Decomposition](https://www.nasa.gov/reference/4-3-logical-decomposition/) | Operational concept, stakeholder expectations, requirements and decomposition are mutually refined; functions follow intended system work, constraints and purpose. | Aerospace process is not a software-project stage prescription. Adopt the iteration and adequacy principle, not NASA gates or architecture depth. |
| SEBoK, [System Requirements Definition](https://sebokwiki.org/wiki/System_Requirements_Definition) | Transforms the integrated perspective of stakeholder needs and life-cycle concepts into requirements, using textual and modeling evidence. | Requirements can inform modeling as well as result from it; a final integrated requirements catalog need not imply that obligations were unknown earlier. |
| Eric Evans, [DDD Reference](https://www.domainlanguage.com/ddd/reference/), [Ubiquitous Language](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), pp. 3–4 | Exercise domain vocabulary using scenarios, and refine concepts when those scenarios expose inadequate meaning. | Conceptual domain learning can start before detailed use cases and is not equivalent to database design. The code/model coupling aspects of DDD are outside this task. |
| Existing [Capability Map research](capability-map.md) (PR #180) | Prior adaptation of TOGAF G211, ArchiMate, BIZBOK, SEBoK and NASA to product capabilities; explicitly separates capability, goal, function and use case. | Reuse that prior research; the official online G211 text was not accessible during this follow-up. No fresh full TOGAF/BIZBOK examination, ISO/OMG clause audit or conformity claim is made. |

This is a focused qualitative comparison based on the referenced accessible text/excerpts and repository artifacts, not a systematic literature review or empirical trial. The recommendations below are project tailoring, not mandatory steps from these sources.

## 3. Distinct views and their basis

| View | Question and responsibility | Typical inputs / relationships |
|---|---|---|
| Stakeholder need | Which problem or expectation should be addressed, for whom and under what circumstances? | Domain and operational evidence, stakeholder knowledge, constraints. |
| Product Goal | Which desirable user or organizational result should the product contribute to? | Needs, Vision, outcome evidence. Goals are not operations or capabilities. |
| Operational Scenario (OS) | In what real context do people/systems work toward an outcome, including external responsibilities? | Problems, actors, goals; multiple actors and system-level goals may participate. Can precede or reshape vision and capability discovery. |
| Product Capability | Which stable ability is needed within the product boundary to support valuable outcomes? | Needs/scope, product goals, OS, domain knowledge, regulatory/authority constraints and other capabilities it enables. Not necessarily directly invoked by one actor. |
| Actor Goal / candidate Use Case | What observable result does an external actor seek from this system, given the boundary? | OS, goals, stakeholder interests, relevant context/events. Candidate cases can initially be identified without a complete FM or DM. |
| Detailed Use Case | Which external interactions, success and alternate/failure outcomes provide or protect stakeholder value? | Actor goal and boundary, domain vocabulary/constraints, relevant functional responsibilities; also reveals missing functions and domain concepts. Not an internal workflow or component specification. |
| Functional Model | What work must the system perform, with which inputs, results and dependencies, to enable its capabilities and support its external behavior? | Capabilities, actor goals/use cases, external exchanges, domain semantics, applicable obligations. Functions can be shared or not directly user-invocable. |
| Domain Model | Which concepts, meanings, identities, relationships, rules and lifecycles must be consistent across relevant behavior? | Domain knowledge/evidence, scenario examples, function inputs/results, accepted obligations. May be explored before and independently of specific new user goals; refine when behavior exposes omitted distinctions. |
| System Requirements | Which identifiable obligations and verification expectations apply to the system? | Needs, constraints, use cases, functions and domain rules, existing obligations; some requirements (authority, quality, regulation) are independently justified. |

Conceptual relations (not a workflow):

```mermaid
flowchart TD
    N[Stakeholder needs and product goals]
    OS[Operational scenarios]
    C[Capability Map]
    B[System Context and boundary]
    U[Actor goals and candidate use cases]
    UC[Detailed Use Cases]
    F[Functional Model]
    D[Domain Model]
    SR[System Requirements]
    N <--> OS
    N --> C
    OS <--> C
    OS --> B
    C --> B
    B --> U
    OS --> U
    C <--> U
    U --> UC
    C --> F
    UC <--> F
    UC <--> D
    F <--> D
    UC --> SR
    F --> SR
    D --> SR
    N --> SR
    SR -. refines constraints .-> UC
    SR -. refines obligations .-> F
```

Arrows indicate sources or refinement/validation relationships rather than mandatory temporal dependencies or exhaustive trace edges. The accepted [Capability Map contract](../contracts/capability-map.md) allows many-to-many capability/scenario relations and justified enabling capabilities. No one-to-one transformation or complete link matrix is needed.

### 3.1 Where NAPMS-2 capabilities came from

The project originally adapted business capability analysis to the software product ([research](capability-map.md), PR #180). Product Vision, scope and needs are the essential inputs; goals and scenarios supported the map. In the revised baseline [PR #203](https://github.com/lehater/napms-2/pull/203) co-evolved Vision/Goals/OS and the map. [PR #206](https://github.com/lehater/napms-2/pull/206) decomposed common source and transformation responsibilities. [OS-05](../../product/operational-scenarios.md#os-05--work-with-compose-and-enrich-communication-sets-independently-of-purpose) describes concrete work with, composition and enrichment of sets; PG-10 in [Goals](../../product/goals.md) expresses an intended benefit; CAP-06 and CAP-12 are product abilities supporting this and other results. The owner has accepted the current capability responsibilities, not thereby all candidate goal measures or detailed operational formulations.

The formal UC-01–15 catalog ([PR #210](https://github.com/lehater/napms-2/pull/210)) was not the original source of the map; earlier owner-described operating scenarios and needs existed. A capability may arise from several goals, common work, required supporting knowledge, or audit/security obligations. For example, CAP-12 supports independent construction, comparison and reuse across OS-05; CAP-06 supplies relevant source and normalization abilities; CAP-11/CAP-13 enable accountable and authorized use. Not every goal requires a new CAP. Not every constraint becomes a capability: an obligation may constrain many functions/use cases without being an independent product ability. Preserve CAP identities and hierarchy absent substantive new rationale.

### 3.2 Use cases can start early; detailed cases and models refine each other

The owner’s intuition is correct for **identification of goals and external system behavior**. A user who needs to find a suitable dataset can express that need before F-52, before a Collection concept or before any solution design. Starting the use-case list from an existing functional catalog alone can conceal missing goals and biases the analysis toward current assumptions.

Detailed black-box behavior nevertheless uses substantive domain semantics: finding suitable data requires knowing what an eligible match, preserved provenance and fitness mean; comparing sets requires the distinction between compatible mathematical universes and comparable contexts; recognition must account for partial, ambiguous and unknown associations. Functions make common system work and dependencies explicit, so use cases can be checked for realizability of the stated responsibility and completeness without duplicating those functions. These are dependencies of precision and consistency, not a prerequisite to identify a user goal. Domain modeling can uncover a new rule that changes several scenarios, just as a new scenario can reveal a missing concept.

An actor-goal catalog is the shallow first representation of the existing Use Case Model, not another canonical model. Preserve one stable UC identity as a candidate goal is elaborated. Internal reusable functions, automatic system responsibilities, quality constraints and protected stakeholder interests may have no corresponding independent user-goal UC. Include non-human actors and event/time triggers where relevant; do not force every function into its own use case.

## 4. Alternative methods considered

| Option | Benefit | Material drawback | Disposition |
|---|---|---|---|
| A. Keep FM → DM → UC as the practical sequence | Stable responsibility and semantic baseline before detailed cases | Weak early actor-goal coverage; may bias UC catalog toward known functions | Not preferred as default; can be appropriate for a domain-semantics problem if goals already understood. |
| B. Complete UC specifications before all FM/DM | Strong early behavioral focus | Detailed scenarios depend on domain meaning and can duplicate shared functional analysis; encourages another waterfall | Reject as a mandatory rule. |
| C. Complete a global UC catalog before the Capability Map | Forces extensive user-goal elicitation | Arbitrary whole-product breadth and premature granularity; indirect enabling abilities may lack direct actor goal; costly for existing baseline | Reject; allow early candidate cases to inform capability discovery when useful, without requiring full catalog. |
| D. Early actor-goal/brief UC identification for the selected scope, then integrated refinement of UC/FM/DM and requirements | Broad view of intended outcomes early, preserves distinct responsibilities and accepts useful feedback | Requires disciplined scope, status, references and readiness judgement; no guarantee of eliminating later changes | Recommend a bounded trial for the next slice. |

Do not add a required new stage, separate artifact, or review gate. Operational Scenarios and actor-goal identification may occur before or during initial capability analysis; the selected-slice catalog should be explored before substantial new functional/domain decomposition, except where a concrete dependency demands earlier semantic research. A shallow System Context is needed to interpret system-level interactions, not a fully specified global context. Accepted baseline is reused.

## 5. Case evidence and next-slice application

### Previous slice

The existing OS-05 described patchwork assembly, reuse and enrichment; the Capability Map identified CAP-06/12. PR #207 and #208 established suitable functional and mathematical/domain baseline. The later [PR #209](https://github.com/lehater/napms-2/pull/209) and [PR #210](https://github.com/lehater/napms-2/pull/210) exposed and allocated discovery (UC-13/F-52), profiling (UC-14/F-53), and organization (UC-15/F-54/Collection). Those are independent user goals, not mere algebraic operations. The canonical [Use Case Model](../../system/use-cases.md) itself uses an actor-goal catalog as the first precision level; the problem was its timing relative to substantial FM/DM elaboration. A prior goals sweep would have made it easier to ask about finding, assessing and organizing materials. It might not have identified the exact Collection semantics or all constraints without detailed analysis. Preserve the actual #210 result.

### Domain-assisted Workbench (illustrative, not scope acceptance)

Use existing OS-05, PG-10, W10 and R24–R26 as a starting point. The current [Use Case Model](../../system/use-cases.md) and [Requirements](../../system/workbench-requirements.md) explicitly identify W10 as a future cross-capability scenario. Recognition is not authorization and should not become a prerequisite for the independent Workbench.

An early actor-goal sweep could ask whether an authorized analyst needs to:

- Find out which known resources, application placements or interactions selected communications correspond to (with ambiguity and unknown coverage visible).
- Select a subset of a communication set using available domain associations, then reuse it in established mathematical operations.
- Investigate mismatches or incomplete knowledge, and, where in scope and permitted, supply a correction or confirmation through the appropriate authority mechanism.

These are candidate outcomes, not approved UC IDs, required capabilities or complete scenarios. Determine scope, reuse and status during Product Alignment. Candidate cases should not assume persisted enriched sets, a universal attribute system, automatic completion of authoritative data, or full catalog population. Example counterexamples: initially unknown mapping; one technical interval covers multiple resource identities; an unresolved association must not silently change set membership; evidence from different contexts; partial retrieval or inadequate user authority. Identify the expected actor-observable result before deciding what domain concepts or functions are needed. Reuse the accepted mathematical and provenance invariants and domain concepts unless a demonstrated gap requires change. Distinguish CAP-07 recognition/enrichment from CAP-12 and CAP-06; bring in CAP-01/02 knowledge and CAP-05/08/09 only where goals justify them.

## 6. Crosswalk against current project method

| Existing location | Evidence and assessment | Minimal proposed modification |
|---|---|---|
| [Engineering Profile](../README.md) | Explicitly non-sequential; already assigns OS to concept definition and says FM/DM/UC co-evolve. Working-method paragraph lists models together but lacks an early UC identification distinction and explicit incremental extension practice. | Explain the two precision levels of UC work, early actor-goal sweep within selected scope, feedback among all views, and use of accepted baseline. Replace any implied full repetition with bounded outcome and delta. |
| [Capability Map contract](../contracts/capability-map.md) | Already requires meaningful outcome, scope/needs basis, enabling rationale, many-to-many links; scenarios are listed as useful inputs. | At most one short clarification that actor goals and operational cases can test candidate abilities early; no UC-to-CAP one-to-one rule or required exhaustive UC catalog. Existing structural rules unchanged. |
| [Functional Model contract](../contracts/functional-model.md) | Already specifies capability/OS/context traceability, shared functions and co-evolving artifacts; does not explicitly identify candidate actor goals/use cases as inputs where available. | Add actor goals/candidate uses to inputs and require checking material user-goal coverage or explicit gaps at the selected depth. No separate matrix. |
| [System Context contract](../contracts/system-context.md) | Already covers boundary, external actors/exchanges, relevant scenarios, sufficient depth and iterative consumers. | No substantive contract change justified. Reconcile actual stale System Context during next-slice alignment (EP-03), as a product/system change. |
| [Operational Scenarios](../../product/operational-scenarios.md); [Documentation Structure](../../structure.md) | Already distinguish concept-level scenarios from system-level use cases, permit any order, and give both canonical places. | No new placement or scenario artifact; use the existing actor-goal table in the Use Case Model. No separate UC contract solely for symmetry. |
| [Root AGENTS.md](../../../AGENTS.md) | No explicit instruction to avoid repeated owner approvals when a canonical decision already answers a question. | Add narrow rule: apply accepted decisions without asking again unless new evidence, conflict, substantive change or missing authority; request only new consequential decisions. |
| [SDLC Improvement Roadmap](../sdlc-improvement-roadmap.md) | Already requires evidence-first minimal process improvement; handoff and CI guidance in place. Historical #10 status and next action are stale; no new telemetry needed. | Add a short pointer to the retrospective and agreed follow-up/observables after acceptance; separately reconcile evidenced stale roadmap/status entries. No parallel tracker. |
| [.ai/workflow.yaml](../../../.ai/workflow.yaml) | Existing coherent-task boundary, GitHub handoff and read-back policy supports EP-07. | No change. No Harness, skill, stage, gate, telemetry, mandatory matrix, global UC or domain contract. |

Status cleanup (EP-09) is separate from changing semantics. The Capability Map contract already says ACCEPTED. The Functional Model contract says PROPOSED despite the accepted-reference statement in FM. Validate actual PR decisions and exact status scope before changing labels; do not assume merge of a proposal proves acceptance. Resolve #199–202 and #205 individually, checking material not incorporated and remaining research; no closures authorized or undertaken here.

## 7. Candidate method text for owner decision

The following is a proposal, not current project policy:

> At the start of a bounded product/system-modeling outcome, reuse the accepted baseline and clarify material stakeholder goals, relevant operational scenarios and the system responsibility. Identify candidate system-level use cases at actor-goal depth (actor/trigger, desired observable outcome, basis and unresolved questions) before substantial new functional or domain elaboration, when meaningful and feasible. Use the existing Use Case Model; do not require complete scenario specifications or whole-product coverage at this point.
>
> Capabilities express stable justified product abilities, not scenario steps. Use needs, goals, relevant scenarios and constraints to discover and cross-check abilities, including shared/enabling responsibilities. No one-to-one capability/use-case relationship is implied.
>
> Develop detailed use cases, functional and domain models and requirements iteratively in coherent blocks, using representative success, alternative and failure outcomes and semantic counterexamples. Review the delta for goal coverage, responsibilities, dependencies, domain invariants, applicable obligations and verification sufficiency. Revise earlier models only where new evidence demonstrates a material gap or inconsistency. Do not reopen an accepted decision merely because another artifact uses it.
>
> Use existing PR checkpoints and review policy. Acceptance concerns sufficiency for the next consumer, not final completeness or proof of working software.

## 8. Proposed execution and acceptance

1. Review and accept this research record and the retrospective as evidence; explicitly decide the candidate method before normative edits.
2. In a bounded process-improvement PR update the selected existing documents in §6 only where needed. Check consistency with canonical artifact responsibilities and no duplicated process rules; record precise acceptance statuses, applicable checks and review SHA. No product/OpenSpec changes.
3. Separately reconcile demonstrated stale statuses and research dispositions. In the next Product Alignment selectively reconcile System Context and affected stale functional/product references before elaborating dependent behavior. Do not reopen accepted first-slice invariants or solve unrelated workstreams.
4. Trial the pattern for the Domain-assisted Workbench. Keep candidate UC records in the existing model, then elaborate goal clusters with shared FM/DM refinements and verify new/affected target requirements. Evaluate the limited observations listed in the [retrospective](communication-set-workbench-retrospective.md#7-evaluate-the-improvement).

Acceptance of the trial: (a) early meaningful actor outcomes are visible, related to scope and relevant operating scenarios; (b) existing decisions and relationships are reused; (c) no material goal lacks system responsibility or explicit disposition; (d) representative negative/boundary cases test model consistency; (e) new obligations and changes remain traceable and independently reviewable; (f) no additional process artifact or gate created without evidence. A reduction in repeated approvals or preventable rework is a hypothesis, not a promised metric.

**Research checkpoint (before the normative revision):** research and crosswalk were complete for owner decision. At that checkpoint no normative changes, implementation, OpenSpec changes, Project #6 state changes or merges had occurred. The proposed next action was owner review and authorization of a bounded normative update, followed by independent review/CI/acceptance under existing project policy. See [PR #212](https://github.com/lehater/napms-2/pull/212) for subsequent disposition.
