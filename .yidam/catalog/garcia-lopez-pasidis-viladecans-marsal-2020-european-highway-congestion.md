---
name: Garcia-López, Pasidis & Viladecans-Marsal 2020 — Congestion in highways when tolls and railroads matter, evidence from European cities
description: "Instrumented panel of 545 European functional urban areas (1985, 1995, 2005): the elasticity of highway VKT with respect to highway lane-km is 1.21 in the authors' preferred panel IV (s.e. 0.31), and 1.1–1.6 across the IV specifications of its main tables, with Roman roads as the instrument. Lanes raise VKT more than length does. The elasticity is smaller where highways are tolled, and more railroad kilometres go with less highway VKT, though the instruments for these interactions are weak. Read in full from IEB Working Paper 2020/11, the version before peer review."
type: report
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: url
    value: https://ieb.ub.edu/wp-content/uploads/2020/11/Doc2020-11.pdf
    description: IEB Working Paper 2020/11, version October 2020, on the Barcelona Institute of Economics site (read)
  - kind: identifier
    value: doi:10.1093/jeg/lbab025
    description: the published article in the Journal of Economic Geography (not read)
---

# Garcia-López, Pasidis & Viladecans-Marsal 2020

## What it is

Miquel-Àngel Garcia-López, Ilias Pasidis and Elisabet Viladecans-Marsal, *Congestion in highways
when tolls and railroads matter: evidence from European cities*, IEB Working Paper 2020/11,
Institut d'Economia de Barcelona, version October 2020; 26 pages with appendices. The paper
states that IEB working papers have "not undergone a peer review process". A version was later
published in the *Journal of Economic Geography* (doi:10.1093/jeg/lbab025). That version was
not read, so the figures here are the working paper's.

## What was read

The PDF retrieved 2026-10-19 from the IEB site (8,926,533 bytes, sha256 329afce9…4208), in
full: sections 1–6, Tables 1–7, and Appendices A–D with Tables A.1–A.3, B.1–B.2, C.1 and D.1.
The maps (Figures 1, 2, A.1 and A.2) were not in the extracted text and were not examined.

## What it establishes

- **The data** (section 2, pp. 2–5). 545 Functional Urban Areas, defined by the European
  Commission and the OECD as a central city of at least 50,000 people plus its commuting zone.
  Traffic and inventory come from the UNECE Road Traffic Censuses of the main highways (the
  E-road network), for 1985, 1995 and 2005. VKT is segment length times AADT, summed over the
  highway segments in each FUA. Lane-km is segment length times lanes, summed the same way. The
  measure is highway VKT, not all roads. 34 cities were dropped for lack of traffic data.
- **The method** (section 3). Pooled, panel fixed-effects and first-difference regressions of
  ln(VKT) on ln(lane-km), by OLS and by LIML. The instrument is a shift-share built from the
  length of Roman roads: their historical length times the share of each country's highway
  network completed by each year, excluding the city's own contribution.
- **The elasticity** (section 4.1, Tables 3–4, pp. 9–12).
  - OLS gives 0.69–0.97. LIML gives 1.48 and 1.56 pooled, and 1.21–1.29 with FUA fixed effects.
    In first differences, OLS gives 0.24–0.64 and LIML 1.10–1.25.
  - The preferred specification is Table 3 column 10, panel LIML with population and
    socioeconomic controls: 1.206, standard error 0.314, first-stage F 19.79. In the authors'
    words, "a 1% increase in the highway lane kilometers increases the vehicle kilometers
    traveled by 1.2%".
  - By year (Table B.1, pooled), LIML gives 1.83, 1.31 and 1.84 for 1985, 1995 and 2005.
  - Robustness (Table C.1). The result holds with country-specific trends (1.206), with
    secondary and local roads controlled (1.444), and with a squared term, which is not
    significant. Adding secondary roads lowers highway VKT only slightly (−0.02 to −0.03).
