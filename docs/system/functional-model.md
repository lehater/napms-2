# NAPMS-2 — Functional Model v0.1

**Status:** PROPOSED — shallow target model for independent and owner review. Not a delivery plan, architecture, implementation inventory or amendment of accepted obligations. Contract: [Functional Model v0.1](../engineering/contracts/functional-model.md), accepted in PR #193. Source baseline: [14fa5806](https://github.com/lehater/napms-2/commit/14fa5806bc37f15fd8f26530d0f320c184f75eb8).

## Scope and purpose

The implicit root is NAPMS-2 as defined in [System Context](system-context.md): manage justified network connectivity within its software responsibility. Its environment supplies knowledge, requests, decisions and evidence and performs actual network enforcement. The model describes the target baseline with explicitly conditional extensions. F-16 and associated exception-specific contributions are PROPOSED; their inclusion for analysis does not accept CAP-10.05 or its scope extension. Direct controlled device execution is a target ability, not selected delivery scope. Actual reachability, ordered network path calculation and active reachability testing remain outside scope.

## Function catalog

The primary hierarchy contains 15 baseline L1 functions, one conditional L1 candidate and 34 selectively identified L2 functions. Flat identifiers do not encode rank or execution order. Parent is — for top-level functions. Basis references describe representative capability support and other source justification, not a second capability hierarchy. OS shorthand denotes the corresponding operational scenario IDs. All catalog actions and information access are subject to applicable authority and accepted obligations.

