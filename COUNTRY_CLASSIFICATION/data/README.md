# Source-specific classification snapshots

**Snapshot date:** 22 December 2026. These are independent source datasets, not a merged country register.

## Published files

The following files are committed to this repository and were verified on the `main` branch:

- `WORLD_BANK_FY2027.csv` — 218 country/economy records from the World Bank FY2027 country and lending groups workbook. The workbook's 48 aggregate/group rows are excluded. World Bank codes and economy names are preserved as published. `NOT_CLASSIFIED` is used for lending category where the source has no lending assignment.
- `UNDP_HDR2026_HDI.csv` — 193 classified country/territory rows plus two rows explicitly shown by UNDP under “Other countries or territories” with no HDI value: Korea (Democratic People's Rep. of) and Monaco. Those two are recorded as `NOT_AVAILABLE`, not zero and not assigned an HDI category.
- `POPULATION_VALIDATION_REPORT.json` — row counts, source SHA-256 values, source references and scope controls.

The snapshots were built from the SHA-256-pinned official workbooks and passed the repository's three snapshot validation tests. The manual-only [Classification Source Population workflow](https://github.com/siiro-byte/travel-alerts-ke/actions/workflows/classification_source_population.yml) rebuilds and publishes them. It does not schedule refreshes.

## Source attribution and reuse

**World Bank** — *World Bank Country and Lending Groups*, FY2027, effective 1 July 2026 to 30 June 2027. Source: https://ddh-openapi.worldbank.org/resources/DR0095333/download. Dataset terms: CC BY 4.0, subject to source-specific exceptions. Attribution: The World Bank, *World Bank Country and Lending Groups*, source URL above, accessed 22 December 2026. Changes: aggregate/group rows removed; fields renamed and source vintage and checksum recorded in the validation report. Do not imply World Bank endorsement. Terms: https://www.worldbank.org/ext/en/legal/terms-conditions/datasets.

**United Nations Development Programme** — *Human Development Report 2026, Statistical Annex, Table 1: Human Development Index and its components*, HDI reference year 2025. Source: https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.xlsx. Licence: CC BY 3.0 IGO. Attribution: UNDP Human Development Report Office, HDR 2026 Statistical Annex Table 1, source URL above, accessed 22 December 2026. Changes: extracted rank, HDI value and the source's four category bands; retained the two rows without HDI values as explicit unavailable records; added source metadata. Licence: https://creativecommons.org/licenses/by/3.0/igo/; UNDP terms: https://hdr.undp.org/copyright-and-terms-use.

UNDP recalculates the HDI series annually. Values and rankings from different HDR vintages should not be compared directly without explaining the recalculation. The dataset does not measure travel safety, visa access or tourist readiness.

## Scope limits
- No UN M49 rows, names, codes or geography were copied or derived into these files. M49 remains an external reference pending written permission or an approved alternative reuse strategy.
- Review-only cross-source matching candidates have been generated in temporary staging; none are verified and no production joins are made. Do not join UNDP names to World Bank codes without a separately documented, reviewed mapping.
- These files do not populate `MASTER_COUNTRY_REGISTER_TEMPLATE.csv`.
- IMF WEO bulk data is excluded pending explicit permission for automated bulk retrieval and confirmation of reuse conditions.
- World Bank “country/economy” and UNDP “country” labels do not determine sovereignty or political status.

## Rebuild

Use Python 3.12+ and `openpyxl==3.1.5`. First retrieve the exact official XLSX source files, then run:

```bash
python scripts/build_country_classification_datasets.py \
  --world-bank-xlsx /path/to/world_bank_country_lending_groups_fy2027.xlsx \
  --undp-xlsx /path/to/undp_hdr2026_hdi_table1.xlsx \
  --output-dir COUNTRY_CLASSIFICATION/data \
  --retrieved-at-utc "2026-12-22T15:31:55Z"
```

The builder verifies the expected source SHA-256 values and source workbook structure before writing CSVs. It fails closed if the source files differ; update the pinned hashes only after reviewing a new official vintage and updating the documentation. The build is intentionally manual and does not modify the master register.
