# Classification data reuse and population audit

**Audit date:** 22 December 2026  
**Repository:** `siiro-byte/travel-alerts-ke`  
**Purpose:** Establish which official classification datasets can be stored, transformed and redistributed without assuming that access equals permission to reuse.

## Decision summary

| Source | Verified source / vintage | Reuse position | Population decision |
|---|---|---|---|
| UN Statistics Division M49 | Current online M49 table | The official page supplies country/area names, three-digit M49 codes, ISO alpha-3 codes and geographic groupings. The general UN website terms contain restrictions on redistribution and derivative works; the applicability of any dataset-specific terms must be checked before repository reuse. | **EXTERNAL REFERENCE ONLY.** No M49-derived content is stored. Do not import or redistribute until the applicable reuse basis is documented for the intended use. |
| IMF WEO | October 2026 WEO | IMF statistical-data terms permit specified reuse with attribution, but the terms restrict automated bulk downloads without explicit permission; potential commercial reuse needs confirmation with IMF. | **HOLD bulk population.** No automated bulk extraction or redistribution without explicit permission and review of commercial-use conditions. |
| World Bank | FY2027 country and lending groups; 2025 Atlas GNI thresholds | World Bank dataset terms generally permit copying, adaptation and sharing under CC BY 4.0, subject to source-specific exceptions, attribution, link to terms and no implied endorsement. | **PUBLISHED.** Source-specific CSV contains 218 economies. Aggregate/group rows were excluded. No cross-source or M49 join. |
| UNDP | Human Development Report 2026; HDI data year 2025 | UNDP HDR materials are under CC BY 3.0 IGO. Attribution, licence link and notice of changes are required. HDI values and rankings are recalculated annually. | **PUBLISHED.** Source-specific CSV contains 193 classified rows and two explicit unavailable records. No cross-source or M49 join. |

## Verified source facts

### UN Statistics Division — M49
- Official source: https://unstats.un.org/unsd/methodology/M49/
- The current online table lists country/area names, three-digit M49 codes, ISO alpha-3 identifiers and geographic groupings.
- M49 assignments are for statistical convenience and do not imply political or other affiliation.
- The United Nations website terms: https://www.un.org/en/about-us/terms-of-use/ describe limits on redistribution and derivative works, unless specific material terms state otherwise.
- The official M49 page directs further enquiries to the UN Statistics Division at `statistics@un.org`.
- **Current decision:** no M49 names, codes, geographic groupings or derived mapping have been copied into this repository. The live official page is cited as an external reference only.
- No email permission request is planned. This is an operational decision, not a finding that M49 reuse is unrestricted.
- Before any M49 content is copied, cached, transformed or redistributed, record the applicable dataset-specific terms and verify that they cover public repository storage, redistribution, derivative mapping, automated retrieval and any commercial use. If the terms do not clearly permit the intended use, keep M49 external or choose another independently licensed reference.
- Do not treat public accessibility as evidence of permission to reproduce or redistribute the table.

### IMF — WEO
- Official dataset: https://data.imf.org/Datasets/WEO
- Vintage located: October 2026.
- IMF statistical-data terms permit specified reuse with attribution and require data to be represented accurately; material transformation must be disclosed.
- IMF site terms prohibit bulk downloads by automated technology without explicit permission. Potential commercial reuse requires confirmation with `copyright@imf.org`.
- The repository is public and future commercial use has not been ruled out. No automated bulk extraction or redistribution of the WEO country-group composition dataset is approved by this audit.

### World Bank
- Official classification page: https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups-
- Current fiscal year: FY2027, based on 2025 Atlas-method GNI per capita.
- FY2027 thresholds: low income at USD 1,175 or less; lower-middle income USD 1,176–4,635; upper-middle income USD 4,636–14,375; high income above USD 14,375.
- The source uses “country” and “economy” for territories with separate statistical reporting; this does not imply political independence.
- The downloaded workbook contains aggregate entities as well as country/economy records. Aggregate records were excluded from the published country/economy CSV.
- Attribution and source-specific exceptions are documented in [data/README.md](data/README.md).

### UNDP — HDI
- Official report: https://hdr.undp.org/content/human-development-report-2026
- Official Table 1: https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.xlsx
- Report posted 1 December 2026; HDI reference data year is 2025.
- Table 1 includes ranked country/territory rows and a separate “Other countries or territories” section with entries for which HDI values are unavailable.
- Korea (Democratic People's Rep. of) and Monaco are retained as explicit `NOT_AVAILABLE` records; no category or numeric value is inferred.
- UNDP recalculates the HDI series annually. Historical vintages should not be compared directly without explaining the recalculation.

## Data population and release gate

The combined master register must not be described as complete until all of the following are true:
1. The selected geographic reference has a documented reuse basis for the intended repository visibility and use.
2. Each source's reuse terms have been checked for the intended storage and redistribution.
3. Records are joined by documented compatible identifiers where possible; name-only matches are manually reviewed.
4. Aggregate rows are excluded from country/area rows and separately documented where useful.
5. Source-specific non-coverage is retained as `NOT_CLASSIFIED`, `NOT_AVAILABLE` or `NOT_APPLICABLE`; blanks are not interpreted as negative values.
6. Dataset vintage, reference year, retrieval date and source URL are recorded.
7. Duplicate keys, unmatched names, missing values and regional totals are validated.
8. The final file is read back from GitHub and checked against the acceptance tests in [README.md](README.md).

## Current execution status
- **Verified:** repository write access; official source pages; source vintages; source-specific reuse terms; successful GitHub Actions download and workbook inspection; source-file SHA-256 values.
- **Published and verified:** World Bank FY2027 CSV (218 economies), UNDP HDR 2026 HDI CSV (193 classified rows plus two unavailable rows), and population validation report. The files were read back from GitHub on `main`; see [POPULATION_REPORT_2026-12-22.md](POPULATION_REPORT_2026-12-22.md).
- **Not completed:** no M49-derived country/area register, no cross-source name matching, and no populated master register.
- **Blocked:** M49-derived repository population pending a documented reuse basis; IMF bulk data pending confirmation of automated-download and other reuse conditions.
- **Next safe step:** continue the register with independently reusable sources and keep M49 as a linked external reference unless a compliant reuse basis is documented.

## Historical execution notes
Earlier entries in `UPDATE_LOG.md` record the initial retrieval failures and the staged feasibility workflow. Those entries describe the status at the time; the later successful source-specific population and publication supersede the earlier pending-publication statements.