| ID | Parent | Name | Responsibility | Inputs | Outputs | Basis |
|---|---|---|---|---|---|---|
| F-01 | — | Maintain connectivity knowledge | Maintain and provide accepted connectivity-relevant domain facts and their history. | Authorized facts, accepted enrichment changes, domain context. | Accepted domain knowledge, identities, relationships and revisions. | CAP-01.01–04, CAP-02, CAP-03, CAP-09.01; OS-01/03/04/06/07 |
| F-02 | — | Coordinate resource retirement | Coordinate connectivity-related retirement across affected knowledge, access and technical realization; assess outstanding work. | Selected resources, known dependencies, policy and evidence, authorized decisions. | Retirement scope, affected dependencies, action status and evidence-qualified completion assessment. | CAP-01.05; System Context boundary |
| F-03 | — | Manage domain authority | Maintain domain grants and establish the authority of identified actors to perform scoped actions. | Trusted actor evidence, grant decisions, requested actions, scopes and evaluation time. | Grant state and attributable action-admission results. | CAP-04.01–02; OS-03/04/07 |
| F-04 | — | Manage source information | Acquire, retain, normalize and interpret connectivity-relevant source assertions without conflating their meanings. | Source descriptions, supplied assertions, artifacts, scope, time and coverage. | Source-qualified information, retained originals, normalized data and interpreted configured permissions. | CAP-06.01–04; OS-01/05/06/07 |
| F-05 | — | Manage communication sets | Maintain, compose and export semantic sets independently of domain recognition or traffic authorization. | Suitable source or derived information, manual descriptions, selected sets and transformation criteria. | Reusable set revisions and faithful exports with provenance and limitations. | CAP-06.05–06; OS-05 |
| F-06 | — | Recognize domain relationships | Associate technical or other normalized information with known domain subjects and identify gaps without authorizing access. | Selected information, accepted domain knowledge and recognition criteria. | Full, partial, multiple or unresolved associations, conflicts and missing knowledge. | CAP-07.01; OS-01/03/05/06 |
| F-07 | — | Govern knowledge enrichment | Coordinate reviewable proposals, attributable contributions and authorized incorporation of domain knowledge. | Proposals, recognition findings, contributions, authority and decisions. | Reviewed proposals, accepted or rejected dispositions, unresolved issues and accepted changes. | CAP-07.02; OS-01/03 |
| F-08 | — | Govern access lifecycle | Manage identifiable access requests, authorized decisions, canonical permissions and review of continuing justification. | Access requests, resolved subjects, justification, authority, prior access and decisions. | Request outcomes, authorized access state, review findings and attributable history. | CAP-04.03–05, CAP-05.01–02; OS-03/04/06/07 |
| F-09 | — | Provide required policy | Derive and provide selected required policy from effective authorized access and applicable current or historical realization facts. | Authorized access, selected scope and evaluation conditions, domain knowledge and applicability. | Explainable required permissions, readiness, unresolved applicability and authorized policy representations. | CAP-05.03; OS-04/06/07 |
| F-10 | — | Determine enforcement applicability | Determine relevant unordered enforcement locations and applicable local directions from available knowledge. | Selected communications, enforcement knowledge, resource and network-area context. | Established, candidate or unresolved enforcement applicability. | CAP-09.02; OS-02/07 |
| F-11 | — | Assess policy conformity | Compare comparable required and configured coverage, support discrepancy review and independently reassess realization. | Required policy, interpreted configured permissions, applicable scope, evidence and review input. | Matching, missing, excess or incomparable coverage; review dispositions and reassessment findings. | CAP-10.01–02, CAP-10.04; OS-01/02/06/07 |
| F-12 | — | Manage policy changes | Prepare justified targeted changes and support controlled authorized direct or delegated execution. | Selected change intent, required and configured coverage, applicability, authority and constraints. | Prepared changes, unresolved prerequisites, attributable operation outcomes. | CAP-10.03–04; OS-02/07 |
| F-13 | — | Analyze connectivity | Explain known communications, dependencies, potential change effects and historical states with qualified evidence. | Investigation or impact criteria, domain knowledge, access, policy and technical evidence. | Connectivity explanations, impact and historical findings, uncertainty. | CAP-08; OS-04/06/07 |
| F-14 | — | Produce connectivity reports | Combine relevant knowledge and analytical findings for domain-specific authorized reporting. | Reporting criteria, applicable knowledge, policy, evidence and analysis. | Combined connectivity, access and policy reports with limitations. | CAP-11.02; PG-09, OS-06/07 |
| F-15 | — | Maintain accountability evidence | Record and provide attributable evidence of material actions, decisions and changes without replacing domain histories. | Action and decision facts, actors, time, grounds and authority evidence. | Attributable accountability records and qualified history. | CAP-11.01; OS-03/04/07 |
| F-16 | — | Govern transitional exceptions (PROPOSED) | Manage explicitly approved scoped transitional permission exceptions and their replacement or retirement. | Selected configured coverage, exception rationale, authority, validity, review decisions and independent evidence. | Exception dispositions, preservation constraints, replacement status and retirement findings. | CAP-10.05 (PROPOSED); OS-02 (conditional scope) |
| F-17 | F-01 | Maintain resource knowledge | Maintain stable resource and endpoint identities, address realization, affiliations, responsibility and history. | Authorized resource facts and changes. | Identifiable resources and endpoints, current or historical realization and responsibility. | CAP-01.01–04 |
| F-18 | F-01 | Maintain application communication knowledge | Maintain profiles, participant roles, directed interactions, revisions and placements independently of addresses. | Authorized profile, role, interaction and deployment facts. | Accepted application communication and placement knowledge with revisions. | CAP-02.01–04 |
| F-19 | F-01 | Maintain business connectivity knowledge | Maintain applicable process context, needs, dependencies, criticality and relevance; expose changes requiring review. | Attributed business context and need changes. | Identifiable needs and dependencies, relevance findings and history. | CAP-03.01–03 |
| F-20 | F-01 | Maintain enforcement knowledge | Maintain connectivity-relevant enforcement identities, points, scope and network-area relationships. | Authorized enforcement facts and changes. | Accepted enforcement knowledge, scope and relevant state. | CAP-09.01 |
| F-21 | F-02 | Identify retirement scope and dependencies | Identify selected resources and connectivity-relevant consequences of their retirement using shared analysis. | Resource selection, accepted knowledge and dependency findings. | Retirement scope and affected knowledge, permissions and dependencies. | CAP-01.05 |
| F-22 | F-02 | Coordinate retirement actions | Determine and track needed authorized catalogue and policy actions, outstanding work and exceptions. | Retirement scope, affected dependencies, decisions and action outcomes. | Coordinated action status and unresolved work. | CAP-01.05 |
| F-23 | F-02 | Assess retirement completeness | Evaluate whether required retirement actions and their technical consequences are evidenced within scope. | Required actions, current domain and policy state, independent reassessment findings. | Evidence-qualified completion or outstanding conditions. | CAP-01.05 |
| F-24 | F-03 | Maintain domain grants | Maintain scoped grants, validity, revocation and relevant history from authorized assignments. | Authorized grant decisions, subjects, scopes and validity. | Current and historical grant facts. | CAP-04.01 |
| F-25 | F-03 | Evaluate action authority | Evaluate applicable action-specific authority and visibility conditions for a trusted actor at a defined time. | Trusted actor, action, scope, grant facts, relevant ownership and evaluation conditions. | Admitted or rejected action and attributable authority basis. | CAP-04.02 |
| F-26 | F-03 | Resolve trusted actor | Establish the actor used for protected actions from a trusted source rather than caller assertions. | Credential or trusted identity evidence and applicable context. | Resolved actor or failed identity resolution. | Accepted local-dev-runtime; CAP-04.02 |
| F-27 | F-04 | Acquire source information | Receive or obtain supported source assertions and register provenance, time, coverage and quality. | Source descriptions, acquisition criteria, supplied artifacts and assertions. | Source-qualified acquired information or explicit acquisition limitations. | CAP-06.01 |
| F-28 | F-04 | Preserve source artifacts | Retain and retrieve original artifacts independently of normalized representations and expose verification limits. | Source originals, provenance, applicable retention conditions. | Available originals or explicit unavailability with provenance. | CAP-06.03 |
| F-29 | F-04 | Normalize connectivity information | Produce reusable normalized assertions preserving source meaning, including ordering and conditions where applicable. | Acquired or supplied source information, source semantics. | Normalized information with uncertainty, provenance and temporal scope. | CAP-06.02 |
| F-30 | F-04 | Interpret configured policy | Derive effective configured permission coverage without changing the source assertion. | Suitable normalized configuration and applicable enforcement context. | Effective configured coverage and unsupported or unresolved interpretation. | CAP-06.04 |
| F-31 | F-05 | Maintain communication sets | Create, identify, retain and retrieve set revisions from manual descriptions or suitable selected information. | Manual descriptions or selected suitable assertions, revision intent. | Identifiable reusable sets and revision provenance. | CAP-06.05 |
| F-32 | F-05 | Compose communication sets | Select and combine or transform semantic coverage while preserving meaning except for deliberate changes. | Selected suitable sets and transformation criteria. | Derived set coverage with provenance and explicit changes or limitations. | CAP-06.05 |
| F-33 | F-05 | Export communication sets | Produce authorized faithful neutral or supported representations of selected sets. | Selected set, representation criteria, applicable read/export authority. | Exported representation and any representation limitations. | CAP-06.06 |
| F-34 | F-07 | Prepare and review enrichment proposals | Enable distributed attributable contributions and review of missing or conflicting knowledge. | Recognition findings or user proposals, steward contributions and review criteria. | Reviewable proposals, responses, unresolved ownership and conflicts. | CAP-07.02; OS-03 |
| F-35 | F-07 | Dispose of enrichment proposals | Record authorized acceptance, rejection or requested revision and coordinate incorporation of accepted knowledge through F-01. | Reviewed proposal, applicable authority and disposition. | Attributable disposition and accepted change outcome or unresolved conditions. | CAP-07.02 |
| F-36 | F-08 | Prepare and admit access requests | Support contextually eligible subject selection, justification and independent authorized admission of identifiable requests. | Request intent, participant and interaction references, justification, actor and applicable authority. | Prepared or admitted request, admission evidence or rejection. | CAP-04.03; access-requests |
| F-37 | F-08 | Record authorized access decisions | Support accountable authorized decisions on admitted requests and retain their distinct meanings. | Request, resolved subject, sufficient documented justification, authority and decision input. | Attributable accepted decision or refusal of invalid action. | CAP-04.04; access-decisions |
| F-38 | F-08 | Maintain authorized access | Maintain canonical access state and provenance according to effective authorized decisions and lifecycle conditions. | Authorized decisions, existing access, time and applicable lifecycle conditions. | Effective or non-effective authorized access, revisions and retained decision evidence. | CAP-05.01–02; access-decisions |
| F-39 | F-08 | Review continuing access justification | Assess continuing relevance of access and known independent bases; identify review needs without implicit revocation. | Authorized access, basis changes, evidence and review input. | Review findings and proposals for reaffirmation, change or withdrawal. | CAP-03.03, CAP-04.05 |
| F-40 | F-08 | Provide authorized access information | Provide scoped request, decision and permission state and history without changing it. | Selection criteria, actor, visibility conditions and existing access information. | Authorized list or detail, provenance and current state, or access refusal. | CAP-04.03–05, CAP-05.02; access-requests, policy-export |
| F-41 | F-09 | Derive required policy | Determine required semantic permissions for the selected scope from effective authorized access with available realization knowledge. | Effective access, interaction semantics, evaluation conditions, resource addresses and applicability. | Required policy, identities, provenance, readiness and unresolved prerequisites. | CAP-05.03; policy-export |
| F-42 | F-09 | Export required policy | Provide an authorized representation of the selected required policy preserving semantic information and readiness. | Selected required policy, export authority and representation criteria. | Authorized required-policy representation with provenance and evaluation context. | CAP-05.03; policy-export |
| F-43 | F-11 | Compare policy coverage | Compare comparable required and effective configured permissions within applicable scope and time. | Required policy, effective configured coverage, comparability conditions. | Matching, missing, excess or incomparable coverage. | CAP-10.01 |
| F-44 | F-11 | Review policy discrepancies | Support accountable assessment and disposition of discrepancies and evidence gaps without conferring change authority. | Comparison findings, additional knowledge and review input. | Review rationale, selected correction intent or unresolved findings. | CAP-10.02 |
| F-45 | F-11 | Reassess policy realization | Independently reassess configured policy using fresh technical evidence after relevant changes, reusing acquisition, normalization, interpretation and comparison. | Scope, required policy, fresh source-qualified evidence and applicability. | Independent conformity assessment or explicit evidence limitation. | CAP-10.04; OS-02/07 |
| F-46 | F-12 | Prepare policy changes | Prepare targeted justified changes, preserve unaffected permissions and expose unresolved applicability or prerequisites. | Authorized change intent where applicable, required and configured coverage, applicability and constraints. | Prepared change instructions and readiness findings. | CAP-10.03 |
| F-47 | F-12 | Execute controlled policy changes | Support authorized direct or delegated execution within scope and retain attributable operation outcomes. | Prepared changes, execution authority, applicable preconditions and external outcomes. | Execution result, partial or failed outcomes and attributable evidence. | CAP-10.04 |
| F-48 | F-13 | Investigate connectivity | Explain selected communications and known related domain and technical facts without conflating their meanings. | Selected communication or scope, knowledge, access and technical evidence. | Qualified connectivity explanation, multiple associations and gaps. | CAP-08.01; OS-04/06 |
| F-49 | F-13 | Assess connectivity impact | Assess potential effects of proposed changes on known dependencies and criticality without simulating network behavior. | Proposed change, selected scope, known dependencies and evidence. | Potential impact, criticality and uncertainty findings. | CAP-08.02; OS-06 |
| F-50 | F-13 | Reconstruct historical connectivity | Reconstruct and compare known historical states within available temporal coverage. | Selected scope and time, retained domain and policy history and source evidence. | Qualified historical connectivity states and differences. | CAP-08.03 |

