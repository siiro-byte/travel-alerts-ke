#!/usr/bin/env python3
"""Build a review-only queue for unmatched WB FY2027 and UNDP HDR 2026 entities."""
from __future__ import annotations
import argparse, csv, json, re, unicodedata
from collections import Counter
from pathlib import Path
import shapefile

NE_SOURCE_URL = "https://github.com/nvkelso/natural-earth-vector/tree/v5.1.1/10m_cultural"
WB_SOURCE_URL = "https://ddh-openapi.worldbank.org/resources/DR0095333/download"
UNDP_SOURCE_URL = "https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.xlsx"
COLUMNS = [
    "queue_id", "source_name", "source_identifier", "source_entity_name", "source_url",
    "source_vintage", "reference_year", "issue_type", "suggested_action",
    "suggested_entity_ids", "suggested_entity_names", "suggestion_basis",
    "review_status", "reviewer", "reviewed_at_eat", "review_notes"
]

# These are discovery suggestions only. Each remains PENDING_REVIEW and requires
# independent source/identity review before any crosswalk or entity is created.
NAME_ALIASES = {
    "hong kong china sar": ["Hong Kong"],
    "belgium": ["Flemish", "Walloon", "Brussels"],
    "korea republic of": ["South Korea"],
    "united kingdom": ["England", "Scotland", "Wales", "N. Ireland"],
    "turkiye": ["Turkey"],
    "antigua and barbuda": ["Antigua", "Barbuda"],
    "bosnia and herzegovina": ["Fed. of Bos. & Herz.", "Rep. Srpska", "Brcko District"],
    "moldova republic of": ["Moldova"],
    "iran islamic republic": ["Iran"],
    "iran islamic republic of": ["Iran"],
    "viet nam": ["Vietnam"],
    "bolivia plurinational state of": ["Bolivia"],
    "venezuela bolivarian republic of": ["Venezuela"],
    "naoero": ["Nauru"],
    "palestine state of": ["Gaza", "West Bank"],
    "west bank and gaza": ["West Bank", "Gaza"],
    "british virgin islands": ["British Virgin Is."],
    "eswatini kingdom of": ["eSwatini"],
    "micronesia federated states of": ["Micronesia"],
    "lao peoples democratic republic": ["Laos"],
    "tanzania united republic of": ["Tanzania"],
    "congo democratic republic of the": ["Dem. Rep. Congo"],
    "korea democratic peoples rep of": ["North Korea"],
    "congo dem rep": ["Dem. Rep. Congo"],
    "gambia the": ["Gambia"],
    "egypt arab rep": ["Egypt"],
    "iran islamic rep": ["Iran"],
    "korea dem peoples rep": ["North Korea"],
    "korea rep": ["South Korea"],
    "lao pdr": ["Laos"],
    "micronesia fed sts": ["Micronesia"],
    "hong kong sar china": ["Hong Kong"],
}


def clean(value) -> str:
    if value is None:
        return ""
    text = str(value).strip()
    return "" if text in {"", "-99", "-999", "None"} else text


def normalise(value: str) -> str:
    value = unicodedata.normalize("NFKD", clean(value)).casefold().replace("’", "").replace("'", "")
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return " ".join(re.findall(r"[a-z0-9]+", value))


