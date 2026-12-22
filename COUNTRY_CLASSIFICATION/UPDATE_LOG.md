# Update log

## 2026-12-22 — Initial framework

- Added the global country-classification framework and source/methodology notes for UN M49, IMF WEO, World Bank income groups and UNDP HDI.
- Added neutral country/area and territory handling, source-vintage requirements, research integration rules and a master-register CSV schema.
- Recorded latest source vintages located during setup: IMF WEO October 2026; World Bank FY2027; UNDP HDR 2026 (HDI reference data 2025); current online UN M49 table.
- **Not completed:** country/area rows have not yet been imported; IMF, World Bank and UNDP country-level values have not yet been reconciled; automated validation and refresh are not implemented.
- Next required phase: acquire official machine-readable datasets, populate the canonical register, manually resolve unmatched entity names, run acceptance tests and publish a dated first data snapshot.

## 2026-12-22 — Data reuse audit

- Added `DATA_REUSE_AUDIT.md` documenting verified source vintages and source-specific reuse conditions for UN M49, IMF WEO, World Bank FY2027 and UNDP HDR 2026.
- Updated the source register to distinguish source-page access from actual dataset import and validation.
- World Bank and UNDP datasets are eligible for a source-specific population pass subject to attribution, coverage and validation checks.
- IMF bulk extraction is on hold because IMF terms prohibit automated bulk downloads without explicit permission; potential commercial reuse also requires contacting the IMF.
- **Not completed:** no source-specific country-level data file or populated master register has been committed.
- Next step: extract and validate World Bank FY2027 and UNDP HDR 2026 as separate datasets, then reconcile against the agreed M49 lookup approach.


## 2026-12-22 — Source-file retrieval blocker

- Located the official World Bank FY2027 classification XLSX and UNDP HDR 2026 HDI Table 1 PDF download resources.
- Attempts to retrieve both files into the available execution environment failed; no source file was obtained, parsed or transformed.
- The official web pages and parsed excerpts are not being substituted for complete machine-readable source files.
- **Stopped before data population:** no reconstructed or partial country-level CSVs were created. Resume only when the official files can be retrieved through a permitted working route.


## 2026-12-22 — Manual source feasibility workflow added

- Added a manual-only GitHub Actions workflow for official World Bank FY2027 and UNDP HDR 2026 XLSX download and workbook structure inspection.
- Added a read-only downloader/inspector, synthetic workbook tests and feasibility documentation.
- Local Python compilation and both unit tests passed.
- GitHub Actions execution remains pending because no workflow-dispatch capability is exposed through the connected GitHub tools; manual owner trigger required.
- No classification data was committed and the master register remains unpopulated.


## 2026-12-22 — World Bank and UNDP source-specific population

- Retrieved and SHA-256 verified the official World Bank FY2027 and UNDP HDR 2026 Table 1 workbooks from the successful feasibility workflow artifact.
- Generated locally `data/WORLD_BANK_FY2027.csv` with 218 economies; excluded 48 aggregate/group rows; preserved 73 absent lending assignments as `NOT_CLASSIFIED`. Repository publication awaits the manual workflow.
- Generated locally `data/UNDP_HDR2026_HDI.csv` with 193 classified rows and two explicit `NOT_AVAILABLE` records for Korea (Democratic People's Rep. of) and Monaco. Repository publication awaits the manual workflow.
- Added a hash-pinned extraction script, source attribution/licence notes, population report and three automated snapshot tests.
- No M49-derived content, ISO reconciliation, cross-source name matching, master-register population, IMF data or automated refresh was introduced.
- **Status:** local source-specific extraction and validation complete; manual GitHub Actions publication remains pending; combined register remains pending M49 permission/reference strategy and reviewed entity mapping.
