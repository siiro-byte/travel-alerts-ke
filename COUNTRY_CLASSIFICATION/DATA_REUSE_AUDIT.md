# Classification data reuse and population audit

**Audit date:** 22 December 2026  
**Repository:** `siiro-byte/travel-alerts-ke`  
**Purpose:** Establish which official classification datasets can be populated into repository data files without assuming that access equals permission to redistribute.

## Decision summary

| Source | Verified source / vintage | Reuse position | Population decision |
|---|---|---|---|
| UN Statistics Division M49 | Current online M49 table | Official online table provides the authoritative country/area names, codes and geographic hierarchy. This project has selected the live official table as its reference and lookup source rather than copying an unofficial mirror. | Keep as live reference/lookup. Do not import a substitute M49 master list in this phase. |
| IMF WEO | October 2026 WEO | IMF's special statistical-data terms permit download, extraction, copying, derivative works, publication and distribution with accurate attribution. However, IMF terms prohibit automated bulk downloads without explicit permission and direct potential commercial reuse enquiries to copyright@imf.org. General content terms separately restrict systematic automated copying. | **HOLD bulk population.** Do not automate a bulk download or mirror the full IMF country-group composition file without explicit permission. Continue to cite the official WEO vintage and methodology. |
| World Bank | FY2027 country and lending groups; 2025 Atlas GNI thresholds | World Bank dataset terms generally permit copying, adaptation and sharing under CC BY 4.0, with attribution, a link to terms, no implied endorsement and exceptions for third-party datasets. The official country-and-lending-groups page publishes the current group lists and thresholds. | **Eligible for population**, subject to extracting the official source, filtering aggregate records, preserving economy names and recording FY2027. No file has yet been imported or validated. |
| UNDP | Human Development Report 2026; HDI data year 2025 | UNDP's HDR website materials are under CC BY 3.0 IGO. Attribution, license link and notice of changes are required. UNDP states HDI values and rankings are recalculated annually; historical vintages must not be treated as directly comparable. | **Eligible for population**, using the official 2026 Table 1 and its country/territory coverage. Preserve missing HDI values as unavailable, not zero. No file has yet been imported or validated. |

## Verified source facts

### UN Statistics Division — M49

- Official source: https://unstats.un.org/unsd/methodology/M49/
- The current online table supplies country/area names, three-digit M49 codes, ISO alpha-3 identifiers and geographic groupings.
- M49 states that statistical group assignments do not imply political or sovereign status.
- The project decision is to retain this official table as the live geographic reference and use its codes/geography as lookup keys. Do not replace it with a third-party mirror or infer political status from M49.

### IMF — WEO

- Official dataset: https://data.imf.org/Datasets/WEO
- Vintage located: October 2026.
- The official portal identifies a downloadable entire-dataset workbook with country, country-group and commodity-price sheets.
- IMF statistical-data terms permit reuse with attribution and require data to be represented accurately; material transformation must be disclosed.
- IMF site terms prohibit bulk downloads by automated technology without explicit permission. Potential commercial reuse requires contacting copyright@imf.org.
- The repository is public and its future commercial use has not been ruled out. Therefore, no automated bulk extraction or redistribution of the WEO country-group composition dataset is approved by this audit.

### World Bank

- Official classification page: https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups-
- Current fiscal year: FY2027, based on 2025 Atlas-method GNI per capita.
- Thresholds published for FY2027: low income at USD 1,175 or less; lower-middle income USD 1,176–4,635; upper-middle income USD 4,636–14,375; high income above USD 14,375.
- The World Bank page uses “country” and “economy” interchangeably for territories with separate statistical reporting; this does not imply political independence.
- The API includes aggregate entities as well as country/economy records. Aggregate records must be excluded from the country/area register, not treated as countries.
- Attribution must identify the World Bank, dataset and source URL. Do not imply World Bank endorsement. Check metadata for third-party exceptions before redistributing any particular dataset.

### UNDP — HDI

- Official report: https://hdr.undp.org/content/human-development-report-2026
- Official Table 1: https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.pdf
- Report posted 1 December 2026; HDI reference data year is 2025.
- Table 1 presents ranked country/territory rows across the four human-development categories and a separate “Other countries or territories” section with entries for which HDI values are unavailable.
- The “Other countries or territories” rows must be retained as explicit non-availability records if included in the source-specific file; do not assign an HDI category or numeric value.
- UNDP says the complete HDI series is recalculated annually using the latest data and methodology. Keep the report vintage and reference year and do not directly compare values from different report vintages without explaining the recalculation.

## Data population gate

The combined master register must not be described as complete until all of the following are true:

