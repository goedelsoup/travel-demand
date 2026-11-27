---
name: MTC 1990 Bay Area work mode choice data, as distributed with Larch (MTCwork.csv.gz)
description: "The estimation file behind Koppelman and Bhat's work-trip mode choice models: 22,033 available-alternative rows for 5,029 San Francisco Bay Area home-to-work trips from MTC's 1990 survey, with the variable names of the course's LIMDEP command file. It reproduces Table 5-1's availabilities, shares and mean times and costs, and refitting Model 17W on it returns Table 6-13's log-likelihood, −3444.185, and every coefficient and t-statistic. Refitting Model 26W, the nested logit, returns Table 9-3's log-likelihood, −3440.601, and all 28 of its estimates to the printed precision, except the bike income coefficient, which comes out at −0.0097 where the table prints −0.0970. Motorized and bike total time is in-vehicle plus out-of-vehicle time. The work-zone employment density the coefficients multiply has mean 79.3, median 24.0 and maximum 1,068 over the 5,029 workers, and 431 on average for the 613 who work in the core CBD — far below what employees per square mile would be, so the course's printed unit cannot be the scale of the variable. The file states no units. Its workers have a median household income of 55.0 thousand 1990 dollars and a median of 1.00 vehicle a worker, and 28.9% work in a CBD zone; the work zone is the column named `hmzone`, the two zone columns being swapped against their names. It prices driving at about 9 cents a mile plus a charge by work zone, gives shared ride 2 half and shared ride 3+ 1/3.5 of drive alone's cost, and 5.0 and 7.0 more minutes in the vehicle with the same out-of-vehicle time, which is a median 3.0 minutes driving alone; bikes cover a median 10.8 miles an hour in the vehicle. The 161 who chose shared ride 3+ record a mean occupancy of 3.90."
type: dataset
obtained: true
retrieved: 2026-11-10
ttl_days: 3650
location:
  - kind: url
    value: https://raw.githubusercontent.com/jpn--/larch/master/larch/data_warehouse/MTCwork.csv.gz
    description: the file in Larch's data warehouse, last changed in Larch commit c5070d2 (8 January 2019), read at master f3d932a (downloaded; read in full by program on 2026-10-26, and again, with the same sha256, on 2026-11-10 for the Model 26W refit)
---

# MTC 1990 work mode choice data, as distributed with Larch

## What it is

A comma-separated file that Jeffrey Newman's Larch, a discrete choice estimation package,
ships as example data for the Koppelman and Bhat course,
[Koppelman and Bhat 2006](koppelman-bhat-2006-self-instructing-course-mode-choice.md). One row
per available alternative per worker: alternatives 1–6 are drive alone, shared ride 2, shared
ride 3+, transit, bike and walk, as in the course. No data dictionary, unit or provenance note
came with it in what was read.

## What was read

The gzipped file, 375,578 bytes, sha256
f773164b063f34e1725b738b99fd68e0cdf8941ada76d423d13432cbaae68b83; decompressed, 2,647,746
bytes, sha256 5ab2829f55e439d869a4e3c036106a9bdbbb423434e62082a6827ba57dfcf4ae. Read in full
by a script, not committed: no calculator here reads it.

## What it establishes

- **It is the course's estimation file** [verified]. 22,033 rows for 5,029 cases, the
  `nobs = 22033` of the course's LIMDEP command file (Figure A.3, p. 235), with the same
  variable names in lower case: `ivtt`, `ovtt`, `tottime`, `totcost`, `dist`, `rspopden`,
  `rsempden`, `wkpopden`, `wkempden`, `wkccbd`, `wknccbd`, `vehbywrk`, `hhinc` and the rest.
  Its availabilities and shares match Table 5-1 (p. 73) exactly, and its mean in-vehicle and
  out-of-vehicle times and costs to within 0.2 minutes and 1 cent.
- **Model 17W reproduces from it** [verified]. A multinomial logit with Table 6-13's
  specification — cost over income, `tottime` for the motorized and for the non-motorized modes,
  `ovtt / dist` for the motorized modes, income on transit, bike and walk, vehicles per worker
  with one term for both shared rides, a CBD dummy, `wkempden`, and constants, drive alone the
  base throughout — converges at −3444.185, Table 6-13's value, and returns each of its
  coefficients and t-statistics to the printed precision. The CBD dummy that does so is
  `wkccbd + wknccbd`, core and non-core CBD together; `wkccbd` alone gives −3456.491.
