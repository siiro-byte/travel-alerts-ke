import unittest
from scripts.build_source_crosswalk_candidates import normalise_name

class CandidateCrosswalkTests(unittest.TestCase):
    def test_name_normalisation_removes_case_accents_and_punctuation(self):
        self.assertEqual(normalise_name("Côte d’Ivoire"), "cote d ivoire")
    def test_empty_name_remains_empty(self):
        self.assertEqual(normalise_name(""), "")

if __name__ == "__main__":
    unittest.main()
