# Research integration rules

## How the classification layer is used

The register is a reference and routing aid for all regional and global Travel Alerts.ke research. It does not replace the live research workflow, the source registry, or primary-source verification.

1. **Scope completeness:** use UN M49 region/subregion fields to build reproducible geographic country/area lists. Broad Africa coverage should retain the project's five-region approach while mapping each record to the official M49 hierarchy.
2. **Global coverage:** use the same canonical register for South America, North America, Europe, Asia, the Middle East and Oceania. Do not create regional country lists from memory.
3. **Entity clarity:** distinguish sovereign states from territories and statistical economies. Include territories where they are relevant to travel routes, airports, borders, destinations or official reporting.
4. **Source discovery:** use entity names, ISO codes and local names as search seeds. Classification is not evidence that an authority, source, route or event has been checked.
5. **Context only:** IMF, World Bank and UNDP labels may add economic/development context to a report when materially useful. They must never determine alert severity, urgency, credibility, publication priority or whether a country is researched.
6. **No assumptions:** never infer visa policy, insurance coverage, safety, affordability, service quality, political status or traveller eligibility from a classification.
7. **Freshness:** country classifications are slow-moving reference data. They do not qualify as 24-hour travel news and must not appear as alerts unless a classification change itself has a direct, verified travel consequence.
8. **Gaps:** if a country/area has no value for an organisation, state `NOT_CLASSIFIED` or `NOT_AVAILABLE` with the relevant source vintage. Do not backfill with another institution's category.

## Reporting

When classification context is used, identify the organisation and vintage in the text (for example, “World Bank FY2027 income group” or “IMF WEO October 2026 group”). Cite the institution's source. Avoid shorthand such as “developed country” unless the source and exact classification system are explicitly named.

## Population gate

Until `MASTER_COUNTRY_REGISTER_TEMPLATE.csv` is populated, checked for duplicates and reconciled against each official dataset, do not claim the global register is complete. Use the official source pages directly for any country-level classification needed in an individual report.
