# Identifier and crosswalk rules

## Matching precedence
1. Exact, documented shared identifier with compatible namespace.
2. Explicit identifier crosswalk published by the source authority.
3. Manually reviewed alias/name mapping with evidence.
4. Unresolved cases remain in REVIEW_REQUIRED.csv.

## Prohibited shortcuts
- No fuzzy or name-only automatic production joins.
- No assumption that Natural Earth, ISO, UN M49, World Bank and UNDP codes are interchangeable.
- No reuse of a source-specific code outside its namespace.
- No silent dropping of unmatched records.
- No invented identifiers for territories or disputed areas.

## Review statuses
PENDING_REVIEW, VERIFIED, REJECTED. Only VERIFIED mappings may be used for production joins. Preserve the source's original name and identifier.

## Current gates
Natural Earth map units are a candidate geographic baseline. Its archive retrieval and checksum must be verified in the build environment before import. M49 and IMF reuse restrictions remain in force. Existing World Bank and UNDP source snapshots remain separate.
