#!/usr/bin/env python3
"""Build source-specific World Bank FY2027 and UNDP HDR 2026 CSV snapshots.

No M49 import, cross-source name matching, IMF data, or master-register mutation.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
from pathlib import Path
from openpyxl import load_workbook

WB_URL = "https://ddh-openapi.worldbank.org/resources/DR0095333/download"
UNDP_URL = "https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.xlsx"
WB_SHA256 = "f164422e0c9868d12775727c88fc5fc4242512acc4006cc501fbcc5792c96b5d"
UNDP_SHA256 = "43e9a5e75fb78da44c1efa6a5a8c0ba6dfa2d1ff3955e1f9a72ce3ff43005fd6"

WB_FIELDS = ["world_bank_economy_name", "world_bank_code", "world_bank_region", "income_group", "lending_category"]
UNDP_FIELDS = ["undp_country_or_territory_name", "hdi_rank_2025", "hdi_value_2025", "hdi_category_2025", "record_status"]

def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

def build(wb_path: Path, undp_path: Path, out: Path, retrieved_at: str) -> dict:
    wb_hash, undp_hash = sha(wb_path), sha(undp_path)
    if wb_hash != WB_SHA256:
        raise ValueError(f"World Bank source SHA-256 mismatch: {wb_hash}")
    if undp_hash != UNDP_SHA256:
        raise ValueError(f"UNDP source SHA-256 mismatch: {undp_hash}")
    out.mkdir(parents=True, exist_ok=True)

    workbook = load_workbook(wb_path, read_only=True, data_only=True)
    sheet = workbook["List of economies"]
    header = next(sheet.iter_rows(min_row=1, max_row=1, values_only=True))
    expected = ("Economy", "Code", "Region", "Income group", "Lending category")
    if tuple(header[:5]) != expected:
        raise ValueError(f"Unexpected World Bank columns: {header[:5]}")
    wb_rows, aggregates, seen = [], [], set()
    for row in sheet.iter_rows(min_row=2, values_only=True):
        name, code, region, income, lending = row[:5]
        if not name and not code:
            continue
        if not region:
            aggregates.append({"name": name, "code": code})
            continue
        if not name or not code or not income:
            raise ValueError(f"Incomplete World Bank economy row: {row[:5]}")
        code = str(code).strip()
        if code in seen:
            raise ValueError(f"Duplicate World Bank code: {code}")
        seen.add(code)
        wb_rows.append({
            "world_bank_economy_name": str(name).strip(),
            "world_bank_code": code,
            "world_bank_region": str(region).strip(),
            "income_group": str(income).strip(),
            "lending_category": str(lending).strip() if lending else "NOT_CLASSIFIED",
        })
    workbook.close()
    if len(wb_rows) != 218:
        raise ValueError(f"Unexpected World Bank economy count: {len(wb_rows)}")

    workbook = load_workbook(undp_path, read_only=True, data_only=True)
    sheet = workbook["Table 1. HDI"]
    categories = {
        7: "Very high human development",
        90: "High human development",
        136: "Medium human development",
        178: "Low human development",
    }
    active, hdi_rows, seen_names, missing = None, [], set(), []
    for index, row in enumerate(sheet.iter_rows(min_row=7, max_row=207, values_only=True), start=7):
        rank, name, value = row[0], row[1], row[2]
        if index in categories:
            active = categories[index]
            continue
        if isinstance(rank, int) and name:
            if active is None:
                raise ValueError(f"HDI category missing before row {index}")
            name = str(name).strip()
            if name in seen_names:
                raise ValueError(f"Duplicate UNDP country name: {name}")
            seen_names.add(name)
            if not isinstance(value, (int, float)):
                raise ValueError(f"Missing HDI value for ranked row {index}: {name}")
            hdi_rows.append({
                "undp_country_or_territory_name": name,
                "hdi_rank_2025": rank,
                "hdi_value_2025": f"{float(value):.3f}",
                "hdi_category_2025": active,
                "record_status": "CLASSIFIED",
            })
        elif name and value == "..":
            name = str(name).strip()
            if name in seen_names:
                raise ValueError(f"Duplicate UNDP country name: {name}")
            seen_names.add(name)
            missing.append(name)
            hdi_rows.append({
                "undp_country_or_territory_name": name,
                "hdi_rank_2025": "NOT_AVAILABLE",
                "hdi_value_2025": "NOT_AVAILABLE",
                "hdi_category_2025": "NOT_AVAILABLE",
                "record_status": "HDI_NOT_AVAILABLE_IN_TABLE_1",
            })
    workbook.close()
    if len([r for r in hdi_rows if r["record_status"] == "CLASSIFIED"]) != 193:
        raise ValueError("Unexpected UNDP classified row count")
    expected_missing = {"Korea (Democratic People's Rep. of)", "Monaco"}
    if set(missing) != expected_missing:
        raise ValueError(f"Unexpected UNDP unavailable rows: {missing}")

    wb_rows.sort(key=lambda r: r["world_bank_economy_name"].casefold())
    hdi_rows.sort(key=lambda r: (
        r["hdi_rank_2025"] if isinstance(r["hdi_rank_2025"], int) else 9999,
        r["undp_country_or_territory_name"],
    ))
    write_csv(out / "WORLD_BANK_FY2027.csv", WB_FIELDS, wb_rows)
    write_csv(out / "UNDP_HDR2026_HDI.csv", UNDP_FIELDS, hdi_rows)
    report = {
        "snapshot_date": "2026-12-22",
        "retrieved_at_utc": retrieved_at,
        "source_files": {
            "world_bank": {"sha256": wb_hash, "source_url": WB_URL, "license": "CC BY 4.0"},
            "undp": {"sha256": undp_hash, "source_url": UNDP_URL, "license": "CC BY 3.0 IGO"},
        },
        "world_bank": {
            "classified_economy_rows": len(wb_rows),
            "aggregate_or_group_rows_excluded": len(aggregates),
            "not_classified_lending_category": sum(r["lending_category"] == "NOT_CLASSIFIED" for r in wb_rows),
            "duplicate_codes": 0,
        },
        "undp": {
            "classified_country_or_territory_rows": 193,
            "unavailable_hdi_rows": len(missing),
            "unavailable_names": missing,
            "total_rows": len(hdi_rows),
        },
        "controls": {
            "m49_imported": False,
            "m49_used_for_matching": False,
            "cross_source_name_matching_performed": False,
            "master_register_populated": False,
            "imf_imported": False,
            "aggregate_world_bank_rows_excluded": True,
            "source_vintage_and_sha_recorded": True,
        },
    }
    (out / "POPULATION_VALIDATION_REPORT.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return report

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--world-bank-xlsx", required=True, type=Path)
    parser.add_argument("--undp-xlsx", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--retrieved-at-utc", required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.world_bank_xlsx, args.undp_xlsx, args.output_dir, args.retrieved_at_utc), indent=2))
