---
name: DfT TAG Data Book v2.03 (May 2026)
description: "The UK appraisal values behind TAG. Table A1.3.1 gives values of time per person at 2023 prices and values. Employers' business: working-person average £25.23/h perceived (£30.03 market price), car £23.17, rail £38.22, distance bands £13.13–£53.33. Commuting £15.51/h perceived; other non-work £7.08/h. Table A1.3.1 read."
type: dataset
obtained: true
retrieved: 2026-10-18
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
workbook's macros (6,025,933 bytes, sha256 d5a24066…6108). Price year and value year 2023;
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

## What it does not establish

Any confidence interval: the uncertainty is stated as sensitivity ranges in the unit's text.

## What else it holds, unread

Every other sheet, including forecast values (A1.3.2), values per vehicle and operating costs.

## Defects

None known.

## Access constraints

None: published openly on gov.uk. The workbook is macro-enabled.

## Currency

DfT revises the data book at least each May; this is v2.03 of May 2026.
