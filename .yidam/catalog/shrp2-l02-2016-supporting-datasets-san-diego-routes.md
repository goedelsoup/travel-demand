---
name: "SHRP 2 L02 supporting datasets, 2016 — San Diego Use Case 1 (I-8) and Use Case 2 (Study Routes 1–3) and I-66 westbound 5-minute travel times (ROSA P item 3602, archive dot_3602_DS2.zip)"
description: "The datasets behind SHRP 2 project L02, deposited at the USDOT National Transportation Library as one 89 MB zip of 26 CSV files dated 20 December 2016, with a 3-page readme. Three of the files hold 5-minute route travel times, in minutes, for every day from 1 January 2009 to mid-September or 1 October 2009 on three alternative southbound San Diego commutes of about 13–15 minutes free-flow, from just south of the I-5/I-805 diverge to the US Naval Base in National City: by I-5 (Route 1), by I-805, I-15 and I-5 (Route 2), and by I-805, SR-163 and I-5 (Route 3). The readme says the values are based on PeMS detector speeds along the route, aggregated over all lanes and given per lane. Each row also carries a lane-point count and the percent of those points observed rather than imputed. The files have no gaps: one row per 5-minute slot per day, 257–274 days per route. Two more files hold 5-minute travel times on other corridors. I-8 westbound in San Diego, from La Mesa to I-5, about 8.6 minutes overnight, covers 78 non-holiday weekdays from November 2008 to February 2009, and labels each slot None, Weather, Incident or Special Event. I-66 westbound in Northern Virginia, a 26-mile stretch about 26 minutes overnight, covers 227 complete weekdays, holidays left out, from January to November 2009; it stops at 13:10 on 30 November after 65,535 data rows, the old spreadsheet limit, so it is truncated, and the readme's March to April 2009 does not match it. How any route time was built from detector speeds (snapshot or trajectory) is not stated in what was read. These five files, the readme and the zip's listing were read; the other 21 files were not."
type: dataset
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/3602/dot_3602_DS2.zip
    description: the zip of all 26 CSV files as served by ROSA P (downloaded; five files read)
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/3602/dot_3602_DS1.pdf
    description: the readme, 3 pages (read in full)
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/3602
    description: ROSA P's record for the datasets, doi 10.21949/1503770
---

# SHRP 2 L02 supporting datasets: San Diego routes, I-8 and I-66

## What it is

The data deposited for SHRP 2 Reliability project L02, *Establishing Monitoring Programs for
Mobility and Travel Time Reliability*, whose report is recorded as
[SHRP 2 L02 2014](shrp2-l02-2014-establishing-monitoring-programs-reliability.md). The
National Transportation Library (ROSA P) holds them as item 3602, doi 10.21949/1503770: one zip
archive and a readme. The readme lists 26 datasets from San Diego, Atlanta, Northern Virginia,
New York City and the Lake Tahoe corridors. Only five travel-time files are recorded here as
read: the three San Diego Use Case 2 routes, San Diego Use Case 1 on I-8, and I-66.

## What was read

- **The zip.** 88,794,935 bytes, sha256
  a666b027c44ed3e07c75d9e5dc33655aeaf43a9bea6e783a958d0300a37d6e81. Its listing was read: 26
  CSV files, all dated 20 December 2016.
- **The readme.** 3 pages, sha256
  2212f71d8d8f4cabd9f2f0e9dd0ab10f24566f38f95117795e361605b5ec6740, read in full.
- **Five CSV files**, read in full by program:

  | File | Bytes | sha256 | Committed as |
  |---|---|---|---|
  | San Diego Freeway Use Case 2 Study Route 1 Travel Times.csv | 5,617,110 | 6fc0dd5e…385baed | `route-1.csv.gz` |
  | San Diego Freeway Use Case 2 Study Route 2 Travel Times.csv | 5,422,264 | 8dba6023…385c077 | `route-2.csv.gz` |
  | San Diego Freeway Use Case 2 Study Route 3 Travel Times.csv | 5,783,123 | 7e9a434e…5ad5d0d | `route-3.csv.gz` |
  | San Diego Freeway Use Case 1 I-8 Westbound Travel Times.csv | 1,169,616 | 94bfa357…2b32c6e | `i8-westbound.csv.gz` |
  | I-66 Westbound 5-minute Travel Times.csv | 3,162,117 | 0958da22…77dff55 | `i66-westbound.csv.gz` |

  They are committed unchanged, compressed with `gzip -n -9`, under
  `.yidam/capabilities/l02/`, so that a calculator can read them. Decompressed, each
  matches the hash above.

## What it establishes

