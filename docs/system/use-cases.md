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
| UC-06 | Compose Communication Sets | Workbench User | F-32 |
| UC-07 | Compare Communication Sets | Workbench User | F-32 |
| UC-08 | Save Communication Set | Workbench User | F-31 |
| UC-09 | Access Saved Communication Sets | Workbench User | F-31 |
| UC-10 | Manage Saved Communication Sets | Workbench User | F-31 |
| UC-11 | Export Normalized Data | Workbench User | F-33 |

Lifecycle goal groupings and identities are provisional; distinct goals may be split when elaborating. Operand selection and direct normalized input are candidate reusable interaction paths, not mandatory acquisition or persistence steps. No mandatory end-to-end sequence is implied.

## Modeling continuation

1. Confirm actor–goal catalog, particularly distinct restructuring, composition and comparison goals.
2. Elaborate sources, acquisition and retrieval.
3. Elaborate normalization, source object selection and direct normalized input admission.
4. Elaborate set operations and named set lifecycle.
5. Elaborate external representation.
6. Verify S1–S6, applicable authority/accountability, exceptions and traceability.
7. Prepare a Draft PR for independent and owner review.

Apply the [follow-up domain review](https://github.com/lehater/napms-2/pull/208#issuecomment-7727822696) and [review addendum](https://github.com/lehater/napms-2/pull/208#issuecomment-7728054981): validate local ACL selection/context and mathematical compatibility versus contextual comparability in S1/S2. Defer attachment/applicability, required-versus-configured policy reconciliation and expanded region-level attribution to their consumers. Preserve explicit normalization outcomes, direct-input validity, independent retention and applicable accountability. Change accepted upstream models only on demonstrated need.
