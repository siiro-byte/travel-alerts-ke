#!/usr/bin/env python3
"""Validate the canonical entity-register CSV framework; standard library only."""
from __future__ import annotations
import argparse, csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "COUNTRY_CLASSIFICATION" / "data"
SCHEMAS = {
 "MASTER_ENTITY_REGISTER.csv": ["entity_id","canonical_name","entity_type","geographic_region","geographic_subregion","travel_relevance","status_assessment","record_status","created_at","last_verified_eat","review_notes"],
 "ENTITY_IDENTIFIERS.csv": ["entity_id","identifier_namespace","identifier_value","source_name","source_url","source_vintage","valid_from","valid_to","verification_status","review_notes"],
 "ENTITY_RELATIONSHIPS.csv": ["relationship_id","subject_entity_id","relationship_type","object_entity_id","source_name","source_url","source_vintage","effective_from","effective_to","verification_status","review_notes"],
 "ENTITY_ALIASES.csv": ["entity_id","alias_name","language_or_script","source_name","source_url","source_vintage","verification_status","review_notes"],
 "CLASSIFICATION_VALUES.csv": ["entity_id","classification_system","classification_name","classification_value","source_entity_name","source_entity_code","source_url","source_vintage","reference_year","effective_from","effective_to","record_status","review_notes"],
 "ORGANISATION_MEMBERSHIPS.csv": ["entity_id","organisation","membership_status","effective_from","effective_to","source_url","source_vintage","verification_status","review_notes"],
 "SOURCE_CROSSWALKS.csv": ["source_name","source_identifier","entity_id","match_method","evidence_url","review_status","reviewer","verified_at_eat","review_notes"],
}
ENTITY_TYPES = {"SOVEREIGN_STATE","TERRITORY_OR_DEPENDENCY","SPECIAL_ADMINISTRATIVE_REGION","SELF_GOVERNING_ASSOCIATED_STATE","CONSTITUENT_COUNTRY_OR_AREA","DISPUTED_OR_SPECIAL_STATUS","OTHER_STATISTICAL_ECONOMY","UNDETERMINED_PENDING_REVIEW"}
RECORD_STATUSES = {"ACTIVE","PENDING_REVIEW","DEPRECATED"}
VERIFICATION = {"VERIFIED","PENDING_REVIEW","REJECTED","NOT_ASSESSED"}
RELATIONSHIPS = {"PART_OF","ADMINISTERED_BY","ASSOCIATED_WITH","CONSTITUENT_OF","CLAIMED_BY","STATISTICALLY_REPORTED_UNDER"}

def read_rows(path: Path, expected: list[str]) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != expected:
            raise ValueError(f"{path.name}: header mismatch: {reader.fieldnames}")
        rows = list(reader)
    for i,row in enumerate(rows, start=2):
        if None in row or any(v is None for v in row.values()):
            raise ValueError(f"{path.name}:{i}: malformed row")
    return rows

def validate(data_dir: Path, allow_empty: bool=False) -> dict:
    tables = {name: read_rows(data_dir/name, cols) for name,cols in SCHEMAS.items()}
    errors=[]
    entities=tables["MASTER_ENTITY_REGISTER.csv"]
    ids=[r["entity_id"] for r in entities]
    if len(ids)!=len(set(ids)): errors.append("duplicate entity_id")
    if any(not x for x in ids): errors.append("blank entity_id")
    entity_set=set(ids)
    if not entities and not allow_empty: errors.append("master entity register is empty; population not complete")
    for r in entities:
        if r["entity_type"] not in ENTITY_TYPES: errors.append(f"invalid entity_type for {r['entity_id']}")
        if r["record_status"] not in RECORD_STATUSES: errors.append(f"invalid record_status for {r['entity_id']}")
        if not r["canonical_name"]: errors.append(f"blank canonical_name for {r['entity_id']}")
    ident=tables["ENTITY_IDENTIFIERS.csv"]
    keys=[(r["identifier_namespace"],r["identifier_value"]) for r in ident if r["valid_to"]==""]
    if len(keys)!=len(set(keys)): errors.append("duplicate active identifier within namespace")
    for r in ident:
        if r["entity_id"] not in entity_set: errors.append(f"identifier references unknown entity: {r['entity_id']}")
        if r["verification_status"] not in VERIFICATION: errors.append("invalid identifier verification_status")
    rel=tables["ENTITY_RELATIONSHIPS.csv"]
    relids=[r["relationship_id"] for r in rel]
    if len(relids)!=len(set(relids)): errors.append("duplicate relationship_id")
    for r in rel:
        if r["subject_entity_id"] not in entity_set or r["object_entity_id"] not in entity_set: errors.append("relationship references unknown entity")
        if r["subject_entity_id"]==r["object_entity_id"]: errors.append("self-referential relationship")
        if r["relationship_type"] not in RELATIONSHIPS: errors.append("invalid relationship_type")
    for filename in ("ENTITY_ALIASES.csv","CLASSIFICATION_VALUES.csv","ORGANISATION_MEMBERSHIPS.csv"):
        for r in tables[filename]:
            if r["entity_id"] not in entity_set: errors.append(f"{filename} references unknown entity")
    for r in tables["SOURCE_CROSSWALKS.csv"]:
        if r["entity_id"] not in entity_set: errors.append("crosswalk references unknown entity")
        if r["review_status"] not in {"PENDING_REVIEW","VERIFIED","REJECTED"}: errors.append("invalid crosswalk review_status")
        if r["match_method"]=="NAME_ONLY_AUTOMATIC": errors.append("prohibited automatic name-only crosswalk")
    review_complete = bool(entities) and all(r["entity_type"] != "UNDETERMINED_PENDING_REVIEW" and r["record_status"] != "PENDING_REVIEW" for r in entities)
    report={"entity_count":len(entities),"table_counts":{k:len(v) for k,v in tables.items()},"errors":errors,"valid":not errors,"register_nonempty":bool(entities),"structurally_valid":not errors,"review_complete":review_complete}
    if errors: raise ValueError(json.dumps(report,indent=2))
    return report

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data-dir",type=Path,default=ROOT)
    p.add_argument("--allow-empty",action="store_true")
    p.add_argument("--report",type=Path)
    a=p.parse_args()
    result=validate(a.data_dir,a.allow_empty)
    output=json.dumps(result,indent=2)
    print(output)
    if a.report: a.report.write_text(output+"\n",encoding="utf-8")
