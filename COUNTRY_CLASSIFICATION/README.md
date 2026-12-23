# Global Country Classification System

**Status:** World Bank FY2027 and UNDP HDR 2026 source-specific CSV snapshots are committed to the repository and were verified on `main`. The combined country/area register remains unpopulated. M49 remains an external reference pending a documented source-specific reuse assessment; IMF WEO bulk extraction remains on hold pending confirmation of applicable reuse conditions.
**Owner:** Travel Alerts.ke
**Scope:** All countries and territories relevant to global travel research.
**Reference snapshot:** 22 December 2026

## Purpose
Provide a consistent, source-traceable country and territory reference layer for regional research, global coverage, traveller-impact analysis and source discovery. This is a research taxonomy, not a ranking of destinations and not a measure of travel safety.

## Files
- `data/MASTER_ENTITY_REGISTER.csv` and linked entity tables — new canonical relational register scaffold; currently header-only and not populated.
- `REGISTER_SCHEMA.md`, `ENTITY_TYPES.md`, `RELATIONSHIP_RULES.md` and `CROSSWALK_RULES.md` — entity model and mapping rules.
- `scripts/validate_country_entity_register.py` and `tests/test_country_entity_register.py` — structural and referential-integrity validation.
- `scripts/build_source_crosswalk_candidates.py` — review-only WB/UNDP candidate generation; it does not verify or promote mappings.
- `scripts/build_entity_review_queue.py` and `ENTITY_REVIEW_QUEUE.md` — unresolved/ambiguous entity worklist and manual review rules.\n- `ENTITY_REVIEW_DECISIONS_2026-12-23.md` — first evidence-backed review of parent/component cases and the Channel Islands statistical composite; no production mappings promoted.
- `MASTER_COUNTRY_REGISTER_TEMPLATE.csv` — legacy flat template retained for compatibility; the new relational model supersedes it for future population.
- `data/WORLD_BANK_FY2027.csv` — published source-specific World Bank snapshot (218 economies).
- `data/WORLD_BANK_REGISTER_STAGE_FY2027.csv` — 218-row staging extract using only World Bank-cleared fields; not the canonical master register.
- `data/UNDP_HDR2026_HDI.csv` — published source-specific UNDP snapshot (193 classified rows and two explicit unavailable rows).
- `data/POPULATION_VALIDATION_REPORT.json` — source hashes, row counts and scope controls.
- `data/README.md` — attribution, licence and rebuild instructions.
- `POPULATION_REPORT_2026-12-22.md` — extraction scope and validation results.
- `UN_CLASSIFICATIONS.md` — UN M49 geography and special development groupings.
- `IMF_CLASSIFICATIONS.md` — IMF World Economic Outlook economy groups.
- `WORLD_BANK_CLASSIFICATIONS.md` — World Bank income and operational groupings.
- `UNDP_HDI_CLASSIFICATIONS.md` — Human Development Index categories and report vintage.
- `SPECIAL_COUNTRY_GROUPS.md` — treatment of territories, disputed status, regional blocs and special cases.
- `RESEARCH_INTEGRATION.md` — how research uses these fields.
- `CLASSIFICATION_SOURCES.md` — authoritative source register and reference vintages.
- `DATA_REUSE_AUDIT.md` — source-specific reuse decisions and outstanding permission gates.
- `UPDATE_LOG.md` — change history and data-population status.

## Core design rules
1. **One canonical identifier:** use ISO alpha-3 as the primary join key where assigned; retain UN M49 numeric code and ISO alpha-2 as additional identifiers only when their use is authorised. Preserve M49 codes as three-character strings, including leading zeroes.
2. **Country is not always territory:** use the neutral record label `country_or_area` and a separate `entity_type`. Do not silently equate statistical economies, territories and sovereign states.
3. **Separate classifications:** never collapse UN geography, UN special groupings, IMF WEO groups, World Bank income groups and UNDP HDI categories into one “developed/developing” field.
4. **Version every value:** store source organisation, source URL, publication/vintage, effective period or reference year, retrieval date and record status for each classification family.
5. **Unknown is not negative:** use `NOT_CLASSIFIED`, `NOT_AVAILABLE`, `NOT_APPLICABLE` or `PENDING_VERIFICATION`; never infer a negative status from a missing row.
6. **No ranking bias:** economic or development category must not determine alert priority, editorial treatment, traveller risk or research volume.
7. **Preserve history:** do not overwrite previous classification vintages. Append a new dated snapshot and record material changes.

