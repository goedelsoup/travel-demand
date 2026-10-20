---
name: "Batley, Dekker & Mackie 2022 — Congested Values of Travel Time (CVTT): Re-analysis of the 2014/15 SP Study"
description: "A final report to the UK Department for Transport by ITS Leeds, dated March 2022 and published on gov.uk in April 2023, that re-estimates the car congestion game (SP3) of the 2014/15 national value of time study, the study whose multipliers the Department's 2018 reviewers judged implausibly high. Relative to the headline value of time from the first game (SP1), the 2014/15 sample-mean values of a car minute were 0.42–0.51 in free flow, 0.68–0.83 in light congestion and 1.26–1.89 in heavy congestion; against free flow, heavy congestion was 2.66–3.98. A simpler model on SP1 and SP3 alone, without reference dependence, gives heavy congestion at 2.60 (commuting), 3.08 (employees' business) and 3.94 (other non-work) free-flow minutes, and at 1.37–2.25 times the SP1 value. The authors find no fault in the original analysis and multipliers that are, if anything, slightly higher; the multipliers rise with time spent in congestion. They still judge the evidence some way off the bar for appraisal guidance and recommend a scoping study before any new survey. TAG had not adopted congestion multipliers at the time. On presentation, the authors say SP3 merged the six traffic levels of the M6 Toll study into three, shown with stylised pictures, and they do not take up the reviewers' point that the heavy-traffic picture looked like gridlock. They argue that TAG's reliability ratio, from a game whose preamble named 'general traffic' as a cause of unreliability, may already capture part of congestion. Sections 1, 3, 4 and 6–9 and the annex were read; sections 2 and 5 were not."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6437d83adb4ba9000c448e26/congested-values-travel-time-re-analysis-2014-2015-sp-study.pdf
    description: the report as published on gov.uk, 79 pages (read in part)
  - kind: url
    value: https://www.gov.uk/government/publications/congested-values-of-travel-time-cvtt-in-transport-modelling
    description: gov.uk publication page, published 14 April 2023
---

# Batley, Dekker & Mackie 2022

## What it is

Richard Batley, Thijs Dekker and Peter Mackie (Institute for Transport Studies, University of
Leeds), *Congested Values of Travel Time (CVTT): Re-analysis of the 2014/15 SP Study*, final
report to the Department for Transport, version 1.1, dated 8 March 2022. It is a consultancy
report and has not been peer reviewed. ITS Leeds was part of the team behind the 2014/15 study
([Arup, ITS Leeds and Accent 2015](arup-its-accent-2015-vtts-phase-2-report.md)), so this is a
re-analysis by some of the original analysts, not an independent one.

It answers the Department's questions after
[WSP, RAND Europe & Mott MacDonald 2018](wsp-rand-mott-macdonald-2018-congestion-dependent-values-of-time.md)
judged the 2014/15 congestion multipliers not robust. It names that report, a 2019 WSP
follow-on on the PRISM model, and a 2020 ITS "Forward Look" as the rest of the workstream.

## What was read

The gov.uk PDF: 79 pages, 2,083,449 bytes, sha256 e9d139dacbca2221a3f4ef78327f1352d9347e6908e5e50ddc6d25b84ff1c626.
Its author field is "Department for Transport"; it was made on 23 June 2022 and modified on
13 April 2023. It was read from extracted text.

Read: the glossary; section 1 with Tables 1.1 and 1.2; section 3 (data, the original model,
the new base model and its variations for each purpose, and the 3.6 synthesis); section 4
with Table 4.1; section 6 (survey presentation, and congestion against reliability); section
7 (stated against revealed preference); section 8 (synthesis); section 9 (recommendations);
and the annex, Tables A.1–A.3. The SP3 screen reproduced as Figure 6.1 and Hensher's screen
in Figure 6.2 are images and were not read.

## What it establishes

- **Definitions** (glossary). Light congestion: "can travel close to the speed limit most of
  the time, but have to slow down every so often". Heavy congestion: "speed is noticeably
  restricted and frequent gear changes are required".