- **The routes** (readme). Three alternative southbound routes, each "starting just south of
  the I-5/I-805 diverge near La Jolla and Del Mar to the US Naval Base in National City, south
  of downtown San Diego": Route 1 via I-5; Route 2 via I-805, I-15 and I-5; Route 3 via I-805,
  SR-163 and I-5.
- **What a value is** (readme). "5-minute time-aggregated travel times", "for each lane and
  aggregated for all lanes", "based on PeMS detector speeds along the route".
- **The columns** (files). DATE, TIME, LATITUDE, LONGITUDE, Mainline_Agg, Mainline_Lane_1 to
  Mainline_Lane_4, Lane_Pts and PCT_Observed. Travel times are in minutes to two decimals;
  overnight values on Route 1 are about 14.4 minutes.
- **Coverage** (files). One row for each of the 288 five-minute slots on every calendar day,
  with no blank aggregate value:

  | Route | Days | From | To | Weekdays |
  |---|---|---|---|---|
  | 1 | 266 | 1 Jan 2009 | 23 Sep 2009 | 190 |
  | 2 | 257 | 1 Jan 2009 | 14 Sep 2009 | 183 |
  | 3 | 274 | 1 Jan 2009 | 1 Oct 2009 | 196 |

  The readme says Routes 1 and 2 run "to part of September" and Route 3 "to the first day of
  October", which the files bear out.
- **How much was observed** (files). PCT_Observed is at least 70% in about 98% of each route's rows;
  about 0.5–0.7% of rows have less than 10% observed.
- **I-8 westbound** (readme and file). "Non-holiday weekdays of 5-minute-aggregated travel times
  derived from PeMS detector data on Westbound I-8 in San Diego, from Lake Murray Boulevard in La
  Mesa, to the interchange with I-5, from November 2008 through February 2009." The file has
  columns DATE, TIME, LATITUDE, LONGITUDE, Travel_Time, obs and Event: 78 weekdays from 3 November
  2008 to 27 February 2009, 288 rows each. The seven weekdays missing in that span are holidays
  and the day after Thanksgiving. The overnight median is 8.63 minutes. Event is None in 20,110
  rows, Weather in 1,726, Incident in 575 and Special Event in 53. Weather marks whole days (six
  of them); incidents mark 6 to 32 slots a day on 43 days.
- **I-66 westbound** (readme and file). "Five-minute travel times calculated on a 26 mile stretch
  of westbound I-66", with columns DATE, TIME, TRAVEL_TIME, LATITUDE, LONGITUDE and LANE_PTS_OBS,
  and CRLF line ends. It holds weekdays only, from 2 January to 30 November 2009: 227 days with
  all 288 slots and a 228th, 30 November, with 159. The nine weekdays missing in that span are
  federal holidays and the day after Thanksgiving. The overnight median is 26.05 minutes.

## What it does not establish

- **How the route travel time was built** from detector speeds: whether it is the sum of
  segment times at one instant or follows a vehicle's trajectory through later slots, and
  whether the time stamp is the slot's start. The report's chapters on data processing were not
  read.
- **Route lengths** and the detector stations used, except I-66's 26 miles. The station
  configuration file was extracted but not read. What I-66's LANE_PTS_OBS counts is not stated.
- **Which days had incidents, weather or special events** on the Use Case 2 routes or I-66. Only
  the I-8 file carries a label. The report sets out how labels were assigned for its three-route
  San Diego use case: outliers first, each checked against web databases for an explanation,
  so that events making no outlier could be missed
  ([SHRP 2 L02 2014](shrp2-l02-2014-establishing-monitoring-programs-reliability.md), p. 79).
  Whether the I-8 labels were made the same way is not stated in what was read. [inference]
- **Spread between drivers.** Each value is an average over detector speeds, not a vehicle's
  travel time.

## What else it holds, unread

The other 21 files: I-66's hourly travel times, the Atlanta and Northern Virginia station
data, the New York City GPS tracks and synthetic travel times, and the Tahoe Bluetooth and
FasTrak data, with their configuration files. The L02 Guidebook, to which the readme refers for
I-66 (p. C3-18), was not read.

## Defects

- **I-66 truncated.** The five-minute file has 65,536 lines with its header, the row limit of
  older spreadsheets, and stops at 13:10 on 30 November 2009, mid-day. [inference, from the count]
- **I-66 dates.** The readme says "March through April of 2009"; the file runs from 2 January to
  30 November 2009.
- **Typing errors in the readme.** "ttravel times", "route_carraigeway"; the third synthetic
  travel-time file is said to be explained in the "L02 Project Handbook", the others in the
  "L02 Guidebook".

## Access constraints

Open, from ROSA P, with no registration.

## Currency

Data from November 2008 to November 2009, deposited in 2016. The freeways, and PeMS's imputation, have changed
since; nothing later was read.
