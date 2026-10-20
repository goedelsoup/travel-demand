---
name: "WSP, RAND Europe & Mott MacDonald 2018 — Congestion dependent values of time in transport modelling"
description: "A report for the UK Department for Transport, dated March 2018 and published on gov.uk, that checks the car congestion multipliers from the 2015 UK value of time study's third stated preference game (SP3), reviews UK and European evidence, and works through what congestion-dependent values of time would mean for assignment, demand modelling and appraisal. Against free-flow time, SP3 values a minute in light traffic at 1.40 (commuting), 1.61 (employees' business) and 1.76 (other non-work), and a minute in heavy traffic at 2.66, 2.99 and 3.98. The reviewers judge the heavy-traffic values 'implausibly high' and not robust, and advise against using them in models. Among their explanations: the heavy-traffic picture looked like gridlock, respondents may have over-reacted, and congestion may have been confounded with reliability. SP3's free-flow value is 0.50–0.70 of the headline value of time, so respondents seem to have read the headline game as average traffic. The literature points to a UK multiplier of about 1.5 that rarely exceeds 2. Sections 1–5 and 12 were read; the network tests and the modelling chapters (6–11) were not."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/824172/Congestion_dependent_values_of_time_in_transport_modelling.pdf
    description: the report as published on gov.uk, 116 pages (read in part)
---

# WSP, RAND Europe & Mott MacDonald 2018

## What it is

*Congestion Dependent Values of Time in Transport Modelling*, a report for the Department for
Transport by WSP with RAND Europe and Mott MacDonald. Project 1-348, WSP ref. 70036523, dated
March 2018. The PDF's author field names WSP, RAND Europe and Mott MacDonald, and its quality
control page names James Fox, Andrew Gordon and John Collins. It is a consultancy report and
has not been peer reviewed.

The report has two jobs. It is a feasibility study of congestion-dependent values of time in
modelling and appraisal. It is also a "sense check" of the car congestion multipliers in
[Arup, ITS Leeds and Accent 2015](arup-its-accent-2015-vtts-phase-2-report.md), the study
behind TAG's values; that catalog entry left those SP3 estimates unread. What this report
says about SP3 is the reviewers' account and copies of that study's tables. The 2015 report
itself was not read for them.

## What was read

The gov.uk PDF: 116 pages, 4,418,240 bytes, sha256 5c8ef146…9439. It was made from Word on
8 August 2019 and modified on 9 December 2020. It was read from extracted text.

Read:
- the contents;
- section 1.1;
- section 2 on the 2015 survey design, the congestion experiment and respondent understanding;
- section 3, including Tables 6 and 7;
- section 4 on quality assurance and audit;
- section 5, the literature review, including Tables 8–10;
- section 12, the summary and recommendations, up to the start of the paragraph on collecting
  more stated preference data (12.2.22).

## What it establishes

- **The congestion game** (sections 2.1–2.2). SP3 presented time in three traffic conditions,
  each with a text description and a picture:
  - free flowing, "you can travel at your own speed with no-problems over-taking";
  - light traffic, "you can travel close to the speed limit most of the time, but you have to
    slow down every so often";
  - heavy traffic, "your speed is noticeably restricted and frequent gear changes are
    required".

  Times were not pivoted around the respondent's own trip, but cost was. Each respondent saw
  five pairs. No speeds, delays or share of time stationary were given. The reviewers say the
  heavy-traffic picture "looks like total gridlock or stop-start traffic"; it is the image the
  M6 toll study used for "gridlock". The focus groups did not test how to present congestion.
- **The multipliers** (section 3.3, Tables 6–7, 17). Rescaled so that free-flow time is 1;
  t-ratios against 1 are in brackets:

  | Traffic | Commute | Employees' business | Other non-work |
  |---|---|---|---|
  | Light | 1.40 (1.71) | 1.61 (3.25) | 1.76 (2.85) |
  | Heavy | 2.66 (4.04) | 2.99 (6.79) | 3.98 (6.08) |

  Against the headline value of time from the first game (SP1), Table 6 gives these SP3
  values:

  | SP3 condition | Commute | Employees' business | Other non-work |
  |---|---|---|---|
  | Free flow | 0.6968 | 0.5718 | 0.5008 |
  | Light | 0.9770 | 0.9206 | 0.8801 |
  | Heavy | 1.8557 | 1.7076 | 1.9955 |

  The free-flow values are all significantly below 1. The authors read this as respondents
  having "factored in congestion" in SP1, even though its preamble asked them to imagine free
  flow (3.3.4).
- **The congestion on the respondent's own trip** (3.2.6). People who met some congestion on
  their own trip have 35% to 56% higher values of time in the commuting and other non-work
  models.