- **Time** [verified]. `tottime` equals `ivtt + ovtt` on every drive-alone, shared-ride,
  transit and bike row. Bike averages 28.0 minutes in-vehicle and 3.7 out-of-vehicle, 31.7 in
  all. Walk rows carry `ivtt` and `ovtt` of zero and a `tottime` averaging 48.7 minutes, which
  Table 5-1 prints as walk's out-of-vehicle time, 49.0. `dist` averages 11.73 over the cases.
- **Work-zone employment density** [verified]. Over the 5,029 workers `wkempden` has mean 79.3,
  standard deviation 166.4, median 24.0, minimum 0.00 and maximum 1,068.0; its 10th, 25th, 75th,
  90th and 99th percentiles are 6.6, 13.3, 46.2, 171.4 and 764.2. 14.6% of workers have a value
  above 100 and 0.1% above 1,000. The 613 workers whose zone is in the core CBD (`wkccbd`) average
  430.7; the 841 in the non-core CBD (`wknccbd`) average 60.5. Residence-zone population and
  employment densities average 22.6 and 35.3, and work-zone population density 57.2.
- **What scale that is** [inference]. Read as employees per square mile, the core of San
  Francisco's CBD would average 431 jobs a square mile, under one job an acre, and the median
  Bay Area workplace 24, one job in every 27 acres. The numbers fit employees per acre (431 an
  acre is about 276,000 a square mile) or thousands of employees per square mile; which one is
  not stated in this file or in the course. The file's data dictionaries, read later, state it:
  employment per commercial/industrial acre, net of the zone's other land
  ([data dictionaries](koppelman-bhat-2004-mtc-work-1990-data-dictionaries.md)). [verified]

- **Model 26W reproduces from it** [verified]. A nested logit with 17W's utilities, drive
  alone the base, nested root → {motorized → {drive alone, transit, shared ride → {SR2, SR3+}},
  bike, walk}, each nest's logsum parameter on the scale of the root, converges at −3440.601,
  Table 9-3's value. Each of its 28 estimates matches the printed value to the printed
  precision except bike income, below. The motorized nest is 0.7253 and the shared-ride nest
  0.2420, Table 9-3's 0.725 and 0.242, so 0.242 is on the root's scale, not a ratio to the
  motorized nest's (that ratio is 0.334).
  - **Bike income** is −0.009696, so Table 9-3's −0.0970 is a misprint for −0.0097. [verified]
  - **Shared-ride employment density** is two free estimates, 0.001361 and 0.001393, which
    both round to the printed 0.0014. Constraining them to one value gives −3440.629, not the
    printed −3440.601, so the two equal entries are rounding, not a constraint. [verified]
  - **t-statistics** are not all reproduced. With standard errors from the inverse numerical
    Hessian, bike income's t is −1.86. From the outer product of the gradients (BHHH) it is
    −2.19, near the printed −2.2, which fits −0.0097 and not a value ten times larger. Neither
    estimator returns every printed t: cost by income gives −3.31 by the first and −4.00 by
    the second, where −3.3 is printed, and motorized time −3.84 and −3.92, where −4.4 is
    printed. Which variance estimator the course used for its nested logits is not stated.
    [open]
  Refitted 2026-11-10 by a script with numpy and scipy, by BFGS from 17W's estimates, on the
  file of the hash above; the script is not committed, because no calculator here reads it.

- **The workers** [verified]. Read again by a script on 2026-11-10, one row per case. Household
  income, `hhinc`, takes fifteen values, 3.0 to 145.0, which read as bracket midpoints in
  thousands of 1990 dollars, the unit the course prints [inference]: median 55.0, mean 58.5,
  10th and 90th percentiles 22.5 and 112.5. Vehicles a worker, `vehbywrk`, has median 1.00,
  mean 1.33 and 10th and 90th percentiles 0.50 and 2.00; 160 workers (3.2%) have none, and
  2,387 (47.5%) exactly one. 613 workers (12.2%) work in a core CBD zone (`wkccbd`) and 841
  (16.7%) in a non-core one (`wknccbd`), 1,454 (28.9%) in either, which is the CBD term
  Models 17W and 26W carry. Home-to-work distance, `dist`, has median 7.67 and mean 11.73,
  in miles by the course's Table 5-1 [inference]. Chosen shares: drive alone 72.3%, shared
  ride 2 10.3%, shared ride 3+ 3.2%, transit 9.9%, bike 1.0%, walk 3.3%.
