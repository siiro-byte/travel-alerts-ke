# Canonical entity register schema

**Status:** implementation framework with a staged Natural Earth candidate baseline; legal/entity-type review and source crosswalks remain incomplete.

## Design principles
- `entity_id` is an internal immutable key and is not derived from an external identifier.
- Geographic entities, identifiers, relationships, aliases, institutional classifications and organisation memberships are separate datasets.
- Natural Earth is a geographic catalogue, not an authority on sovereignty or legal status.
- Source-specific World Bank and UNDP snapshots remain independent and unchanged.
- M49 and IMF data remain excluded until their reuse gates are cleared.

- The Natural Earth Admin-0 map-unit layer is a cartographic baseline, not a complete sovereign-country register. It contains constituent units, dependencies and special cartographic areas, and may represent a parent state through several map units or omit the parent-level entity. Reconcile it against separately sourced country/economy lists before claiming global country coverage.

## Dataset contracts

### MASTER_ENTITY_REGISTER.csv
One row per registered geographic entity. Required fields:
`entity_id,canonical_name,entity_type,geographic_region,geographic_subregion,travel_relevance,status_assessment,record_status,created_at,last_verified_eat,review_notes`.

### ENTITY_IDENTIFIERS.csv
`entity_id,identifier_namespace,identifier_value,source_name,source_url,source_vintage,valid_from,valid_to,verification_status,review_notes`.
Uniqueness is enforced on (identifier_namespace, identifier_value) for active identifiers. Namespace is mandatory.

### ENTITY_RELATIONSHIPS.csv
`relationship_id,subject_entity_id,relationship_type,object_entity_id,source_name,source_url,source_vintage,effective_from,effective_to,verification_status,review_notes`.
Relationships are directed. Multiple relationships are allowed. The data model does not infer legal conclusions.

### ENTITY_ALIASES.csv
`entity_id,alias_name,language_or_script,source_name,source_url,source_vintage,verification_status,review_notes`.

### CLASSIFICATION_VALUES.csv
`entity_id,classification_system,classification_name,classification_value,source_entity_name,source_entity_code,source_url,source_vintage,reference_year,effective_from,effective_to,record_status,review_notes`.
Missing values must be explicit: NOT_CLASSIFIED, NOT_AVAILABLE, NOT_APPLICABLE or PENDING_VERIFICATION.

### ORGANISATION_MEMBERSHIPS.csv
`entity_id,organisation,membership_status,effective_from,effective_to,source_url,source_vintage,verification_status,review_notes`.
Memberships are many-to-many and must be sourced independently.

### SOURCE_CROSSWALKS.csv
`source_name,source_identifier,entity_id,match_method,evidence_url,review_status,reviewer,verified_at_eat,review_notes`.
Production mappings require review_status VERIFIED. Name-only matching is never an automatic production match.

## Controlled values
Entity types: SOVEREIGN_STATE, TERRITORY_OR_DEPENDENCY, SPECIAL_ADMINISTRATIVE_REGION, SELF_GOVERNING_ASSOCIATED_STATE, CONSTITUENT_COUNTRY_OR_AREA, DISPUTED_OR_SPECIAL_STATUS, OTHER_STATISTICAL_ECONOMY, UNDETERMINED_PENDING_REVIEW.

Record statuses: ACTIVE, PENDING_REVIEW, DEPRECATED.
Verification statuses: VERIFIED, PENDING_REVIEW, REJECTED, NOT_ASSESSED.
Relationship types: PART_OF, ADMINISTERED_BY, ASSOCIATED_WITH, CONSTITUENT_OF, CLAIMED_BY, STATISTICALLY_REPORTED_UNDER.
Travel relevance: IN_SCOPE, OUT_OF_SCOPE, REVIEW_REQUIRED.

## Versioning
Do not overwrite historical classification vintages. Record source publication vintage separately from reference year and effective dates. Never convert missing source coverage into a negative classification.