- **The verdict** (3.3.6–3.3.17, 12.1.10–12.1.12). The values "are high in comparison with
  values quoted in the literature, which in the UK are around 1.5 on average and rarely exceed
  two". The heavy-traffic values "are implausibly high and therefore we conclude that they are
  not robust". The 2015 report gives a route-choice illustration with heavy traffic at 4 times
  free flow, 70 mph free-flow and 25 mph heavy-traffic speeds: drivers would go 11 times as
  far to avoid congestion, or about 4.5 times once vehicle operating costs are counted.

  The reviewers give five possible causes:
  - the gridlock-like picture;
  - over-reaction to a game that focused on congestion;
  - confounding with reliability;
  - long-distance respondents, about 80% of the sample being intercepted at service and
    petrol stations;
  - assuming congested time has the same distribution of values as time overall.

  The first three lie in how people answered, so "even after further analysis the congestion
  multipliers will be unacceptably high" is "quite likely" (12.2.8). Respondents who did the
  reliability game first scaled differently. ITS told the reviewers by email that game order
  had "little impact" on the SP3 results.
- **Quality assurance and audit** (section 4). The external audit (SYSTRA, Imperial College,
  DTU) raised no concern specific to SP3 and did not comment on the high values. A coding
  error is judged "unlikely".
- **UK literature** (5.2), as the reviewers report it:
  - Abrantes and Wardman (2011): 29 congestion multipliers from nine studies, mean 1.54 ± 0.06
    (stated preference 1.55, revealed preference 1.51 from four values). The meta-model's 1.34
    is relative to in-vehicle time in general.
  - Wardman and Ibáñez (2012) cite a 1986 ITS Leeds study (1.39 commuting, 1.46 other, 1.28
    business) and its 1999 repeat (1.70, 2.04, 1.90).
  - A 2004 Steer Davies Gleave study used six conditions, from busy (1.20) to gridlock (1.96).
  - Wardman and Ibáñez's own 2006 M6 toll stated preference data (8,462 choices, 956 people)
    give busy 1.14, light congestion 1.23, heavy congestion 1.31, stop-start 1.45 and gridlock
    1.78. The respondents traded time against time, with no cost. Each picture matched its
    words, and the options were designed so that neither looked obviously less reliable.
  - In Wardman and Ibáñez's meta-model, a term for whether reliability was also presented was
    not significant.
- **European literature** (5.3), as the reviewers report it. These studies leave North
  American evidence out, on the grounds of different fuel costs and trip lengths.
  - The Danish study's congested multiplier was 0.88 (95% CI 0.81–0.97). Its authors recommend
    1 for congested time itself and keep Denmark's 1.5 as covering variability.
  - The Swedish and Dutch studies did not present congested time. Stockholm values are 1.3
    times the national level, which the Swedish authors link to congestion.
  - The Swiss study found no significant multiplier.
  - Eliasson (2004, Stockholm): queue time 1.42–1.53.
  - Prato et al. (2014): GPS route choice by 169 Copenhagen drivers in 2011, with reliability
    in the model. Peak 1.46–1.50, off-peak 1.25–1.26.
- **Definitions** (5.1.3). In these stated preference studies, free-flow and congested minutes
  add up to total time. In assignment, "congested time" usually means total time including
  delay.
- **Recommendations** (12.2). "There is a strong body of evidence that travel time is valued
  more highly in congested conditions", but not enough to make value of time a function of
  congestion in TAG yet.
  - Re-analysing SP3 is not recommended, partly because it never showed total free-flow time,
    so it cannot support a continuous specification.
  - The reviewers prefer revealed preference route choice from GPS data (Trafficmaster) if a
    single set of multipliers across purposes is acceptable. Otherwise they would collect new
    stated preference data.
  - Any new survey should present free-flow total time alongside congested time, and use video
    to show the traffic conditions.

## What it does not establish

- **The 2015 study's own account of SP3.** The 2015 report was not read for it; the tables
  here are the reviewers' copies.
- **Wardman and Ibáñez 2012 at first hand.** That paper (Transportation Research Part A 46)
  was not read: no open copy was found, and its publisher's version is paywalled. Every figure
  credited to it above is the reviewers' account.
- **The 1.5 as a measured UK value.** It is the reviewers' reading of the literature.
- **When SP3 was fielded.** The 2014 focus groups are dated; the main survey dates were not
  read.
- **The network tests and the modelling, assignment and appraisal chapters** (sections 6–11),
  which were not read except through the section 12 summary. The network tests apply the
  multipliers to observed Trafficmaster journey times to find least-cost routes. That makes
  them evidence about the cost function, not about how drivers behave.

## What else it holds, unread

Sections 6–11; section 12.2 from 12.2.22 onwards; the appendices, including the Visum
demonstration.

## Defects

- **Section numbering.** The paragraphs in section 2.2 after Figure 2 are numbered 4.1.1–4.1.6,
  and "Respondent understanding" is headed 4.2, inside section 2.
- **A broken cross-reference.** Paragraph 3.3.18 reads "Error! Reference source not found."
- **Marked confidential.** The cover and title page say "CONFIDENTIAL" and "TYPE OF DOCUMENT
  (VERSION)", although the report is published on gov.uk.
- **Mismatched page counts.** Pages are numbered "of 105"; the PDF has 116.

## Access constraints

Open on gov.uk. The confidential marking is a leftover on the cover, not a restriction stated
by the department; this is an inference from where it is published.

## Currency

Report dated March 2018, published as a PDF made in 2019. Its evidence runs to 2017. TAG had
not adopted congestion-dependent values of time when it was written; whether it has since was
not checked here.
