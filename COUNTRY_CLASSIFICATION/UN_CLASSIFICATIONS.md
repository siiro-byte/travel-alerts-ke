# United Nations classifications

## Geographic classification: UN M49

Use the UN Statistics Division's Standard Country or Area Codes for Statistical Use (M49) as the intended canonical geographic hierarchy, subject to a verified permission basis for copying or deriving its contents into this repository:

- World
- Region
- Subregion
- Intermediate region, where assigned
- Country or area

M49 assigns each listed country or area to one geographic region and supplies a three-digit M49 code plus ISO alpha-2 and alpha-3 identifiers where assigned. M49 groupings are for statistical use and do not imply a position on sovereignty, political affiliation or boundaries.

Official source: https://unstats.un.org/unsd/methodology/M49/
Detailed table: https://unstats.un.org/unsd/methodology/m49/overview/
UN website terms: https://www.un.org/en/about-us/terms-of-use/

**Repository reuse status:** M49 is currently an external live reference only. No M49 names, codes, geographic groupings or derived mapping have been copied into the repository. The UN website terms restrict redistribution and derivative works absent permission, unless specific material terms state otherwise. A written permission request is prepared in [UN_M49_PERMISSION_REQUEST.md](UN_M49_PERMISSION_REQUEST.md), but has not been sent and no permission has been granted. Do not import, scrape, cache, transform or redistribute M49 data until written permission or a documented alternative lawful basis is approved.

## UN special groupings

Record these as independent multi-select flags, not as geographic regions or income categories:

- Least Developed Countries (LDC)
- Landlocked Developing Countries (LLDC)
- Small Island Developing States (SIDS)

The official M49 dataset identifies these groupings in its “Other groupings” fields. Membership is not mutually exclusive; a country may belong to more than one group. Import these fields only if the permission decision covers them.

## Important terminology rule

Do not describe M49 as maintaining a universal developed-country/developing-country classification. The UN states that there is no definition of developed and developing countries or areas within the UN system. The “Developed regions” and “Developing regions” groupings were removed from M49 in December 2021. Historic or separately constructed groupings must be clearly labelled with their source and date.

UN explanation: https://unstats.un.org/unsd/methodology/m49/

## Data capture — conditional on permission

If written permission or another documented lawful basis authorises repository use, retain: official short name as shown by UNTERM/M49; M49 code as a three-character string; ISO alpha-2 and alpha-3 codes; region, subregion and intermediate region; LDC/LLDC/SIDS flags; exact source URL; retrieval date; source snapshot/version; and required attribution and licence notice.

Do not construct a partial country list from memory or treat examples in research notes as exhaustive. If permission is not obtained, use an alternative geographic reference only after its own coverage, identifier compatibility and reuse terms are reviewed.
