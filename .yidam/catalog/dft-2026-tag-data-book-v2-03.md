---
name: DfT TAG Data Book v2.03 (May 2026)
description: "The UK appraisal values behind TAG. Table A1.3.1 gives values of time per person at 2023 prices and values. Employers' business: working-person average £25.23/h perceived (£30.03 market price), car £23.17, rail £38.22, distance bands £13.13–£53.33. Commuting £15.51/h perceived; other non-work £7.08/h. These are the 2015 study's 2014 values (business £18.23, commuting £11.21, other non-work £5.12) multiplied by one factor, 1.384: the GDP deflator from 2014 to 2023 (1.289) times growth in GDP per head (1.074, at an elasticity of 1). Table A1.3.1 with its formulas, the Source VoT sheet, the Annual Parameters rows used, and the elasticity rows of Default Pars read."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a576e102f6185941a9a6569/tag-data-book-v2-03.xlsm
    description: the May 2026 v2.03 workbook (read)
  - kind: url
    value: https://www.gov.uk/government/publications/tag-data-book
    description: the gov.uk publication page, which carries the current version
---

# TAG Data Book, May 2026 v2.03

## What it is

Department for Transport, *TAG Data Book*, May 2026 v2.03: the workbook of values that
[TAG Unit A1.3](dft-2026-tag-unit-a1-3-user-provider-impacts.md) and the other TAG units
refer to.

## What was read

Sheet A1.3.1, "Values of Time per person", read as stored cell values without running the
workbook's macros (6,025,933 bytes, sha256 d5a24066…6108). On 2026-10-20 the same file was
read again for how those values are derived: the formulas in A1.3.1, the "Source VoT" sheet
with its notes, the source notes and the 1990–2023 rows of "Annual Parameters", and the two
value-of-time elasticity rows of "Default Pars". The macros were not run. The cached values
were taken as stored. Price year and value year 2023;
indirect tax correction factor 1.19. Values are given to many decimal places; they are
rounded to the penny here.

## What it establishes

Table A1.3.1, £ per hour, 2023 prices and 2023 values:

| Purpose and mode | Factor cost | Perceived cost | Market price |
|---|---|---|---|
| Business: working person average (car, bus, other PT, rail) | 25.23 | 25.23 | 30.03 |
| Business: car driver or passenger | 23.17 | 23.17 | 27.57 |
| Business: rail passenger | 38.22 | 38.22 | 45.48 |
| Business: PSV (bus) passenger, Underground passenger, walker, cyclist | 13.13 | 13.13 | 15.62 |
| Commuting | 13.04 | 15.51 | 15.51 |
| Other non-work | 5.95 | 7.08 | 7.08 |

Business values by distance band, car and rail (perceived cost): 0–50 km £13.13 for both;
50–100 km £21.23 for both; 100–200 km car £28.82, rail £36.97; 200 km+ car £37.05, rail
£53.33. The logistic function's parameters (perceived cost) are car U = 38.66, Xmid = 66.53 km,
k = 67.02; rail U = 56.84, Xmid = 107.04 km, k = 63.95.

The sheet's notes say the per-person values are from Table 7.28 of the 2014/15 VTTS Phase 2
study (Arup, Accent and ITS Leeds). The distance bands were computed by DfT from that study.
Values are uplifted 1.5% a year in real terms in appraisal.

**From the study's values to Table A1.3.1.** The "Source VoT" sheet holds the per-person values
at 2014 prices and 2014 values:
- employers' business: car driver and passenger £16.74; rail £27.61; bus passenger, Underground
  passenger, walker and cyclist £9.49;
- "Working person average (passenger only)" £18.23;
- commuting £11.21 and other non-work £5.12 (market prices).

Its notes say the working person average covers car, bus, other public transport and rail
employers' business travellers. The exceptions to the 2014/15 source are LGV, OGV, bus driver
and taxi driver values, which come from wage data or a 2023 freight study. Each cell of A1.3.1
is the source value times:
- an indirect tax factor;
- the ratio of the work or non-work value-of-time index (column Z or AA of "Annual
  Parameters") in the value year to its level in the source's value year;
- the ratio of the GDP deflator in the price year to its level in the source's price year.

The relevant rows of "Annual Parameters":

| Year | GDP deflator (2023 = 100) | GDP per person (£, 2023 prices) | Value-of-time index, work (2002 = 100) |
|---|---|---|---|
| 2014 | 77.56 | 37,411 | 109.93 |
| 2023 | 100 | 40,162 | 118.01 |

The deflator is the ONS MNF2 series and real GDP the ONS ABMI series, both published
12 February 2026. The value-of-time index grows with GDP per person at elasticities set in
"Default Pars": 1 for work time (dated 2002) and 1 for non-work time (dated 2003). Growth from
2019 to 2022 is interpolated "to account for short-term fluctuations due to Covid-19".

## What it does not establish

Any confidence interval: the uncertainty is stated as sensitivity ranges in the unit's text.

## What else it holds, unread

The forecast values in A1.3.2, values per vehicle, operating costs, the "Indirect tax correction"
sheet beyond the factor of 1.19, and every other sheet.

## Defects

None known.

## Access constraints

None: published openly on gov.uk. The workbook is macro-enabled.

## Currency

DfT revises the data book at least each May; this is v2.03 of May 2026.
