# Update log

## 2026-12-22 — Initial framework

- Added the global country-classification framework and source/methodology notes for UN M49, IMF WEO, World Bank income groups and UNDP HDI.
- Added neutral country/area and territory handling, source-vintage requirements, research integration rules and a master-register CSV schema.
- Recorded latest source vintages located during setup: IMF WEO October 2026; World Bank FY2027; UNDP HDR 2026 (HDI reference data 2025); current online UN M49 table.
- **Not completed:** country/area rows have not yet been imported; IMF, World Bank and UNDP country-level values have not yet been reconciled; automated validation and refresh are not implemented.
- Next required phase: acquire official machine-readable datasets, populate the canonical register, manually resolve unmatched entity names, run acceptance tests and publish a dated first data snapshot.
