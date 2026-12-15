# NAPMS-2 — Use Case Model: Communication Set Workbench

**Status:** DRAFT / PROPOSED — incremental modeling checkpoint. Actor grouping below is owner-confirmed; the candidate catalog and modeling conventions remain subject to review. Not a delivery commitment, architecture or amendment of accepted OpenSpec obligations.

**Source baseline:** [c6948e8d](https://github.com/lehater/napms-2/commit/c6948e8d5e31d08cfa341e4647c94457fcf17319), including accepted [PR #207](https://github.com/lehater/napms-2/pull/207) and [PR #208](https://github.com/lehater/napms-2/pull/208).

## Scope and method

System of interest: NAPMS-2, limited here to CAP-06.07–06.10 and CAP-12.01–12.02. Use the current [Vision](../product/vision.md), [Capability Map](../product/capability-map.md), [Operational Scenarios](../product/operational-scenarios.md), [System Context](system-context.md), [Functional Model](functional-model.md), [Domain Model](../domain.md) and [accepted specifications](../../openspec/specs/). The current product scope takes precedence over superseded target proposals in System Context and Functional Model; existing normative obligations remain effective.

Use actor goals and black-box use cases, following Alistair Cockburn, *Writing Effective Use Cases*. Model independent meaningful outcomes, main success scenarios, alternatives and exceptions, preconditions, trigger, success and minimal guarantees, domain constraints and traceability. Avoid UI, API and algorithm design. This is lightweight local tailoring, not a new engineering contract.

## Actors — owner-confirmed

| Role in this model | Existing context | Responsibility in scope |
|---|---|---|
| Workbench User | EA-06, EA-07 and other applicable authorized users | Obtain, interpret, inspect, transform, compare, save, reuse and convert suitable data and sets. |
| Source Administrator | EA-08, source-administration aspect | Manage reusable connectivity data sources. |
| Configuration Evidence Provider | ES-02 | Supply configuration evidence in supported direct exchanges. |
| Traffic Evidence Provider | ES-03 | Supply traffic observations in supported direct exchanges. |
| External Domain Client | ES-06 | Use equivalent authorized domain abilities programmatically. |

A person may play several roles. Existing System Context actors remain unchanged. Roles are not IAM grants. One-off submission does not require source administration. Manual submission is an exchange with the submitting actor; provider roles participate directly only when supported. External clients have no additional authority by virtue of their channel.

## Candidate actor–goal catalog — proposed

| ID (provisional) | Goal | Principal role | Functional basis |
|---|---|---|---|
| UC-01 | Manage Data Sources | Source Administrator | F-51 |
| UC-02 | Acquire Source Data | Workbench User | F-27, F-28 |
| UC-03 | Access Source Snapshots | Workbench User | F-28 |
| UC-04 | Normalize Source Data | Workbench User | F-29, F-30, F-28 |
| UC-05 | Restructure Communication Set | Workbench User | F-32 |
| UC-06 | Derive Communication Set | Workbench User | F-32 |
| UC-07 | Compare Communication Sets | Workbench User | F-32 |
| UC-08 | Save Communication Set | Workbench User | F-31 |
| UC-09 | Access Saved Communication Sets | Workbench User | F-31 |
| UC-10 | Manage Saved Communication Sets | Workbench User | F-31 |
| UC-11 | Export Normalized Data | Workbench User | F-33 |
| UC-12 | Create Communication Set | Workbench User | F-31/F-32 input admission; direct normalized input |

Lifecycle goal groupings and identities are provisional; distinct goals may be split when elaborating. Operand selection and direct normalized input are candidate reusable interaction paths, not mandatory acquisition or persistence steps. No mandatory end-to-end sequence is implied.

## Workbench composition and future domain-assisted operations

Owner clarification: the Workbench supports iterative, user-directed assembly of communication sets from fragments of multiple sources, not a prescribed linear workflow. Users can compare sets, reuse common or differing coverage, filter, combine, manually add or exclude coverage, and save selected intermediate or final results. The intended product also supports domain-assisted mass processing of otherwise anonymous address-based communication data.

Candidate catalog refinement (pending detailed review): UC-06 derives coverage from one or more operands, including semantic filtering and manually supplied additions/exclusions. UC-07 makes matching and differing coverage available as reusable set values where requested. UC-12 represents direct creation of valid normalized input (including an empty value with defined interpretation), without mandatory source snapshots or persistence. It is not a new function; validation responsibility remains to be elaborated. Any valid intermediate set can be reused without saving; transformations do not mutate inputs. The generalized construction scenario composes use cases, not a mandatory workflow or history entity.

Future cross-capability scenario (outside the current CAP-06.07–06.10 / CAP-12.01–12.02 analysis): take selected normalized sets, recognize full/partial/ambiguous/unresolved associations with resources, applications, deployments and interactions using CAP-07 and CAP-01/02 knowledge; optionally compare with selected comparable configured or required authorized coverage (CAP-05/06 and relevant CAP-08/09 context); inspect and filter by supported associations and analysis findings; derive a selected semantic subset and continue normal Workbench operations, saving or exporting when desired. See OS-05 and PG-10. This is a candidate integrated scenario, not an accepted extension of this stage or a new CAP-12 responsibility.

Recognition and analysis findings are distinct from membership semantics. Domain-based selection must not silently include unrecognized portions or discard ambiguity; exact selection criteria and handling of partial or conflicting associations require later analysis. Recognition alone does not authorize communications, change coverage, or create authoritative catalogue facts. No generic annotation engine, persistent enriched-set entity, mandatory region-level lineage, or cross-capability architecture is selected here. The current slice remains usable without any domain recognition.

## Workbench product priority — owner-confirmed need and direction

The owner confirms the practical need for a complete, domain-assisted Communication Set Workbench based on decades of direct professional experience with ACL preparation and related network-policy tasks. This is owner-provided practitioner evidence and an accepted basis for further product analysis; no additional research to establish the existence or practical relevance of this need is required. The owner identifies the integrated Workbench as the current central and highest-priority product direction.

Immediate utility for iterative ACL preparation and bulk processing is expected to motivate users to contribute resource, application and other domain knowledge. Increased knowledge can improve recognition, filtering and construction, which in turn can increase Workbench utility and benefit adjacent capabilities. Distinguish the confirmed need and owner priority from the unmeasured extent of this feedback effect and the usability and efficiency of a particular implementation. Evaluation of these implementation outcomes is not a prerequisite for proceeding with modeling or establishing the product need.

Implication for delivery planning: distinguish a useful independent mathematical increment (CAP-06/12) from the prioritized integrated outcome (including applicable CAP-07 recognition and domain-assisted selection, supported by CAP-01/02 knowledge; CAP-05/08/09 where justified by concrete goals). Prioritize the minimum end-to-end domain-assisted workflow before unrelated capabilities; do not require complete catalogue population before first use. Unrecognized or ambiguous coverage remains usable with explicit limitations. Investigate low-friction knowledge contribution and reuse under applicable authority, not automatic acceptance of inferred facts.

The Workbench is a cross-capability product experience, not a proposal to merge capability responsibilities. Reconcile this owner direction with the canonical Product Roadmap and Goals as appropriate in subsequent product work. The accepted main baseline, exact delivery selection, current use-case scope and architectural commitments are not changed by this note.

## Detailed use cases — sources, acquisition and retrieval (proposed)

These use cases are independently usable. Applicable authority and F-15 accountability govern material actions and outcomes. Failure does not fabricate successful data or mutate unrelated retained facts. Exact grant model, event retention, acquisition mechanisms and physical storage are requirements/design matters.

### UC-01 — Manage Data Sources

- Goal / primary actor: Source Administrator maintains a reusable means of acquiring connectivity data. This is a lifecycle scenario family at the current modeling depth, not a mandatory sequence of CRUD actions.
- Preconditions: applicable authority. Trigger: need to register, inspect, modify or remove a source.
- Success guarantee: requested source lifecycle outcome is available; a registered source has stable identity and acquisition description.
- Minimal guarantee: rejected actions do not establish an invalid source or alter existing snapshots or their provenance.
- Main success scenario (registration): (1) actor supplies source description and acquisition information; (2) system validates applicable information and authority; (3) system registers source and provides its identity and description.
- Extensions: inspect an existing authorized source; modify its description for subsequent acquisitions; remove it from future use; reject invalid descriptions or unauthorized actions. A source may be registered without successful acquisition. Physical deletion versus deactivation/archiving is deferred.
- Constraints: source identity is not device identity; one-off submission requires no registration; source changes/removal do not rewrite or cascade-delete previous snapshots.
- Traceability: CAP-06.07, F-51, Connectivity Data Source and source/snapshot invariants in Domain Model, OS-01/05 as applicable.

### UC-02 — Acquire Source Data

- Goal / primary actor: Workbench User obtains retained raw source data. Supporting actors: ES-02/03 for supported direct exchanges.
- Preconditions: applicable authority and a means of providing data; registration and known format are not universal prerequisites. Trigger: need for new source data.
- Success guarantee: identities of successfully acquired retained raw snapshots, material acquisition context and outcome are available.
- Minimal guarantee: failed acquisition does not create a fictitious successful snapshot; independent successful snapshots and pre-existing snapshots remain unaffected.
- Main success scenario: (1) actor selects a reusable source or supplies data directly; (2) system obtains original content and available acquisition/source evidence; (3) system identifies independent logical snapshots; (4) system retains successfully acquired raw content unchanged under applicable conditions; (5) system provides snapshot references, context and outcomes.
- Extensions: unknown or unsupported format does not block raw retention; independent snapshot failures are reported without discarding other successes; multiple jointly meaningful artifacts can constitute one snapshot; repeated successful acquisition creates a distinct snapshot even for identical content; unavailable source or acquisition failure is explicit; unauthorized actions are rejected.
- Constraints: preserve acquisition-time provenance and distinguish original source, immediate provider, submitting actor, acquisition time and represented time where known; never silently combine independently registered sources into one raw snapshot. Normalization is independent (UC-04).
- Open owner question: may a manual submission be explicitly associated with an existing registered source when justified, without implying it was acquired through that source's configured acquisition means? Proposed yes, subject to authority and truthful provenance. No source registration or mandatory attribution for ad hoc submission. Association semantics must remain consistent with Domain Model.
- Traceability: CAP-06.08, F-27/28, Raw Data Snapshot, Source Context and source/snapshot invariants; S1–S5 when acquiring originals, OS-01/05.

### UC-03 — Access Source Snapshots

- Goal / primary actor: Workbench User finds, inspects and obtains authorized previously retained raw or normalized snapshots for use.
- Preconditions: applicable authority. Trigger: need for existing evidence, repeat processing or historical inspection.
- Success guarantee: selected available snapshot and its material provenance/context are accessible without mutation; information about availability and limitations is truthful.
- Minimal guarantee: inaccessible or unavailable data is not substituted with a valid empty snapshot or unrelated data, and protected content is not disclosed.
- Main success scenario: (1) actor supplies search or identification criteria; (2) system provides matching authorized snapshot descriptions and relevant context; (3) actor identifies a desired snapshot; (4) system provides the available snapshot for inspection or subsequent use.
- Extensions: no matching authorized data; requested snapshot unavailable; original raw content no longer available but normalized snapshot retained (provide normalized result and disclose reduced verifiability); access denied as applicable without exposing protected content. Direct reuse of already identified/available snapshots need not repeat search.
- Constraints: independent retention, immutable snapshot identity/content, historical provenance. Selection of individual ACL objects inside a normalized snapshot is elaborated separately as operand selection; retrieving a snapshot does not imply union of its ACLs or automatic normalization. Exact supported search criteria and retention periods remain requirements work.
- Traceability: CAP-06.08, F-28, Raw/Normalized Data Snapshot and Source Context, S4 and relevant reuse paths in S1/S2, OS-01/05.

## Modeling continuation

1. Confirm actor–goal catalog, particularly distinct restructuring, composition and comparison goals.
2. Elaborate sources, acquisition and retrieval.
3. Elaborate normalization, source object selection and direct normalized input admission.
4. Elaborate set operations and named set lifecycle.
5. Elaborate external representation.
6. Verify S1–S6, applicable authority/accountability, exceptions and traceability.
7. Prepare a Draft PR for independent and owner review.

Apply the [follow-up domain review](https://github.com/lehater/napms-2/pull/208#issuecomment-7727822696) and [review addendum](https://github.com/lehater/napms-2/pull/208#issuecomment-7728054981): validate local ACL selection/context and mathematical compatibility versus contextual comparability in S1/S2. Defer attachment/applicability, required-versus-configured policy reconciliation and expanded region-level attribution to their consumers. Preserve explicit normalization outcomes, direct-input validity, independent retention and applicable accountability. Change accepted upstream models only on demonstrated need.