- **Where TAG stands** (1.1, 4.1). The Department left congestion multipliers out of the 2017
  update of TAG unit A1.3, on robustness ("multipliers appeared very high") and practicability.
  TAG took the headline value of time from SP1 and the reliability multiplier from SP2, and
  "apart from annual uplift" had not revised them since. The 2014/15 team itself read SP1 as
  "'average' travel conditions, rather than free-flow".
- **The original values, two ways** (Tables 1.1, 1.2 and A.2). Sample-mean values of a car
  minute in each condition from the 2014/15 models:

  | Condition | Commute | Employees' business | Other non-work |
  |---|---|---|---|
  | Free flow, relative to SP1 | 0.51 | 0.42 | 0.47 |
  | Light congestion, relative to SP1 | 0.72 | 0.68 | 0.83 |
  | Heavy congestion, relative to SP1 | 1.37 | 1.26 | 1.89 |
  | Light congestion, relative to free flow | 1.40 | 1.61 | 1.76 |
  | Heavy congestion, relative to free flow | 2.66 | 2.99 | 3.98 |

  Annex Table A.3 gives the same as £/h in 2014 perceived prices; for commuting, SP1 £11.70,
  free flow £6.00, light £8.41, heavy £15.98.
- **Why the ratios to SP1 differ from the model's game multipliers** (3.3, 4.3). In the
  2014/15 model, SP1 values carried reference dependence and SP3 values did not, so the game
  multipliers (for example 0.697, 0.977 and 1.856 for commuting) are not the ratios of mean
  values. Measured against SP1, a congestion multiplier is confounded with reference effects,
  that is with the size of the time change and trip length. Measured against free flow, it is
  a ratio of SP3 values alone.
- **The re-analysis** (3.4–3.5, Table 3.1 and the equivalents for the other purposes). A joint
  model on SP1 and SP3 only (SP2 dropped), without reference dependence or the self-reported
  congestion term, on the same cleaned data (922, 917 and 977 respondents). SP3 alone gave a
  free-flow value above SP1, which the authors "considered undesirable".

  | New base model | Commute | Employees' business | Other non-work |
  |---|---|---|---|
  | SP1 value, £/h | 10.17 | 16.78 | 8.50 |
  | Free flow, £/h | 8.22 | 7.47 | 4.86 |
  | Light congestion, £/h | 11.48 | 12.27 | 8.47 |
  | Heavy congestion, £/h | 21.39 | 23.00 | 19.16 |
  | Heavy relative to free flow | 2.60 | 3.08 | 3.94 |
  | Light relative to free flow | 1.40 | 1.64 | 1.74 |

  The commuting SP1 value falls from £13.09 to £10.17 and the free-flow ratio to SP1 rises from
  0.51 to 0.81. A model on shares of time in each condition fits commuting better and gives
  heavy congestion 2.35 against free flow (2.88 and 3.72 for the other purposes).
- **Multipliers rise with time in congestion** (3.5, 3.6). Quadratic and exponential terms
  are significant (commuting t 2.14 and 2.92), strongest for commuting: against SP1, heavy
  congestion goes from 2.05 at 10 minutes to 2.16 at 30. The authors read this as "a direct
  result of discomfort… and not of journey length per se". Non-constant multipliers "are not
  readily implementable in network models".
- **Self-reported conditions** (Table 4.1). Respondents put roughly a third of their reference
  trip in each condition (heavy 0.31, 0.26, 0.23), which the authors take as casting doubt on
  self-reporting. Other non-work respondents reported 64 congested minutes against commuting's
  44, which they think may partly explain the high other non-work multiplier.
- **Verdict on the analysis** (3.6, 4.3, 4.4). "The re-analysis does not indicate concerns
  relating to the quality of the original data analysis." The multipliers are "high and robust
  to modelling scrutiny", but data problems such as the SP3 pictures cannot be ruled out. They
  are "higher than typical results from previous studies" and part of the difference from the
  original is "the confounding between reference dependence and congestion".
