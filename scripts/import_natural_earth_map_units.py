#!/usr/bin/env python3
"""Verify and import Natural Earth Admin-0 map units as review-only entities."""
from __future__ import annotations
import argparse, csv, hashlib, json, urllib.request
from datetime import date
from pathlib import Path

SOURCE_COMMIT = "9380cca83db5f9aef52d5e762765100745f84b27"
SOURCE_TAG = "v5.1.1"
BASE_URL = f"https://raw.githubusercontent.com/nvkelso/natural-earth-vector/{SOURCE_COMMIT}/10m_cultural/"
FILES = {
    "ne_10m_admin_0_map_units.README.html": ("942c663309c66fa613c0f4616ab867524674fbe9", 92821),
    "ne_10m_admin_0_map_units.VERSION.txt": ("ac14c3dfaa865ea332c62348d1bca867bdbbd1cf", 6),
    "ne_10m_admin_0_map_units.cpg": ("3ad133c048f2189041151425a73485649e6c32c0", 5),
    "ne_10m_admin_0_map_units.dbf": ("d4cdfae2ad126ca34dc3e6a2aa6027cf5c6a15c7", 1124400),
    "ne_10m_admin_0_map_units.prj": ("f45cbadf0074d8b7b2669559a93bc50bb95f82d4", 145),
    "ne_10m_admin_0_map_units.shp": ("2af840c84a4a36d15cea949537fadb29fb1a28af", 8878092),
    "ne_10m_admin_0_map_units.shx": ("2e24dcd3d92f1827ac811aa84921eaf6c34b3589", 2484),
}
EXPECTED_FEATURES = 298
SOURCE_URL = "https://github.com/nvkelso/natural-earth-vector/tree/v5.1.1/10m_cultural"

