#!/usr/bin/env python3
"""Zero-cost RSS poller for Travel Alerts.ke (stdlib only, no paid APIs).

Fetches items published within the last 24 hours (EAT / UTC+3) from verified
official and independent discovery RSS/Atom/RDF feeds, deduplicates against a
local seen-URL state file, flags feeds that provide only pubDate without an
explicit event date, and writes a Markdown digest.
"""

from __future__ import annotations

import datetime as dt
import email.utils
import json
import os
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from typing import Dict, List, Optional, Set, Tuple

EAT = dt.timezone(dt.timedelta(hours=3))
WINDOW_HOURS = 24
USER_AGENT = "TravelAlertsKe-RSS-Poller/1.1 (+https://github.com/siiro-byte/travel-alerts-ke)"
STATE_PATH = os.environ.get("RSS_STATE_PATH", "seen_rss_urls.json")
MAX_STATE_ENTRIES = 5000

FEEDS: List[Dict[str, str]] = [
    {
        "name": "USGS Earthquakes (M4.5+ Daily)",
        "region": "Global",
        "category": "Weather & Natural Hazards",
        "url": "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_day.atom",
    },
    {
        "name": "GDACS Alerts",
        "region": "Global",
        "category": "Weather & Natural Hazards",
        "url": "https://www.gdacs.org/xml/rss.xml",
    },
    {
        "name": "BBC News — Africa",
        "region": "Africa",
        "category": "Independent Media",
        "url": "https://feeds.bbci.co.uk/news/world/africa/rss.xml",
    },
    {
        "name": "BBC News — Middle East",
        "region": "Middle East",
        "category": "Independent Media",
        "url": "https://feeds.bbci.co.uk/news/world/middle_east/rss.xml",
    },
    {
        "name": "BBC News — Asia",
        "region": "Far East / South Asia",
        "category": "Independent Media",
        "url": "https://feeds.bbci.co.uk/news/world/asia/rss.xml",
    },
    {
        "name": "ReliefWeb Updates",
        "region": "Global / Africa",
        "category": "Disaster & Humanitarian",
        "url": "https://reliefweb.int/updates/rss.xml",
    },
    {
        "name": "Al Jazeera English",
        "region": "Global",
        "category": "Independent Media",
        "url": "https://www.aljazeera.com/xml/rss/all.xml",
    },
    {
        "name": "France 24 — Africa",
        "region": "Africa",
        "category": "Independent Media",
        "url": "https://www.france24.com/en/africa/rss",
    },
    {
        "name": "France 24 — World",
        "region": "Global",
        "category": "Independent Media",
        "url": "https://www.france24.com/en/rss",
    },
    {
        "name": "DW News — Africa",
        "region": "Africa",
        "category": "Independent Media",
        "url": "https://rss.dw.com/rdf/rss-en-africa",
    },
    {
        "name": "DW News — World",
        "region": "Global",
        "category": "Independent Media",
        "url": "https://rss.dw.com/rdf/rss-en-world",
    },
    {
        "name": "Africanews",
        "region": "Africa",
        "category": "Independent Media",
        "url": "https://www.africanews.com/feed/",
    },
    {
        "name": "AllAfrica — Latest Headlines",
        "region": "Africa",
        "category": "Independent Media",
        "url": "https://allafrica.com/tools/headlines/rdf/latest/headlines.rdf",
    },
    {
        "name": "Nation Africa (Kenya)",
        "region": "East Africa",
        "category": "Independent Media",
        "url": "https://nation.africa/kenya/rss.xml",
    },
    {
        "name": "Simple Flying",
        "region": "Global",
        "category": "Aviation",
        "url": "https://simpleflying.com/feed/",
    },
    {
        "name": "WHO News",
        "region": "Global",
        "category": "Health & Advisories",
        "url": "https://www.who.int/rss-feeds/news-english.xml",
    },
]


