---
name: "Volker & Handy 2022 — Updating the Induced Travel Calculator (NCST research report NCST-UCD-RR-22-34)"
description: "A National Center for Sustainable Transportation research report from UC Davis, September 2022 (doi 10.7922/G2P55KTX), read in full in the accessible version Caltrans hosts. It reviews the induced-travel literature for the Calculator that Caltrans uses to estimate or benchmark induced VMT. Its Table 1 sets out 12 area-wide studies that relate VMT to lane-miles and try to correct for the endogeneity of capacity: eight in the US, four abroad. Longer-run elasticities are 0.77–1.06 in the US once the two all-roads studies are set aside. One study, Melo et al. (2012), estimates an elasticity for principal and minor arterials alone: 0.98 long run, by GMM on internal instruments. The review concludes that the longer-run elasticity is close to 1.0 for FHWA classes 1–4, perhaps greater for interstates. It judges that classes 5–6 are likely lower and local roads lowest, on less evidence. Noland (2001) is described as splitting classes 1–2, 3–4 and 5–6, urban and rural, with no numbers given and no correction for endogeneity. The Calculator uses 1.0 for interstates and 0.75 for classes 2–3. It cannot handle capacity reductions; the FAQ's 'best estimate' is that reductions are symmetric with additions, which no elasticity measured for a cut supports. None of the reviewed studies was read through it."
type: report
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.7922/G2P55KTX
    description: eScholarship record of the report
  - kind: url
    value: https://dot.ca.gov/-/media/dot-media/programs/research-innovation-system-information/documents/final-reports/ca22-3354-a11y.pdf
    description: Accessible version hosted by Caltrans, 43 PDF pages with the eScholarship cover, report pages i–iii and 1–34 (read in full)
  - kind: url
    value: https://ncst.ucdavis.edu/research-product/updating-induced-travel-calculator
    description: NCST project page (seen in search results, not opened)
---

# Volker & Handy 2022

## What it is

Jamey M. B. Volker and Susan L. Handy (University of California, Davis), *Updating the
Induced Travel Calculator*, National Center for Sustainable Transportation research report
NCST-UCD-RR-22-34 (also UCD-ITS-RR-22-86), funded by USDOT and Caltrans. It is a project
report reviewed by an expert panel that the authors convened, among them Duranton, Turner and
Noland (Acknowledgments). It was not journal peer reviewed as read. Handy is an author of
[Handy & Boarnet 2014](handy-boarnet-2014-highway-capacity-induced-travel.md), which it
updates in part.

## What was read

