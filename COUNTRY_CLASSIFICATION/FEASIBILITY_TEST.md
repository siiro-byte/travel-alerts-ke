# Classification source feasibility test

**Scope:** one manually triggered GitHub Actions run that tests retrieval and XLSX structure for the official World Bank FY2027 and UNDP HDR 2026 Table 1 sources.

## What it does

1. Downloads the two official XLSX files directly from their publisher URLs.
2. Checks HTTP response, minimum payload size, XLSX/ZIP signature and archive integrity.
3. Opens each workbook read-only and inventories worksheet names and dimensions.
4. Searches the first 20 rows of each sheet for a likely country/economy header.
5. Emits a JSON manifest and retains both original source workbooks as a seven-day GitHub Actions artifact.

## What it deliberately does not do

- It does not extract classification values into repository CSV files.
- It does not join or reconcile country names or ISO codes.
- It does not alter the master country register or commit downloaded data.
- It does not claim full source coverage or validate category assignments.
- It does not download IMF WEO data.

## Trigger and result

Open Actions → Classification Source Feasibility Test → Run workflow in GitHub. The workflow is manual-only (workflow_dispatch) and has read-only repository permissions. Download the artifact named classification-source-feasibility after the run.

A successful run proves only that the two source files were retrievable and structurally readable by the runner. A failed run preserves per-source diagnostics where possible and exits non-zero. No source data are published.

## Official sources and reuse

- World Bank FY2027: https://ddh-openapi.worldbank.org/resources/DR0095333/download. World Bank dataset terms generally use CC BY 4.0, subject to source-specific exceptions and attribution.
- UNDP HDR 2026 Table 1: https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.xlsx. UNDP HDR materials use CC BY 3.0 IGO; attribution and notice of changes are required.

Before any later redistribution, recheck current dataset-specific terms and source metadata. This test's manifest records the URLs and vintage labels used for retrieval.

## Acceptance criteria

- Both downloads return valid XLSX archives.
- Both workbooks open with the pinned openpyxl version.
- At least one likely country/economy header is found in each workbook.
- The manifest contains retrieval timestamp, source URL, file size, SHA-256, sheet names/dimensions, detected header rows and status.
- The workflow produces a seven-day artifact.
- No repository classification data file or master register is modified.
