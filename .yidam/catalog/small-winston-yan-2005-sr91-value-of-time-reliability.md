---
name: Small, Winston & Yan 2005 — Uncovering the distribution of motorists' preferences for travel time and reliability
description: "Mixed logit on joint revealed- and stated-preference choices of SR-91 commuters between tolled express and free lanes: median RP value of time $21.46/h, value of reliability $19.56/h, SP value of time about half the RP value. Read in full from the authors' January 2005 pre-publication draft, with its 10-page online supplement. Neither states a price year; the cost variable is the published toll at the time of travel, and nothing is deflated."
type: paper
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1111/j.1468-0262.2005.00619.x
    description: the identifier this entry was added by (published version, paywalled, not read)
  - kind: url
    value: https://sites.socsci.uci.edu/~ksmall/Value%20of%20time%20note.pdf
    description: author-hosted draft dated 19 January 2005, "forthcoming, Econometrica" (read)
  - kind: url
    value: https://sites.socsci.uci.edu/~ksmall/Econometrica%20supp.pdf
    description: author-hosted Econometrica supplementary material, 10 pages, PDF created July 2005 (read)
---

# Small, Winston & Yan 2005

## What it is

Kenneth A. Small, Clifford Winston and Jia Yan, "Uncovering the Distribution of Motorists'
Preferences for Travel Time and Reliability", *Econometrica* 73(4): 1367–1382, July 2005.
Peer-reviewed. The page range is from the RePEc listing.

## What was read

The whole 22-page pre-publication draft on Small's UC Irvine page, including tables. Page
numbers below are the draft's. The published text was not read. The copy re-read on
2026-10-21 is 24 PDF pages, sha256
4f1d7a3973ad453c683554417c6fa83a2efd7dac2901e3569013f7bad9ba88b4, created 24 February 2005.

The supplement on the same page was read in full on 2026-10-21: 10 pages, sha256
6bf4fa6536baf27259c0ece355457fc1bc48e2451976ba2f2cb5bb58f01df6d6, created 7 July 2005 under
the file name ecta4185supp. It holds the SP questionnaire, the likelihood, extended descriptive
statistics, the construction of the RP time and reliability variables, and robustness models.

## What it establishes

- **Setting** (§2, p.2). California SR-91 has "four regular freeway lanes (91F) and two
  express lanes (91X) in each direction". The paper applies "mixed logit to combined revealed
  and stated preference data on commuter choices of whether to pay a toll". The RP sample is
  522 commuters, and the SP sample is 633 observations from 81 of them. Surveys were "taken
  over a ten-month period in 1999 and 2000".
- **Values** (p.12; Table 3, base model). "the median value of time is $21.46/hour ... The
  median RP value of reliability is $19.56/hour". The 90% CIs are VOT [11.47, 29.32] and VOR
  [6.26, 42.80]. The VOT is "about 93 percent of the average wage rate". Robustness variants
  give VOT 27.44 / VOR 24.31 with a time-of-day dummy, and VOT 23.64 / VOR 24.59 with occupancy
  and transponder choice.
- **SP against RP** (Table 3, p.12). The median SP VOT is $11.92/h, "an SP value of time only
  half the RP value". The authors attribute this to commuters overstating congested time in
  hypothetical answers.
- **Reliability measure** (p.8). "We measure dispersion as the difference between the 80th
  and the 50th percentiles", from "field measurements on SR91 taken at many times of day on
  eleven different days. Students drove repeatedly on the free lanes". Express-lane time was
  assumed constant at 8 minutes. In SP, unreliability is "the frequency of being delayed 10
  minutes or more".
- **Heterogeneity** (p.11–12; Table 3). The inter-quartile range across commuters is $10.47
  for RP VOT (4.04 observed, 7.12 unobserved) and $26.49 for RP VOR. "Total heterogeneity in
  VOT and VOR ranges from about half to more than 100 percent of the corresponding median
  value. Most of the heterogeneity is from unobserved sources."

## What it does not establish

- **A stated price year.** Neither the draft nor the supplement says which year's dollars the
  values are in, and neither describes deflating any money variable. What they do state:
  - **Cost.** "The express-lane toll for a given trip is the published toll for the time of
    day the commuter reported passing the sign", halved for carpools of three or more (draft
    §4). SP tolls are hypothetical amounts such as $3.75 (supplement, Scenario 1).
  - **Survey dates.** "a ten-month period in 1999 and 2000" (draft §2). Caltrans' travel-time
    run on 28 October 1999 was "six weeks before the first wave of our survey"; the authors'
    runs on 10–14 July and 18–22 September 2000 cover "two later waves" (supplement, p. 4).
  - **Wage.** The average wage of about $23/h is built from BLS mean hourly wages by
    occupation in Riverside and San Bernardino counties "for the year 2000", plus 10%
    (supplement, p. 2). The paper sets the $21.46 VOT at "about 93 percent" of it with no
    adjustment; 21.46 / 23 is 0.93. [inference, arithmetic]
  - So the values are in the nominal dollars of tolls paid from late 1999 to September 2000.
    [inference] Whether the published toll schedule changed within that window was not
    checked.
- **Beyond SR-91.** The values hold for peak commuters on one corridor with a priced
  alternative, not for travellers generally.

## What else it holds, unread

A 2002 UCI-ITS working paper with a different subtitle. The Cal Poly survey report (Sullivan
et al. 2000) that the RP sample comes from.

## Defects

- **Convergence.** An RP-only mixed logit did not converge, and log-normal and truncated
  distributions failed, so coefficients are normal and cost is fixed.
- **Identification.** It assumes unobserved influences do not vary by time of day; the
  time-of-day test raises the medians.
- **Toll.** The toll may be endogenous.

## Access constraints

The published version is paywalled. The author draft is freely readable.

## Currency

A 2005 estimate on 1999–2000 data. Later SR-91 and I-15 studies may revise it.
