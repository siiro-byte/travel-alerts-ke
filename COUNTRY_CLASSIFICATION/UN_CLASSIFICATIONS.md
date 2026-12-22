# United Nations classifications

## Geographic classification: UN M49

Use the UN Statistics Division's Standard Country or Area Codes for Statistical Use (M49) as the canonical geographic hierarchy:

- World
- Region
- Subregion
- Intermediate region, where assigned
- Country or area

M49 assigns each listed country or area to one geographic region and supplies a three-digit M49 code plus ISO alpha-2 and alpha-3 identifiers where assigned. M49 groupings are for statistical use and do not imply a position on sovereignty, political affiliation or boundaries.

Official source: https://unstats.un.org/unsd/methodology/M49/
Detailed table: https://unstats.un.org/unsd/methodology/m49/overview/

## UN special groupings

Record these as independent multi-select flags, not as geographic regions or income categories:

- Least Developed Countries (LDC)
- Landlocked Developing Countries (LLDC)
- Small Island Developing States (SIDS)

The official M49 dataset identifies these groupings in its “Other groupings” fields. Membership is not mutually exclusive; a country may belong to more than one group.

## Important terminology rule

Do not describe M49 as maintaining a universal developed-country/developing-country classification. The UN states that there is no definition of developed and developing countries or areas within the UN system. The “Developed regions” and “Developing regions” groupings were removed from M49 in December 2021. Historic or separately constructed groupings must be clearly labelled with their source and date.

UN explanation: https://unstats.un.org/unsd/methodology/m49/
UN note on removal: https://unstats.un.org/unsd/methodology/m49/

## Data capture

For each M49 record retain: official short name as shown by UNTERM/M49; M49 code as a three-character string; ISO alpha-2 and alpha-3 codes; region, subregion and intermediate region; LDC/LLDC/SIDS flags; exact source URL; retrieval date; and source snapshot/version.

The full M49 table must be imported from the current official table during the population pass. Do not construct a partial country list from memory or treat the examples in research notes as exhaustive.
