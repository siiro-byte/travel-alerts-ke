import csv, tempfile, unittest
from pathlib import Path
from scripts.validate_country_entity_register import SCHEMAS, validate

class EntityRegisterTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        for name,header in SCHEMAS.items():
            with (self.root/name).open("w",newline="",encoding="utf-8") as f:
                csv.writer(f).writerow(header)
    def tearDown(self): self.tmp.cleanup()
    def add(self,name,row):
        with (self.root/name).open("a",newline="",encoding="utf-8") as f:
            csv.writer(f).writerow(row)
    def entity(self,eid="E001"):
        self.add("MASTER_ENTITY_REGISTER.csv",[eid,"Example","SOVEREIGN_STATE","Africa","East Africa","IN_SCOPE","SOURCE_RECORDED","ACTIVE","2026-12-22","2026-12-22","test fixture"])
    def test_empty_scaffold_only_valid_when_explicitly_allowed(self):
        with self.assertRaises(ValueError): validate(self.root)
        self.assertTrue(validate(self.root,allow_empty=True)["valid"])
    def test_valid_entity_and_identifier(self):
        self.entity()
        self.add("ENTITY_IDENTIFIERS.csv",["E001","ISO_ALPHA3","XYZ","Test source","https://example.org","test","","","VERIFIED","fixture"])
        self.assertTrue(validate(self.root)["valid"])
    def test_duplicate_internal_ids_rejected(self):
        self.entity("E001"); self.entity("E001")
        with self.assertRaises(ValueError): validate(self.root)
    def test_unknown_relationship_endpoint_rejected(self):
        self.entity()
        self.add("ENTITY_RELATIONSHIPS.csv",["R1","E001","PART_OF","MISSING","Test","https://example.org","v1","","","VERIFIED","fixture"])
        with self.assertRaises(ValueError): validate(self.root)
    def test_duplicate_active_identifier_namespace_rejected(self):
        self.entity()
        for eid in ("E001","E001"):
            self.add("ENTITY_IDENTIFIERS.csv",[eid,"WB_CODE","ABC","WB","https://example.org","FY2027","","","VERIFIED","fixture"])
        with self.assertRaises(ValueError): validate(self.root)
    def test_name_only_automatic_mapping_rejected(self):
        self.entity()
        self.add("SOURCE_CROSSWALKS.csv",["UNDP","Example","E001","NAME_ONLY_AUTOMATIC","https://example.org","VERIFIED","tester","2026-12-22","fixture"])
        with self.assertRaises(ValueError): validate(self.root)

if __name__=="__main__": unittest.main()
