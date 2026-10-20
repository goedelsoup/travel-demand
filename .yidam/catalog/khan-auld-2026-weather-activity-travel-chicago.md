---
name: "Khan & Auld 2026 — The Meteorological Modulators: Quantifying Weather's Influence on Activity-Travel Behavior"
description: "Research Square preprint (CC BY 4.0), January 2026, of a paper submitted for revision to Transportation Research Record. The Chicago region's 2018–19 My Daily Travel household survey (12,391 households, 98,091 trips) joined by hour to weather from a single station at O'Hare airport. Mixed logit models of activity participation against staying home and of mode choice among SOV, HOV, walk, bike, bus, rail and taxi. In an hour of light precipitation (under 0.20 in) the odds of SOV, walking, bus and taxi rise against the bicycle (SOV 0.5410, walk 0.2488; bus and taxi fail the authors' multiple-testing correction). Heavy precipitation (over 0.35 in) interacted with transit service frequency lowers walking (−0.3158) and raises bus (0.2107) and rail (0.0954) against SOV. Light precipitation also goes with more out-of-home activity of every type against staying home. The authors rank precipitation as the weakest weather influence. The elasticity table cannot be reproduced from the light-rain coefficients, terms failing the correction are kept, and the rain dummy's definition omits a lower bound. Read in full."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.21203/rs.3.rs-8703831/v1
    description: Khan & Auld 2026, Research Square preprint, version 1
  - kind: url
    value: https://www.researchsquare.com/article/rs-8703831/latest.pdf
    description: Preprint PDF on Research Square (read)
  - kind: identifier
    value: doi:10.1177/03611981261468777
    description: Transportation Research Record version as listed by OpenAlex; not checked and not read
---

# Khan & Auld 2026

## What it is

Nazmul Arefin Khan and Joshua A. Auld (Argonne National Laboratory), "The Meteorological
Modulators: Quantifying Weather's Influence on Activity-Travel Behavior". A Research Square
preprint posted 28 January 2026 under CC BY 4.0, declared as submitted for revision to
*Transportation Research Record*; its declarations also name the 105th TRB Annual Meeting of
January 2026.
Funded by the US Department of Energy's Vehicle Technologies Office. It is meant to feed
weather into Argonne's POLARIS activity-based model.

It asks how hourly temperature, humidity, precipitation, wind and visibility shape whether
people take part in out-of-home activities and which mode they use.

## What was read

The Research Square PDF, 36 pages, 2,390,075 bytes, sha256 cff46048…e53e. Read in full,
tables, conclusion and references included, from extracted text. The four figures were read
only as their captions. The published TRR version was not read; its DOI comes from OpenAlex and
was not checked.

## What it establishes

- **Data** (section 2.1, Table 1).
  - The Chicago Metropolitan Agency for Planning's My Daily Travel survey, 2018–19: one- or
    two-day diaries recruited by several methods, the smartphone app giving the most completed
    surveys (4,397).
  - 12,068 households retained plus 323 pilot households, 12,391 in all: 30,683 respondents
    and 98,091 trips. Weighted, and compared with ACS 2013–17 for Cook County.
- **Weather** (sections 2.1.2 and 2.2).
  - NOAA-NCEI Local Climatological Data from the single O'Hare airport station, applied to
    the whole region and joined to trips by month, date and hour.
  - Built-environment measures come from the EPA Smart Location Database at the block group of
    the activity location.
- **Precipitation variables** (Tables 2 and 3).
  - Light precipitation is a dummy defined as hourly precipitation "below 0.20"" and equal to
    1 for 5.18% of observations.
  - Heavy precipitation (over 0.35 in) enters only interacted with transit service frequency
    (mean 0.022) or with IT and finance employment (4.02%).
- **Descriptive** (section 3.2). In daily averages, auto shares rise with rainfall while
  active and public-transport shares fall.
- **Models** (section 4).
  - Mixed logits with Halton draws, estimated in PandasBiogeme. The activity model compares
    mandatory, maintenance and discretionary activity with staying home. The mode model chooses
    among SOV, HOV, walk, bike, bus, rail and taxi from availability-based choice sets, with a
    generic travel time (−0.0028).
  - The reference alternative changes from variable to variable. A Holm-Bonferroni correction
    is applied, and terms that fail it are kept, marked †, "because of their meaningful
    coefficient signs".
  - Fits: activity model 97,118 observations, log-likelihood −164,186.10 null and −129,135.10
    final. Mode model 94,481 observations, −183,851.5 null and −117,305.2 final.
