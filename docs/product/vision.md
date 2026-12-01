# NAPMS-2 — Product Vision

**Status:** PROPOSED — target scope agreed with the owner on 2026-12-01; final document review and acceptance pending. Contract: [Product Vision v0.1](../../engineering/contracts/product-vision.md).

## Vision Statement

NAPMS-2 manages justified network connectivity in an organization's infrastructure. It connects business and technical intent, authorized access decisions and technical evidence throughout the lifecycle of access, from establishing its justification to realizing and assessing the required network policy.

The intended change is to replace fragmented communication descriptions, approvals and technical rules with a coherent, explainable view of which access is needed and authorized, why, how it is configured and observed, and where knowledge or policy requires correction.

## Target Users

These are product roles, not an IAM or organizational model. One person may perform several roles subject to the applicable authority.

| User | Context and need |
|---|---|
| Resource and deployment steward | Maintains reliable knowledge of resources, network endpoints, addresses, placements and responsible parties. |
| Communication profile steward | Describes and maintains reusable directed application-component interactions independently of deployments and addresses. |
| Business process or need owner | Records why communication is needed, its business criticality and continuing relevance. |
| Access requester | Initiates justified requests to establish, change or withdraw access within their authority. |
| Authorized decision maker | Evaluates access and its justification, makes authorized decisions and reviews continuing relevance. |
| Network policy operator | Obtains required policy, investigates discrepancies, prepares and performs authorized technical changes and verifies policy realization. |
| Network or security analyst | Investigates connectivity, interprets technical evidence, identifies knowledge gaps and assesses the impact of changes. |
| Authority or source administrator | Maintains applicable domain authority and trusted knowledge or evidence sources and investigates data quality issues. |

The target organization is assumed to have distributed responsibility for resources, applications, business processes and network access. Role allocation, scale, operating constraints and actual user outcomes remain to be validated.

## Problem and Needs

Declared business or technical intent, authorization, configured access and observed traffic are distinct facts. Treating them as interchangeable obscures the origin and continuing justification of access, creates dependence on changing addresses and makes existing infrastructure difficult to onboard or reconcile.

| Need | Beneficiary and purpose |
|---|---|
| Maintain stable resource, deployment and communication knowledge | Stewards, requesters and operators; preserve the meaning of access despite address changes or missing data and reuse profiles across deployments. |
| Understand business dependencies and continuing justification | Process owners and decision makers; identify affected processes, criticality and access whose basis needs review. |
| Govern access throughout its lifecycle | Requesters and decision makers; establish, review, change and withdraw access through authorized decisions, including time-limited permissions. |
| Establish trustworthy knowledge from incomplete or conflicting sources | Stewards and analysts; normalize connectivity-relevant information from different sources, recognize its domain context and incrementally enrich incomplete knowledge while distinguishing source assertions from accepted domain facts. |
| Obtain an explainable required policy | Operators and authorized users; understand what is authorized, why, for which evaluation time and with what completeness. |
| Investigate connectivity in both domain and technical terms | Responsible parties and analysts; inventory communications, explain specific traffic and distinguish what is needed, authorized, configured and observed. |
| Assess and realize required policy | Operators and analysts; locate applicable enforcement targets, compare required and configured permissions, prepare and execute authorized corrections and independently reassess the result. |
| Understand impact, history and accountability | Responsible parties, decision makers, operators and analysts; identify potentially affected communications and business processes, reconstruct known historical states and audit actions and decisions. |
| Exchange connectivity knowledge and operations with enterprise systems | Administrators and operators; reuse trusted sources and external processes without requiring external catalogues for basic product use. |

## Expected Value

- Reuse stable communication knowledge across deployments instead of repeatedly defining access solely by IP address.
- Explain access through its subject, justification, authority and decision history, and identify access that requires review.
- Onboard existing infrastructure and externally supplied communication proposals incrementally using normalized information, domain recognition and authorized review, exposing rather than inventing missing knowledge.
- Provide actionable vendor-neutral and target-specific required policy with explicit uncertainty and address incompleteness.
- Distinguish intended policy from configured permissions and observed communications; reduce unexplained discrepancies through controlled correction and independent policy reassessment.
- Understand known connectivity dependencies and historical changes, supporting accountable decisions and more informed change planning.

These are expected outcomes, not measured benefits, guarantees of security or reachability, or claims of implementation readiness.

## Product Concept

NAPMS-2 combines connectivity knowledge, business- and technically justified access governance informed by external information, policy realization and connectivity analysis. Its responsibility is limited to justified network connectivity and the knowledge and operations necessary to manage it.

### Target product scope — IN SCOPE