## Significant functional relationships

The following identifies material information exchanged (producer → consumer) and reuse. A uses dependency points from consumer to provider; the table below intentionally uses information-flow direction instead. Flows are logical, not mandatory processing sequences or software calls.

| Producer | Information / result | Consumer |
|---|---|---|
| F-17–20 | Accepted identities, domain relations, current and historical knowledge | F-21, F-06, F-34, F-36–39, F-41, F-10, F-48–50 |
| F-26, F-24, F-25 | Resolved actor, grants and action-specific admission/visibility | All protected actions, particularly F-35–37, F-40, F-42, F-33, F-46–47 |
| F-27 | Acquired assertions and original artifacts with source context | F-28, F-29; F-34 when proposing domain corrections |
| F-28 | Retained originals and provenance | F-29, F-45, F-48–50 when useful |
| F-29 | Normalized source assertions | F-30, F-31–32 where suitable, F-06, F-48–50 |
| F-30 | Interpreted effective configured permissions | F-31–32 where suitable, F-43, F-45, F-46, F-48–50 |
| F-31–32 | Selected or derived semantic communication sets | F-33, F-06, F-48; further set work |
| F-06 | Associations, missing or conflicting knowledge | F-34, F-48, F-36 where applicable |
| F-34, F-35 | Proposals, review dispositions and authorized accepted changes | F-01 (incorporation), F-06 (repeat recognition), external stewards |
| F-36, F-37 | Requests and accountable decisions | F-38, F-40, F-15 |
| F-19, F-38 | Changes in justification and authorized access state | F-39, F-41, F-21–23, F-48–50 |
| F-39, F-44, F-49 | Review findings and potential correction intent | Relevant authorized knowledge, access or policy actions; no automatic authorization |
| F-41, F-10 | Required policy and applicability | F-42, F-43, F-45, F-46 |
| F-43, F-44 | Comparable coverage findings and review rationale | F-46 where authorized, F-48, F-14; F-16 only for proposed exception disposition |
| F-46 | Prepared changes and unresolved prerequisites | F-47 or independent external application |
| F-47 or external executor | Attributable operation outcomes and scope needing reassessment | F-15, F-45 (context, not proof of conformity) |
| F-45 | Independently reassessed coverage and evidence limitations | F-23, F-44, F-48, F-14; F-16 only for proposed exception review |
| F-48–50 | Explanations, dependency, impact and historical findings | F-21, F-39, F-44, F-14 |
| Material domain actions and decisions | Attributable facts and authority evidence | F-15 |
| F-16 (PROPOSED) | Separately approved preservation constraints and exception status | F-44, F-46, F-23 where applicable (conditional contributions only) |

