# Identifier and crosswalk rules

## Matching precedence
1. Exact, documented shared identifier with compatible namespace.
2. Explicit identifier crosswalk published by the source authority.
3. Manually reviewed alias/name mapping with evidence.
4. Unresolved cases remain pending review.

## Prohibited shortcuts
- No fuzzy or name-only automatic production joins.
- No assumption that Natural Earth, ISO, UN, World Bank and UNDP codes are interchangeable.
- No reuse of a source-specific code outside its namespace.
- No silent dropping of unmatched records.
- No invented identifiers for territories or disputed areas.

## Review statuses
PENDING_REVIEW, VERIFIED, REJECTED. Only VERIFIED mappings may be used for production joins. Preserve the source's original name and identifier.

## Current gates
Natural Earth v5.1.1 map-unit source is pinned to publisher commit `9380cca83db5f9aef52d5e762765100745f84b27`; its seven component files, byte lengths, Git blob hashes, version, required fields and 298-feature count are verified in CI. The imported map units are a candidate geographic baseline only. They remain `UNDETERMINED_PENDING_REVIEW`; no legal status or sovereignty is inferred.

World Bank FY2027 and UNDP HDR 2026 snapshots remain independent. No cross-source mappings are verified yet. Candidate matches must be documented and reviewed before classification joins. M49 and IMF reuse restrictions remain in force.
