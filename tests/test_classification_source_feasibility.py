import importlib.util
import tempfile
import unittest
from pathlib import Path
from openpyxl import Workbook

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "fetch_classification_sources.py"
SPEC = importlib.util.spec_from_file_location("classification_feasibility", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class WorkbookInspectionTests(unittest.TestCase):
    def test_detects_country_header(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.xlsx"
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "FY2027"
            sheet.append(["Economy", "Code", "Income group"])
            sheet.append(["Kenya", "KEN", "Lower middle income"])
            workbook.save(path)
            result = MODULE.inspect_workbook(path)
            self.assertTrue(result["country_header_found"])
            self.assertEqual(result["sheets"][0]["likely_header_rows"][0]["row"], 1)

    def test_fails_closed_without_country_header(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.xlsx"
            workbook = Workbook()
            workbook.active.append(["Metric", "Value"])
            workbook.active.append(["HDI", 0.6])
            workbook.save(path)
            with self.assertRaises(RuntimeError):
                MODULE.inspect_workbook(path)

if __name__ == "__main__":
    unittest.main()
