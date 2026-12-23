# Entity review decisions — first evidence pass

**Review date:** 23 December 2026 (EAT)  
**Branch:** `feature/global-entity-register-framework`  
**Scope:** Five parent/component cases and the World Bank Channel Islands composite (CHI).  
**Purpose:** Record authoritative identity and source-scope findings for the 44-row discovery queue. This document does not itself create production entities, identifiers, relationships, or classification joins.

## Decision rules

- A source record's identity and statistical scope can be confirmed without deciding every legal-status question about its geography.
- A Natural Earth map unit is a cartographic feature, not proof of sovereignty or a complete administrative hierarchy.
- Parent classifications must attach to a parent entity, never be copied to one or more component map units.
- The review status below applies to the finding described, not to a production crosswalk. All canonical crosswalks and classification rows remain unpopulated pending separate implementation and validation.

## Findings

| Queue case | Evidence-backed finding | Register treatment | Remaining control |
|---|---|---|---|
| Antigua and Barbuda (UNDP; WB ATG) | The Constitution describes Antigua and Barbuda as one unitary sovereign democratic State and defines its territory to include Antigua, Barbuda and Redonda. It establishes a Barbuda Council as the island's principal local-government organ. | Parent identity and sovereign-state type are confirmed. Keep Antigua and Barbuda as one parent record; island map units are geographic components, not separate national classification targets. | The importer must create a separate parent candidate and sourced component relationships before any national classifications are attached. Redonda's absence/presence in the map-unit source requires its own coverage check. |
| Belgium (UNDP; WB BEL) | Belgium's Constitution defines a federal State composed of three Communities and three Regions. The Regions are Flemish, Walloon and Brussels; Communities have different competences and overlapping territorial scope. | Parent identity and federal-state structure are confirmed. A single Belgium parent is required. The three Natural Earth map units are regional components only; they do not represent the three Communities as a complete set. | Add parent and Region entities separately. Do not invent one-to-one territorial mappings for Communities. Obtain the authoritative federal source for any Community records and relationships. |
| Bosnia and Herzegovina (UNDP; WB BIH) | The Parliamentary Assembly states that the State comprises two Entities — the Federation of Bosnia and Herzegovina and Republika Srpska — and that Brčko District has special status. | Parent identity and the two-Entity-plus-special-District structure are confirmed. Brčko is not a third Entity and is not to be assigned to either Entity. | Add the parent, two Entity records and Brčko District only after each has its own identifiers and relationship evidence. Keep political/legal assessment neutral. |
| State of Palestine (UNDP; WB PSE “West Bank and Gaza”) | The UN lists the State of Palestine as a non-member Observer State. UN General Assembly material describes the Gaza Strip as an integral part of the Palestinian territory occupied in 1967 and calls for its unity with the West Bank. | Parent source identity and UN observer designation are confirmed. Keep the parent separate from the Gaza and West Bank map units. Do not infer a final sovereignty or recognition conclusion from this register. | Use a neutral pending entity-type assessment until the repository's status policy specifies how to represent observer-state status and contested legal questions. Record geographic relationships only with carefully scoped UN source citations. |
| United Kingdom (UNDP; WB GBR) | UK government geographical guidance identifies four constituent parts: England, Scotland, Wales and Northern Ireland. It distinguishes Great Britain from the UK. UK government guidance confirms Crown Dependencies are self-governing and are not part of the UK. | Parent identity and four constituent-part scope are confirmed. Use a UK parent plus four constituent-area records. Do not include Jersey, Guernsey or the Isle of Man as UK constituent parts. | Add the four constituent relationships with the official source. Model Crown Dependencies separately, with their own constitutional relationship evidence. |
| Channel Islands (WB CHI) | World Bank metadata identifies CHI as “Channel Islands” and gives Guernsey and Jersey as the latest population-census jurisdictions. The World Bank's classification guidance says “country/economy” does not imply political independence and can mean a territory whose authorities report separate statistics. UK guidance confirms Jersey and Guernsey are Crown Dependencies, not part of the UK. | The WB source's composite statistical-economy identity is confirmed. If represented in the register, use a parent statistical-economy record, not a sovereign-state record. Guernsey and Jersey remain distinct Crown Dependency entities. | Do not claim that the WB CHI statistical unit is identical to every possible geographic definition of the Channel Islands. Verify whether Alderney and Sark are included in the source's statistical scope before creating complete component relationships. |

## Evidence register

1. **Antigua and Barbuda Constitution**, Government of Antigua and Barbuda: https://www.ab.gov.ag/detail_template.php?page=aboutAB%2Four_constitution  
   Supports the unitary sovereign State, territorial definition and Barbuda Council.
2. **Belgian Constitution, 2026 official text**, Chamber of Representatives: https://www.dekamer.be/kvvcr/pdf_sections/publications/constitution/2026-0487_-_sjd_Grondwet_en_202607_webversie_drukversie.pdf  
   Articles 1–4 establish the federal State, three Communities, three Regions and four linguistic regions. See also the Flemish Government's explanation: https://www.vlaanderen.be/en/finance-flanders/discover-flanders/flanders-part-of-a-federal-state/belgium-is-a-federal-state
3. **Parliamentary Assembly of Bosnia and Herzegovina**, “About Bosnia and Herzegovina”: https://www.parlament.ba/Content/Read/233?lang=en  
   Supports the two Entities and Brčko District's special status. The Constitution page is https://www.parlament.ba/Content/Read/175?lang=en
4. **United Nations**, Non-Member States: https://www.un.org/en/about-us/non-member-states  
   Supports State of Palestine's non-member Observer State status. UN General Assembly resolution A/RES/81/16: https://www.un.org/unispal/en/general-assembly-resolution-peaceful-settlement-question-palestine-ares8116
5. **UK Government**, Toponymic guidelines for the United Kingdom: https://www.gov.uk/government/publications/toponymic-guidelines/toponymic-guidelines-for-map-and-other-editors-united-kingdom-of-great-britain-and-northern-ireland--2  
   Supports the four constituent parts and the distinction between Great Britain and the UK. Crown Dependencies guidance: https://www.gov.uk/government/publications/crown-dependencies-jersey-guernsey-and-the-isle-of-man
6. **World Bank**, Channel Islands metadata: https://databank.worldbank.org/metadataglossary/world-development-indicators/country/CHI  
   Identifies CHI, the Channel Islands name, and Guernsey/Jersey census references. World Bank classification methodology: https://datahelpdesk.worldbank.org/knowledgebase/articles/378834-how-does-the-world-bank-classify-countries. Office for National Statistics Channel Islands coding guidance: https://www.ons.gov.uk/methodology/classificationsandstandards/otherclassifications/nationalstatisticscountryclassification/explanatorynotesandcodingguidelines

## Current implementation status

- Evidence review completed for the six cases above.
- No rows have been added to `MASTER_ENTITY_REGISTER.csv`, `ENTITY_RELATIONSHIPS.csv`, `ENTITY_IDENTIFIERS.csv`, `SOURCE_CROSSWALKS.csv` or `CLASSIFICATION_VALUES.csv`.
- No World Bank or UNDP classification has been promoted or joined.
- The 44 discovery queue rows remain `PENDING_REVIEW` until the remaining alias and multi-map-unit cases are reviewed and the approved parent/component model is implemented.
- The feature branch remains unmerged. A passing CI run is still required after this documentation update.