Shared constituent work: F-35 incorporates accepted knowledge using F-01 rather than redefining catalogue maintenance; F-21 reuses dependency/impact analysis F-48–49; F-22 coordinates, but does not duplicate, authorized catalogue, access and policy actions; F-45 reuses F-27, F-29, F-30 and F-43 as constituent contributions, and F-28 where applicable. These contributions do not change the primary parent of shared functions. F-25 is reused for different protected actions without merging their authority criteria. F-14 consumes analytical results and does not own their derivation. No mandatory recognition, authorization or enrichment stage is imposed on set composition/export.

## Boundary and scenario coverage

This is a coarse reverse-coverage review, not exhaustive interaction or requirement elaboration.

| System Context role | Principal functional exchange coverage |
|---|---|
| EA-01/02 | F-01, F-02, F-34–35, F-40, F-48–49: knowledge contributions, review questions and status, dependency and access information |
| EA-03 | F-19, F-34–35, F-39–40, F-48–49: applicable business/technical context, justification and findings |
| EA-04 | F-36, F-40: request and outcome information |
| EA-05 | F-25, F-35, F-37, F-44, F-46–47: distinct authorized dispositions and change decisions; F-16 conditional |
| EA-06/07 | F-04–05, F-09–14: supplied evidence, communication sets, policy, analysis, authorized operations and reports; F-16 conditional |
| EA-08 | F-03, F-27, F-15: authority, source information and accountability |
| ES-01/02/03/07 | F-27: supported receipt or acquisition of domain assertions, configuration, traffic observations or existing external test evidence; provider selection and initiation remain open |
| ES-04/05 | F-46–47: prepared or authorized changes and attributable outcomes; F-45 via independent fresh evidence (ES-02 where applicable) |
| ES-06 | Equivalent authorized domain actions and results through the relevant functions, not a separate integration capability |

