# Global Country Classification System

**Status:** World Bank FY2027 and UNDP HDR 2026 source files have been extracted and validated locally; repository publication is pending one manual GitHub Actions run. The combined country/area register remains pending.
**Owner:** Travel Alerts.ke
**Scope:** All countries and territories relevant to global travel research.
**Reference snapshot:** 22 December 2026

## Purpose

Provide a consistent, source-traceable country and territory reference layer for regional research, global coverage, traveller-impact analysis and source discovery. This is a research taxonomy, not a ranking of destinations and not a measure of travel safety.

## Files

- `MASTER_COUNTRY_REGISTER_TEMPLATE.csv` — canonical schema for the eventual country/area register. It remains an unpopulated template.
- `data/` — destination for independent World Bank FY2027 and UNDP HDR 2026 CSV snapshots, attribution notes and validation report. The CSV outputs are committed by the manual population workflow.
- `POPULATION_REPORT_2026-12-22.md` — extraction scope, validation results and remaining gates.
- `UN_CLASSIFICATIONS.md` — UN M49 geography and special development groupings.
- `IMF_CLASSIFICATIONS.md` — IMF World Economic Outlook economy groups.
- `WORLD_BANK_CLASSIFICATIONS.md` — World Bank income and operational groupings.
- `UNDP_HDI_CLASSIFICATIONS.md` — Human Development Index categories and current report vintage.
- `SPECIAL_COUNTRY_GROUPS.md` — treatment of territories, disputed status, regional blocs and special cases.
- `RESEARCH_INTEGRATION.md` — how research uses these fields.
- `CLASSIFICATION_SOURCES.md` — authoritative source register and reference vintages.
- `UPDATE_LOG.md` — change history and data-population status.

## Core design rules

1. **One canonical identifier:** use ISO alpha-3 as the primary join key where assigned; retain UN M49 numeric code and ISO alpha-2 as additional identifiers. Preserve M49 codes as three-character strings, including leading zeroes.
2. **Country is not always territory:** use the neutral record label `country_or_area` and a separate `entity_type`. Do not silently equate statistical economies, territories and sovereign states.
3. **Separate classifications:** never collapse UN geography, UN special groupings, IMF WEO groups, World Bank income groups and UNDP HDI categories into one “developed/developing” field.
4. **Version every value:** store source organisation, source URL, publication/vintage, effective period or reference year, retrieval date and record status for each classification family.
5. **Unknown is not negative:** use `NOT_CLASSIFIED`, `NOT_AVAILABLE`, `NOT_APPLICABLE` or `PENDING_VERIFICATION`; never infer a negative status from a missing row.
6. **No ranking bias:** economic or development category must not determine alert priority, editorial treatment, traveller risk or research volume.
7. **Preserve history:** do not overwrite previous classification vintages. Append a new dated snapshot and record material changes.

## Data status and limitations

The first source-specific snapshots have been extracted and locally validated for 218 World Bank economies and 193 UNDP HDI-classified rows, plus two explicit UNDP unavailable records. Repository publication is pending the manual population workflow. They are intentionally kept separate. The master register has **not yet been populated or validated for every M49 country/area**. IMF, World Bank and UNDP classifications have different coverage universes; some entities may be absent or named differently. Do not infer a cross-source match from similar names.

The eventual master-register pass must use a permission-cleared M49 reference strategy and then join each institution's dataset by verified identifiers where possible. Name-only matches require manual review. The current source-specific snapshots deliberately contain no M49-derived identifiers or cross-source name joins. Do not manufacture a value to fill a gap.

## Update cadence

- UN M49: check for changes at each scheduled quarterly register review and before major scope expansion.
- IMF WEO: refresh when a new April or October WEO vintage is released.
- World Bank income groups: refresh each 1 July fiscal-year release.
- UNDP HDI: refresh on each Human Development Report/data release.
- Special memberships: refresh when the responsible organisation publishes a formal change.

## Acceptance tests for a populated release

- Every M49 country/area row is represented exactly once in the canonical register.
- ISO alpha-3 and M49 codes are unique where assigned; M49 leading zeroes are preserved.
- Every classification value has a source URL and vintage/reference year.
- Missing and non-covered values are explicit and never silently inferred.
- Country/territory status and contested designations are represented neutrally.
- Region filters return complete and internally consistent country/area sets.
- A sample cross-check from every world region matches the current official source.
- Historical snapshots remain retrievable after refresh.
