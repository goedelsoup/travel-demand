---
name: "Small, Noland, Chu & Lewis 1999 — NCHRP Report 431: Valuation of travel-time savings and predictability in congested conditions for highway user-cost estimation"
description: "NCHRP Report 431 (Transportation Research Board, National Academy Press, 1999); the summary, Chapters 1 and 3, sections 2.2.1, 4.1–4.2 in part, 5.1 and 5.2, and the passenger part of Appendix C were read from TRB's scanned PDF. A two-step mail survey of residents along SR 91 in Orange and Riverside counties, California, mailed in mid- and late 1995: 1348 usable background surveys and 959 stated preference surveys, each with six pairwise choices among trips described by average travel time, five equally likely arrival times early or late, and cost. With travel-time spread alone, a minute of standard deviation is worth $0.210 and a minute of travel $0.065. With expected minutes early (quadratic), the probability of being late, expected minutes late, and the probability of arriving beyond the stated tolerance after the official work start, the standard deviation loses all explanatory power. In the preferred model a commuter pays $2.87 to avoid being late at all, $0.31 a minute of lateness, and $0.98 more to avoid passing the tolerance, against $0.03–0.13 a minute early at 5–15 minutes early and $0.056 a minute of travel. A second experiment traded total time, the fraction of it congested and cost: a minute of total time is worth $0.1055 ($6.33/h, a third of the median wage), and moving one minute from free-flow to congested traffic costs $7.855 divided by total trip minutes, $0.30 at the median 26 minutes, which the authors call probably toward the upper end for US cities. The questionnaire itself is not in the PDF."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://onlinepubs.trb.org/onlinepubs/nchrp/nchrp_rpt_431.pdf
    description: NCHRP Report 431, scanned PDF of the printed report, 83 pages (read)
  - kind: url
    value: https://trid.trb.org/View/492077
    description: TRID record of the report
---

# Small, Noland, Chu & Lewis 1999, NCHRP Report 431

## What it is

Kenneth A. Small (University of California, Irvine), Robert Noland (Imperial College), Xuehao
Chu (University of South Florida) and David Lewis (HLB Decision Economics), *Valuation of
Travel-Time Savings and Predictability in Congested Conditions for Highway User-Cost
Estimation*, NCHRP Report 431, Transportation Research Board, National Academy Press, 1999,
project A2-18(2). A sponsored research report accepted by an NCHRP technical committee, not a
journal article. It is by the author of Small 1982, and is not that paper.

## What was read

TRB's PDF, 83 pages, 6,222,336 bytes, sha256 b4dfbc67…0044, a scan of the printed report made
in April 2015, from OCR text. Read: the summary; Chapter 1; section 2.2.1 on scheduling theory
and the start of 2.2.2; Chapter 3 (survey method); section 4.2 up to the lateness-tolerance
table; section 5.1 with Tables 18–21; section 5.2 with Tables 22–26; and the passenger part of Appendix C (design of the stated
preference attribute levels). Coefficients were read from OCR of the tables and checked
against the report's own derived values in Tables 23 and 25.

## What it establishes

- **Survey** (sections 1.2, 3.1–3.4). 2500 surveys mailed to addresses in zip codes along SR 91
  from Anaheim to Riverside, while HOV and toll lanes were being built in its median: a pilot of
  200 on 7 July 1995 and 2300 on 15 November 1995. 1348 usable background surveys (53.9%) and
  959 usable stated preference surveys (71.1% of those sent) came back, 38.4% of the mailing in
  all. A $400 lottery was offered, and the word "toll" was avoided after a pilot found it biased
  choices.
- **Respondents** (section 4.2). Median household income about $55,000, median hourly
  earnings about $19.20, median commute about 15 miles and 26 minutes, 83% driving alone.
  About 30% say they can arrive at any time without penalty to job status or pay, and 32.5%
  have under five minutes of tolerance; the median tolerance is 10–14 minutes.
- **The reliability experiment** (sections 3.2–3.3, Appendix C). Each respondent chose six
  times between two trips described by an average travel time, five equally likely arrival
  times given as minutes early or late, and a cost. Levels were customised to the respondent's
  own trip length, from three levels each of mean time, coefficient of variation (0.1, 0.2,
  0.3), a departure shift (0 "representing an expected on-time arrival", and two percentages of
  mean time) and cost. Questions were framed as work trips only for those who drive to work
  regularly.
- **Spread alone** (section 5.2.1, Tables 22–23). With mean time, standard deviation and cost
  (Model 11, 5630 choices), a minute of travel is worth $0.0653 ($3.92/h), which the authors
  call low and ascribe to respondents attending less to average time when shown seven numbers,
  and a minute of standard deviation $0.210. Set against half the median wage the reliability
  ratio is 1.31; Small et al. 1995 had 1.27 and Black and Towriss 1993 0.7. With interactions
  (Model 13) the value is $0.258 for higher-income work trips and $0.167 for lower-income
  non-work trips.
- **Scheduling costs explicit** (section 5.2.2, Tables 24–25). The model takes expected minutes
  early and its square, the probability of being late PL (larger for work trips), expected
  minutes late, and the probability PXL of arriving beyond the respondent's own answer to "How
  much later than [the official starting time] can you normally arrive at work without it
  having an impact on your job status or take-home pay?" With these, the standard deviation is
  "small in magnitude, statistically insignificant, and not of the expected sign" in every
  model (Model 14), and the authors conclude that "scheduling costs account for all the
  aversion to travel-time uncertainty". Model 15 (5624 choices; t-statistics in brackets):

  | Variable | Coefficient | Value (Table 25) |
  |---|---|---|
  | Mean travel time | −0.0578 (−7.09) | — |
  | Expected minutes early | 0.0236 (1.04) | $0.028, 0.078 and 0.128 a minute at 5, 10 and 15 minutes early |
  | Expected minutes early, squared | −0.005173 (−6.01) | |
  | Probability late | −1.8487 (−4.79) | $1.80 per late arrival, non-work trips |
  | Work trip × probability late | −1.0984 (−2.46) | $2.87 per late arrival, work trips |
  | Expected minutes late | −0.3181 (−13.38) | $0.310 a minute |
  | Probability beyond tolerance | −1.0030 (−2.14) | $0.98 per such arrival |
  | Cost | −1.0256 (−19.85) | |

  The early terms imply a benefit up to about three minutes early, then a rising cost, which
  the authors read as people allowing "a small margin of error". A quadratic in lateness fitted
  worse than the tolerance penalty.
