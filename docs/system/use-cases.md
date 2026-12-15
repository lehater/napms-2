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

## Modeling continuation

1. Confirm actor–goal catalog, particularly distinct restructuring, composition and comparison goals.
2. Elaborate sources, acquisition and retrieval.
3. Elaborate normalization, source object selection and direct normalized input admission.
4. Elaborate set operations and named set lifecycle.
5. Elaborate external representation.
6. Verify S1–S6, applicable authority/accountability, exceptions and traceability.
7. Prepare a Draft PR for independent and owner review.

Apply the [follow-up domain review](https://github.com/lehater/napms-2/pull/208#issuecomment-7727822696) and [review addendum](https://github.com/lehater/napms-2/pull/208#issuecomment-7728054981): validate local ACL selection/context and mathematical compatibility versus contextual comparability in S1/S2. Defer attachment/applicability, required-versus-configured policy reconciliation and expanded region-level attribution to their consumers. Preserve explicit normalization outcomes, direct-input validity, independent retention and applicable accountability. Change accepted upstream models only on demonstrated need.
