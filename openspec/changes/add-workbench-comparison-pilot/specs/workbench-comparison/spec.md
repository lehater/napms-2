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

The system SHALL compute disjoint regions with homogeneous applicable source membership for comparable operands and distinguish A-only, both and B-only coverage. It SHALL retain interpretable source references for the result, preserve joint address and protocol-parameter constraints, and report inability to establish or complete exact comparison as non-success.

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

### Requirement: Save and reopen an authorized comparison

The system SHALL save an exact comparison explicitly as a named result and retrieve its captured interpretation and attributable membership only under applicable server-side authority. An uncertain save SHALL be resolvable without assuming success or creating another result by retrying. Saving SHALL NOT alter either input, infer authorization, or substitute a fresh comparison on retrieval.

#### Scenario: Reopen a direct-input result
- **WHEN** an authorized caller explicitly saves and later reopens a comparison of directly submitted inputs
- **THEN** the saved result has a stable identity, name and creation time and remains interpretable without separate saved input records
- **AND** an unauthorized caller receives no protected result or source information

### Requirement: Provide a REAL comparison journey

The REAL interface SHALL allow an authorized user to compare two normalized operands, distinguish exclusive and common regions from an error, inspect source membership, and save and reopen the result using the running backend.

#### Scenario: Inspect and retain a difference
- **WHEN** the user compares the partially overlapping operands and inspects the B-only region
- **THEN** the interface shows the B1 membership and allows the result to be saved and reopened through the real application
