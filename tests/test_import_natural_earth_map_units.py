import unittest
from scripts.import_natural_earth_map_units import build_rows, git_blob_sha, clean

class NaturalEarthImportTests(unittest.TestCase):
    def test_git_blob_hash_matches_git_object_format(self):
        self.assertEqual(git_blob_sha(b"hello"), "b6fc4c620b67d95f953a5c1c1230aaab5db5a1b0")
    def test_clean_normalises_missing_sentinels(self):
        self.assertEqual(clean(-99), "")
        self.assertEqual(clean("  Example  "), "Example")
    def test_import_never_infers_legal_status(self):
        master, identifiers, aliases = build_rows([{
            "NE_ID": 123, "NAME": "Example", "NAME_LONG": "Example Long",
            "REGION_UN": "Africa", "SUBREGION": "Eastern Africa"
        }], "2026-12-22")
        self.assertEqual(len(master), 1)
        self.assertEqual(master[0]["entity_id"], "NE-MU-123")
        self.assertEqual(master[0]["entity_type"], "UNDETERMINED_PENDING_REVIEW")
        self.assertEqual(master[0]["record_status"], "PENDING_REVIEW")
        self.assertEqual(master[0]["travel_relevance"], "REVIEW_REQUIRED")
        self.assertIn("NOT_LEGAL_STATUS", master[0]["status_assessment"])
        self.assertEqual(identifiers[0]["identifier_namespace"], "NATURAL_EARTH_NE_ID")
        self.assertEqual(aliases[0]["alias_name"], "Example Long")
    def test_no_duplicate_alias_when_name_is_same(self):
        _, _, aliases = build_rows([{"NE_ID":"1","NAME":"Example","NAME_LONG":"example"}], "2026-12-22")
        self.assertEqual(aliases, [])

if __name__ == "__main__":
    unittest.main()