| Operational scenario | Principal function coverage |
|---|---|
| OS-01 Existing infrastructure onboarding | F-01, F-04–07, F-11, F-13 |
| OS-02 Transition to justified enforcement | F-04, F-08–12, F-15; F-16 and exception-specific contributions conditional |
| OS-03 Distributed recognition and justification | F-01, F-03, F-06–08, F-15 |
| OS-04 Resource-scoped connectivity management | F-01–03, F-08–09, F-13 |
| OS-05 Independent communication-set reuse | F-04–07; F-05 independent of recognition and traffic authorization |
| OS-06 Explain communication and removal consequences | F-01, F-04, F-06, F-08–11, F-13–14 |
| OS-07 Maintain justified access and conformity | F-01–04, F-08–15; F-16 conditional |

All CAP groups have a candidate function association in the catalog; individual L2 capabilities are represented directly or through explicit ranges and constituent work. CAP-10.05 remains conditional. Coverage is at the chosen depth and requires independent semantic review, particularly CAP-01.05, CAP-03.03, CAP-06.01–06, CAP-07.02 and CAP-10.01–05. No coverage claim is made for implementation.

## Accepted obligations and constraints

The [domain baseline](../domain.md) and accepted [OpenSpec specifications](../../openspec/specs/) remain authoritative. The following reverse mapping identifies functional responsibility and material constraints, not a replacement specification.