- **How SP3 presented congestion** (6.2). SP3 used "a simplified version" of the M6 Toll
  study's presentation, "consolidating six levels of congestion into three". Each level had an
  "artificial stylised image", generic to all respondents so as not to bring in "extraneous
  factors". The authors found no "demonstrable evidence of success with materially different
  SP presentations". The section does not discuss whether the heavy-traffic picture looked
  like gridlock.
- **Alternative designs** (6.2). Hensher's Australian design splits time into "time in
  free-flow" and "time slowed down" and shows reliability as a separate attribute in the same
  choice. It has given "robust and plausible" values, but several uses were toll road studies,
  where the authors say ex post evidence shows "systematic and substantial over-forecasting"
  of toll road demand; they advise reviewing the role of the congestion multiplier there. The
  authors suggest a new game in terms of free-flow time and minutes of delay, without the
  word congestion.
- **Congestion and reliability overlap** (6.3). The 2014/15 reliability game (SP2) named
  "breakdowns, unplanned roadworks, or general traffic" as causes of unreliability, so the
  0.4 reliability ratio taken for all purposes may capture "aspects of both reliability and
  congestion". The authors would rather congestion describe the body of the travel time
  distribution and reliability its tail, and suggest valuing recurrent delay through
  congestion multipliers and rare large delays separately.
- **Stated against revealed preference** (7). The picture "has not materially changed" since
  2017: there are "no near-to-market options" for revealed preference values of time or of
  congested time. A revealed preference congestion multiplier would need two or three route
  options per car trip across a national sample, with time, cost, variability and congestion
  inferred for each. The authors expect a joint approach eventually, and note that revealed
  preference could use an objective congestion index, delay over free-flow time.
- **Verdict on guidance** (8, 9). The authors accept that congestion should be weighted above
  free-flow time, but judge the TAG hurdle "some way off being jumped". The open issues:
  - context specificity (urban or interurban, short or long);
  - the overlap between congestion and reliability, which TAG already values;
  - the gap between categorical conditions and a continuous measure modellers can use, perhaps
    by asking about "Delay" rather than "Congestion";
  - whether GPS or phone revealed preference data could help.

  Recommendations: keep the headline value from SP1 with multipliers from SP3 (R1); commission
  a scoping study, then a new survey of the multipliers (R2–R4); test the effect on scheme
  appraisal (R5). They raise a possible "Approach 3" with the headline value set at free flow.
  On commercial vehicles they note that the employer pays for minutes, so congested and
  uncongested time are worth the same under the cost-saving approach.

## What it does not establish

- **Independent confirmation.** The re-analysis is by members of the original study team, on
  the same data. It tests the modelling, not the survey.
- **A congestion multiplier free of how SP3 was presented.** Section 6 describes the pictures
  but does not answer the reviewers' gridlock objection, and neither SP3 screen was read.
- **The toll road over-forecasting.** It is stated without sources in the passage read.
- **Whether TAG has adopted congestion multipliers since 2022.** The report says it had not.
  The May 2026 TAG unit A1.3 still declines to (see
  [its catalog entry](dft-2026-tag-unit-a1-3-user-provider-impacts.md)).
- **The 2014/15 report at first hand.** Tables 1.1, 1.2 and A.2–A.3 are copies by members of
  its team; the 2015 report itself was still not read for SP3.

## What else it holds, unread

Section 2 (engineering and economic relationships of congestion); section 5 (the generalised
cost function and the case for new stated preference work); Figures 6.1 and 6.2.

## Defects

- **"Crowding" for congestion.** Several passages call SP3 a game about "crowding
  conditions" and its outputs "crowding multipliers", although SP3 was about road traffic.
- **Marked restricted.** The document control page gives availability as "Restricted",
  although the report is published on gov.uk.

## Access constraints

Open on gov.uk. The "Restricted" marking is a leftover in the document control page, not a
restriction stated by the Department; this is an inference from where it is published.

## Currency

Report dated March 2022, published April 2023. Its data are the 2014 survey.
