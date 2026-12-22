# Special country and territory groupings

## Entity model

The master register uses `country_or_area` because official statistical and economic datasets often include territories, dependencies and separately reported economies as well as sovereign states.

Use a separate `entity_type` field with controlled values such as:

- SOVEREIGN_STATE
- TERRITORY_OR_DEPENDENCY
- SPECIAL_ADMINISTRATIVE_REGION
- SELF_GOVERNING_ASSOCIATED_STATE
- DISPUTED_OR_SPECIAL_STATUS
- OTHER_STATISTICAL_ECONOMY
- UNDETERMINED_PENDING_REVIEW

These labels are repository data-management categories, not legal determinations. Do not assign a disputed or special status without an authoritative, clearly scoped source and review note.

## Multiple official universes

UN M49, IMF WEO, World Bank and UNDP datasets do not necessarily cover the same entities or use the same names. A missing classification is not a contradiction and must not be filled by copying a value from another organisation.

Keep the original organisation-specific name and source ID in addition to the canonical ISO join key. Name-only matching must be manually reviewed.

## Regional organisations and memberships

Optional memberships may be recorded as separate many-to-many relationships, not as mutually exclusive country classes. Examples include African Union, EAC, ECOWAS, SADC, COMESA, IGAD, EU, EFTA, GCC, ASEAN, CARICOM, MERCOSUR, Pacific Islands Forum, OECD, OPEC and other formal groupings relevant to traveller mobility or regional policy.

For each membership retain organisation, membership status (member, associate, observer, suspended, candidate or other official label), effective date, source URL and last verification date. Do not infer membership from geography.

## Travel-specific attributes remain separate

Visa regime, entry requirements, safety advisories, conflict exposure, public-health measures, transport connectivity, currency, tourism season and insurance requirements are operational research fields. They must not be inferred from income or HDI classifications.
