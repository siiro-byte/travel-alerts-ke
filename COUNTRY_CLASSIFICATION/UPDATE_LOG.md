# Update log

## 2026-12-22 — Initial framework
- Added the global country-classification framework and source/methodology notes for UN M49, IMF WEO, World Bank income groups and UNDP HDI.
- Added neutral country/area and territory handling, source-vintage requirements, research integration rules and a master-register CSV schema.
- Recorded source vintages located during setup: IMF WEO October 2026; World Bank FY2027; UNDP HDR 2026 (HDI reference data 2025); current online UN M49 table.

## 2026-12-22 — Data reuse audit
- Added `DATA_REUSE_AUDIT.md` documenting source-specific reuse conditions for UN M49, IMF WEO, World Bank FY2027 and UNDP HDR 2026.
- IMF bulk extraction remains on hold pending explicit permission for automated bulk download and confirmation of potential commercial reuse conditions.
- M49 content remains outside the repository pending a verified reuse basis.

## 2026-12-22 — Source-file retrieval and feasibility
- Initial local retrieval attempts failed; the project stopped rather than reconstructing country-level datasets from partial excerpts.
- Added a manual-only GitHub Actions feasibility workflow for official World Bank FY2027 and UNDP HDR 2026 XLSX retrieval and workbook inspection.
- The feasibility workflow subsequently completed successfully and produced source workbooks plus a manifest with source SHA-256 values.

## 2026-12-22 — World Bank and UNDP source-specific population and publication
- Retrieved and SHA-256 verified the official World Bank FY2027 and UNDP HDR 2026 Table 1 workbooks from the successful feasibility workflow artifact.
- Published `data/WORLD_BANK_FY2027.csv`: 218 economies; 48 aggregate/group rows excluded; 73 absent lending assignments marked `NOT_CLASSIFIED`.
- Published `data/UNDP_HDR2026_HDI.csv`: 193 classified rows and two explicit `NOT_AVAILABLE` records (Korea (Democratic People's Rep. of) and Monaco).
- Published `data/POPULATION_VALIDATION_REPORT.json` and added a hash-pinned extraction script, source attribution/licence notes, population report and three automated snapshot tests.
- Successful publication workflow run: https://github.com/siiro-byte/travel-alerts-ke/actions/runs/51101325989
- **Validation:** source-specific snapshots passed the repository tests and were read back from GitHub `main`. This did not populate or reconcile the combined master register.

## 2026-12-22 — M49 permission and documentation correction
- Rechecked the current UN M49 page and UN website terms. The M49 page directs enquiries to `statistics@un.org`; general UN website terms restrict redistribution and derivative works without permission, unless specific material terms provide otherwise.
- Prepared `UN_M49_PERMISSION_REQUEST.md` for written clarification/permission covering public repository redistribution, derivative mapping, automated retrieval, attribution, versioning and potential commercial use. The request has not been sent.
- Corrected stale documentation that incorrectly described the already-published World Bank and UNDP CSV snapshots as pending publication.
- Updated M49 capture instructions to make repository import conditional on written permission or a documented alternative lawful basis.
- No M49 data was imported, no master register was populated, and no IMF data was downloaded.

## 2026-12-22 — World Bank-only register staging
- Added `data/WORLD_BANK_REGISTER_STAGE_FY2027.csv` with 218 World Bank economy records and unique World Bank codes.
- Preserved the source's economy names, World Bank regional assignments, FY2027 income groups and lending categories.
- Left ISO, UN M49, IMF and UNDP fields blank; no cross-source name matching or identifier inference was performed.
- Marked every row `SOURCE_SPECIFIC_ONLY`. This is a staging extract, not a completed or comprehensive country/area master register.

## 2026-12-22 — Retire M49 email permission request workflow
- Removed the unsent draft permission request and references to sending it.
- Recorded that no email request will be pursued.
- Retained the source-reuse compliance gate: no M49-derived content is to be copied, cached, transformed or redistributed until the applicable reuse terms are documented for the intended repository use.
- M49 remains an external reference; this change does not assert that its data are unrestricted for redistribution.
