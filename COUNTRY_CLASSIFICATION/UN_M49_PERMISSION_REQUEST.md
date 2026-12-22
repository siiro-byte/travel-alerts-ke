# Draft permission request — UN M49 data reuse

**Status:** Prepared for review; not sent.  
**Intended recipient:** United Nations Statistics Division — `statistics@un.org`  
**Official reference:** https://unstats.un.org/unsd/methodology/M49/  
**Related terms:** https://www.un.org/en/about-us/terms-of-use/

## Email draft

**Subject:** Permission request: reuse and redistribution of UN M49 country/area classification data

Dear United Nations Statistics Division,

I am writing on behalf of Travel Alerts.ke, which maintains a public research repository at https://github.com/siiro-byte/travel-alerts-ke.

We would like to use the United Nations Statistics Division's Standard Country or Area Codes for Statistical Use (M49) as a geographic reference for a global country-and-area register supporting travel research. Before copying, transforming or redistributing any M49 content, we are seeking written clarification and, if required, permission for the uses described below.

The proposed use may involve:

1. Retrieving the current M49 country/area table and its geographic hierarchy, including country/area names, three-digit M49 codes, ISO alpha-2 and alpha-3 identifiers where provided, region, subregion and intermediate-region assignments, and the LDC, LLDC and SIDS groupings.
2. Storing an attributed, dated snapshot in a public GitHub repository so that the research register can be reproducible and independently reviewed.
3. Creating a derivative country/area mapping that links M49 records to independently published country/economy records from the World Bank and UNDP, using documented identifiers and manually reviewed exceptions. The M49 source fields would remain distinguishable from other institutions' data.
4. Making the resulting repository files and derivative mapping available for public download and redistribution under repository terms, with clear source attribution, a link to the applicable UN terms or licence, a notice of modifications, and a disclaimer that statistical groupings do not imply political status or UN endorsement.
5. Potentially using the research repository in commercial as well as non-commercial contexts in the future. We therefore seek permission broad enough to cover both, or clear guidance on any restrictions.

We also request clarification on the following points:

- Does the current M49 table have a dataset-specific licence or reuse policy that differs from the general UN website Terms of Use?
- May we reproduce and redistribute the listed fields in a public repository, including as a dated CSV snapshot?
- May we create and redistribute derivative mappings and crosswalks that retain M49 codes and geographic assignments?
- Is automated retrieval of the current M49 table permitted for periodic updates? If so, are there preferred download endpoints, APIs, rate limits or update-notification mechanisms?
- What exact attribution, copyright, disclaimer and change-notice wording should accompany the data?
- Are there restrictions on commercial use, sublicensing, or making derivative data available under an open-source repository licence?
- Are there any fields or groupings that must be excluded or handled under separate terms?

We will not import or redistribute M49-derived content until we receive written guidance and confirm that the proposed use is authorised. If redistribution or derivative use is not permitted, we would appreciate advice on an approved alternative reference or a method for linking to the live official table without reproducing protected content.

Thank you for your guidance.

Kind regards,

Travel Alerts.ke  
Repository: https://github.com/siiro-byte/travel-alerts-ke

---

## Send checklist
- Confirm the sender's preferred name and reply-to email address.
- Review the intended commercial-use description. The request deliberately discloses possible future commercial use rather than assuming the project is non-commercial.
- Send to `statistics@un.org`.
- Preserve the sent message and UNSD's written response in the project records.
- Do not begin M49 ingestion until the response is reviewed and the permitted scope is documented.

## Decision record
Until written permission or a separately documented lawful basis is approved:
- Keep M49 as an external live reference only.
- Do not scrape, cache, mirror, copy, transform or redistribute M49 table content.
- Do not generate an M49-derived master list or crosswalk.
- Continue to keep the published World Bank and UNDP source-specific snapshots separate.
