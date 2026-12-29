"""Offline tests for the Travel Alerts.ke research coverage pilot.

Run: python -m unittest discover -s tests -p 'test_research_coverage.py' -v

The tests use synthetic records only. They do not access the web or claim to
verify any real country, source, event, or legal instrument.
"""
import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COVERAGE_TEMPLATE = ROOT / "RESEARCH_COVERAGE_TEMPLATE.csv"
EVIDENCE_TEMPLATE = ROOT / "RESEARCH_EVIDENCE_TEMPLATE.csv"

REQUIRED_CATEGORIES = {
    "aviation_airports_airlines",
    "roads_traffic_ground_transport",
    "borders_immigration_visas",
    "maritime_ports_ferries",
    "accommodation_hotels_resorts",
    "destinations_attractions_parks",
    "tour_operators_excursions_activities",
    "travel_regulations_fees_taxes_licensing",
    "security_safety_incidents",
    "weather_environment_disasters",
    "health_public_health",
    "cultural_events_festivals_major_gatherings",
    "previous_coverage_reconciliation",
}
SATISFYING_STATUSES = {"CHECKED_NO_ALERT", "FINDING_RECORDED"}
ALLOWED_STATUSES = SATISFYING_STATUSES | {
    "PARTIAL", "SOURCE_UNAVAILABLE", "NOT_STARTED", "NOT_APPLICABLE"
}


def assess_country_coverage(records):
    """Return a fail-closed coverage assessment for one jurisdiction."""
    by_category = {}
    for record in records:
        by_category.setdefault(record.get("category", ""), []).append(record)

    gaps = []
    for category in sorted(REQUIRED_CATEGORIES):
        category_records = by_category.get(category, [])
        if not category_records:
            gaps.append(f"{category}: missing record")
            continue

        qualifying = False
        for record in category_records:
            status = record.get("check_status", "")
            role = record.get("source_role", "")
            checked = record.get("checked_at_eat", "").strip()
            evidence_id = record.get("evidence_id", "").strip()
            source_url = record.get("source_url", "").strip()
            source_name = record.get("source_name", "").strip()

            if status == "NOT_APPLICABLE":
                reason = record.get("not_applicable_reason", "").strip()
                if reason:
                    qualifying = True
                    break
                continue

            if (
                status in SATISFYING_STATUSES
                and role == "PRIMARY"
                and checked
                and (status != "FINDING_RECORDED" or evidence_id)
                and source_url
                and source_name
            ):
                qualifying = True
                break

        if not qualifying:
            gaps.append(f"{category}: no qualifying primary-source check")

    return {
        "status": "COVERAGE_COMPLETE" if not gaps else "PARTIAL_COVERAGE",
        "complete_categories": len(REQUIRED_CATEGORIES) - len(gaps),
        "required_categories": len(REQUIRED_CATEGORIES),
        "gaps": gaps,
    }


class ResearchCoverageTests(unittest.TestCase):
    def test_templates_exist_and_have_expected_columns(self):
        with COVERAGE_TEMPLATE.open(newline="", encoding="utf-8") as handle:
            coverage_headers = next(csv.reader(handle))
        with EVIDENCE_TEMPLATE.open(newline="", encoding="utf-8") as handle:
            evidence_headers = next(csv.reader(handle))

        self.assertIn("checked_at_eat", coverage_headers)
        self.assertIn("source_role", coverage_headers)
        self.assertIn("check_status", coverage_headers)
        self.assertIn("legal_stage", evidence_headers)
        self.assertIn("event_datetime_eat", evidence_headers)
        self.assertIn("previous_coverage_reference", evidence_headers)

    def test_missing_category_fails_closed(self):
        result = assess_country_coverage([])
        self.assertEqual(result["status"], "PARTIAL_COVERAGE")
        self.assertEqual(result["complete_categories"], 0)
        self.assertEqual(result["required_categories"], 13)

    def test_secondary_source_cannot_complete_category(self):
        records = [{
            "category": "aviation_airports_airlines",
            "check_status": "CHECKED_NO_ALERT",
            "source_role": "SECONDARY",
            "checked_at_eat": "2026-12-29 10:00 EAT",
            "source_url": "https://example.invalid/source",
            "source_name": "Synthetic newsroom",
        }]
        result = assess_country_coverage(records)
        self.assertEqual(result["status"], "PARTIAL_COVERAGE")
        self.assertIn(
            "aviation_airports_airlines: no qualifying primary-source check",
            result["gaps"],
        )

    def test_primary_source_without_timestamp_cannot_complete_category(self):
        records = [{
            "category": "aviation_airports_airlines",
            "check_status": "CHECKED_NO_ALERT",
            "source_role": "PRIMARY",
            "checked_at_eat": "",
            "source_url": "https://example.invalid/authority",
            "source_name": "Synthetic authority",
        }]
        result = assess_country_coverage(records)
        self.assertEqual(result["status"], "PARTIAL_COVERAGE")

    def test_unavailable_source_cannot_be_reported_as_no_alert(self):
        records = [{
            "category": "aviation_airports_airlines",
            "check_status": "SOURCE_UNAVAILABLE",
            "source_role": "PRIMARY",
            "checked_at_eat": "2026-12-29 10:00 EAT",
            "source_url": "https://example.invalid/authority",
            "source_name": "Synthetic authority",
        }]
        result = assess_country_coverage(records)
        self.assertEqual(result["status"], "PARTIAL_COVERAGE")

    def test_finding_without_evidence_record_cannot_complete_category(self):
        records = [{
            "category": "aviation_airports_airlines",
            "check_status": "FINDING_RECORDED",
            "source_role": "PRIMARY",
            "checked_at_eat": "2026-12-29 10:00 EAT",
            "source_url": "https://example.invalid/authority",
            "source_name": "Synthetic authority",
            "evidence_id": "",
        }]
        result = assess_country_coverage(records)
        self.assertEqual(result["status"], "PARTIAL_COVERAGE")

    def test_all_categories_with_primary_checks_pass(self):
        records = [{
            "category": category,
            "check_status": "CHECKED_NO_ALERT",
            "source_role": "PRIMARY",
            "checked_at_eat": "2026-12-29 10:00 EAT",
            "source_url": f"https://example.invalid/{category}",
            "source_name": f"Synthetic authority for {category}",
        } for category in REQUIRED_CATEGORIES]
        result = assess_country_coverage(records)
        self.assertEqual(result["status"], "COVERAGE_COMPLETE")
        self.assertEqual(result["complete_categories"], 13)
        self.assertEqual(result["gaps"], [])

    def test_not_applicable_requires_reason(self):
        record = {
            "category": "maritime_ports_ferries",
            "check_status": "NOT_APPLICABLE",
            "not_applicable_reason": "",
        }
        result = assess_country_coverage([record])
        self.assertEqual(result["status"], "PARTIAL_COVERAGE")
        self.assertIn(
            "maritime_ports_ferries: no qualifying primary-source check",
            result["gaps"],
        )


if __name__ == "__main__":
    unittest.main()
