import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "COUNTRY_CLASSIFICATION" / "data"

def read_csv(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))

class SnapshotTests(unittest.TestCase):
    def test_world_bank_snapshot_counts_and_keys(self):
        rows = read_csv("WORLD_BANK_FY2027.csv")
        self.assertEqual(len(rows), 218)
        codes = [row["world_bank_code"] for row in rows]
        self.assertEqual(len(codes), len(set(codes)))
        self.assertTrue(all(row["income_group"] in {
            "Low income", "Lower middle income", "Upper middle income", "High income"
        } for row in rows))
        self.assertFalse(any(row["world_bank_region"] == "World" for row in rows))

    def test_undp_snapshot_categories_and_unavailable_values(self):
        rows = read_csv("UNDP_HDR2026_HDI.csv")
        self.assertEqual(len(rows), 195)
        classified = [row for row in rows if row["record_status"] == "CLASSIFIED"]
        unavailable = [row for row in rows if row["record_status"] != "CLASSIFIED"]
        self.assertEqual(len(classified), 193)
        self.assertEqual(len(unavailable), 2)
        self.assertEqual({row["hdi_category_2025"] for row in classified}, {
            "Very high human development", "High human development",
            "Medium human development", "Low human development"
        })
        self.assertTrue(all(row["hdi_value_2025"] == "NOT_AVAILABLE" for row in unavailable))

    def test_validation_report_declares_scope_controls(self):
        report = json.loads((ROOT / "POPULATION_VALIDATION_REPORT.json").read_text())
        self.assertFalse(report["controls"]["m49_imported"])
        self.assertFalse(report["controls"]["cross_source_name_matching_performed"])
        self.assertFalse(report["controls"]["master_register_populated"])
        self.assertFalse(report["controls"]["imf_imported"])

if __name__ == "__main__":
    unittest.main()