def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def download_and_verify(target: Path) -> dict:
    target.mkdir(parents=True, exist_ok=True)
    results = {}
    for filename, (expected_sha, expected_size) in FILES.items():
        request = urllib.request.Request(BASE_URL + filename, headers={"User-Agent": "TravelAlertsKE-EntityRegister/1.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read()
        actual_sha = git_blob_sha(data)
        if len(data) != expected_size or actual_sha != expected_sha:
            raise ValueError(f"source integrity failure for {filename}: bytes={len(data)} sha={actual_sha}")
        (target / filename).write_bytes(data)
        results[filename] = {"bytes": len(data), "git_blob_sha1": actual_sha}
    version = (target / "ne_10m_admin_0_map_units.VERSION.txt").read_text(encoding="utf-8").strip()
    if version != SOURCE_TAG.removeprefix("v"):
        raise ValueError(f"version mismatch: expected {SOURCE_TAG}, got {version}")
    return results

def read_source(source_dir: Path):
    try:
        import shapefile
    except ImportError as exc:
        raise RuntimeError("Install pinned dependency pyshp==2.3.1") from exc
    shp = source_dir / "ne_10m_admin_0_map_units.shp"
    reader = shapefile.Reader(str(shp), encoding="utf-8")
    fields = [f[0] for f in reader.fields[1:]]
    required = {"NE_ID", "NAME", "NAME_LONG", "REGION_UN", "SUBREGION"}
    missing = required - set(fields)
    if missing:
        raise ValueError(f"Natural Earth schema missing required fields: {sorted(missing)}")
    records = [record.as_dict() for record in reader.iterRecords()]
    if len(records) != EXPECTED_FEATURES:
        raise ValueError(f"feature count mismatch: expected {EXPECTED_FEATURES}, got {len(records)}")
    ne_ids = [str(r.get("NE_ID", "")).strip() for r in records]
    if any(not x for x in ne_ids) or len(ne_ids) != len(set(ne_ids)):
        raise ValueError("NE_ID values must be populated and unique")
    if any(not clean(r.get("REGION_UN")) or not clean(r.get("SUBREGION")) for r in records):
        raise ValueError("every map unit must have a populated UN region and subregion")
    return fields, records

def clean(value) -> str:
    if value is None:
        return ""
    text = str(value).strip()
    return "" if text in {"", "-99", "-999", "None"} else text

def build_rows(records: list[dict], verified_date: str):
    master, identifiers, aliases = [], [], []
    for row in records:
        ne_id, name = clean(row.get("NE_ID")), clean(row.get("NAME"))
        if not ne_id or not name:
            raise ValueError("every map unit must have NE_ID and NAME")
        entity_id = f"NE-MU-{ne_id}"
        master.append({
            "entity_id": entity_id, "canonical_name": name,
            "entity_type": "UNDETERMINED_PENDING_REVIEW",
            "geographic_region": clean(row.get("REGION_UN")),
            "geographic_subregion": clean(row.get("SUBREGION")),
            "travel_relevance": "REVIEW_REQUIRED",
            "status_assessment": "CARTOGRAPHIC_UNIT_ONLY_NOT_LEGAL_STATUS",
            "record_status": "PENDING_REVIEW", "created_at": verified_date,
            "last_verified_eat": verified_date,
            "review_notes": f"Natural Earth Admin-0 map unit {SOURCE_TAG}; cartographic source only; legal status and travel relevance require independent review."
        })
        identifiers.append({
            "entity_id": entity_id, "identifier_namespace": "NATURAL_EARTH_NE_ID",
            "identifier_value": ne_id, "source_name": "Natural Earth",
            "source_url": SOURCE_URL, "source_vintage": SOURCE_TAG,
            "valid_from": "", "valid_to": "", "verification_status": "VERIFIED",
            "review_notes": "Publisher source identifier; does not imply sovereignty or legal status."
        })
        long_name = clean(row.get("NAME_LONG"))
        if long_name and long_name.casefold() != name.casefold():
            aliases.append({
                "entity_id": entity_id, "alias_name": long_name, "language_or_script": "en",
                "source_name": "Natural Earth", "source_url": SOURCE_URL,
                "source_vintage": SOURCE_TAG, "verification_status": "PENDING_REVIEW",
                "review_notes": "Publisher-supplied NAME_LONG; alias retained for review."
            })
    return master, identifiers, aliases

def write_csv(path: Path, rows: list[dict], columns: list[str]):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def import_register(source_dir: Path, output_dir: Path, verified_date: str):
    fields, records = read_source(source_dir)
    master, identifiers, aliases = build_rows(records, verified_date)
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(output_dir / "MASTER_ENTITY_REGISTER.csv", master, list(master[0]))
    write_csv(output_dir / "ENTITY_IDENTIFIERS.csv", identifiers, list(identifiers[0]))
    alias_cols = ["entity_id","alias_name","language_or_script","source_name","source_url","source_vintage","verification_status","review_notes"]
    write_csv(output_dir / "ENTITY_ALIASES.csv", aliases, alias_cols)
    return {"source_feature_count": len(records), "entity_count": len(master),
            "identifier_count": len(identifiers), "alias_count": len(aliases),
            "field_count": len(fields), "fields": fields,
            "entity_types": {"UNDETERMINED_PENDING_REVIEW": len(master)},
            "record_statuses": {"PENDING_REVIEW": len(master)}}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path, default=Path(".cache/natural-earth-map-units"))
    parser.add_argument("--download-source", action="store_true")
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--verified-date", default=date.today().isoformat())
    args = parser.parse_args()
    manifest = download_and_verify(args.source_dir) if args.download_source else None
    fields, records = read_source(args.source_dir)
    report = {"source": SOURCE_URL, "source_tag": SOURCE_TAG,
              "source_commit": SOURCE_COMMIT, "source_feature_count": len(records),
              "field_count": len(fields), "fields": fields,
              "unique_ne_id_count": len({clean(r.get("NE_ID")) for r in records}),
              "download_verification": manifest}
    if args.output_dir and not args.check_only:
        report.update(import_register(args.source_dir, args.output_dir, args.verified_date))
    print(json.dumps(report, indent=2))
if __name__ == "__main__":
    main()
