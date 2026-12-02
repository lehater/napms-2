# NAPMS-2 — System Context v0.1

**Status:** PROPOSED — target model for owner review, not an implementation inventory, accepted system requirements or release scope. Contract: [System Context v0.1](../engineering/contracts/system-context.md). Source baseline: [3b6b70bd](https://github.com/lehater/napms-2/commit/3b6b70bd794c03c13950ed73712365f1fbd4a23a). The transitional-permission scope extension and CAP-10.05 remain proposed pending joint product acceptance.

## System of Interest and Boundary

NAPMS-2 is the software system for managing justified network connectivity in an organization's infrastructure. It relates connectivity-relevant knowledge, communication needs and justification, authorized decisions, required network policy and evidence of technical realization.

| Concern | NAPMS-2 responsibility | External responsibility |
|---|---|---|
| Resources, applications and business context | Maintain connectivity-relevant knowledge and coordinate connectivity-related retirement | Operate, deploy and retire infrastructure and applications; conduct business processes |
| Communication needs and access | Manage needs, requests and authorized decisions; enforce applicable domain authority and invariants | Establish and justify needs; assign responsibility and make authorized decisions |
| Network policy | Maintain authorized access, derive required policy, determine applicable unordered enforcement devices/points and local traffic directions, reconcile comparable coverage, prepare changes and support controlled direct or delegated execution. PROPOSED: govern the lifecycle of scoped transitional exceptions, their preservation constraints, replacement and retirement; distinguish excess relative to required policy from exception disposition | Provide actual technical enforcement; make authorized exception and change decisions and perform externally assigned execution |
| Technical evidence | Acquire or receive, preserve, normalize, interpret and assess source-qualified information | Produce configuration, traffic observations and external test evidence |
| Analysis and accountability | Explain known dependencies, assess comparable policy coverage and retain relevant attributable history | Supply knowledge and evidence, assess operational risk and take authorized action |

The organization and operational infrastructure are the wider environment. Managed resources, deployed components and actual communications are subjects of knowledge, not necessarily direct participants. The physical enforcement and actual behavior of the network remain external even when NAPMS-2 directly initiates a supported authorized change. General asset, business process, IAM, network monitoring and integration management, independent path/reachability computation and active reachability testing remain outside scope as defined in the [Vision](../product/vision.md).

## External Participants and Interactions

The catalog identifies logical roles, not concrete integrations, IAM roles or a permission matrix. One person or system can play multiple roles. Inbound and outbound are relative to NAPMS-2; all exchanges are subject to applicable authority and supported scope. External clients may act in equivalent authorized domain roles. Information exchange can be initiated by either side as applicable.

| ID / role | Responsibility | Inbound information | Outbound information | Basis |
|---|---|---|---|---|
| EA-01 Resource and Deployment Steward | Contribute and maintain resource and placement knowledge | Identities, addresses, placements, responsibility, lifecycle, attributable recognition/enrichment contributions and review responses | Known resources, dependencies, reviewable knowledge and access questions, unresolved ownership/conflicts, access state and retirement findings | CAP-01, CAP-02, CAP-07; OS-01, OS-03, OS-04, OS-06 |
| EA-02 Communication Profile Steward | Maintain reusable application/service communication descriptions | Profiles, roles, directed interactions, revisions, attributable recognition/enrichment contributions and review responses | Existing descriptions, associated placements, reviewable knowledge and access questions, gaps, unresolved ownership/conflicts and review status | CAP-02, CAP-07; OS-01, OS-03, OS-05 |
| EA-03 Business or Technical Need Owner | Establish and review communication purpose and necessity, including applicable business process context | Business process and dependency context where applicable, needs, justification, criticality, relevance and attributable review responses | Related communications, reviewable knowledge and access questions, unresolved gaps/conflicts, access state, dependencies and impact findings | CAP-03, CAP-07, CAP-08; OS-03, OS-06, OS-07 |
| EA-04 Access Requester | Initiate justified access lifecycle requests | Establish/change/withdrawal requests, supporting justification | Request state, decisions and known realization status | CAP-04, CAP-05; OS-04, OS-07 |
| EA-05 Authorized Decision Maker | Make distinct decisions within applicable granted authority | Access decisions, authorized knowledge enrichment dispositions, technical change decisions and, PROPOSED, separately authorized scoped exception approval, review and exit decisions | Requests, reviewable enrichment proposals, contributions, unresolved conflicts/ownership, grounds, evidence, applicable policy, discrepancies and decision history; PROPOSED: exception scope, validity and preservation constraints, excess and exception disposition separately, replacement/retirement status and independent exit evidence | CAP-04, CAP-05, CAP-07, CAP-10; OS-02, OS-03, OS-07 |
| EA-06 Network Policy Operator | Prepare, perform and assess authorized policy operations; create and reuse communication sets | Configuration or other evidence, manually described or imported communication fragments, selected sets and composition/transformation/export criteria, operation requests and results | Reusable sets and neutral or supported platform-specific exports, required policy, applicable enforcement targets/directions, discrepancies, prepared changes and reassessment results; PROPOSED: approved exception preservation constraints, distinct excess/disposition, replacement/retirement status and independent exit evidence | CAP-06, CAP-09, CAP-10; OS-01, OS-02, OS-05, OS-07 |
| EA-07 Network or Security Analyst | Investigate, create, compose, interpret and reuse connectivity information | Analysis criteria, manually described or imported communication fragments, selected sets and composition/transformation/export criteria, evidence, enrichment proposals | Reusable sets and neutral or supported platform-specific exports, comparisons, explanations, dependency and historical findings, uncertainty and reports | CAP-06–CAP-08, CAP-11; OS-05, OS-06 |
| EA-08 Authority or Source Administrator | Maintain applicable domain authority or trusted sources | Authority assignments, source descriptions and review input | Authority and source information, quality issues and relevant audit history | CAP-04, CAP-06, CAP-11; OS-01, OS-04 |
| ES-01 Domain Knowledge Provider | Supply connectivity-relevant external domain assertions | Resource, application, address, placement, affiliation and responsibility information | Acquisition requests where supported | CAP-01–CAP-03, CAP-06.01; OS-01 |
| ES-02 Configuration Evidence Provider | Supply source-qualified configuration evidence | Configurations, provenance, scope, acquisition context and available time/coverage information | Acquisition requests where supported | CAP-06.01–CAP-06.04, CAP-10; OS-01, OS-07 |
| ES-03 Traffic Evidence Provider | Supply observations of network communications | Observations, source, observation period and coverage limitations | Acquisition requests where supported | CAP-06, CAP-08; OS-01, OS-02 |
| ES-04 Network Enforcement System | Enforce actual technical policy; receive direct controlled changes where supported | Operation outcome and applicable state information; configuration evidence through ES-02 | Authorized technical changes and associated operation requests where direct execution is supported | CAP-09, CAP-10.03, CAP-10.04; OS-02, OS-07 |
| ES-05 External Change Executor | Execute externally delegated authorized technical changes | Attributable execution outcomes | Prepared and authorized change instructions with applicable scope | CAP-10.03, CAP-10.04; OS-02, OS-07 |
| ES-06 External Domain Client | Consume or contribute through the same authorized domain abilities as users | Domain operation requests, data or decisions within authority | Domain knowledge, policy, sets, analysis, status, reports and operation results within authority | Vision external-use principle; CAP-01–CAP-11 as applicable |
| ES-07 External Test Evidence Provider | Supply results of independently performed external connectivity checks | Test results, context, scope, provenance and limitations | Requests for existing results where supported; no active test orchestration commitment | Vision connectivity analysis scope; CAP-06, CAP-08; OS-06 |

Knowledge enrichment dispositions and access decisions are distinct; review questions and responses do not imply mandatory assignment or bilateral approval. Communication set creation, composition, reuse and export are independent of domain recognition and traffic authorization, subject to applicable read/export and other action authority and the prerequisites of the operation. Common query and command exchanges are implicit in the applicable roles. Users may supply information manually or via artifacts; source roles describe direct machine exchanges where supported. For example, an enforcement device may also play ES-02 and ES-03, but a backup repository may be the immediate ES-02 provider instead. Preserve the distinction between original source, intermediary and submitting actor. The identity of a source role does not establish authority or trust in its assertions.

## Context Diagram

The diagram groups human roles for readability. Arrows label the main information exchanged, not execution order or protocol. The catalog is the detailed reference; acquisition requests to evidence providers are omitted in the overview.

```mermaid
flowchart TB
    H["Human actors · EA-01–08"]
    N["NAPMS-2<br/>System of Interest"]
    K["ES-01 · Domain knowledge provider"]
    C["ES-02 · Configuration evidence provider"]
    T["ES-03 · Traffic evidence provider"]
    V["ES-07 · External test evidence provider"]
    E["ES-04 · Network enforcement system"]
    X["ES-05 · External change executor"]
    D["ES-06 · External domain client"]
    H <-->|"Knowledge, decisions, requests, results"| N
    K -->|"Domain assertions"| N
    C -->|"Configuration evidence"| N
    T -->|"Traffic observations"| N
    V -->|"External test results"| N
    N <-->|"Controlled changes, operation outcomes"| E
    N <-->|"Delegated changes, execution outcomes"| X
    N <-->|"Authorized domain operations and results"| D
```

## Constraints and Open Questions

- Preserve the distinct meanings of declared needs, requests, authorized access, required policy, configured permissions, observed communications, external test results and transitional exceptions. Technical equivalence does not imply semantic equivalence. Transitional exceptions remain proposed; they do not authorize underlying communications.
- Responsibility, data visibility, authority to act, authority to authorize access, exception approval and technical execution authority are distinct. Actor roles are not access grants. Exact authority allocation and separation of duties remain open.
- Configuration and observations are evidence limited by source, scope, time and coverage. Execution success is not confirmation of policy conformity; reassessment uses fresh independent evidence regardless of executor. Neither conformity nor observations establish end-to-end reachability.
- Initial useful delivery may be read-only towards devices and support external application of prepared changes. Direct device writes remain a target ability, not a prerequisite or selected release commitment. External catalogues are optional for basic use. The single non-conflicting address-space assumption in Vision applies.
- Source freshness ownership and acquisition initiation remain open. Provider formats, source precedence, evidence retention, supported test evidence, operating constraints and production identity integration require further analysis.
- EA-01 and EA-08 combine related responsibilities as in Vision. Split roles only when different interaction goals or authority boundaries warrant it. EA-03 explicitly includes technical needs; EA-05 groups decision makers without equating their authorities. ES-07 is a proposed logical role, not a requirement for a new testing system.
- Select an initial analysis/delivery slice separately. A full AS-IS assessment is not required for this target model.

## Basis and follow-up

Inputs: [Product Vision, Stakeholder Needs and Scope](../product/vision.md), [Product Goals](../product/goals.md), [Capability Map](../product/capability-map.md), [Operational Scenarios](../product/operational-scenarios.md), [Engineering Profile](../engineering/README.md).

All seven operational scenarios inform this shallow target model; the catalog references representative scenarios, not a complete traceability matrix. Detailed interactions and completeness should be reviewed for the selected slice before deriving obligations. Existing OpenSpec and domain obligations remain in force until explicitly changed. This model does not define internal functions, domain entities, implementation architecture or interfaces.
