#!/usr/bin/env python3
"""Zero-cost RSS poller for Travel Alerts.ke (stdlib only, no paid APIs).

Fetches items published within the last 24 hours (EAT / UTC+3) from verified
official and independent discovery RSS feeds, and writes a Markdown digest.
"""

from __future__ import annotations

import datetime as dt
import email.utils
import os
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from typing import Dict, List, Optional

EAT = dt.timezone(dt.timedelta(hours=3))
WINDOW_HOURS = 24
USER_AGENT = "TravelAlertsKe-RSS-Poller/1.0 (+https://github.com/siiro-byte/travel-alerts-ke)"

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


def fetch_feed(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def extract_items(xml_bytes: bytes, cutoff: dt.datetime) -> List[Dict[str, str]]:
    root = ET.fromstring(xml_bytes)
    items: List[Dict[str, str]] = []

    # RSS 2.0 items
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        pub_raw = item.findtext("pubDate") or item.findtext("{http://purl.org/dc/elements/1.1/}date")
        pub_dt = parse_date(pub_raw)
        if pub_dt and pub_dt >= cutoff and title and link:
            items.append(
                {
                    "title": title,
                    "link": link,
                    "published_eat": pub_dt.astimezone(EAT).strftime("%Y-%m-%d %H:%M EAT"),
                }
            )

    # Atom entries
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    for entry in root.findall(".//atom:entry", ns):
        title = (entry.findtext("atom:title", default="", namespaces=ns) or "").strip()
        link_el = entry.find("atom:link", ns)
        link = (link_el.attrib.get("href", "") if link_el is not None else "").strip()
        pub_raw = entry.findtext("atom:updated", default="", namespaces=ns) or entry.findtext(
            "atom:published", default="", namespaces=ns
        )
        pub_dt = parse_date(pub_raw)
        if pub_dt and pub_dt >= cutoff and title and link:
            items.append(
                {
                    "title": title,
                    "link": link,
                    "published_eat": pub_dt.astimezone(EAT).strftime("%Y-%m-%d %H:%M EAT"),
                }
            )

    return items


def main() -> int:
    now_eat = dt.datetime.now(EAT)
    cutoff = now_eat - dt.timedelta(hours=WINDOW_HOURS)

    lines: List[str] = [
        f"# Travel Alerts.ke — 24h RSS Discovery Digest",
        "",
        f"- **Checked:** {now_eat.strftime('%Y-%m-%d %H:%M EAT')}",
        f"- **Window:** Last {WINDOW_HOURS} hours (since {cutoff.strftime('%Y-%m-%d %H:%M EAT')})",
        "- **Rule:** Discovery leads only. Verify every candidate alert against the issuing primary authority in `SOURCES.md` before drafting or publishing.",
        "",
    ]

    gaps: List[str] = []
    total_items = 0

    for feed in FEEDS:
        lines.append(f"## {feed['name']} ({feed['region']})")
        try:
            xml_bytes = fetch_feed(feed["url"])
            found = extract_items(xml_bytes, cutoff)
            if not found:
                lines.append("_No items within the last 24 hours._")
            else:
                for entry in found[:15]:
                    lines.append(f"- **{entry['title']}** ({entry['published_eat']}) — [Source]({entry['link']})")
                total_items += len(found[:15])
        except (urllib.error.URLError, ET.ParseError, TimeoutError, OSError) as exc:
            msg = f"{feed['name']}: {exc}"
            gaps.append(msg)
            lines.append(f"_Gap: failed to fetch ({exc})._")
        lines.append("")

    if gaps:
        lines.append("## Feed Gaps")
        for g in gaps:
            lines.append(f"- {g}")
        lines.append("")

    lines.append(f"---\nTotal leads listed: **{total_items}**\n")

    output_path = os.environ.get("RSS_DIGEST_PATH", "latest_rss_digest.md")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    print(f"Wrote {total_items} leads to {output_path} ({len(gaps)} gaps).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
