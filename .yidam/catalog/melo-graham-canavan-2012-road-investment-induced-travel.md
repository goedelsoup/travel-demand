---
name: "Melo, Graham & Canavan 2012 — Effects of road investments on economic output and induced travel demand: evidence for urbanized areas in the US (manuscript hosted by WCTRS)"
description: "A dynamic panel VAR study of the 100 urbanized areas in the Texas Transportation Institute's Urban Mobility database, 1982–2009. It runs Granger-causality tests by system GMM among lane-miles, daily VMT, delay per peak traveller and GDP per capita, separately for freeways and arterial streets. Read in full in a 23-page manuscript that the World Conference on Transport Research Society hosts; that it matches the version in Transportation Research Record 2297 (2012) was not checked. The authors say plainly that producing VMT–lane-mile elasticities is not their objective. Arterial lane-miles Granger-cause arterial VMT with a long-run coefficient of 0.989, significant at 10% only. Freeway lane-miles do not Granger-cause freeway VMT. The 0.989 is a ratio of two negatives: the lane-mile lags sum to −0.138, and the VMT lags sum to 1.139, so one minus that is −0.139. This is the arterial-only 0.98 that Volker & Handy (2022) restate. Delay Granger-causes arterial lane-miles, and lane-miles and VMT Granger-cause GDP per capita for both road types."
type: paper
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.3141/2297-20
    description: Transportation Research Record 2297, pages 163 onward (journal version; access restricted, not read)
  - kind: url
    value: https://wctrs-society.com/wp-content/uploads/abstracts/rio/general/1097.pdf
    description: Manuscript hosted under the WCTRS Rio (13th WCTR) abstracts, 23 pages (read in full)
---

# Melo, Graham & Canavan 2012

## What it is

Patricia C. Melo, Daniel J. Graham and Shane Canavan (Railway and Transport Strategy Centre,
Imperial College London), "The Effects of Road Investments on Economic Output and Induced
Travel Demand: Evidence for Urbanized Areas in the US". The journal version is *Transportation
Research Record* 2297 (2012), as cited in
[Volker & Handy 2022](volker-handy-2022-updating-induced-travel-calculator.md). The copy read
is a manuscript in TRB layout, with no journal pagination or review history. It is filed among
the WCTRS Rio conference abstracts.

## What was read

The WCTRS-hosted PDF: 23 pages, 471,693 bytes, sha256
8cb113c7d8400e5d9576986393fe107616183faadff64cc58ae766262eda996d, created 6 March 2013 with
Word 2007. Read in full from the extracted text, with Tables 1–3 and the references. Equations
1–3 and Figures 1–2 are images and did not extract. Whether this text matches the TRR article
was not checked; the journal version is access-restricted.

## What it establishes

- **Aim** (page 3). "The objectives of this paper are not to produce new estimates of the
  output elasticity of transportation infrastructure nor elasticities of vehicle miles
  travelled (VMT) with respect to road lane miles." Its aim is to test the direction of
  causation among capacity, travel, congestion and output.
- **Data** (pages 7–8; Table 1).
  - **Source.** The 100 urbanized areas in TTI's Urban Mobility database, which the text says
    covers 1982 to 2010.
  - **Variables.** Lane-miles and daily VMT for freeways and for "arterial streets", 1982–2009,
    2,800 observations each. Annual delay per peak-period traveller. Real GDP per capita,
    available only for 2001–2009 and only by MSA, which the authors assign to urbanized areas.
  - **Arterial streets** are "major thoroughfares that serve traffic in urban areas", by
    reference to FHWA's functional classification guidelines. No class numbers are given.
  - **Growth.** Lane-miles grew 1.71% a year (freeways) and 1.63% (arterials); VMT grew 3.13%
    and 2.2%.
- **Method** (pages 8–10).
  - **Model.** Bivariate panel VARs in logs, with area and year effects and up to three lags,
    chosen general-to-particular. Estimated by difference and system GMM, with lagged levels
    and differences as instruments.
  - **Tests.** Arellano–Bond serial correlation, Hansen overidentification, and Wald tests on
    the first stages.
  - **Long-run coefficient.** The sum of the causing variable's lag coefficients over one minus
    the sum of the dependent variable's own lag coefficients. The equation is an image; this
    form is inferred from the text around it and reproduces Table 3 from Table 2 to within
    rounding. [inference]