def parse_date(raw: Optional[str]) -> Optional[dt.datetime]:
    if not raw:
        return None
    raw = raw.strip()
    try:
        parsed = email.utils.parsedate_to_datetime(raw)
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)
    except (TypeError, ValueError):
        pass
    try:
        iso = raw.replace("Z", "+00:00")
        parsed = dt.datetime.fromisoformat(iso)
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)
    except ValueError:
        return None


def load_seen_urls(path: str) -> Dict[str, str]:
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, dict):
            return {str(k): str(v) for k, v in data.items()}
        if isinstance(data, list):
            return {str(u): "" for u in data}
    except (OSError, json.JSONDecodeError):
        return {}
    return {}


def save_seen_urls(path: str, seen: Dict[str, str]) -> None:
    if len(seen) > MAX_STATE_ENTRIES:
        sorted_items = sorted(seen.items(), key=lambda kv: kv[1], reverse=True)
        seen = dict(sorted_items[:MAX_STATE_ENTRIES])
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(seen, fh, indent=2, sort_keys=True)


def fetch_feed(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def extract_items(xml_bytes: bytes, cutoff: dt.datetime) -> Tuple[List[Dict[str, str]], bool]:
    """Return (items_within_window, has_any_explicit_event_date)."""
    root = ET.fromstring(xml_bytes)
    items: List[Dict[str, str]] = []
    has_event_date_field = False

    # RSS 2.0 items
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        pub_raw = item.findtext("pubDate") or item.findtext("{http://purl.org/dc/elements/1.1/}date")
        pub_dt = parse_date(pub_raw)

        # Check for explicit event-date tags (e.g., GDACS fromdate, GeoRSS/custom eventDate)
        event_raw = (
            item.findtext("{http://www.gdacs.org}fromdate")
            or item.findtext("fromdate")
            or item.findtext("eventDate")
            or item.findtext("event_date")
        )
        if event_raw:
            has_event_date_field = True

        if pub_dt and pub_dt >= cutoff and title and link:
            items.append(
                {
                    "title": title,
                    "link": link,
                    "published_eat": pub_dt.astimezone(EAT).strftime("%Y-%m-%d %H:%M EAT"),
                    "event_date": event_raw.strip() if event_raw else "",
                }
            )

    # RSS 1.0 / RDF items (e.g., DW Africa, DW World)
    rdf_ns = {
        "rss": "http://purl.org/rss/1.0/",
        "dc": "http://purl.org/dc/elements/1.1/",
    }
    for item in root.findall(".//rss:item", rdf_ns):
        title = (item.findtext("rss:title", default="", namespaces=rdf_ns) or "").strip()
        link = (item.findtext("rss:link", default="", namespaces=rdf_ns) or "").strip()
        pub_raw = item.findtext("dc:date", default="", namespaces=rdf_ns)
        pub_dt = parse_date(pub_raw)

        if pub_dt and pub_dt >= cutoff and title and link:
            items.append(
                {
                    "title": title,
                    "link": link,
                    "published_eat": pub_dt.astimezone(EAT).strftime("%Y-%m-%d %H:%M EAT"),
                    "event_date": "",
                }
            )

    # Atom entries
    ns = {
        "atom": "http://www.w3.org/2005/Atom",
        "dc": "http://purl.org/dc/elements/1.1/",
    }
    for entry in root.findall(".//atom:entry", ns):
        title = (entry.findtext("atom:title", default="", namespaces=ns) or "").strip()
        link_el = entry.find("atom:link", ns)
        link = (link_el.attrib.get("href", "") if link_el is not None else "").strip()
        pub_raw = entry.findtext("atom:updated", default="", namespaces=ns) or entry.findtext(
            "atom:published", default="", namespaces=ns
        )
        pub_dt = parse_date(pub_raw)

        event_raw = (
            entry.findtext("atom:eventDate", default="", namespaces=ns)
            or entry.findtext("dc:date", default="", namespaces=ns)
        )
        if event_raw:
            has_event_date_field = True

        if pub_dt and pub_dt >= cutoff and title and link:
            items.append(
                {
                    "title": title,
                    "link": link,
                    "published_eat": pub_dt.astimezone(EAT).strftime("%Y-%m-%d %H:%M EAT"),
                    "event_date": event_raw.strip() if event_raw else "",
                }
            )

    return items, has_event_date_field


def main() -> int:
    now_eat = dt.datetime.now(EAT)
    now_iso = now_eat.isoformat()
    cutoff = now_eat - dt.timedelta(hours=WINDOW_HOURS)

    seen_urls = load_seen_urls(STATE_PATH)
    run_seen: Set[str] = set()

    lines: List[str] = [
        "# Travel Alerts.ke — 24h RSS Discovery Digest",
        "",
        f"- **Checked:** {now_eat.strftime('%Y-%m-%d %H:%M EAT')}",
        f"- **Window:** Last {WINDOW_HOURS} hours (since {cutoff.strftime('%Y-%m-%d %H:%M EAT')})",
        f"- **Deduplication:** Active (`{STATE_PATH}`, {len(seen_urls)} previously seen URLs)",
        "- **Rule:** Discovery leads only. Verify every candidate alert against the issuing primary authority in `SOURCES.md` before drafting or publishing.",
        "",
    ]

    gaps: List[str] = []
    pubdate_only_feeds: List[str] = []
    total_new = 0
    total_dupes = 0

    for feed in FEEDS:
        lines.append(f"## {feed['name']} ({feed['region']})")
        try:
            xml_bytes = fetch_feed(feed["url"])
            found, has_event_date = extract_items(xml_bytes, cutoff)

            if not has_event_date:
                pubdate_only_feeds.append(feed["name"])
                lines.append(
                    "> **Date warning:** Feed returns `pubDate`/`updated` only (no explicit event date). Verify event date before treating as a new `<24h` incident."
                )

            new_items: List[Dict[str, str]] = []
            dupes_in_feed = 0
            for entry in found:
                url = entry["link"]
                if url in seen_urls or url in run_seen:
                    dupes_in_feed += 1
                    continue
                run_seen.add(url)
                seen_urls[url] = now_iso
                new_items.append(entry)

            total_dupes += dupes_in_feed

            if not new_items:
                if dupes_in_feed:
                    lines.append(
                        f"_No new unseen items within the last 24 hours ({dupes_in_feed} already seen skipped)._"
                    )
                else:
                    lines.append("_No items within the last 24 hours._")
            else:
                for entry in new_items:
                    ev_note = f" | Event: {entry['event_date']}" if entry["event_date"] else ""
                    lines.append(
                        f"- **{entry['title']}** ({entry['published_eat']}{ev_note}) — [Source]({entry['link']})"
                    )
                if dupes_in_feed:
                    lines.append(f"_{dupes_in_feed} previously seen item(s) skipped._")
                total_new += len(new_items)
        except (urllib.error.URLError, ET.ParseError, TimeoutError, OSError) as exc:
            msg = f"{feed['name']}: {exc}"
            gaps.append(msg)
            lines.append(f"_Gap: failed to fetch ({exc})._")
        lines.append("")

    if pubdate_only_feeds:
        lines.append("## Feeds Without Explicit Event Date (`pubDate` Only)")
        for name in pubdate_only_feeds:
            lines.append(f"- {name}")
        lines.append("")

    if gaps:
        lines.append("## Feed Gaps")
        for g in gaps:
            lines.append(f"- {g}")
        lines.append("")

    lines.append(
        f"---\nTotal new leads listed: **{total_new}** | Duplicates skipped: **{total_dupes}**\n"
    )

    save_seen_urls(STATE_PATH, seen_urls)

    output_path = os.environ.get("RSS_DIGEST_PATH", "latest_rss_digest.md")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    print(
        f"Wrote {total_new} new leads ({total_dupes} duplicates skipped, {len(pubdate_only_feeds)} pubDate-only feeds, {len(gaps)} gaps) to {output_path}."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
