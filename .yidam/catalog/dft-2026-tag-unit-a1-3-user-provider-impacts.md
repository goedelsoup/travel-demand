---
name: DfT TAG Unit A1.3 (May 2026) — User and provider impacts
description: "The UK Department for Transport's appraisal guidance on valuing travel time. Business values are willingness-to-pay values from the 2015 national VTTS study, varying with distance for car and rail. Walking, cycling access and waiting time are factored by 2 for all purposes, on the strength of Wardman et al. (2013). Sensitivity ranges are ±25% for business and commuting and ±60% for other non-work. It still declines to vary road values of time with congestion, saying more research is needed (para 4.4.3). Sections 4 and 6 read."
type: standard
obtained: true
retrieved: 2026-10-18
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a034015e71c4cdf4026baae/tag-unit-a1-3-user-and-provider-impacts.pdf
    description: the May 2026 PDF (read)
  - kind: url
    value: https://www.gov.uk/government/publications/tag-unit-a1-3-user-and-provider-impacts
    description: the gov.uk publication page, which carries the current edition
---

# TAG Unit A1.3, May 2026

## What it is

Department for Transport, *TAG Unit A1.3: User and Provider Impacts*, May 2026, part of the
Transport Analysis Guidance. It is the UK's official appraisal guidance: it tells scheme
promoters which values to use, so its numbers are recommendations, not estimates. The values
themselves are in the [TAG Data Book](dft-2026-tag-data-book-v2-03.md), Table A1.3.1.

## What was read

Section 4, "Values of travel time savings" (pp. 8–17), and section 6, "Reliability" (pp. 22–25),
from the PDF retrieved 2026-10-18 (1,036,349 bytes, sha256 888840a5…0f07). On 2026-10-20 the
same file (same hash) was searched for "congest", and paras 4.4.3, 6.1.1, 6.2.1 and the
change log (section 13) were read for it.

## What it establishes

- **Basis of business values** (paras 4.2.4–4.2.6, pp. 10–11). Values for employers' business
  trips by car and public transport are willingness-to-pay values from stated preference, from
  the 2015 national value of time study (Arup, Accent and ITS Leeds). They replace the earlier
  cost-saving (wage-cost) approach, which "was shown to yield values that are reasonably close".
  Professional drivers and freight are valued differently (paras 4.2.7–4.2.9).
- **Business values vary with distance** (paras 4.2.10–4.2.20, pp. 11–13). For car and rail,
  the value is a logistic function of trip distance, with parameters in the data book; four
  distance bands and a single average are allowed where the function is disproportionate.
- **Sensitivity ranges.** Business: ±25%, "the average size of the 95% confidence interval
  around the VTTS across all trip distances" (para 4.2.22, pp. 13–14). Commuting ±25%, other
  non-work ±60% (Table 1, p. 15).
- **Non-work values** (paras 4.3.1–4.3.4, pp. 14–15). Commuting and "other" values come from
  the same 2015 study, rebased to 2010 values and prices with a GDP-per-capita elasticity of 1,
  and national averages are used rather than income-varying values on equity grounds.
- **Walk and wait multiplier** (para 4.4.1, p. 16). Values "should be factored by 2 for time
  spent waiting for public transport", and the same for walking or cycling to access or
  interchange, for all purposes. The basis cited is a meta-analysis of "over 130 estimates of
  wait time multipliers across Europe": Wardman et al. (2013), *Value of Time Multipliers: A
  Review and Meta-Analysis of European-Wide Evidence*.
- **No congestion multiplier for road** (para 4.4.3, p. 16). "There is a wide body of evidence
  suggesting people and businesses have a greater willingness-to-pay for time savings in
  congested and crowded conditions." For rail, PDFH applies. "For other modes, while latest
  research shows support for varying the VTTS according to crowing/congestion levels, more
  research is needed before reliable values can be derived on a robust basis." The footnote
  points to p. 217 of the 2015 study report, not to the later re-analysis. The May 2026 update
  concerned road freight values of time (para 13.1.6, p. 32).
- **What reliability covers** (paras 6.1.1 and 6.2.1, p. 22). Reliability means variation in
  journey times "that individuals are unable to predict", from recurring congestion
  (day-to-day variability) or incidents, excluding predictable variation by time of day, day of
  week and season. On interurban roads below capacity, delays from congestion unrelated to
  incidents "can be assumed to be allowed for in the journey time forecasts".
- **Reliability, car** (paras 6.3.3–6.3.4, pp. 23–24). The reliability ratio is "Value of SD
  of travel time / Value of travel time". For car and non-freight LGVs, all purposes, it is
  0.4, from the 2015 national value of time study (ITS and Accent for DfT). Freight: 0.58 for
  OGVs, 0.7 for freight LGVs. Urban changes in standard deviation come from a fitted function of
  journey time and distance (para 6.3.2). On motorways, reliability benefits go in the
  Appraisal Summary Table but not the NPV or BCR (para 6.2.4).
- **Reliability, public transport** (paras 6.5.1–6.5.7, pp. 24–25). Reliability is measured
  as lateness against the timetable, early arrivals ignored. Average lateness is valued at 2.5
  times in-vehicle time (from PDFH, a subscription document), and the reliability ratio is
  "Value of SD of lateness / Value of average lateness", 1.4 for all purposes and modes.
  Outside rail, the lateness factor may be 2.4: the wait multiplier of 2 uplifted 20%.
- **Growth over time** (para 4.5.1, p. 16). Values grow with GDP per head at an income
  elasticity of 1.0, attributed to Abrantes & Wardman (2010).

## What it does not establish

No values in £ (those are in the data book). No walk multiplier separate from the wait
multiplier. No evidence for the factor of 2 beyond the citation. No evidence for the
reliability ratios beyond naming their sources.

## What else it holds, unread

Vehicle operating costs, provider and tax impacts, annualisation, and Appendices A to C
(pp. 17–21, 25–61). Appendix C details the reliability methods.

## Defects

None known.

## Access constraints

None: published openly on gov.uk.

## Currency

DfT revises TAG each May; this is the May 2026 edition. A later edition may change the values.
