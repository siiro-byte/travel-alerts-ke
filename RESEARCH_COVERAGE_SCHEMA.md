# Travel Alerts.ke — Research Coverage Schema (Pilot)

**Status:** Pilot specification; isolated on `research-coverage-pilot-2026-12-29`. Not merged into `main`.
**Purpose:** Make research coverage auditable. This register records what was actually checked; it does not discover news, verify sources automatically, or provide continuous monitoring.
**Cost target:** KSh 0. Manual CSV workflow; no paid APIs.

## 1. Record model

The pilot uses two append-only CSV registers:

- `RESEARCH_COVERAGE_TEMPLATE.csv`: one row per country/jurisdiction × required category × source checked.
- `RESEARCH_EVIDENCE_TEMPLATE.csv`: one row per candidate development or material update.

Do not overwrite earlier research runs. Copy the templates for each run and retain the run ID across both registers.

## 2. Mandatory research categories

Use one coverage record for each category in every country/jurisdiction in scope:

1. `aviation_airports_airlines`
2. `roads_traffic_ground_transport`
3. `borders_immigration_visas`
4. `maritime_ports_ferries`
5. `accommodation_hotels_resorts`
6. `destinations_attractions_parks`
7. `tour_operators_excursions_activities`
8. `travel_regulations_fees_taxes_licensing`
9. `security_safety_incidents`
10. `weather_environment_disasters`
11. `health_public_health`
12. `cultural_events_festivals_major_gatherings`
13. `previous_coverage_reconciliation`

Split a category into multiple jurisdiction-specific records where legal or operational jurisdiction differs. In particular, Zanzibar and Mainland Tanzania must never be treated as one legal jurisdiction.

A category may be marked `NOT_APPLICABLE` only with a written reason. Do not use it merely because a source was difficult to find.

## 3. Coverage register fields

- `research_run_id`: stable ID shared by all records in one research run.
- `country_or_area`, `jurisdiction`, `region`: explicit scope.
- `category`: one of the twelve identifiers above.
- `source_name`, `source_url`, `source_language`: exact source checked.
- `source_role`: `PRIMARY`, `SECONDARY`, or `DISCOVERY_ONLY`.
- `checked_at_eat`: actual check timestamp with EAT and date.
- `source_published_at`: source publication/update timestamp if available.
- `check_status`: `CHECKED_NO_ALERT`, `FINDING_RECORDED`, `PARTIAL`, `SOURCE_UNAVAILABLE`, `NOT_STARTED`, or `NOT_APPLICABLE`.
- `result_summary`: concise factual outcome; do not write "normal" unless operational status was directly established.
- `evidence_id`: matching evidence-register ID, where a finding exists.
- `gap_reason`: what remains unchecked or inaccessible.
- `not_applicable_reason`: mandatory explanation for `NOT_APPLICABLE`.
- `reviewer`: responsible researcher.

## 4. Completion rules

A country/jurisdiction is **COVERAGE_COMPLETE** only when every mandatory category has at least one qualifying `PRIMARY` source check with a real `checked_at_eat` timestamp and status `CHECKED_NO_ALERT` or `FINDING_RECORDED`. A justified `NOT_APPLICABLE` may satisfy a category only where the category genuinely does not apply to that jurisdiction.

A secondary source, search-engine result, discovery feed or social post alone cannot satisfy a primary-source requirement.

The following always prevent a complete status:
- `NOT_STARTED`, `PARTIAL` or `SOURCE_UNAVAILABLE` in any mandatory category;
- missing source URL, source identity or check timestamp;
- a finding with no corresponding evidence record;
- an unjustified `NOT_APPLICABLE`;
- a category omitted from the register.

Report **PARTIAL_COVERAGE** when any mandatory check is incomplete. Report **NO_QUALIFYING_ALERT_FOUND** only after coverage is complete and no evidence record qualifies. Coverage completeness and alert count are separate metrics.

## 5. Evidence register and confidence

Each candidate must record event date/time, publication/update date/time, time checked (EAT), affected travellers, traveller impact, source links, primary-source confirmation, independent corroboration, previous coverage and current status.

Use confidence labels:
- `CONFIRMED`: material claim established by suitable primary evidence; corroborate where the claim requires it.
- `PARTLY_CONFIRMED`: occurrence or part of claim established; material details unresolved.
- `CONFLICTING`: credible sources disagree.
- `UNVERIFIED`: insufficient evidence.
- `STALE`: outside the requested window without a material new development.

Legal findings additionally require the exact instrument/version, jurisdiction, legal stage, gazette/publication reference, commencement/effective date, exemptions and implementation/enforcement evidence. A regulator's operational notice must not be represented as a statutory provision unless the legal basis is verified.

## 6. Source and category rules

- Record the actual authority/operator page or document checked, not just a search query.
- Use local-language discovery where relevant; record the language.
- For hotels, attractions, parks and tour operators, absence of a closure notice is not proof of opening or operation.
- For airports, flight-board snapshots are not daily totals or proof of network-wide normality.
- For roads, distinguish an incident report from verified current clearance/traffic status.
- For regulations, distinguish proposal, bill, passed, assented/enacted, gazetted, commenced, implemented/enforced, challenged, suspended and repealed.
- For previous coverage, record whether a story is new, materially updated, continuing, duplicate or stale.
- Do not treat social media or Reddit as final verification.

## 7. Output contract

Every research report must state:
1. Countries/jurisdictions in scope.
2. Research window and actual check time in EAT.
3. Coverage status for each country/jurisdiction.
4. Categories and sources not checked or unavailable.
5. Confirmed developments separately from uncertain leads.
6. Regulatory findings separately from ordinary news.
7. Whether the result is complete, partial or unable to establish status.

Never describe a regional research run as comprehensive if any country or mandatory category remains partial or unavailable.

## 8. Pilot limitations

This schema is a manual control layer. It does not currently integrate with GitHub Actions, Crosswalk, RSS, GDELT, live flight data, road feeds, hotel systems or legal databases. No automatic checks, scheduled execution, alerts or monitoring are claimed. The pilot must be tested with synthetic records and a manually populated country sample before any production adoption.