- **Rain and mode** (Table 5):

  | Term | Reference | SOV | Walk | Bike | Bus | Rail | Taxi |
  |---|---|---|---|---|---|---|---|
  | Light (< 0.20 in) | bike | 0.5410 | 0.2488 | ref. | 0.1036† | – | 0.2547† |
  | Heavy (> 0.35 in) × transit frequency | SOV | ref. | −0.3158 | −0.6489† | 0.2107 | 0.0954 | – |

  All are significant at 1% except the heavy-rain bike term at 5%. The authors read this as
  light precipitation favouring SOV, walking, bus and taxi over the bicycle, and heavy
  precipitation moving walkers and cyclists to bus and rail where transit is frequent.
- **Rain and activity** (Table 4). Against staying home, light precipitation raises
  participation in mandatory (0.1085), maintenance (0.1540) and discretionary activity
  (0.0585). Heavy precipitation × transit frequency raises mandatory (0.3205) and lowers
  maintenance (−0.9958) and discretionary activity (−0.7419).
- **Ranking** (section 5, Tables 6 and 7). By the authors' elasticities, precipitation has the
  least effect on activity participation and a lower effect than temperature, humidity, wind
  and visibility on mode choice.

## What it does not establish

- **How much rain moves mode shares.** The coefficients are against a reference that differs
  by row, and no sample mode shares are reported, so no share change can be computed from them.
  The elasticities that would give it are not consistent with the coefficients; see Defects.
- **That light rain causes more travel.** Light precipitation goes with more out-of-home
  activity of every type. With weather from one airport station, an hour's rain may stand for
  the season or time of day as much as for rain where the traveller is. That is an inference.
- **A dose-response.** Light rain is a dummy and heavy rain appears only in interactions, so
  there is no main effect of heavy rain and nothing between 0.20 and 0.35 in.
- **Cycling in rain apart from its role as reference.** The bicycle is the reference for light
  rain, so its fall is the mirror of the other modes' rise against it.

## What else it holds, unread

It cites Heinen, Maat & van Wee 2011, Creemers, Wets & Cools 2015, Cools et al. 2010, Tao et
al. 2018 and Böcker, van Amen & Helbich 2017, which this corpus holds. It also cites Liu,
Susilo & Karlström 2015 on Sweden, Saneinejad, Roorda & Kennedy 2012 on Toronto, Anta et al.
2016 on Spanish corridors, Böcker, Dijst & Faber 2016 and Parady & Axhausen 2024 on
significance in discrete choice models. None were read for this entry.

## Defects

- **The elasticities contradict the coefficients.** In a logit with fixed light-rain
  coefficients, the rain dummy multiplies every person's probability of SOV and bus by factors
  whose ratio is exp(0.5410 − 0.1036), about 1.55, so SOV's proportional rise must exceed
  bus's. Table 7 gives SOV +3.82% and bus +9.40%, and walk (+2.15%) below bus despite its larger
  coefficient. Modes without a light-rain term are shown as "–", though in a logit their
  probabilities must change. That is an inference from the model form; the paper does not say
  how the elasticities were computed.
- **The light-rain dummy has no lower bound.** It is defined as hourly precipitation below
  0.20 in, which would include dry hours; its 5.18% frequency suggests it means wet hours only.
  That is an inference.
- **Terms failing the multiple-testing correction are kept** and discussed as findings,
  including the bus and taxi light-rain terms. The significance level for the correction is
  given as 0.01 in one place and 5% in another.
- **Frequencies disagree between tables.** Poor visibility is 2.16% in Table 2 and 0.22% in
  Table 3.
- **A reference category is read as behaviour.** The text says walking "is assumed as a
  reference under freezing conditions, suggesting it remains a necessary baseline".
- **Wrong table references.** Model fits are said to be at the bottom of Tables 3 and 4; they
  are in Tables 4 and 5.

## Access constraints

The preprint is open on Research Square under CC BY 4.0. The published TRR version was not
tried.

## Currency

Chicago region household travel survey, 2018–19, before the pandemic, which the authors name
as a limit. Preprint posted January 2026.
