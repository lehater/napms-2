# NAPMS-2 Capability Assessment (AS-IS)

**Status:** PROPOSED — shallow product-wide assessment for review, not a delivery commitment.  
**Date:** 2026-12-02. **NAPMS-2 evidence baseline:** `fa44585d6658ecfc7a76d0079459ff2f0e09b6a9`.  
**Target:** [accepted Capability Map at baseline](https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/docs/product/capability-map.md) and [Product Vision](https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/docs/product/vision.md).

## Assessment approach

Purpose: establish a comparable current-state inventory as input to Product Planning. Each current map ID receives an assessment, evidence of implemented outcomes (or relevant inputs), and the main gap/uncertainty. Parent status is a qualitative assessment of its outcome, not a count or average of children. No coverage percentages or prioritization.

- **COVERED:** sufficient evidence for the capability's target outcome within stated scope.
- **PARTIAL:** evidence of a meaningful implemented subset, but material target coverage is incomplete or unverified.
- **NOT EVIDENCED:** no meaningful implementation of the stated outcome identified in the inspected NAPMS-2 product surface. This is not a proof of universal absence; adjacent primitives, documentation and research alone do not count as implementation.

Evidence depth: static inspection of the full recursive repository file inventory, current HTTP route surface, service methods, storage schema/migrations, local grant bootstrap, relevant selected test assertions and test inventory. The inspection is bounded, not an exhaustive audit of every source line or all branches. Existing [Roadmap R0/R1](https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/docs/product/roadmap.md) and [historical real-flow evidence](https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/docs/evidence/semantic-labels-current-policy.md) support the delivered local slice; the latter records historical limitations, not current full target coverage. The detailed [CAP-05 study](research/capability-assessment.md) from PR #186 remains the primary supporting evidence for that group. No fresh runtime test, deployment verification, or production-readiness conclusion.

