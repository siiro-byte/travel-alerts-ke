import unittest
from scripts.build_entity_review_queue import build_queue

class ReviewQueueTests(unittest.TestCase):
    def setUp(self):
        self.ne = [
            {"NE_ID":"1", "NAME":"Turkey", "NAME_LONG":"Republic of Turkey", "WB_A3":"TUR", "ISO_A3_EH":"TUR"},
            {"NE_ID":"2", "NAME":"Hong Kong", "NAME_LONG":"Hong Kong S.A.R.", "WB_A3":"HKG", "ISO_A3_EH":"HKG"},
            {"NE_ID":"3", "NAME":"Flemish", "NAME_LONG":"Flemish Region", "WB_A3":"-99", "ISO_A3_EH":"-99"},
            {"NE_ID":"4", "NAME":"Walloon", "NAME_LONG":"Walloon Region", "WB_A3":"-99", "ISO_A3_EH":"-99"},
            {"NE_ID":"5", "NAME":"Nauru", "NAME_LONG":"Nauru", "WB_A3":"-99", "ISO_A3_EH":"NRU"},
        ]
        self.wb = [
            {"world_bank_economy_name":"Türkiye", "world_bank_code":"TUR"},
            {"world_bank_economy_name":"Hong Kong SAR, China", "world_bank_code":"HKG"},
            {"world_bank_economy_name":"Nauru", "world_bank_code":"NRU"},
            {"world_bank_economy_name":"Belgium", "world_bank_code":"BEL"},
        ]
        self.undp = [
            {"undp_country_or_territory_name":"Türkiye"},
            {"undp_country_or_territory_name":"Hong Kong, China (SAR)"},
            {"undp_country_or_territory_name":"Belgium"},
        ]

    def test_secondary_code_and_alias_suggestions_remain_pending(self):
        rows, report = build_queue(self.ne, self.wb, self.undp)
        by_id = {r["queue_id"]:r for r in rows}
        self.assertEqual(by_id["WORLD_BANK_FY2027:NRU"]["issue_type"], "ALTERNATE_IDENTIFIER_CANDIDATE")
        self.assertEqual(by_id["UNDP_HDR_2026:Türkiye"]["suggested_entity_names"], "Turkey")
        self.assertEqual(by_id["UNDP_HDR_2026:Belgium"]["suggested_entity_names"], "Flemish;Walloon")
        self.assertTrue(all(r["review_status"] == "PENDING_REVIEW" for r in rows))
        self.assertEqual(report["verified_mappings_created"], 0)
        self.assertEqual(report["production_register_changes"], 0)

    def test_exact_wb_a3_matches_are_not_in_unmatched_queue(self):
        rows, _ = build_queue(self.ne, self.wb, [])
        self.assertNotIn("WORLD_BANK_FY2027:TUR", {r["queue_id"] for r in rows})

    def test_ambiguous_wb_code_is_not_silently_selected(self):
        ne = self.ne + [{"NE_ID":"6", "NAME":"Turkey East", "NAME_LONG":"Turkey East", "WB_A3":"TUR"}]
        rows, _ = build_queue(ne, self.wb, [])
        row = next(r for r in rows if r["queue_id"] == "WORLD_BANK_FY2027:TUR")
        self.assertEqual(row["issue_type"], "AMBIGUOUS_WB_A3_MATCH")
        self.assertEqual(row["review_status"], "PENDING_REVIEW")


    def test_multi_unit_code_is_separated_from_single_entity_candidate(self):
        ne = self.ne + [
            {"NE_ID":"7", "NAME":"Flemish", "NAME_LONG":"Flemish Region", "WB_A3":"-99", "ISO_A3_EH":"BEL"},
            {"NE_ID":"8", "NAME":"Walloon", "NAME_LONG":"Walloon Region", "WB_A3":"-99", "ISO_A3_EH":"BEL"},
        ]
        wb = [{"world_bank_economy_name":"Belgium", "world_bank_code":"BEL"}]
        rows, _ = build_queue(ne, wb, [])
        row = rows[0]
        self.assertEqual(row["issue_type"], "MULTI_MAP_UNIT_CODE_REVIEW")
        self.assertEqual(row["suggested_action"], "REVIEW_MULTIPLE_MAP_UNITS_AND_PARENT_SCOPE")

    def test_apostrophe_names_and_official_long_form_aliases(self):
        undp = [
            {"undp_country_or_territory_name":"Lao People's Democratic Republic"},
            {"undp_country_or_territory_name":"Iran (Islamic Republic of)"},
            {"undp_country_or_territory_name":"Korea (Democratic People's Rep. of)"},
        ]
        ne = self.ne + [
            {"NE_ID":"9", "NAME":"Laos", "NAME_LONG":"Lao PDR"},
            {"NE_ID":"10", "NAME":"Iran", "NAME_LONG":"Iran"},
            {"NE_ID":"11", "NAME":"North Korea", "NAME_LONG":"Democratic People's Republic of Korea"},
        ]
        rows, _ = build_queue(ne, [], undp)
        by_name = {r["source_identifier"]: r for r in rows}
        self.assertEqual(by_name["Lao People's Democratic Republic"]["suggested_entity_names"], "Laos")
        self.assertEqual(by_name["Iran (Islamic Republic of)"]["suggested_entity_names"], "Iran")
        self.assertEqual(by_name["Korea (Democratic People's Rep. of)"]["suggested_entity_names"], "North Korea")

if __name__ == "__main__":
    unittest.main()
