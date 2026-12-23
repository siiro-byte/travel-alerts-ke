#!/usr/bin/env python3
"""Build review-only candidate crosswalks for World Bank FY2027 and UNDP HDR 2026."""
from __future__ import annotations
import argparse, csv, json, re, unicodedata
from pathlib import Path
import shapefile

NE_SOURCE_URL = "https://github.com/nvkelso/natural-earth-vector/tree/v5.1.1/10m_cultural"
WB_SOURCE_URL = "https://ddh-openapi.worldbank.org/resources/DR0095333/download"
UNDP_SOURCE_URL = "https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.xlsx"
CROSSWALK_COLUMNS = ["source_name","source_identifier","entity_id","match_method","evidence_url","review_status","reviewer","verified_at_eat","review_notes"]
CLASSIFICATION_COLUMNS = ["entity_id","classification_system","classification_name","classification_value","source_entity_name","source_entity_code","source_url","source_vintage","reference_year","effective_from","effective_to","record_status","review_notes"]

def clean(value):
    if value is None: return ""
    value = str(value).strip()
    return "" if value in {"", "-99", "-999", "None"} else value

def normalise_name(value):
    value = unicodedata.normalize("NFKD", clean(value)).casefold()
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return " ".join(re.findall(r"[a-z0-9]+", value))

def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, columns):
    with Path(path).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def build(source_dir, data_dir, output_dir):
    reader = shapefile.Reader(str(Path(source_dir) / "ne_10m_admin_0_map_units.shp"), encoding="utf-8")
    ne_rows = [r.as_dict() for r in reader.iterRecords()]
    entities = {clean(r.get("NE_ID")): f"NE-MU-{clean(r.get('NE_ID'))}" for r in ne_rows}
    crosswalks, classifications = [], []
    report = {"natural_earth_map_units": len(ne_rows), "world_bank_source_records": 0,
              "world_bank_candidates": 0, "world_bank_unmatched_codes": [],
              "world_bank_ambiguous_codes": [], "undp_source_records": 0,
              "undp_candidates": 0, "undp_unmatched_names": [],
              "undp_ambiguous_names": [], "verified_crosswalks": 0}
    wb_rows = read_csv(Path(data_dir) / "WORLD_BANK_FY2027.csv")
    report["world_bank_source_records"] = len(wb_rows)
    wb_by_code = {}
    for row in wb_rows:
        code = clean(row.get("world_bank_code"))
        if code: wb_by_code.setdefault(code, []).append(row)
    ne_by_wb = {}
    for row in ne_rows:
        code = clean(row.get("WB_A3"))
        if code: ne_by_wb.setdefault(code, []).append(row)
    for code, source_rows in wb_by_code.items():
        candidates = ne_by_wb.get(code, [])
        if len(candidates) == 1:
            source = source_rows[0]
            ne = candidates[0]
            eid = entities[clean(ne.get("NE_ID"))]
            crosswalks.append({
                "source_name":"World Bank FY2027", "source_identifier":code, "entity_id":eid,
                "match_method":"NATURAL_EARTH_WB_A3_CODE_CANDIDATE", "evidence_url":NE_SOURCE_URL,
                "review_status":"PENDING_REVIEW", "reviewer":"", "verified_at_eat":"",
                "review_notes":"Candidate only: Natural Earth WB_A3 exactly matches the World Bank economy code. Independently review before any production join."
            })
            for name, value in (("Income group", clean(source.get("income_group"))),
                                ("Lending category", clean(source.get("lending_category")) or "NOT_AVAILABLE")):
                classifications.append({
                    "entity_id":eid, "classification_system":"WORLD_BANK",
                    "classification_name":name, "classification_value":value,
                    "source_entity_name":clean(source.get("world_bank_economy_name")),
                    "source_entity_code":code, "source_url":WB_SOURCE_URL,
                    "source_vintage":"FY2027", "reference_year":"2025",
                    "effective_from":"2026-07-01", "effective_to":"2027-06-30",
                    "record_status":"PENDING_REVIEW",
                    "review_notes":"Candidate classification; crosswalk remains pending review and is not approved for production use."
                })
            report["world_bank_candidates"] += 1
        elif len(candidates) == 0:
            report["world_bank_unmatched_codes"].append(code)
        else:
            report["world_bank_ambiguous_codes"].append(code)
    name_index = {}
    for row in ne_rows:
        eid = entities[clean(row.get("NE_ID"))]
        for name in (row.get("NAME"), row.get("NAME_LONG")):
            key = normalise_name(name)
            if key: name_index.setdefault(key, set()).add(eid)
    undp_rows = read_csv(Path(data_dir) / "UNDP_HDR2026_HDI.csv")
    report["undp_source_records"] = len(undp_rows)
    for source in undp_rows:
        source_name = clean(source.get("undp_country_or_territory_name"))
        key = normalise_name(source_name)
        matches = sorted(name_index.get(key, set())) if key else []
        if len(matches) == 1:
            eid = matches[0]
            crosswalks.append({
                "source_name":"UNDP HDR 2026", "source_identifier":source_name, "entity_id":eid,
                "match_method":"EXACT_NORMALISED_NAME_CANDIDATE", "evidence_url":NE_SOURCE_URL,
                "review_status":"PENDING_REVIEW", "reviewer":"", "verified_at_eat":"",
                "review_notes":"Candidate only: exact normalised match against Natural Earth NAME or NAME_LONG. Human review and source-identity confirmation required."
            })
            for name, value in (("HDI category", clean(source.get("hdi_category_2025")) or "NOT_AVAILABLE"),
                                ("HDI value", clean(source.get("hdi_value_2025")) or "NOT_AVAILABLE")):
                classifications.append({
                    "entity_id":eid, "classification_system":"UNDP",
                    "classification_name":name, "classification_value":value,
                    "source_entity_name":source_name, "source_entity_code":"",
                    "source_url":UNDP_SOURCE_URL, "source_vintage":"HDR 2026",
                    "reference_year":"2025", "effective_from":"", "effective_to":"",
                    "record_status":"PENDING_REVIEW",
                    "review_notes":"Candidate classification; crosswalk remains pending review and is not approved for production use."
                })
            report["undp_candidates"] += 1
        elif len(matches) == 0:
            report["undp_unmatched_names"].append(source_name)
        else:
            report["undp_ambiguous_names"].append(source_name)
    report["crosswalk_candidate_count"] = len(crosswalks)
    report["classification_candidate_count"] = len(classifications)
    report["verified_crosswalks"] = 0
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(output_dir / "SOURCE_CROSSWALKS.csv", crosswalks, CROSSWALK_COLUMNS)
    write_csv(output_dir / "CLASSIFICATION_VALUES.csv", classifications, CLASSIFICATION_COLUMNS)
    (output_dir / "classification-candidate-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source-dir",type=Path,required=True)
    p.add_argument("--data-dir",type=Path,default=Path("COUNTRY_CLASSIFICATION/data"))
    p.add_argument("--output-dir",type=Path,required=True)
    args=p.parse_args()
    print(json.dumps(build(args.source_dir,args.data_dir,args.output_dir),indent=2))