NAPMS-1 is a separate knowledge source, not a contribution to NAPMS-2 implementation coverage. [Earlier NAPMS-1 inventory](https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/docs/research/product-capability-inventory.md) is historical research using legacy IDs; a fresh NAPMS-1 assessment/mapping was not performed. Open [PR #189](https://github.com/lehater/napms-2/pull/189) proposes a revised map (including CAP-10.05); those changes are not part of this accepted baseline and need delta assessment if integrated.

## Summary

| Status | Parent capabilities | Sub-capabilities |
| --- | ---: | ---: |
| COVERED | 0 | 0 |
| PARTIAL | 7 | 18 |
| NOT EVIDENCED | 4 | 21 |
| Total | 11 | 39 |

All 50 IDs at the fixed baseline are represented. The existing implemented chain is concentrated in CAP-01–05, with limited investigation and accountability outcomes in CAP-08 and CAP-11. The absence of a COVERED classification reflects the broad target map and conservative shallow evidence, not failure of previously accepted R0/R1. No rank or delivery sequence is inferred from these counts.

## Assessment matrix

| ID | Capability | AS-IS | Evidence of implementation / existing inputs | Main gap or uncertainty | Evidence |
| --- | --- | --- | --- | --- | --- |
| CAP-01 | Resource Knowledge and Retirement | PARTIAL | Stable resource and endpoint catalogue. | Affiliation, history and coordinated retirement remain uncovered. | [R][R], [S][S], [H][H] |
| CAP-01.01 | Resource Identity | PARTIAL | Create/list/read named resources; stable identity independent of address. | No resource retirement or general lifecycle management. | [R][R], [RC][RC] |
| CAP-01.02 | Endpoint and Address Knowledge | PARTIAL | One stable endpoint per resource; null on creation; canonical HOST/PREFIX update and address-independent policy. | No validity intervals or user operation to clear an existing address; no address-space consistency guarantee established. | [R][R], [RC][RC] |
| CAP-01.03 | Resource Affiliation and Responsibility | NOT EVIDENCED | Resource names only; resource-scoped grants are authority, not responsibility. | No resource site, affiliation or responsible-party management found. | [S][S], [H][H] |
| CAP-01.04 | Resource History | NOT EVIDENCED | Stable IDs preserve request and policy references. | Address update overwrites current value; no recoverable resource change history found. | [R][R], [S][S], [RC][RC] |
| CAP-01.05 | Resource Retirement Management | NOT EVIDENCED | Placements and policy refer to resources. | No coordinated retirement, affected-access review or completion tracking found. | [S][S], [H][H] |
| CAP-02 | Application Communication and Deployment Knowledge | PARTIAL | Reusable named profiles, roles, directed interactions, revisions and placements support real request composition. | Catalogue maintenance and placement lifecycle remain limited. | [C][C], [A][A], [D][D], [I][I] |
| CAP-02.01 | Communication Profiles | PARTIAL | Create/list/read an Application as a reusable profile; placements are separate. | No general profile update/lifecycle; infrastructure-service-specific classification is not established (a generic named profile may represent one). | [C][C], [A][A] |
| CAP-02.02 | Application Component Roles | PARTIAL | Named component roles belong to a profile independently of deployments; names unique within profile. | Only basic role metadata; richer role description and maintenance not established. | [C][C], [A][A] |
| CAP-02.03 | Directed Communication Contracts | PARTIAL | One directed interaction per ordered role pair, optional purpose, immutable published revisions with owned TCP/UDP clauses and source/destination ports; old policy unchanged. | Broader traffic semantics and lifecycle beyond publication not evidenced; no claim that additional semantics are needed in the next increment. | [C][C], [I][I] |
| CAP-02.04 | Component Placement Knowledge | PARTIAL | Create/list/read component placements on concrete resources; placements participate in compatible request composition. | No placement retirement or evolution history; no deployment orchestration required by target. | [R][R], [D][D] |
| CAP-03 | Business Connectivity | PARTIAL | Real process/Need lifecycle and request links. | Criticality, attributable historical justification and review coverage incomplete. | [B][B], [BP][BP], [N][N] |
| CAP-03.01 | Business Process Context | PARTIAL | Create/list/read/edit process name, description, responsible organization; ACTIVE/ARCHIVED with stable identity. | No criticality or recoverable history of metadata changes found. | [B][B], [BP][BP] |
| CAP-03.02 | Connectivity Needs | PARTIAL | Create/list/read Need tied to process, directed interaction and participant; distinct stable identity and nonblank business basis for new records; edit/retire/restore. | Limited dependency representation; no claim of full target context coverage. | [B][B], [N][N], [Q][Q] |
| CAP-03.03 | Continuing Relevance of Needs | PARTIAL | Current business basis, lifecycle state, linked visible requests; retirement blocks new requests without implicit policy withdrawal. | No historical basis revisions, actor/time for basis changes or systematic affected-access review. | [B][B], [N][N], [AC][AC] |
| CAP-04 | Authority and Access Governance | PARTIAL | Server-held scoped grants and accountable admission and terminal decisions. | Withdrawal/change requests, access review and authority lifecycle remain incomplete. | [G][G], [Q][Q], [P][P], [SE][SE] |
| CAP-04.01 | Domain Authority Management | PARTIAL | Persisted actor/action/scope grants with time bounds; explicit local bootstrap and resource grant CLI. | No general grant administration, revocation/history workflow or enterprise scope management found. | [S][S], [G][G], [SE][SE] |
| CAP-04.02 | Authority Admission | PARTIAL | Effective server-side grants for catalogue/business operations, source-only request admission, decider and both-resource export; local shared-read exception. | Local demo scopes; no verified authority for network change execution or full domain scope management. | [G][G], [Q][Q], [SE][SE], [EX][EX] |
| CAP-04.03 | Access Request Management | PARTIAL | Compatible participant/revision selection, distinct immutable PENDING requests, terminal outcome tracking and authorized retrieval. | Establishment only; Need mandatory; no governed change/withdrawal request or progressive unresolved proposal workflow. | [Q][Q], [AR][AR], [QC][QC] |
| CAP-04.04 | Authorized Access Decisions | PARTIAL | Authorized terminal ALLOWED/DENIED, actor/time, immutable evidence; repeated ALLOWED reuses Rule. | No controlled withdrawal/change decisions; no independent decision rationale field; no inference of revocation from DENIED. | [P][P], [AD][AD], [AC][AC] |
| CAP-04.05 | Access Review | NOT EVIDENCED | Current Need and policy views provide inputs to review. | No explicit continuing-justification review or reaffirmation/withdrawal review outcome found. | [B][B], [P][P], [H][H] |
| CAP-05 | Desired Policy | PARTIAL | Canonical authorized policy and selected/current export. | Controlled lifecycle, policy revision history and richer export scope incomplete. | [A5][A5] |
| CAP-05.01 | Authorized Policy Lifecycle | PARTIAL | ACTIVE/INACTIVE state, first ALLOWED and repeated decision evidence. | No authorized lifecycle operation or time-limited permission contract. | [A5][A5] |
| CAP-05.02 | Policy Revision and Justification History | PARTIAL | Immutable subject/revision/request/decision and linked allowances. | No policy lifecycle revision history or full effective-basis history. | [A5][A5] |
| CAP-05.03 | Required Policy Generation | PARTIAL | Authorized selected/current JSON/CSV policy projection, explicit incompleteness and origin. | No broader selection/evaluation-time/enforcement applicability; origin not complete basis coverage. | [A5][A5] |
| CAP-06 | Connectivity Information Management | NOT EVIDENCED | Desired-policy export and manually authored domain records exist, but are different responsibilities. | No product information acquisition/normalization/interpretation/set lifecycle found. | [INV][INV] |
| CAP-06.01 | External Data Acquisition | NOT EVIDENCED | Manual catalogue/request entry is not source-qualified external acquisition. | No device capture, import or external-source registration workflow found. | [INV][INV] |
| CAP-06.02 | Data Normalization | NOT EVIDENCED | Typed domain input validation is not normalization of external assertions. | No source-semantic normalized evidence store or uncertainty handling found. | [INV][INV] |
| CAP-06.03 | Source Artifact Preservation | NOT EVIDENCED | Repository verification artifacts are engineering evidence, not a product artifact store. | No original source artifact retention/retrieval policy or service found. | [INV][INV] |
| CAP-06.04 | Configured Policy Interpretation | NOT EVIDENCED | Desired-policy rows are not interpreted configured permissions. | No interpretation of normalized device configurations found. | [INV][INV] |
| CAP-06.05 | Communication Set Management | NOT EVIDENCED | Traffic clauses belong to an interaction revision; policy rows belong to an authorized Rule. | No independent communication sets, composition, revisions or semantic set algebra found. | [INV][INV], [I][I] |
| CAP-06.06 | Communication Set Export | NOT EVIDENCED | JSON/CSV export is restricted to desired policy. | No independent communication-set export found. | [INV][INV], [EX][EX] |
| CAP-07 | Domain Recognition and Enrichment | NOT EVIDENCED | Manual selection links existing catalogue entities. | No evidence-driven recognition or enrichment proposal lifecycle found. | [INV][INV] |
| CAP-07.01 | Domain Recognition | NOT EVIDENCED | Request composition validates explicitly selected known participants. | No association of normalized evidence to domain candidates or unresolved/ambiguous recognition found. | [INV][INV], [Q][Q] |
| CAP-07.02 | Domain Knowledge Enrichment Governance | NOT EVIDENCED | Direct authorized catalogue creation exists. | No reviewable enrichment proposals, source provenance and authorized incorporation workflow found. | [INV][INV], [C][C] |
| CAP-08 | Connectivity Analysis | PARTIAL | Need/request/Rule and policy views explain a limited authorized communication. | No integrated multi-evidence investigation, impact assessment or historical state reconstruction found. | [B][B], [P][P], [EX][EX], [INV][INV] |
| CAP-08.01 | Connectivity Investigation | PARTIAL | Inspect selected domain communication, participants, traffic, Need, request, decision and desired policy through linked views. | No combined configured/observed/test evidence, discrepancy and uncertainty analysis or broad scoped investigation. | [B][B], [P][P], [EX][EX] |
| CAP-08.02 | Connectivity Impact Assessment | NOT EVIDENCED | Linked requests and catalogue dependencies provide inputs. | No assessed effects of proposed changes, criticality or uncertainty analysis found. | [INV][INV], [B][B] |
| CAP-08.03 | Historical Connectivity Reconstruction | NOT EVIDENCED | Historical request/decision/revision facts are retained. | No cross-catalogue/evidence historical reconstruction or comparison; arbitrary historical export time rejected. | [INV][INV], [P][P], [EX][EX] |
| CAP-09 | Enforcement Knowledge and Applicability | NOT EVIDENCED | Resources/endpoints are not enforcement targets. | No device/enforcement-point catalogue or applicability determination found. | [INV][INV] |
| CAP-09.01 | Enforcement Target Knowledge | NOT EVIDENCED | Generic resource identity is a possible input only. | No enforcement target identity, scope, state or network-area relationship management found. | [INV][INV], [S][S] |
| CAP-09.02 | Enforcement Applicability | NOT EVIDENCED | Desired-policy export identifies participants and addresses. | No established/candidate/unresolved enforcement applicability or local direction determination found. | [INV][INV], [EX][EX] |
| CAP-10 | Policy Reconciliation and Change Management | NOT EVIDENCED | Desired-policy projection is available; configured policy is not established. | No reconciliation, discrepancy disposition, technical change preparation or execution found. | [INV][INV] |
| CAP-10.01 | Policy Reconciliation | NOT EVIDENCED | Desired policy alone is one comparison input. | No configured-policy semantic coverage comparison found. | [INV][INV], [EX][EX] |
| CAP-10.02 | Discrepancy Review | NOT EVIDENCED | No confirmed discrepancy workflow found. | No accountable disposition of discrepancies or evidence gaps found. | [INV][INV] |
| CAP-10.03 | Network Policy Change Preparation | NOT EVIDENCED | Neutral desired-policy JSON/CSV is not a targeted configuration delta. | No rule addition/removal/modification/placement preparation preserving unaffected permissions found. | [INV][INV], [EX][EX] |
| CAP-10.04 | Controlled Network Policy Changes | NOT EVIDENCED | No product execution operation found. | No authorized device/delegated changes, applicability precheck or retained outcomes found. | [INV][INV] |
| CAP-11 | Reporting and Accountability | PARTIAL | Attributable access request and decision evidence. | Cross-domain audit and connectivity reporting not established. | [P][P], [S][S], [INV][INV] |
| CAP-11.01 | Audit and Accountability | PARTIAL | Request actor/time/source admission grant and terminal decision actor/time; immutable provenance. | No general attributable history of catalogue, grant or lifecycle changes; no full audit claim. | [S][S], [Q][Q], [P][P], [AC][AC] |
| CAP-11.02 | Connectivity Reporting | NOT EVIDENCED | Lists, details and desired-policy export are available. | No combined domain-specific reporting across connectivity/evidence/governance found. | [INV][INV], [EX][EX] |

## Evidence index

Pinned references identify the inspected baseline. INV is the common bounded negative-evidence basis: the product module inventory, HTTP surface, service operations, storage schema and test inventory, not a separate test of absence. Where needed, validate NOT EVIDENCED classifications by a targeted search or reproducible scenario before choosing an outcome.

[INV]: https://github.com/lehater/napms-2/tree/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/src/napms
[R]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/src/napms/use_cases.py#L334-L420
[RC]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_resource_catalog.py
[S]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/src/napms/storage.py
[H]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/src/napms/http.py#L571-L764
[C]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/src/napms/use_cases.py#L207-L333
[A]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_application_catalog.py
[D]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_deployment_catalog.py
[I]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_interaction_revisions.py
[B]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/src/napms/use_cases.py#L421-L602
[BP]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_business_processes.py
[N]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_connectivity_needs.py
[G]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/src/napms/dev.py#L44-L93
[Q]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/src/napms/use_cases.py#L603-L709
[P]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/src/napms/use_cases.py#L710-L815
[SE]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_security.py
[EX]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_current_policy.py
[AR]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/openspec/specs/access-requests/spec.md
[QC]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_request_composition.py
[AD]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/openspec/specs/access-decisions/spec.md
[AC]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/tests/test_acceptance.py
[A5]: https://github.com/lehater/napms-2/blob/fa44585d6658ecfc7a76d0079459ff2f0e09b6a9/docs/product/research/capability-assessment.md

## Handoff

Use this inventory with the accepted map and Product Goals to compare target outcomes and material gaps. Resolve the map delta from PR #189 if accepted, and retain separate NAPMS-1 knowledge evidence where relevant. Deepen only material uncertain areas before selecting a Target State. No candidate (including controlled withdrawal) is selected here; no domain model, use-case design, OpenSpec change, backlog admission or implementation follows automatically from this assessment. The document is proposed until reviewed and accepted.
