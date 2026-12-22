# Country classification population report — 22 December 2026

## Outcome

A first source-specific population pass for World Bank FY2027 and UNDP HDR 2026 has been generated, validated and **published to the repository**. The CSVs are independent source snapshots, not a merged global master register. This release does not include UN M49 or IMF WEO data.

## Published records

| Dataset | Published rows retained | Excluded / unavailable | Notes |
|---|---:|---:|---|
| World Bank FY2027 | 218 economies | 48 aggregate/group rows excluded | All 218 have an income group and unique World Bank code; 73 have no lending category in the source and are marked `NOT_CLASSIFIED`. |
| UNDP HDR 2026 Table 1 | 193 classified rows | 2 rows without HDI values | Korea (Democratic People's Rep. of) and Monaco remain in the output with `NOT_AVAILABLE`; no HDI category or numeric value is inferred. |

World Bank income group counts: 25 low income, 47 lower-middle income, 59 upper-middle income, 87 high income.

UNDP HDI category counts: 82 very high, 45 high, 41 medium, 25 low; plus two unavailable records.

## Validation performed
- Verified source SHA-256 values against the downloaded GitHub Actions artifact manifest.
- Verified workbook names, worksheet and column structure before extraction.
- Preserved source names and World Bank codes without normalising them into ISO or M49 identifiers.
- Excluded World Bank aggregate/group rows (the source rows with no geographic region assignment).
- Checked World Bank code uniqueness and valid income-group labels.
- Applied UNDP category headings from Table 1 to the ranked rows; checked all four category labels are represented.
- Preserved the two UNDP no-HDI entries as explicit unavailable records.
- Recorded source URL, vintage, reference year, retrieval date and source checksum in the validation report.
- Ran three repository tests covering counts, uniqueness, category coverage, unavailable values and scope controls.
- Read back the published CSVs and validation report from GitHub and confirmed their presence on `main`.

## Publication verification
- World Bank CSV: https://github.com/siiro-byte/travel-alerts-ke/blob/main/COUNTRY_CLASSIFICATION/data/WORLD_BANK_FY2027.csv
- UNDP CSV: https://github.com/siiro-byte/travel-alerts-ke/blob/main/COUNTRY_CLASSIFICATION/data/UNDP_HDR2026_HDI.csv
- Validation report: https://github.com/siiro-byte/travel-alerts-ke/blob/main/COUNTRY_CLASSIFICATION/data/POPULATION_VALIDATION_REPORT.json
- Successful population workflow run: https://github.com/siiro-byte/travel-alerts-ke/actions/runs/51101325989

## Explicitly not done
- No UN M49 table was copied or redistributed.
- No M49-based geographic join, ISO reconciliation or sovereignty inference was performed.
- No World Bank-to-UNDP name matching was performed.
- No master register was populated.
- No IMF WEO data was downloaded or imported.
- No automated refresh was enabled.

## Acceptance status
**PASS for source-specific extraction, snapshot validation and repository publication.**

**PENDING for the combined canonical register.** That requires written permission or an approved alternative M49 reference strategy, reviewed cross-source entity mapping, and subsequent merge validation. IMF remains a separate permission gate.

## Sources and licences
- World Bank FY2027 country and lending groups: https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups ; dataset terms CC BY 4.0: https://www.worldbank.org/ext/en/legal/terms-conditions/datasets.
- UNDP HDR 2026 Table 1: https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.xlsx ; CC BY 3.0 IGO: https://hdr.undp.org/copyright-and-terms-use.
