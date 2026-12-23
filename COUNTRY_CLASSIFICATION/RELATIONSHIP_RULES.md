# Entity relationship rules

Relationships are stored as directed edges in ENTITY_RELATIONSHIPS.csv.

- `PART_OF`: geographic or administrative containment where the source explicitly supports it.
- `ADMINISTERED_BY`: administration relationship, not a sovereignty conclusion.
- `ASSOCIATED_WITH`: sourced association arrangement.
- `CONSTITUENT_OF`: constituent relationship.
- `CLAIMED_BY`: a documented claim; claims must not be presented as control or recognition.
- `STATISTICALLY_REPORTED_UNDER`: statistical reporting relationship only.

Every edge requires a source URL, source name and verification status. Use effective dates for changes. Multiple edges can coexist. Do not assume that all edges form one tree.

The validation framework checks missing entity references and self-links. It does not automatically adjudicate political status or infer transitive sovereignty. Cycles in containment-like relationships must be manually reviewed; claims and administrative relationships are not treated as containment.