1. The selected official source file or table has been retrieved and its actual file format and coverage recorded.
2. Each source's reuse terms have been checked for the intended storage and redistribution.
3. Records are joined by ISO identifiers where available; name-only matches are manually reviewed.
4. Aggregate rows are excluded from country/area rows and separately documented where useful.
5. Source-specific non-coverage is retained as `NOT_CLASSIFIED`, `NOT_AVAILABLE` or `NOT_APPLICABLE`; blanks are not interpreted as negative values.
6. Dataset vintage, reference year, retrieval date and source URL are recorded.
7. Duplicate keys, unmatched names, missing values and regional totals are validated.
8. The final file is read back from GitHub and checked against the acceptance tests in `README.md`.

## Current execution status

- **Verified:** repository write access; official source pages; source vintages; source-specific reuse terms; successful GitHub Actions download and workbook inspection; source-file SHA-256 values.
- **Completed locally:** source-specific World Bank FY2027 and UNDP HDR 2026 CSV snapshots have been generated and passed three validation tests. The generated CSVs are not yet committed to the repository; run the manual `Classification Source Population` workflow to publish them. See `data/README.md` and `POPULATION_REPORT_2026-12-22.md`.
- **Not completed:** no M49-derived country/area register or cross-source join has been created; the master register remains a template.
- **Blocked:** IMF bulk dataset population pending explicit permission for automated bulk download and confirmation of any commercial reuse conditions. M49 redistribution remains on hold pending permission or an approved alternative reference strategy.
- **Next safe execution step:** resolve M49 licensing/reference strategy, then create a reviewed mapping and merge only after unmatched and ambiguous entities are documented.


## Execution attempt — 22 December 2026

- Located the World Bank's official FY2027 current-classification XLSX resource: https://ddh-openapi.worldbank.org/resources/DR0095333/download.
- Located the official UNDP HDR 2026 Table 1 PDF: https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.pdf.
- Attempted to retrieve both official files into the available execution environment for structured parsing. Both file-download attempts failed. No local source file was obtained, parsed or transformed.
- The web research view exposes the World Bank FY2027 group lists and parsed UNDP table content, but that is not a verified substitute for obtaining and validating the complete source files for a programmatic population run.
- **Stop condition:** do not create country-level CSVs from partial excerpts or manually reconstructed lists. Population remains pending until the official files can be retrieved through a permitted, working route.


## Feasibility workflow added — 22 December 2026

- Added `scripts/fetch_classification_sources.py`, which downloads the two official XLSX sources, checks archive integrity, inventories workbook sheets/dimensions and searches for likely country/economy header rows.
- Added `.github/workflows/classification_source_feasibility.yml`. It is manual-only (`workflow_dispatch`), uses read-only repository permissions, pins `openpyxl==3.1.5`, and uploads source files plus a manifest as a seven-day artifact.
- Added synthetic workbook tests for successful header detection and fail-closed behaviour when no country header exists.
- Added `COUNTRY_CLASSIFICATION/FEASIBILITY_TEST.md` describing scope and acceptance criteria.
- Local syntax compilation and both synthetic workbook tests passed in the available container.
- **Not yet executed on GitHub Actions:** the available GitHub connection supports repository writes and workflow/run reads, but exposes no workflow-dispatch action. The owner must start the manual run from GitHub Actions. No claim is made that the runner can download either file until that run completes.
- No country-level dataset was extracted, reconciled, committed or merged into the master register.


## Source-specific population completed — 22 December 2026

- Retrieved and SHA-256 verified the official World Bank FY2027 and UNDP HDR 2026 XLSX workbooks from the successful manual GitHub Actions artifact; SHA values match the feasibility manifest.
- Generated locally `data/WORLD_BANK_FY2027.csv`: 218 economy rows; 48 aggregate/group rows excluded; all income groups present; 73 lending categories explicitly marked `NOT_CLASSIFIED` where not supplied. Repository publication awaits the manual population workflow.
- Generated locally `data/UNDP_HDR2026_HDI.csv`: 193 classified rows and two explicit no-HDI rows (Korea (Democratic People's Rep. of) and Monaco) with `NOT_AVAILABLE`. Repository publication awaits the manual population workflow.
- Added a reproducible, hash-pinned extraction script, validation report, attribution/licence notes and three automated snapshot tests.
- **Scope control:** no M49 data copied; no M49/ISO join; no cross-source name matching; no master-register population; no IMF data; no automated refresh.
- UNDP attribution follows CC BY 3.0 IGO and includes the annual recalculation comparability warning. World Bank attribution follows CC BY 4.0 dataset terms and includes a no-endorsement statement.
- **Result:** source-specific extraction and snapshot validation PASS. Combined register remains pending.
