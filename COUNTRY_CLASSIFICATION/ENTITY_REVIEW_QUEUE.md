# Unmatched entity review queue

**Scope:** World Bank FY2027 (218 economy records) and UNDP HDR 2026 (195 country/territory rows), compared with Natural Earth v5.1.1 Admin-0 map units (298 cartographic units).

## Purpose and limits

This queue records unmatched or ambiguous source records and discovery-only candidate map units. It is not a country list, a legal-status register, or an approved crosswalk. Every row remains `PENDING_REVIEW`. No entity, classification, relationship or production mapping is created by this queue builder.

Natural Earth names and boundaries are cartographic. A source record may refer to a parent country/economy represented by several Natural Earth map units, or to a separately reported territory/economy. Never assign a parent source classification to one constituent map unit merely because its name looks similar.

## Matching logic

1. The existing first-pass World Bank candidates use exact `WB_A3` equality. The queue captures records not resolved by that pass.
2. Secondary exact matches against Natural Earth `ISO_A3_EH`, `ISO_A3` or `ADM0_ISO` are suggestions only. The World Bank identifier namespace is not silently re-labelled as an ISO identifier. If a code appears on multiple map units, it is explicitly labelled `MULTI_MAP_UNIT_CODE_REVIEW` and cannot be selected automatically.
3. Exact normalised names and the curated alias dictionary are discovery aids only. They never verify a crosswalk.
4. Multi-unit suggestions indicate a possible missing parent entity or composite statistical unit. They do not establish the relationship type.
5. Records with no defensible candidate remain unresolved and may require a new pending entity after scope and source identity review.

## Important review cases

| Source name | Natural Earth candidates / issue | Required review |
|---|---|---|
| Belgium | Flemish, Walloon and Brussels map units; no single Belgium parent map unit | Create a distinct parent candidate only after checking authoritative Belgian administrative/statistical sources; keep constituent units separate. |
| United Kingdom | England, Scotland, Wales and Northern Ireland map units; no single UK parent map unit | Create a parent candidate and source explicit constituent relationships; do not treat Crown Dependencies as constituent countries. |
| Bosnia and Herzegovina | Federation of Bosnia and Herzegovina, Republika Srpska and Brčko District map units | Create/verify parent entity and administrative relationships from authoritative sources. |
| Antigua and Barbuda | Antigua and Barbuda map units | Review whether a parent statistical entity is required; do not map national classification to one island. |
| Palestine, State of | Gaza and West Bank map units | Keep the source's own naming/status; review a separate parent statistical entity and sourced geographic relationships without legal-status inference. |
| Channel Islands (World Bank code CHI) | Composite/ambiguous statistical unit; Jersey and Guernsey are separate map units | Do not select one island; review a composite statistical-economy entity and its components. |
| Naoero / Nauru; Türkiye / Turkey; Viet Nam / Vietnam; Korea names | Name variants / transliterations | Confirm identity from the originating source and an authoritative country/territory source before crosswalking. |

## Queue fields

- `source_name`, `source_identifier`, `source_entity_name`, `source_url`, `source_vintage`, `reference_year`: original source record and provenance.
- `issue_type`, `suggested_action`: reason it needs review and proposed next review action.
- `suggested_entity_ids`, `suggested_entity_names`, `suggestion_basis`: map-unit leads only; may be blank where no candidate was found.
- `review_status`, `reviewer`, `reviewed_at_eat`, `review_notes`: manual review control fields. Do not mark VERIFIED without source evidence and an explicit identity decision.

## Source provenance and reuse

- World Bank FY2027 source CSV: `data/WORLD_BANK_FY2027.csv`; original source https://ddh-openapi.worldbank.org/resources/DR0095333/download. Its published source-specific snapshot and reuse attribution are documented in `data/README.md`.
- UNDP HDR 2026 source CSV: `data/UNDP_HDR2026_HDI.csv`; original source https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.xlsx. Its CC BY 3.0 IGO attribution is documented in `data/README.md`.
- Natural Earth v5.1.1 source commit and component hashes are pinned in `data/NATURAL_EARTH_MAP_UNITS_SOURCE_MANIFEST.json`.
- UN M49 and IMF data remain excluded from bulk population under `DATA_REUSE_AUDIT.md`.

## Regeneration

CI creates `ENTITY_REVIEW_QUEUE.csv` and `entity-review-queue-report.json` inside a temporary staging artifact. The canonical master register, crosswalks and classification CSVs are not changed by this step. Regenerate with:

```bash
python scripts/build_entity_review_queue.py --source-dir .cache/natural-earth-map-units --output-dir .staging/entity-review-queue
```

The queue is a review worklist, not production data. All mappings remain pending until individually reviewed and evidenced.