| Accepted obligation area | Candidate functions and disposition |
|---|---|
| Domain D-01–05, including N2 directed-interaction uniqueness and immutable revisions | F-17–18: stable identities independent of address realization; logical endpoint and placement identities, one interaction per directed pair within a profile. Exact invariants remain in the domain baseline. |
| Domain D-06, D-09 | F-19, F-36–39: needs do not grant access or implicitly revoke existing permissions; exact subject semantics and historical identity remain distinct from changing realization and additional bases. |
| Domain D-07, D-13; access-requests | F-25–26, F-36, F-40: source-only request admission; immutable exact subject and Need reference; separate distinct requests; authorized read/list and preserved request truth. Responsibility is not authority. |
| Domain D-08; access-decisions | F-25, F-37–38: independently authorized terminal decision; DENIED neither creates a Rule nor revokes another effective allowance; one canonical Rule per exact subject, preserving all evidence and original provenance. |
| Domain D-10–12; policy-export | F-25, F-40–42: both resource scopes required for selected rule export/inspection; only effective authorized Rules generate effective rows; inactive rules remain inspectable as authorized; missing addresses retain identity and yield INCOMPLETE, not executable permits. One coherent evaluation snapshot and time; faithful JSON/CSV parity and provenance remain required by the accepted specification. |
| access-requests-web-ui | F-36–37, F-40, F-25–26: existing request creation, list/detail, decision and trusted credential behavior remain supported. Route, UX, pagination, confirmation, token handling and real-backend verification details are retained in the accepted specification; deeper channel/behavior analysis deferred until that consumer needs it. |
| local-dev-runtime | F-26, F-25 and applicable domain functions: trusted server-resolved actor and grants, local credential boundaries and reproducible initialized demo facts remain obligations. Runtime launcher, loopback restrictions and verification belong to existing implementation/operating requirements, not additional target product capabilities; deferred here without relaxing them. |

Material conflicts: target Vision permits technical justification without mandatory business context, while accepted access-requests currently requires a Need reference and accepted policy-export retains Need provenance. F-36–42 must satisfy the current obligations until an explicit accepted change; target flexibility is conditional for consumers depending on that change. Target authority detail remains open, while current source-only admission, independent decision authority and both-scope export are effective. Do not treat either as resolved by this model. Target access lifecycle beyond currently specified behavior requires further analysis and accepted requirements before implementation.

Preserve distinct meanings of needs, requests, decisions, authorized access, required policy, configured permissions, observations, external test evidence and proposed exceptions. Recognition is not authorization. Normalization preserves source assertion semantics, interpretation derives coverage, and reconciliation compares comparable coverage; neither technical equivalence nor operation success establishes actual reachability. F-45 must use independent fresh evidence, regardless of executor. Proposed exceptions do not alter required authorized policy, restore withdrawn or expired access, or hide excess relative to required policy; preserve independent authorized coverage and mandatory restrictions. External actors establish justifications and make authorized decisions; the system supports, validates and records these within scope.

## Open questions and sufficiency

- Review granularity and overlaps, especially the separation of F-01/F-07, F-08/F-09, F-11/F-12, F-13/F-14, and F-02 as a coordinating function. Verify whether shared constituent contributions cover the parent responsibility without duplicating functions.
- Clarify actor, action, data and scope authority, separation of duties and sufficiency of justification; reconcile target optional business context through a separate accepted change where needed.
- Establish source freshness ownership, acquisition initiation, source quality/precedence, retention and available historical coverage; no autonomous polling commitment.
- Elaborate applicability, comparability, change prerequisites, partial execution and independent reassessment only for a selected consumer. Specific report needs remain open.
- Conditional exception scope and its lifecycle, authority, validity and exit evidence remain pending joint product acceptance.
- L3 is not proposed now. This model is for upper-level functional review and selection of a bounded analytical slice. Detailed use cases, domain invariants, requirements and design need subsequent focused work. Material conflicts block dependent consumers until resolved.

## Basis

[Product Vision, Stakeholder Needs and Scope](../product/vision.md), [Product Goals](../product/goals.md), [Capability Map](../product/capability-map.md), [Operational Scenarios](../product/operational-scenarios.md), [System Context](system-context.md), [domain baseline](../domain.md), [OpenSpec](../../openspec/specs/), [Functional Model contract](../engineering/contracts/functional-model.md). Review acceptance of System Context in PR #192 and the Functional Model contract in PR #193. Existing accepted obligations and independent product scope decisions remain effective.
