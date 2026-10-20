---
name: "DfT 2009 — WebTAG Unit 3.5.7, The Reliability Sub-Objective (definitive April 2009, read from the Internet Archive copy)"
description: "The UK's appraisal guidance on journey time reliability as it became definitive in April 2009. Reliability is variation travellers cannot predict, day-to-day variability and incidents, with time-of-day, day-of-week and seasonal variation removed. For car travel it is measured by the standard deviation of journey time at a given time of day, or the coefficient of variation, and valued with a reliability ratio of 0.8; for public transport, by lateness, with a ratio of 1.4 and a lateness factor of 3. For urban roads it adopts CV = 0.16 ci^1.02 d^−0.39 for each origin–destination flow, from Hyder Consulting's 2007 work, and rearranges it at a constant free-flow speed of 44.5 km/h to Δσ = 0.0018 (t₂^2.02 − t₁^2.02) d^−1.41. Motorway and dual-carriageway reliability goes through INCA, whose benefits are kept out of NPV and BCR; rural single carriageways get only a stress proxy. The unit notes in words that a few long delays dominate the standard deviation, but gives no percentile measure and no conversion. The whole PDF was read."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://web.archive.org/web/20101007230143/http://www.dft.gov.uk/webtag/documents/expert/pdf/unit3.5.7.pdf
    description: Internet Archive capture of 7 October 2010 of the DfT's PDF of the unit, dated April 2009 (read in full)
  - kind: url
    value: https://web.archive.org/web/20091003133527/http://www.dft.gov.uk/webtag/documents/expert/unit3.5.7.php
    description: Internet Archive capture of 3 October 2009 of the unit's web page (downloaded, not read)
---

# DfT 2009, WebTAG Unit 3.5.7: The Reliability Sub-Objective

## What it is

*TAG Unit 3.5.7, The Reliability Sub-Objective*, Department for Transport, Transport Analysis
Guidance, dated April 2009. Its provenance section says "This version of this Transport Analysis
Guidance (TAG) Unit became definitive guidance in April 2009." It is the definitive successor to
the July 2008 draft that
[Mott MacDonald 2008, additional road types](mott-macdonald-2008-dtdv-functions-additional-road-types.md)
cites. Current guidance is TAG Unit A1.3, recorded separately as
[DfT 2026, TAG Unit A1.3](dft-2026-tag-unit-a1-3-user-provider-impacts.md).

The DfT no longer serves the file at its own URL. This record was read from the Internet
Archive's capture.

## What was read

The PDF: 19 pages, 113,911 bytes, sha256 931ac5fff100061aaa24bc65261350f46e1d722a23b02f5fffa58af7d9f54294.
PDF metadata: created 2 April 2009, modified 27 March 2010. It is encrypted against changes but
permits copying. All of it was read from extracted text: cover, contents and printed pages 1–17,
which are cited below by printed number. The October 2009 capture of the HTML version was downloaded (sha256
c2e9a136…d553) but not read, so any difference between the two versions is unchecked.

## What it establishes

- **What reliability is** (pp. 1, 10, sections 2.1.1, 2.1.5, 8.1.1). "Variation in journey times
  that drivers are unable to predict", from day-to-day variability in recurrent congestion or
  from incidents. It "excludes predictable variation relating to varying levels of demand by time
  of day, day of week, and seasonal effects". For private vehicles it is "measured by the standard
  deviation of travel time". Annex A warns that the choice of expected value has "led to much
  confusion of measurement".
- **Standard deviation or CV, no percentile** (p. 3, sections 3.1.2–3.1.3; pp. 13–14, Annex D).
  "Reliability can be measured by the standard deviation of journey time at a given time of day,
  or by the coefficient of variation". On shape, in words only: repeated trips "are likely to take
  slightly less time than the average with a small number of trips encountering significant
  delays. The latter have a disproportionate impact on the standard deviation." The worked example
  (30 minutes, plus delays of 20 and 10 minutes on two days of five) gives a standard deviation of
  8 minutes, with 39 of the 64 minutes squared of variance from the longest delay. No percentile
  or percentile-spread measure appears anywhere in the unit.
