#!/usr/bin/env python3
"""Manual feasibility test: fetch official World Bank and UNDP XLSX sources.

Downloads and inspects source workbooks only. Never writes classification records
into the repository or master register.
"""
from __future__ import annotations
import datetime as dt
import hashlib
import json
import os
import re
import sys
import urllib.request
import zipfile
from pathlib import Path
from typing import Any
from openpyxl import load_workbook

ROOT = Path(os.environ.get("CLASSIFICATION_OUTPUT_DIR", "classification_feasibility_output"))
USER_AGENT = "TravelAlertsKe-Classification-Feasibility/0.1 (+https://github.com/siiro-byte/travel-alerts-ke)"
SOURCES = [
    {"key":"world_bank_fy2027","publisher":"World Bank","vintage":"FY2027",
     "url":"https://ddh-openapi.worldbank.org/resources/DR0095333/download",
     "filename":"world_bank_country_lending_groups_fy2027.xlsx",
     "license":"CC BY 4.0; verify dataset-specific exceptions and attribution before redistribution"},
    {"key":"undp_hdr2026_hdi_table1","publisher":"United Nations Development Programme",
     "vintage":"HDR 2026; HDI reference year 2025",
     "url":"https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Statistical_Annex_HDI_Table.xlsx",
     "filename":"undp_hdr2026_hdi_table1.xlsx",
     "license":"CC BY 3.0 IGO; attribute UNDP and identify modifications"},
]
COUNTRY_HEADERS = {"country","country or area","economy","country/economy","country or economy","economy name","country name"}

def fetch(url: str, destination: Path) -> dict[str, Any]:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=90) as response:
        status = getattr(response, "status", 200)
        if status != 200:
            raise RuntimeError(f"HTTP {status} while retrieving {url}")
        content_type = response.headers.get("Content-Type", "")
        payload = response.read()
    if len(payload) < 2048:
        raise RuntimeError(f"Downloaded file is unexpectedly small ({len(payload)} bytes): {url}")
    if not payload.startswith(b"PK"):
        raise RuntimeError(f"Response is not an XLSX/ZIP file (Content-Type: {content_type}): {url}")
    destination.write_bytes(payload)
    if not zipfile.is_zipfile(destination):
        raise RuntimeError(f"Downloaded payload is not a valid ZIP/XLSX archive: {url}")
    return {"http_status":status,"content_type":content_type,"bytes":len(payload),
            "sha256":hashlib.sha256(payload).hexdigest()}

def norm(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "").strip().lower())

def inspect_workbook(path: Path) -> dict[str, Any]:
    workbook = load_workbook(path, read_only=True, data_only=True)
    sheets = []
    country_header_found = False
    for worksheet in workbook.worksheets:
        max_row, max_col = worksheet.max_row or 0, worksheet.max_column or 0
        candidates = []
        for row_index, row in enumerate(worksheet.iter_rows(min_row=1,max_row=min(max_row,20),values_only=True),start=1):
            values = [str(v).strip() if v is not None else "" for v in row]
            matches = [norm(v) for v in values if norm(v) in COUNTRY_HEADERS]
            if matches:
                country_header_found = True
                candidates.append({"row":row_index,"values":values[:30],"country_header_matches":matches})
        sheets.append({"name":worksheet.title,"max_row":max_row,"max_column":max_col,"likely_header_rows":candidates})
    workbook.close()
    if not country_header_found:
        raise RuntimeError(f"No likely country/economy header found in workbook: {path.name}")
    return {"sheet_count":len(sheets),"sheets":sheets,"country_header_found":True}

def main() -> int:
    ROOT.mkdir(parents=True,exist_ok=True)
    manifest = {"test":"classification-source-download-and-workbook-inspection",
      "mode":"manual feasibility test; no repository data population",
      "retrieved_at_utc":dt.datetime.now(dt.timezone.utc).isoformat(),
      "sources":[],"result":"PASS",
      "limitations":["No reconciliation against UN M49.","No master-register population.",
       "No completeness validation or category assignment.","IMF WEO bulk extraction excluded pending explicit permission."]}
    for source in SOURCES:
        entry = {k:source[k] for k in ("key","publisher","vintage","url","license")}
        entry["source_url"] = entry.pop("url")
        entry["license_note"] = entry.pop("license")
        entry["status"] = "PENDING"
        destination = ROOT / source["filename"]
        try:
            entry["download"] = fetch(source["url"],destination)
            entry["workbook"] = inspect_workbook(destination)
            entry["artifact_file"] = destination.name
            entry["status"] = "PASS"
        except Exception as exc:
            entry["status"] = "FAIL"
            entry["error"] = f"{type(exc).__name__}: {exc}"
            manifest["result"] = "FAIL"
        manifest["sources"].append(entry)
    (ROOT/"classification_feasibility_manifest.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(manifest,indent=2,ensure_ascii=False))
    return 0 if manifest["result"] == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())