- **Coverage and capacity** (section 4.2, Table 5, p. 13). Jointly instrumented, ln(km of
  highways) has a coefficient of 1.146 and the average number of lanes 2.198 (first-stage F
  7.65). The authors read this as doubling length raising VKT by 114%, and adding a lane to
  every segment raising it by 212%.
- **Tolls** (section 5.1, Table 6, Appendix D). In 2005, 260 of the 545 FUAs had tolled
  highways. With lane-km interacted with the share of tolled highways (Table 6 column 3), the
  elasticity is 1.894 with no tolls and 0.296 with every highway tolled (1.894 − 1.598). The
  authors compute that the law holds below a 56% tolled share. In subsamples (Table D.1), LIML
  gives 1.132 without tolls and 0.856 with them; 1.335 below a 25% tolled share and 0.589 above
  it. The authors say most European tolls finance construction and maintenance and are not set
  for congestion. The results hold without the 14 cities that applied congestion pricing in 2020.
- **Railroads** (section 5.2, Table 7). With railroad km instrumented by the 1870 network,
  lane-km has an elasticity of 2.208. Railroad km has a coefficient of −0.533: a 1% longer rail
  network goes with 0.5% less highway VKT. With a subway interaction (column 3), the rail
  coefficient is −0.6 with no subways, −0.8 at the average subway share (14%) and −1.3 at a 50%
  share.

## What it does not establish

- **Other roads.** The measure is highway VKT on the E-road network. Whether total VKT rises in
  proportion was not estimated; secondary and local roads enter only as controls.
- **A difference from the US.** The authors call 1.2 "slightly higher" than Duranton and
  Turner's US estimate. The preferred estimate's standard error of 0.314 leaves 1.0 well within
  its 95% interval, and no test of the difference is reported.
- **Tolls and rail with strong instruments.** The first-stage F statistics for the toll
  interactions are 4.50–11.18, and for the rail specifications 2.12–4.98. Several lie well below
  the conventional threshold of 10. The text calls them "near" the Stock–Yogo critical values.
- **Congestion pricing.** The toll variable is the share of tolled highway kilometres, mostly
  finance tolls. Only 14 cities had congestion pricing, and only in 2020, after the sample ends.
- **Japan.** Hsu and Zhang 2014 (1.24) is cited, not shown. Their paper was not read here.

## What else it holds, unread

The published *Journal of Economic Geography* version, and the maps in Figures 1, 2, A.1 and A.2.

## Defects

- **Table 2 (p. 4).** The averages do not agree with each other. An average FUA with 127 km of
  highway and 1.6 lanes would have about 200 lane-km, not the 1,666 the table gives. Length
  rising 45% and lanes rising 31% from 1985 to 2005 would raise lane-km by roughly 90%, not
  the 13.1% shown. What the lane-km row measures is not stated beyond section 2.2's definition.
- **The AADT sentence (p. 3).** It says the average city "in 2005 had 15,900 vehicles"; Table 1
  gives 15,900 for 1985 and 27,020 for 2005.
- **Table 1.** Leipzig's 2005 VKT is printed "6.954", with a decimal point for the thousands
  separator.
- **The US figure (p. 12).** Duranton and Turner's US elasticity is given as 1.02. Their
  manuscript names 1.03 as most defensible, and 1.00 in first differences.
- **Elasticities in percent.** Several elasticities are written with a percent sign, as in
  "an elasticity around 1.2%" (p. 11). The tables give them as plain coefficients.
- **The sample.** Section 1 says 545 metropolitan areas "of the EU28 countries"; section 2 says
  they cover "29 countries". Which 29 is not stated.

## Access constraints

The working paper is posted openly on the IEB site. The published article's open copy on the
publisher's site and the UAB repository copy were behind bot checks on 2026-10-19. No licence
statement was found in the working paper.

## Currency

The data run 1985–2005. The UNECE censuses for 2010 and 2015 do not cover all countries, so
the paper stops at 2005.