- **Why the standard deviation** (pp. 10–11, Annex A). With continuously variable departure times,
  the expected schedule-delay cost "is closely related to the standard deviation of travel time",
  which the unit gives as "some justification" for using the standard deviation, after Noland and
  Small (1995) and Bates et al. (2001).
- **Values** (pp. 2–3, 7). Reliability ratio for car, all purposes: 0.8. Train and bus, tram or
  metro: 1.4. Public-transport lateness factor 3, including a 20% uplift for variability. PDFH
  evidence is summarised as 0.6–1.5 for public transport and "about 0.8 for private passenger
  travel".
- **Urban roads** (pp. 4–5, 11–12, sections 3.3, 9). "Models predicting journey time variability
  from all sources" are used, because drivers can divert around incidents. The recommended model
  is CV = 0.16 ci^1.02 d^−0.39 "for each origin to destination flow", with its derivation in "Hyder,
  2007", the report recorded as
  [Black & Chin 2007](black-chin-2007-forecasting-urban-travel-time-variability-d1.md). The source
  areas had free-flow speeds of 37–47 km/h. At a constant 44.5 km/h, with distance unchanged, the
  change in standard deviation is Δσ = 0.0018 (t₂^2.02 − t₁^2.02) d^−1.41, with t in seconds and
  d in km. It is valued by the rule of a half on trips times the value of reliability. Local
  calibration, or at least validation, "is preferable", and urban reliability benefits are to be
  identified separately from other benefits.
- **Motorways and dual carriageways** (p. 4, section 3.2). Incidents are the main source of
  variability below capacity, and day-to-day variability "is much less important except in urban
  areas where the two effects cannot be readily separated". INCA is used, with "conservative
  assumptions". Its reliability benefits are not to enter NPV or BCR, only the Appraisal Summary
  Table.
- **Other roads** (pp. 5, 15–17, Annex F). For rural single carriageways no monetised benefit is
  possible. Stress, AADT over the Congestion Reference Flow, clipped to 75–125%, serves as a proxy.

## What it does not establish

- **Any percentile of travel time**, or any conversion between a percentile spread and a standard
  deviation.
- **Which standard deviation the urban equation delivers.** The unit calls the urban models
  "journey time variability from all sources" and defines reliability as unpredictable variation.
  It does not say, in what was read, that the equation's standard deviation also pools drivers
  and a trend over time, as its source report says.
- **How INCA computes variability.** Annex E covers only INCA's reports and appraisal years.
- **Anything after April 2009.**

## What else it holds, unread

The HTML version of October 2009, and the works cited only by name: Arup et al. (2004), Bates et
al. (2001), Hamer et al. (2005), PDFH, DMRB Vol 5.

## Defects

- **Wrong cross-reference.** Section 3.3.2 says "See Annex F for more details on the analysis" of
  the urban model; Annex F is the stress approach for single carriageways.
- **Stale reference in Annex C.** Section 10.1.3 asks whether "the relationship, which Arup, Bates
  et al developed from the Leeds and London data, is applicable", after Annex B has replaced it
  with the Hyder relationship.
- **Two variance conventions.** Annex D divides by n in the text example and recommends n/(n − 1)
  for small samples in a footnote; the worksheet divides by n.
- **Swapped labels in Worksheet D1.1** (pp. 14–15). The lateness total is "64 - otherwise 66 in
  recommended approach", so 66 is the recommended figure; but the squared average is "40.96 in
  recommended approach – otherwise 43.56", and 40.96 is 6.4². The variance labels then follow the
  first reading (58.44 recommended). [inference, from the arithmetic]
- **Typing errors.** "Theses routes", "Passenger Demand Hand Forecasting Handbook", "of the of the",
  "recommend reliability ratio values".

## Access constraints

The DfT has withdrawn the original URL. The Internet Archive copy is open.

## Currency

Definitive from April 2009. It was superseded: current guidance is TAG Unit A1.3, which gives a
car reliability ratio of 0.4. What replaced the urban equation in current guidance was not checked.