The accessible PDF Caltrans hosts: 43 pages, 1,164,422 bytes, sha256
362cac7769e0fb3c270753387fcb7f1c5c6e219a55ba147fdb997dfb1f321441, created 7 June 2023, with
the eScholarship cover page. Read in full from extracted text, including Tables 1–2 and
Appendix A (the Calculator's FAQ). The equation in footnote 22 did not extract.

## What it establishes

- **Selection** (pages 6–7). Area-wide studies that (1) estimate an elasticity of VMT or VKT
  with respect to lane-miles or lane-km, (2) on regional units, (3) with controls, and (4)
  with some attempt to correct for the endogeneity of capacity. Google Scholar was searched in
  winter 2021–22. Hansen & Huang (1997) and Noland (2001) are left out of Table 1 because they
  make no such correction (footnotes 9 and 10).
- **Table 1** (page 8). Preferred estimates of each study, with FHWA classes where
  discernible:

  | Study | Place, years | Classes | Short run | Longer run |
  |---|---|---|---|---|
  | Fulton et al. 2000 | MD, NC, VA, DC counties, 1985–1995 | 1–3 | 0.46–0.51 | |
  | Noland & Cowart 2000 | US urbanized areas, "1982–1986" | 1–4 | 0.28–0.76 | |
  | Cervero & Hansen 2002 | California counties, 1976–1997 | 1–3 | 0.59 | 0.79 (5 years) |
  | Duranton & Turner 2011 | US MSAs, 1983–2003 | 1 | | 1.03 (10 years) |
  | Su 2011 | US states, 2001–2008 | 1–7 | 0.07 | 0.26 |
  | Melo et al. 2012 | US urbanized areas, 1982–2010 | 3–4 | | 0.98 |
  | Graham et al. 2014 | US urbanized areas, 1985–2010 | 1–4 | | 0.77 |
  | Hymel 2019 | US states, 1981–2015 | freeways and limited-access | 0.32–0.37 | 0.89–1.06 |
  | González & Marrero 2012 | Spain, 1998–2006 | all roads | 0.11–0.17 | 0.27–0.31 |
  | Hsu & Zhang 2014 | Japan, 1990–2005 | national expressways | | 1.24–1.34 (3–5 years) |
  | Chen & Klaiber 2020 | China, 2011–2014 | urban roads | 0.99 | |
  | Garcia-López et al. 2020 | Europe, 1985–2005 | E-road highways | | 1.21 (5 years) |

  Melo et al. and Graham et al. rely on lagged values as internal instruments, by generalized
  method of moments or a propensity score; so do Fulton et al., Su and González & Marrero. The
  others use external instruments.
- **Ranges** (page 9). Longer run 0.26–1.06 in the US; 0.77–1.06 in the US without Su (2011)
  and González & Marrero (2012), the two all-roads studies. Short run 0.28–0.76 in the US
  without them.
- **By road class** (pages 9–10; Appendix A, pages 31–32). The six studies that include class
  3 or 4 facilities give 0.28–0.76 short run and 0.77–1.06 longer run. The three on class 1 or
  1–2 only give 1.03–1.34. "These results indicate a longer-run induced travel elasticity of
  close to 1.0 across all four facility types, albeit a potentially greater elasticity for
  expansions of class 1 facilities than class 2-4 roadways." The FAQ: the elasticity for
  class 4 minor arterials "is likely similar to that of class 1-3 facilities"; for classes 5
  and 6 it is "likely lower", and lowest for class 7. That is reasoned from local roads'
  low VMT per lane-mile (57% of California's lane-miles, 5% of its VMT in 2019) and from the
  low all-roads estimates.
- **The best-vetted estimates** (page 10). The four studies with external instruments that
  passed weak- or invalid-instrument tests all give longer-run elasticities above 1.0; their
  OLS estimates run 0.7–1.1.
- **Noland (2001)** (page 13). Seemingly unrelated regression on US state panels, 1984–1996,
  three road categories covering classes 1–6, urban and rural. Short run larger in urban
  areas for all types; longer run "nearly the same", slightly larger urban for classes 1–2
  and 3–4 and slightly smaller for classes 5–6. No values are printed.
- **Substitution** (pages 10–11). Duranton & Turner's cross-elasticities are no larger than
  −0.1, so diversion is 0–10% of an interstate addition's VKT. Rentziou et al. (2012) find
  two significant cross-elasticities, both positive. Hansen & Huang find no significant effect
  of state-highway lane-miles on other roads' VMT.
- **Congestion** (pages 12–13). Chang et al. (2020), on Duranton & Turner's data by
  instrumental-variable quantile regression, give about 0.8 at the 90th percentile of
  congestion to 1.45 at the 10th, not precise enough to reject equality. The review judges the
  evidence too thin to vary the elasticity by congestion.
- **Managed lanes** (pages 14–17). Anderson et al. (2021) give short-run implied elasticities
  of 0.15–0.84 at four California sites, from traffic flows, not VMT (Table 2). HOV and HOT
  lanes are judged likely similar to general-purpose lanes; pure toll lanes uncertain.
- **The Calculator** (pages 17–20). Project-induced VMT = % change in lane-miles × existing
  VMT × elasticity. The elasticity is 1.0 for class 1 by MSA and 0.75 for classes 2–3 by
  county, each rounded down in part for substitution. Results are shown ±20%, about the 95%
  intervals of the studies that report standard errors. It applies to classes 1–3 in
  California's 37 urbanized counties.
- **Capacity reductions** (page 18; Appendix A, page 31). The Calculator "cannot be used to
  estimate the VMT effects of capacity reductions". The FAQ: "our best estimate based on the
  area-wide econometric studies of induced VMT is that the effects of capacity reductions are
  symmetric with the effects of capacity increases", supported by facility-level studies
  "which do not provide elasticity estimates" (Cairns et al. 2002).

## What it does not establish

- **Any study's own numbers.** All figures are the review's summary. None of the studies in
  Table 1, nor Noland (2001), was read here.
- **That arterials fill at the interstate rate.** One study isolates classes 3–4, Melo et al.
  (2012), and its instruments are internal, which the review does not count among the
  best-vetted. The class 4 and class 5–7 statements in the FAQ are judgements on that thin
  base. [inference]
- **A measured response to a capacity cut.** Symmetry is stated as a best estimate. No
  elasticity for a reduction is reported.

## What else it holds, unread

Nothing; the report was read in full. The Calculator's website, its data and the 2023
summary brief were not retrieved.

## Defects

- **Noland & Cowart's study years** are 1982–1986 in Table 1 but 1982–1996 in the text (page
  13) and in [Handy & Boarnet 2014](handy-boarnet-2014-highway-capacity-induced-travel.md).
- **Hymel (2019)'s road class.** Table 1 gives freeways and limited-access roads. The text
  groups it with the class 1–3 studies (pages 9, 11) and with Graham et al. and Melo et al. as
  including class 3 or 4 (page 20). The "six studies that included class 3 and/or 4" count
  only reaches six with Hymel among them. [inference]
- **Duranton & Turner's OLS range for other roads** is 0.66–0.90 here (page 20). The paper as
  read gives 0.67–0.89 ([Duranton & Turner 2011](duranton-turner-2011-fundamental-law.md)).
  The difference may be rounding or specifications. [inference]
- **Report date.** May 2022 on the documentation page, September 2022 on the cover and in
  eScholarship.
- **"Table 2" for Table 1** (page 15), and "Rentiziou" for Rentziou (page 33).
- **"Gonz?lez"**: an encoding loss in this version.
- **The Chang et al. citation.** This review cites a 2020 working paper. A 2023 journal
  article by the same authors is cited in
  [Noland 2025](noland-2025-local-road-induced-travel.md); that the two are the same work is
  not checked. [inference]

## Access constraints

Open; the eScholarship and Caltrans copies need no registration. Its distribution statement
reads "No restrictions."

## Currency

Report of 2022, with the literature searched in winter 2021–22, on studies of data from 1976
to 2015.