- **Car cost** [verified]. Drive-alone `totcost` has median 97.1 and mean 176.4; divided by
  `dist`, median 9.79 and 10th to 25th percentiles 8.93 to 9.14. For the 3,476 drive-alone
  rows whose work zone is in neither CBD, least squares gives 9.19 × `dist` + 6.2, and cost
  less 9 × `dist` has a median of 0.9 and an interquartile range of −1.8 to 2.8. Core-CBD rows
  give 16.18 × `dist` + 388, and non-core 10.81 × `dist` + 25.7. So the file prices driving at
  about 9 cents a mile, in 1990 cents, with a charge by work zone added that is large in the
  core CBD — parking, by the look of it, though the file names no component [inference].
- **Shared-ride cost** [verified]. On 4,553 of the 4,755 cases with drive alone available,
  shared ride 2's `totcost` is drive alone's divided by 2.00, and on 4,318 shared ride 3+'s is
  drive alone's divided by 3.50, the rest within a few hundredths. So whoever built the file
  divided a car's cost among 2 riders and among 3.5, taking 3.5 as the occupancy of a shared
  ride of three or more; no source read says so. [inference]
- **Recorded occupancy** [verified]. `vocc` is 1 for every chosen drive alone, 2 for every
  chosen shared ride 2, and for the 161 who chose shared ride 3+ it is 3 for 100, 4 for 28, 5
  for 15, 6 for 5, 7 and 8 for 2 each, and 9 for 9: mean 3.90, median 3, and mean 3.60 if the
  nines are left out. That 9 is a top code for nine or more is a guess the file cannot check. [inference]
- **Shared-ride time** [verified]. Shared ride 2's in-vehicle time exceeds drive alone's by
  5.0 minutes on 3,342 cases (median 5.0, mean 4.8), and shared ride 3+'s by 7.0 on 3,273
  (median 7.0, mean 6.5; 105 cases have it faster, 52 of them by 8.0, an HOV lane by the look
  of it [inference]). Both shared rides carry exactly drive alone's out-of-vehicle time on
  every case where drive alone is available.
- **Out-of-vehicle time driving** [verified]. Drive-alone `ovtt` runs 2.0 to 10.0 minutes in
  half-minute steps, median 3.0, mean 3.75, and 2.0 for 1,911 of 4,755. It does not grow with
  distance (correlation −0.01) and does with the work zone: median 2.0 outside the CBDs, 4.5 in
  the non-core CBD and 7.5 in the core.
- **Bike and walk speed** [verified]. Over the 1,738 bike rows, `dist` over in-vehicle time is
  a median 10.8 miles an hour (mean 10.4), and over total time 9.3 (mean 8.9); bike is
  available only to 11.99 miles. Over the 1,479 walk rows, `dist` over `tottime` is a median
  2.78 miles an hour; walk is available only to 4.00 miles. Drive alone's `dist` over
  in-vehicle time is a median 30.2.
- **Transit fare** [verified]. Transit `totcost` runs 55 to 500, median 100.
- **Which zone column is the workplace** [verified]. The work-zone attributes `wkempden`,
  `wkpopden`, `wkccbd` and `wknccbd` are constant within each value of `hmzone` (913 zones, none
  with two values) and vary within 832 of the 973 values of `wkzone`. The residence attributes
  `rsempden` and `rspopden` are constant within `wkzone` and vary within `hmzone`. So the two
  zone columns are swapped against their names, and the workplace is `hmzone`. [inference]
  Counted that way, 30 work zones are core CBD and 183 non-core CBD. [verified]

## What it does not establish

The unit of any density variable. Which of the costs are operating cost, parking or tolls, and
who chose the 3.5, the 5 and the 7 minutes, or the out-of-vehicle times. Who prepared the file from MTC's survey and skims, and when.
The course's other nested logits, 23W to 31W, which were not refitted here.

## Defects

- **Swapped zone columns.** `hmzone` carries the work zone's attributes and `wkzone` the
  residence's, as set out above; a reader keying work-zone density or CBD status by `wkzone`
  gets 973 "zones" of mixed values. Per-worker figures are unaffected.

## Access constraints

None found: distributed openly in Larch's public repository. No licence statement specific to
the data was read.

## Currency

The data are from 1990. Whether Larch's copy is byte-identical to what Koppelman and Bhat
distributed with the course is not known; that it reproduces their Table 6-13 exactly is.