- **Congested time** (section 5.1, Tables 18–20). A second experiment ("Experiment #2") had
  respondents choose between trips described by total travel time, the fraction of it in
  congested conditions and cost. In Model 1 (5644 choices) the coefficients are −0.1018
  (−9.32) on total minutes, −7.3622 (−23.11) on the fraction congested and −0.9655 (−20.02) on
  dollars: a minute of total time is worth $0.1055 ($6.33/h), 33% of the median wage, which
  the authors place toward the low end of the literature and ascribe to the survey's focus on
  congestion. Moving one minute from uncongested to congested travel costs $7.625/T, with T
  total trip minutes; at the median 26 minutes that is $0.29, "nearly three times the value of
  the time itself". In the preferred Model 5 (5056 choices) the value of total time rises with
  household income, less than proportionally, from $2.64/h at $15,000 to $8.05/h at $95,000
  (coefficients −0.09286 (−7.93) on minutes, −0.001044 (−7.05) on minutes × (income − 65),
  −7.2716 (−21.56) on fraction congested, −0.9257 (−18.17) on dollars), and the congestion
  increment is $7.855/T:

  | Total trip minutes | 10 | 15 | 26 | 30 | 45 | 60 |
  |---|---|---|---|---|---|---|
  | Extra cost of a congested minute, Model 5 | $0.79 | $0.52 | $0.30 | $0.26 | $0.17 | $0.13 |

  Employment status, sex, family size, age and carpooling had little or no effect, and income
  acts on the value of total time, not on the congestion increment.
- **Congested time as minutes** (section 5.1, Table 21). With congested minutes in place of the
  fraction (Models 6–10), uncongested time is valued "essentially at zero" and a congested
  minute at $0.204 more ($12.23/h). The authors trust the fractional models more, as they use
  the variables "just as they were presented to people in the survey", and the preferred Model 5
  fits better than its counterpart.
- **Advice on congestion** (section 5.1.1 and the summary). Keep current values of total time;
  add $7.855/T for each minute "in traffic at Level of Service E or F instead of in traffic at
  Levels of Service A through D", "regardless of whether or not the congestion is recurrent,
  because the effects of uncertainty are taken into account separately". The values are
  "probably toward the upper end of the range likely to apply in various metropolitan areas in
  the United States". The summary recommends, as an interim measure, multiplying the value of
  time in congested periods by a "mark-up" factor of 2.5.
- **Socio-economic variation** (Tables 25–26, Models 16–18). Children raise the penalty for being
  late (to $3.87 per late work arrival with two children in Model 18), and lower household
  income lowers the per-minute late value ($0.231 against $0.360).
- **Advice** (section 5.2.3). Use either the scheduling model or the standard-deviation
  model, "but the effects in the two types of model should not be added together".

## What it does not establish

- **Which reference point respondents had in mind for "early" and "late".** The questionnaire
  (Appendix B) is "under separate heading" and not in the PDF. The report's worked example
  measures arrivals from a "preferred arrival time" and the official start from it, and calls
  early arrival "arriving earlier than the preferred time" (section 5.2), but how "on time" was
  put to respondents was not read.
- **Revealed behaviour.** All values are from hypothetical choices.
- **How the 2.5 mark-up was derived.** It is stated in the summary; Chapter 7, where
  user-cost estimation is discussed, was not read. Whether it is meant to cover unreliability as
  well is suggested by the foreword ("including their associated unreliability") but was not
  traced.
- **What respondents took "congested" to mean.** The report equates it with Levels of Service E
  and F; the questionnaire wording was not read.
- **Ratios to travel time that can be taken at face value.** The authors say mean travel time
  was undervalued because of the format, which would inflate any ratio of scheduling values to
  it. That is an inference from their explanation.
- **Standard errors corrected for repeated choices.** Tables 22, 24 and 26 note that t-statistics
  are "uncorrected for dependence among observations from the same respondent".

## What else it holds, unread

Chapter 2 beyond the first part of 2.2.2, the rest of Chapter 4's tables, the freight survey
(Chapter 6, Appendices F–G), Chapter 7 on user-cost estimation, and Appendices A, D and E.

## Defects

- **Text and table disagree on income.** Section 5.2.2 says lower-income people "are less
  resistant to arriving early", but the income interaction in Tables 25–26 is on expected
  minutes late.
- **Sign dropped on uncongested time.** In Table 21's Model 6 the coefficient on total time is
  +0.003154 (t 0.37), yet the text gives the value of uncongested time as "$0.0035 per minute"
  without its sign.
- **OCR-only text.** The PDF is an image scan; symbols in equations are garbled in the text
  layer (for example "J3" for β), and the table columns had to be matched against Table 25.

## Access constraints

Free on TRB's site; the report carries "© 1999 Transportation Research Board". A search summary
of the TRID record says its distribution or copying needs TRB's written permission; that was not
checked on the record itself. It is cited here and not redistributed.

## Currency

Survey July–December 1995; report 1999.
