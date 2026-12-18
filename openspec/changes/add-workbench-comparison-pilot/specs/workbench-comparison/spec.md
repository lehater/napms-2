# Workbench comparison

## Purpose

Compare two normalized communication sets, explain exact coverage membership, and retain an authorized result for later inspection.

## ADDED Requirements

### Requirement: Admit normalized operands without approximation

The system SHALL admit each normalized operand as a complete, interpretable communication set or reject the operation without silently removing or widening unsupported fragments. The accepted semantic basis includes IPv4, TCP/UDP inclusive port ranges including zero, and unambiguous supported protocol-only selectors without fabricated ports.

#### Scenario: Empty operand differs from invalid input
- **WHEN** a caller compares a valid operand with a valid empty operand
- **THEN** all coverage of the nonempty operand is exclusive to that operand
- **AND** an operand containing a reversed port interval or unsupported membership-affecting condition instead produces an explicit non-success outcome, not the result for an empty operand

#### Scenario: Port zero and typed selectors
- **WHEN** a caller submits a valid TCP fragment with a port interval containing zero or a supported protocol-only fragment
- **THEN** zero remains determinate and the protocol-only case does not acquire fabricated port coordinates

### Requirement: Compare exact joint coverage with source membership

The system SHALL compute disjoint regions with homogeneous applicable source membership for comparable operands and distinguish A-only, both and B-only coverage. It SHALL retain all applicable source-qualified fragment references for the result, preserve joint address and protocol-parameter constraints, and report inability to establish or complete exact comparison as non-success.

#### Scenario: Partial overlap and exact membership
- **GIVEN** synthetic operands with protocol TCP, source port 50000, and destination 198.51.100.10
- **AND** A1 is 192.0.2.10 with destination ports 80–82 and A2 is 192.0.2.20 with destination port 443
- **AND** B1 is 192.0.2.10 with destination ports 81–83 and B2 is 192.0.2.20 with destination port 443
- **WHEN** the caller compares A and B
- **THEN** port 80 for 192.0.2.10 is A-only and attributable to A1, ports 81–82 for that source belong to both and are attributable to A1/B1, port 83 is B-only and attributable to B1, and port 443 for 192.0.2.20 belongs to both and is attributable to A2/B2

#### Scenario: Equivalent descriptions and correlated dimensions
- **WHEN** equivalent coverage is expressed using reordered, split or duplicate fragments
- **THEN** there is no exclusive coverage solely because of the change in description
- **AND** operands pairing the same two sources and ports in opposite ways have no common coverage even though their marginal projections agree

#### Scenario: Preserve all overlapping contributors
- **GIVEN** A supplies TCP destination ranges 80–82 (A1) and 81–83 (A2) and B supplies 82 (B1), with identical remaining coordinates
- **WHEN** the caller compares A and B
- **THEN** the region for port 82 references A1, A2 and B1, and the regions attributable to each operand reproduce A's 80–83 and B's 82

#### Scenario: Compare a full protocol selector with constrained traffic
- **WHEN** an unambiguous protocol-only selector is compared with a supported proper subset of the same protocol and addresses
- **THEN** common coverage is exactly the constrained subset and only the unconstrained operand has residual coverage, without fabricated port coordinates in the protocol-only input

### Requirement: Save and reopen an authorized comparison

The system SHALL save an exact comparison explicitly as a named result and retrieve its captured interpretation and attributable membership only under applicable server-side authority. Saving SHALL NOT alter either input, infer authorization, or substitute a fresh comparison on retrieval.

#### Scenario: Reopen a direct-input result
- **WHEN** an authorized caller explicitly saves and later reopens a comparison of directly submitted inputs
- **THEN** the saved result has a stable identity, name and creation time and remains interpretable without separate saved input records
- **AND** an unauthorized caller receives no protected result or source information

### Requirement: Preserve inspected result on save

The system SHALL save only the inspected result or fail explicitly if it cannot verify equivalence. An uncertain save SHALL be resolvable without assuming success or creating another result by retrying.

#### Scenario: Do not substitute a different result on save
- **WHEN** save-time verification cannot establish that the comparison geometry, membership, interpretation and material assertion context are the same as the result the caller inspected
- **THEN** the system reports that the save did not succeed and persists no substitute

#### Scenario: Resolve an uncertain save

- **WHEN** a caller loses the response to an explicit save and checks the same authorized request identity
- **THEN** the system distinguishes an already saved result from an uncompleted request without creating a duplicate

#### Scenario: Same geometry with different assertion context
- **WHEN** coverage and contributors are unchanged but the supplied material assertion context differs from the inspected comparison
- **THEN** the server rejects the save rather than substituting the changed context

### Requirement: Resolve the original save attempt

The view SHALL let the operator check or retry an uncertain save using the same authorized attempt identity. It SHALL NOT create a duplicate or report non-retention when the outcome is unresolved.

#### Scenario: Response lost after commit
- **WHEN** a save commits but its response is lost and the operator checks or retries the same attempt
- **THEN** the view receives the original result reference, without duplicating it
- **AND** a later deliberate save, even with the same name, is a distinct attempt

### Requirement: Restrict the single-operator pilot

Only the authenticated submitting operator, under existing applicable server authorization, SHALL reopen the saved result or resolve its save attempt. The operator can inspect full comparison geometry and submitted local fragment evidence. The pilot does not provide sharing or access to external original records.

#### Scenario: Another actor tries to reopen a result
- **WHEN** another authenticated actor requests the saved result or its save status
- **THEN** the system does not disclose that result, its source details or the save outcome

### Requirement: Retain accountability for protected actions

Named-save outcomes and insufficient-authority rejections SHALL leave attributable evidence according to the existing accountability policy.

#### Scenario: Retain evidence for named saves and authority denials
- **WHEN** a named save succeeds or a protected operation is rejected for insufficient authority
- **THEN** the system records the attributable outcome without granting the caller access to protected evidence

### Requirement: Fail safely when mandatory save evidence cannot be established

The system SHALL prevent a protected effect if mandatory evidence is known to be unavailable. If an unexpected failure leaves a protected effect without mandatory evidence, it SHALL report a distinguishable accountability-incomplete outcome and support authorized reconciliation.

#### Scenario: Audit failure around the save boundary
- **WHEN** the system knows it cannot establish mandatory save evidence
- **THEN** it commits no result
- **AND** any detected post-effect accountability anomaly is not reported as ordinary success or confirmed non-retention

### Requirement: Provide a REAL comparison journey

The REAL interface SHALL allow an authorized user to compare two normalized operands, distinguish exclusive and common regions from an error, inspect source membership, and save and reopen the result using the running backend. Before a supported action would discard an unsaved comparison, the view SHALL offer save, cancellation or explicit discard.

#### Scenario: Inspect and retain a difference
- **WHEN** the user compares the partially overlapping operands and inspects the B-only region
- **THEN** the interface shows the B1 membership and allows the result to be saved and reopened through the real application

#### Scenario: Filter displayed sectors without changing the saved comparison
- **WHEN** the operator combines protocol and address or port filters on a complete comparison
- **THEN** the view shows matching sectors and all five typed fields for each sector, unchanged with its original membership
- **AND** saving retains the complete compared result, not only the rows visible under the filters

#### Scenario: Avoid unintended loss of an unsaved result
- **WHEN** the user replaces input in a way that would discard a valid unsaved comparison
- **THEN** the view offers saving, cancellation or explicit discard before losing that result