| Area | Conceptual responsibility |
|---|---|
| Resource and application knowledge | Maintain stable resources, endpoints and their address realization; reusable application communication profiles, component roles, directed interactions and their evolution; component placements; relevant location, affiliation, responsibility and history. Maintain only knowledge needed for connectivity management. |
| Business connectivity | Maintain business processes, communication needs, criticality, dependencies, continuing relevance and history as they relate to connectivity. Identify access whose justification needs review. |
| Authority and access governance | Manage domain-specific authority and distinguish responsibility, authority to act, access decisions and permitted traffic. Support justified requests, authorized decisions, review, modification, expiry and controlled withdrawal of previously authorized access. Support time-limited and indefinite permissions and retain relevant authority, decision and justification history. |
| Desired policy | Maintain canonical authorized access and provide explainable current or selected vendor-neutral required policy, including participant identities, traffic semantics, known addresses or explicit incompleteness, provenance and consistent evaluation time. |
| External information management | Obtain and register connectivity-relevant technical evidence, catalogue facts, communication proposals, requests, decisions and other relevant information from supported external sources or supplied artifacts, independently of source, vendor and format. Normalize them into appropriate internal representations with explicit semantic type, provenance, time, coverage, uncertainty and data quality. Retain original artifacts for verification and reinterpretation under retention policies independent of normalized records. |
| Domain recognition and enrichment | Relate normalized connectivity-relevant information to existing domain entities and relationships, including resources, application or infrastructure service profiles, components, placements and directed interactions, and business context where applicable. Identify full, partial, ambiguous or unresolved associations and missing or conflicting knowledge; support incremental, accountable enrichment and candidates for access requests or policy review. Recognition and enrichment do not themselves authorize access. |
| Connectivity investigation | Inventory communications within an authorized domain scope and explain individual technical communications (Traffic Checker) using available current and historical domain knowledge, decisions and evidence. Use externally supplied reachability test results as evidence where available. |
| Enforcement applicability and target policy | Maintain relevant knowledge of network enforcement devices, policy enforcement points and their relation to network areas. For each required communication, determine an unordered set of relevant devices, enforcement points on those devices and applicable traffic directions from available knowledge, distinguishing established applicability, candidates and unresolved applicability. Derive required policy for the applicable locations and directions and prepare semantically faithful vendor-specific representations. |
| Policy comparison and correction | Compare applicable required policy with interpreted configured permissions and relevant traffic evidence, preserving their distinct meanings. Identify matching, missing, excess or incomparable configured permissions; support review of discrepancies and prepare applicable technical additions, modifications or removals with assessment of their consistency with required policy. |
| Controlled policy execution and verification | Support authorized direct or externally delegated changes to network access configuration, assess applicability before execution, retain operation outcomes and independently reassess configured policy using new technical evidence. Distinguish operation success from verified policy conformity. |
| Impact, history, audit and reporting | Assess potential effects of changes on known communications, policies, resources and business dependencies; reconstruct and compare known historical states within available evidence; audit actions and decisions, report connectivity and reveal knowledge quality issues and uncertainty. |
| External knowledge and process integration | Exchange relevant knowledge and evidence, authority information, access requests and decisions, and policy change or verification results with external sources and consumers. Support integration with catalogues, business repositories, identity providers, approval and change systems, equipment and collectors without making external catalogues or processes mandatory for basic use. Maintain source provenance, authority, freshness and completeness; expose conflicting knowledge. |

### Product principles and distinctions

- BusinessProcess and ConnectivityNeed are optional business context in the target product, including at the point of authorization. Business needs, technical or operational necessities, technical evidence or other justified initiatives may originate access proposals. Proposals may be progressively enriched. Granting access requires an adequately resolved domain subject (identifiable participating resources, application or infrastructure service context, relevant component roles and placements, and directed interaction semantics), identifiable provenance, sufficient documented justification and an authorized decision. Business context is required when it constitutes the basis of the requested access; infrastructure or other technical access does not require an artificial business process or business approval. Missing applicable context remains visible. Optional business context requires a subsequent explicitly agreed change to the current access-requests specification, which requires a Need reference; until then, existing specification obligations remain in force.
- A need is not a permission; responsibility is not authority; permission to request or decide access is distinct from authority to read policy or execute network changes. Rejection of a new request does not revoke existing access or imply a technical DENY. Incomplete addresses do not invalidate authorization. Incomplete technical materialization preserves authorization but unresolved material prerequisites prevent treating the affected policy as ready for execution.
- Changing or terminating one business need does not itself revoke a permission that may have another valid basis. Review and controlled access lifecycle decisions determine the desired policy. Withdrawal of authorization and actual removal of configured access are separate results.
- Source-native artifacts and normalized records have independent retention policies. Expiry of an original artifact does not by itself delete its retained normalized evidence or information; provenance and the limits of subsequent verification remain visible. Exact retention periods belong to later requirements and operating constraints.
- Normalization preserves the meaning of the source assertion; equivalent address, protocol and port semantics may describe configured permissions, observed traffic or proposed communications, without making those facts interchangeable. Domain recognition establishes associations with known entities and relationships; unresolved or ambiguous associations may be progressively enriched through accountable review. Neither normalization nor recognition nor technical observation confers permission. Conflicting source facts do not unconditionally overwrite accepted domain knowledge, and proposals or recognized communications do not directly create authorized rules.
- Configured permissions and observed traffic have different meanings. A configuration snapshot is evidence of configured state within its scope and time, not proof of end-to-end reachability. Observed traffic is not proof of authorization; absence of observed traffic is not proof of denial. Comparisons respect evidence type, scope, time, coverage and uncertainty; incomparable cases remain explicit. Missing or incomparable evidence and unresolved applicability must not be represented as a confirmed discrepancy warranting technical correction.
- Domain recognition and policy reconciliation answer distinct questions: whether information can be associated with known domain entities, and whether comparable configured permissions conform to required policy. A recognized communication may lack authorization; technical comparison can establish conformity or discrepancy without full business context. A successful round trip from required policy to configuration and independent read-back should preserve the full semantics of the applied required policy within the managed scope when the evidence is complete, comparable and unchanged by other operations. This is not a guarantee of identical rule syntax, unique domain recognition or conformity of unmanaged configuration. A discrepancy may call for revising desired policy, correcting technical realization or clarifying knowledge. It does not by itself determine which action is appropriate or authorize a change. Enforcement applicability identifies relevant devices, enforcement points and local traffic directions without determining their traversal order or establishing a traffic path. Even confirmed policy conformity at these locations is not proof of end-to-end reachability. Successful execution is not proof of policy conformity; reassessment uses fresh evidence independently of the execution result.