## Data status and limitations
The repository contains independent source-specific snapshots for 218 World Bank economies and 193 UNDP HDI-classified rows, plus two explicit UNDP unavailable records. These files are published and remain separate. The canonical entity register scaffold has been added on a feature branch but remains header-only; it has **not** been populated or validated for every country/area. A separate 218-row World Bank-only staging extract is available; it deliberately leaves ISO/M49, IMF and UNDP fields blank rather than inferring identifiers or joining on names. IMF, World Bank and UNDP classifications have different coverage universes; some entities may be absent or named differently. Do not infer a cross-source match from similar names.

M49 remains an external official reference. No M49-derived rows, names, codes or geography have been copied into the repository. No email permission request is planned. Before any M49 content is copied, cached, transformed or redistributed, document the applicable dataset-specific reuse terms and confirm that they cover the intended repository and use. If that cannot be established, keep M49 as a linked external reference or select another independently licensed geographic reference after reviewing its coverage and terms.

The source-specific snapshots contain no M49-derived identifiers and no cross-source name joins. Do not manufacture a value to fill a gap.

## Update cadence
- UN M49: check for changes at each scheduled quarterly register review and before major scope expansion; keep the source as an external reference unless a compliant reuse method is documented.
- IMF WEO: refresh when a new April or October WEO vintage is released, only after applicable permission conditions are met.
- World Bank income groups: refresh each 1 July fiscal-year release.
- UNDP HDI: refresh on each Human Development Report/data release.
- Special memberships: refresh when the responsible organisation publishes a formal change.

## Acceptance tests for a populated release
- Every authorised M49 country/area row is represented exactly once in the canonical register, or an approved alternative reference is documented.
- ISO alpha-3 and authorised M49 codes are unique where assigned; M49 leading zeroes are preserved.
- Every classification value has a source URL and vintage/reference year.
- Missing and non-covered values are explicit and never silently inferred.
- Country/territory status and contested designations are represented neutrally.
- Region filters return complete and internally consistent country/area sets.
- A sample cross-check from every world region matches the current official source.
- Historical snapshots remain retrievable after refresh.
- All source reuse conditions are satisfied for repository visibility and intended use.


## Canonical entity-register implementation status

The relational register design is documented in [REGISTER_SCHEMA.md](REGISTER_SCHEMA.md). The master entity table and linked identifier, relationship, alias, classification, membership and crosswalk tables have been added as header-only CSV scaffolds on the feature branch. No Natural Earth records or new cross-source mappings have been imported. The validator checks schema headers, internal entity references, identifier uniqueness within namespaces, controlled values and prohibited automatic name-only mappings. An empty scaffold is not a complete register; production validation fails closed unless `--allow-empty` is explicitly supplied for schema-only checks.

Natural Earth Admin-0 Map Units is pinned to the publisher-maintained `nvkelso/natural-earth-vector` repository, tag `v5.1.1`, commit `9380cca83db5f9aef52d5e762765100745f84b27`. The source manifest records individual Git blob SHA-1 values and byte lengths for every required shapefile component; `scripts/import_natural_earth_map_units.py` downloads the exact commit files, verifies each Git object hash and byte length, then checks the version, schema and 298-feature count. Imported map units are assigned `UNDETERMINED_PENDING_REVIEW`, `PENDING_REVIEW` and `REVIEW_REQUIRED`; the import does not infer sovereignty, legal status, or cross-source classifications. Natural Earth is cartographic reference data, not a sovereignty authority. M49 and IMF reuse gates remain unchanged.


## Natural Earth staging and unmatched-source review

The pinned Natural Earth v5.1.1 layer has been imported in CI to a temporary artifact: 298 map units, all held as pending review. A separate review-only reconciliation compares the 218 World Bank FY2027 and 195 UNDP HDR 2026 source rows against those map units. Candidate crosswalks and classification values remain pending and are not production joins.

The unmatched review queue is documented in [ENTITY_REVIEW_QUEUE.md](ENTITY_REVIEW_QUEUE.md) and is generated by `scripts/build_entity_review_queue.py`. It records alternative identifier and curated name/component suggestions while preserving unresolved cases such as composite statistical areas and parent countries represented by constituent map units. No verified mappings or production register changes are created by the queue generator. The canonical master register remains unpopulated; M49 and IMF reuse restrictions remain in force.