- **Results** (pages 10–12; Tables 2–3).
  - **Arterial lane-miles → arterial VMT.** Long run 0.989, significant at 10% only (Table 3).
    Table 2, column 16, has two lags each:
    - lane-miles t−1, 0.079 (not significant);
    - lane-miles t−2, −0.217 (5%);
    - VMT t−1, 0.903; VMT t−2, 0.236.
  - **Freeway lane-miles → freeway VMT.** No Granger causality. The three lane-mile lags in
    column 6 are 0.066, 0.039 and −0.064, none significant. The authors suggest that freeways
    serve trips between urban areas, which their models may not capture (page 11).
  - **Congestion.** Arterial VMT Granger-causes delay (long run 0.031). Delay Granger-causes
    arterial lane-miles (0.559); arterial VMT does not.
  - **Output.** Lane-miles Granger-cause GDP per capita for freeways (0.137) and arterials
    (0.125), as does VMT (0.122 and 0.129). These rest on 700 observations from 2001–2009.
  - **Diagnostics.** The Hansen test rejects in no model. The AR(2) p-values are above 0.05
    except in freeway columns 5 (0.010) and 7 (0.044).
- **Reading** (pages 11–13). Added arterial capacity draws traffic that restores congestion.
  Capacity is allocated where delay is high. Output rises through the scale of travel, not
  through faster trips.

## What it does not establish

- **A reliable arterial elasticity.** In column 16 the lane-mile lags sum to −0.138, a net
  negative. The 0.989 is positive only because the VMT lags sum to 1.139, so the
  denominator, 1 − 1.139, is also negative. This reproduces 0.993 from the rounded
  coefficients. When own lags sum above 1 the series has no stable long run for a
  multiplier to describe. So the 0.989 does not show that an added arterial lane-mile
  brings about one more percent of VMT. [inference, from the arithmetic] The authors give no
  standard error or interval for it, and do not discuss the sign of the lags.
- **Induced travel on freeways.** The null for freeways sits against Duranton & Turner's 1.03
  for interstates ([Duranton & Turner 2011](duranton-turner-2011-fundamental-law.md)). The
  authors attribute it to model limits, not to an absence of the effect.
- **A road-class mapping.** "Arterial streets" is TTI's category. The reading as FHWA classes
  3–4 is Volker & Handy's, not the paper's.
- **Exogeneity of capacity.** The instruments are the series' own lags. The paper's own result
  that delay predicts lane-miles shows capacity responds to traffic conditions; lagged
  instruments address this only if shocks are not serially correlated. [inference]

## What else it holds, unread

Nothing; the manuscript was read in full. None of the 41 works cited was read through it.
TTI's Urban Mobility database and its Appendix A methods were not retrieved.

## Defects

- **The text says 1982 to 2010; lane-miles, VMT and delay run 1982–2009** (pages 7–8; Table
  1). Volker & Handy's Table 1 gives 1982–2010.
- **0.989 is restated as 0.98** in [Volker & Handy 2022](volker-handy-2022-updating-induced-travel-calculator.md),
  Table 1.
- **"All the models shown in Table 2 pass" the serial-correlation tests** (page 10), but
  freeway columns 5 and 7 have AR(2) p-values of 0.010 and 0.044.
- **The arterial lag signs are not discussed.** The net-negative lane-mile effect is reported
  only as a positive long-run figure. [inference]
- **Misprints.** "aver time", "Sargen/Hansen", "Graham el al", "does appears", "elastiticity".
  "Hansen [5]" for Cervero & Hansen.
- **Equations and figures are images** that did not extract.

## Access constraints

The journal version is access-restricted on SAGE. The manuscript read is open on the WCTRS
site, with no registration.

## Currency

Written in 2011–2012, on data from 1982–2009, with GDP only for 2001–2009.