### Target product boundaries — OUT OF SCOPE

| Excluded responsibility | Boundary |
|---|---|
| General infrastructure and application management | Universal CMDB, IT asset lifecycle, application installation and deployment orchestration; only connectivity-relevant knowledge is managed. |
| General business management | Business process modeling or execution platforms and enterprise-wide business architecture management. |
| General identity and workflow management | Corporate identity lifecycle and universal IAM, generic business workflow or arbitrary request approval engines; domain authority and connectivity-specific governance remain in scope. |
| Network reachability computation and testing | Independent computation of end-to-end network reachability, determination of ordered traffic paths through devices and enforcement points, full topology discovery or modeling, route computation and active reachability testing. External test evidence and determination of unordered enforcement locations and applicable local traffic directions based on available knowledge remain in scope. These exclusions reflect substantial complexity and cost; reconsider only if demonstrated product demand, value and acceptable cost justify expanding scope. |
| General network and security operations | Arbitrary device configuration management, general infrastructure availability or performance monitoring, SIEM and IDS/IPS. Autonomous correction without established authorization is excluded. Connectivity-related evidence intake, policy execution and verification remain in scope. |
| General enterprise analysis and integration | Enterprise-wide risk assessment, network failure or behavior simulation, universal BI, general integration platforms and enterprise master-data management. |

### Scope decisions and remaining uncertainties

Q1 (access lifecycle), Q2 (connectivity analysis and integration) and Q3 (policy realization) are resolved by the scope above, together with the additional catalogue, business-context, evidence retention and enrichment boundaries. No material target scope decision is deliberately deferred. Independent reachability computation, ordered traffic path determination, route computation and active reachability testing are explicitly excluded, not uncommitted delivery items within the agreed scope.

Detailed authorization and discrepancy disposition processes, source precedence, evidence retention periods, supported providers, integration contracts, historical coverage, operational constraints and measurable goals require later analysis. These are elaboration and delivery decisions, not commitments to specific implementation choices. Historical NAPMS-1 proposals inform the scope but do not override the agreed NAPMS-2 product intent or accepted specifications.

### Delivery planning

The immediate goal is a useful, verifiable working increment. Backend and HTTP API may be sufficient for the next delivery without a mandatory full frontend. Production deployment, production IAM integration, operating requirements, delivery goals, release scope, sequence and acceptance evidence belong to subsequent planning and the [Product Roadmap](roadmap.md). Server-side authorization, domain invariants and end-to-end verification remain necessary.

Target scope is not a claim of implementation or a commitment to the next release. Existing OpenSpec and [domain obligations](../domain.md) remain effective until explicitly changed through the established workflow. The [Capability Map](capability-map.md) represents proposed target abilities; the Roadmap retains historical planning classifications until separately revised after acceptance and assessment.

### Basis

- [Previous Product Vision and Roadmap](https://github.com/lehater/napms-2/blob/b3feecdb4c02ce40f6fdb2a1d645e5a6ed84611a/docs/product/roadmap.md) and [historical product foundation](../product.md).
- [Historical Capability Map](https://github.com/lehater/napms-2/blob/83bc977e150a2da1b474ecf2d2c5becc4e6c2772/docs/product/capability-map.md) and [User Journeys](../research/user-journeys.md): prior accepted, candidate and out-of-plan distinctions; historical scenarios are not automatic commitments.
- [NAPMS-1 strategic capabilities](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/strategic/capabilities.yaml).
- [Engineering Profile](../../engineering/README.md) and [PR #183 disposition](https://github.com/lehater/napms-2/pull/183#issuecomment-7307210143).
- Owner clarifications and scope agreement on 2026-12-01, recorded in [PR #184](https://github.com/lehater/napms-2/pull/184).
