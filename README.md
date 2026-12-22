# travel-alerts-ke

Source registry and integration notes for Travel Alerts.ke, which publishes verified travel alerts for Africa first, then global.

## Contents

- [SOURCES.md](SOURCES.md) — curated starting directory for research: official authorities, media, regional bodies, and weather and natural-hazard sources.
- [START.md](START.md) — redirect pointer to the canonical router at [siiro-byte/Chatgpt.-Md/START.md](https://github.com/siiro-byte/Chatgpt.-Md/blob/main/START.md).
- [COUNTRY_CLASSIFICATION/](COUNTRY_CLASSIFICATION/README.md) — global country/area classification framework covering UN M49, IMF WEO, World Bank income groups, UNDP HDI and special country/territory groupings. The framework is in place; the full country-by-country dataset is not yet populated.
- [COUNTRY_CLASSIFICATION/DATA_REUSE_AUDIT.md](COUNTRY_CLASSIFICATION/DATA_REUSE_AUDIT.md) — source-specific reuse conditions and population gates.\n- [COUNTRY_CLASSIFICATION/FEASIBILITY_TEST.md](COUNTRY_CLASSIFICATION/FEASIBILITY_TEST.md) — manual-only official-source download and workbook inspection test.
- [scripts/poll_rss.py](scripts/poll_rss.py) — zero-cost RSS poller for 24h EAT discovery leads.
- [PIPPIT_BRIDGE.md](PIPPIT_BRIDGE.md) — image/video generation adapter: setup routes, security requirements and deployment status (documented; not yet installed).

## Governing instructions

Always start with [siiro-byte/Chatgpt.-Md/START.md](https://github.com/siiro-byte/Chatgpt.-Md/blob/main/START.md), then load all governing files in the [Chatgpt.-Md](https://github.com/siiro-byte/Chatgpt.-Md) repository: [CHATGPT.md](https://github.com/siiro-byte/Chatgpt.-Md/blob/main/CHATGPT.md), [TRAVELALERTS_RESEARCH.md](https://github.com/siiro-byte/Chatgpt.-Md/blob/main/TRAVELALERTS_RESEARCH.md), [SOURCE_REGISTRY_INDEX.md](https://github.com/siiro-byte/Chatgpt.-Md/blob/main/SOURCE_REGISTRY_INDEX.md), and [TRAVELALERTS_MULTILINGUAL.md](https://github.com/siiro-byte/Chatgpt.-Md/blob/main/TRAVELALERTS_MULTILINGUAL.md), alongside [SOURCES.md](SOURCES.md). When using country/area scope or classification context, consult [COUNTRY_CLASSIFICATION/RESEARCH_INTEGRATION.md](COUNTRY_CLASSIFICATION/RESEARCH_INTEGRATION.md).

A source being listed here does not mean its information is current or verified. A classification framework being documented does not mean its country-level dataset is complete. See the classification directory's data-status and acceptance criteria before relying on it.