def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def build_queue(ne_rows: list[dict], wb_rows: list[dict], undp_rows: list[dict]) -> tuple[list[dict], dict]:
    by_ne_id = {clean(r.get("NE_ID")): r for r in ne_rows}
    name_index: dict[str, set[str]] = {}
    for r in ne_rows:
        eid = f"NE-MU-{clean(r.get('NE_ID'))}"
        for key_name in (r.get("NAME"), r.get("NAME_LONG")):
            key = normalise(key_name)
            if key:
                name_index.setdefault(key, set()).add(eid)
    code_index: dict[str, dict[str, set[str]]] = {}
    for r in ne_rows:
        eid = f"NE-MU-{clean(r.get('NE_ID'))}"
        for field in ("WB_A3", "ISO_A3_EH", "ISO_A3", "ADM0_ISO"):
            code = clean(r.get(field))
            if code:
                code_index.setdefault(field, {}).setdefault(code, set()).add(eid)

    queue: list[dict] = []

    def add(source_name, source_identifier, source_entity_name, source_url, vintage, ref_year,
            issue, action, ids, names, basis, notes):
        queue.append({
            "queue_id": f"{source_name.replace(' ', '_').upper()}:{source_identifier}",
            "source_name": source_name, "source_identifier": source_identifier,
            "source_entity_name": source_entity_name, "source_url": source_url,
            "source_vintage": vintage, "reference_year": ref_year,
            "issue_type": issue, "suggested_action": action,
            "suggested_entity_ids": ";".join(ids), "suggested_entity_names": ";".join(names),
            "suggestion_basis": basis, "review_status": "PENDING_REVIEW", "reviewer": "",
            "reviewed_at_eat": "", "review_notes": notes
        })

    # World Bank: include records not already matched by the exact WB_A3 candidate method.
    for row in wb_rows:
        code = clean(row.get("world_bank_code"))
        name = clean(row.get("world_bank_economy_name"))
        direct = code_index.get("WB_A3", {}).get(code, set())
        if len(direct) == 1:
            continue
        if len(direct) > 1:
            ids = sorted(direct)
            names = [clean(by_ne_id[eid.removeprefix("NE-MU-")].get("NAME")) for eid in ids]
            add("World Bank FY2027", code, name, WB_SOURCE_URL, "FY2027", "2025",
                "AMBIGUOUS_WB_A3_MATCH", "REVIEW_MULTIPLE_MAP_UNIT_CANDIDATES", ids, names,
                "Exact WB_A3 code occurs on multiple Natural Earth map units.",
                "Do not select a map unit automatically; determine whether the statistical economy is composite or a parent entity is needed.")
            continue
        # Secondary code fields are useful candidate evidence, but are not treated as WB_A3 equivalence.
        secondary = []
        for field in ("ISO_A3_EH", "ISO_A3", "ADM0_ISO"):
            matches = code_index.get(field, {}).get(code, set())
            if matches:
                secondary.extend((field, eid) for eid in sorted(matches))
        if secondary:
            ids = sorted({eid for _, eid in secondary})
            names = [clean(by_ne_id[eid.removeprefix("NE-MU-")].get("NAME")) for eid in ids]
            basis = "; ".join(f"{field} exact code -> {eid}" for field, eid in secondary)
            multiple = len(ids) > 1
            add("World Bank FY2027", code, name, WB_SOURCE_URL, "FY2027", "2025",
                "MULTI_MAP_UNIT_CODE_REVIEW" if multiple else "ALTERNATE_IDENTIFIER_CANDIDATE",
                "REVIEW_MULTIPLE_MAP_UNITS_AND_PARENT_SCOPE" if multiple else "REVIEW_CODE_NAMESPACE_AND_ENTITY_SCOPE",
                ids, names, basis,
                "Candidate only: World Bank code equals a Natural Earth ISO/admin code field, not WB_A3. "
                + ("The code occurs across multiple map units; review source scope and whether a parent/composite entity is required. " if multiple else "")
                + "Verify namespace compatibility and whether the target map unit represents the source economy.")
            continue
        key = normalise(name)
        exact = sorted(name_index.get(key, set())) if key else []
        if len(exact) == 1:
            eid = exact[0]
            target = clean(by_ne_id[eid.removeprefix("NE-MU-")].get("NAME"))
            add("World Bank FY2027", code, name, WB_SOURCE_URL, "FY2027", "2025",
                "EXACT_NAME_ONLY_CANDIDATE", "REVIEW_SOURCE_IDENTITY_AND_ADD_CROSSWALK_IF_CONFIRMED", [eid], [target],
                "Exact normalised economy name against Natural Earth NAME/NAME_LONG.",
                "Name-only suggestion; not a verified crosswalk. Confirm source entity scope and identity independently.")
            continue
        aliases = NAME_ALIASES.get(key, [])
        ids = []
        names = []
        for alias in aliases:
            hits = sorted(name_index.get(normalise(alias), set()))
            for eid in hits:
                if eid not in ids:
                    ids.append(eid)
                    names.append(clean(by_ne_id[eid.removeprefix("NE-MU-")].get("NAME")))
        if ids:
            parent = len(ids) > 1
            add("World Bank FY2027", code, name, WB_SOURCE_URL, "FY2027", "2025",
                "PARENT_ENTITY_OR_ALIAS_REVIEW" if parent else "CURATED_ALIAS_CANDIDATE",
                "CREATE_OR_REVIEW_PARENT_ENTITY" if parent else "REVIEW_CURATED_ALIAS",
                ids, names, "Curated discovery alias; component/map-unit names are listed only as leads.",
                "No automatic join. For multiple components, create a distinct parent entity only after authoritative relationship evidence is recorded.")
        else:
            add("World Bank FY2027", code, name, WB_SOURCE_URL, "FY2027", "2025",
                "NO_NATURAL_EARTH_CANDIDATE", "RESEARCH_AND_CREATE_PENDING_ENTITY_IF_IN_SCOPE", [], [],
                "No direct WB_A3, alternate code, exact-name or curated alias candidate found.",
                "World Bank statistical economy record may represent a territory or separate statistical unit. Do not infer sovereignty; source identity and travel relevance need review.")

    # UNDP: identify names not already present as exact normalized Natural Earth NAME/NAME_LONG.
    for row in undp_rows:
        source_name = clean(row.get("undp_country_or_territory_name"))
        key = normalise(source_name)
        exact = sorted(name_index.get(key, set())) if key else []
        if len(exact) == 1:
            continue
        if len(exact) > 1:
            ids = exact
            names = [clean(by_ne_id[eid.removeprefix("NE-MU-")].get("NAME")) for eid in ids]
            add("UNDP HDR 2026", source_name, source_name, UNDP_SOURCE_URL, "HDR 2026", "2025",
                "AMBIGUOUS_NORMALISED_NAME", "REVIEW_MULTIPLE_MAP_UNIT_CANDIDATES", ids, names,
                "Normalised source name resolves to multiple map units.", "Do not choose a map unit automatically; determine parent/composite entity scope.")
            continue
        aliases = NAME_ALIASES.get(key, [])
        ids, names = [], []
        for alias in aliases:
            for eid in sorted(name_index.get(normalise(alias), set())):
                if eid not in ids:
                    ids.append(eid)
                    names.append(clean(by_ne_id[eid.removeprefix("NE-MU-")].get("NAME")))
        if ids:
            parent = len(ids) > 1
            add("UNDP HDR 2026", source_name, source_name, UNDP_SOURCE_URL, "HDR 2026", "2025",
                "PARENT_ENTITY_OR_ALIAS_REVIEW" if parent else "CURATED_ALIAS_CANDIDATE",
                "CREATE_OR_REVIEW_PARENT_ENTITY" if parent else "REVIEW_CURATED_ALIAS",
                ids, names, "Curated discovery alias; component/map-unit names are listed only as leads.",
                "No automatic join. For multiple components, create a distinct parent entity only after authoritative relationship evidence is recorded.")
        else:
            add("UNDP HDR 2026", source_name, source_name, UNDP_SOURCE_URL, "HDR 2026", "2025",
                "NO_NATURAL_EARTH_CANDIDATE", "RESEARCH_AND_CREATE_PENDING_ENTITY_IF_IN_SCOPE", [], [],
                "No exact normalised name or curated alias candidate found.",
                "Keep UNDP record pending. Confirm entity scope and travel relevance before creating or mapping an entity.")

    # Keep deterministic order and guard against duplicate queue keys.
    queue.sort(key=lambda r: (r["source_name"], r["source_identifier"]))
    keys = [r["queue_id"] for r in queue]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate review queue IDs")
    counts = Counter(r["issue_type"] for r in queue)
    report = {
        "natural_earth_map_units": len(ne_rows),
        "world_bank_source_records": len(wb_rows),
        "undp_source_records": len(undp_rows),
        "review_queue_records": len(queue),
        "review_queue_by_source": dict(Counter(r["source_name"] for r in queue)),
        "review_queue_by_issue_type": dict(counts),
        "all_review_statuses_pending": all(r["review_status"] == "PENDING_REVIEW" for r in queue),
        "verified_mappings_created": 0,
        "production_register_changes": 0,
        "notes": "Review suggestions only. No crosswalks, classifications, entity types or relationships are verified or promoted."
    }
    return queue, report


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source-dir", type=Path, required=True)
    p.add_argument("--data-dir", type=Path, default=Path("COUNTRY_CLASSIFICATION/data"))
    p.add_argument("--output-dir", type=Path, required=True)
    a = p.parse_args()
    reader = shapefile.Reader(str(a.source_dir / "ne_10m_admin_0_map_units.shp"), encoding="utf-8")
    ne_rows = [r.as_dict() for r in reader.iterRecords()]
    wb_rows = read_csv(a.data_dir / "WORLD_BANK_FY2027.csv")
    undp_rows = read_csv(a.data_dir / "UNDP_HDR2026_HDI.csv")
    queue, report = build_queue(ne_rows, wb_rows, undp_rows)
    a.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(a.output_dir / "ENTITY_REVIEW_QUEUE.csv", queue)
    (a.output_dir / "entity-review-queue-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
