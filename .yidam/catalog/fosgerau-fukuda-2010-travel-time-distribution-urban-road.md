---
name: "Fosgerau & Fukuda 2010 — Valuing travel time variability: characteristics of the travel time distribution on an urban road (MPRA preprint)"
description: "Minute-by-minute travel times on four consecutive links of Frederikssundsvej, a radial road into Copenhagen, on weekdays 6 a.m.–10 p.m., 16 January–8 May 2007. Once the time-of-day mean is subtracted and the result divided by the time-of-day interquartile range, the travel time distribution is roughly the same at every time of day. That standardized distribution is strongly right-skewed and fat-tailed: a stable distribution fits its body (stability α 1.11–1.16 on single links, 1.3 on the whole road; skewness β 0.88–1.00), but puts too much weight in the extreme right tail. A stable distribution with α below 2 has no finite variance, so the authors measure spread by the interquartile range, not the standard deviation. Table 2 gives each link's mean, standard deviation and quartiles, pooled over the day. The preprint of 7 August 2010 was read in full; the journal version was not read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://mpra.ub.uni-muenchen.de/24330/
    description: MPRA Paper No. 24330, the RePEc archive page (read)
  - kind: url
    value: https://mpra.ub.uni-muenchen.de/24330/1/MPRA_paper_24330.pdf
    description: the preprint PDF, 35 pages (read)
---

# Fosgerau & Fukuda 2010

## What it is

Mogens Fosgerau (Technical University of Denmark) and Daisuke Fukuda (Tokyo Institute of
Technology), *Valuing travel time variability: Characteristics of the travel time distribution
on an urban road*, MPRA Paper No. 24330, posted 11 August 2010. The PDF is a preprint marked
as submitted to *Transportation Research Part C* on 7 August 2010. A later version is reported
to have appeared in that journal (vol. 24, 2012, pp. 83–101); that citation was not checked,
and that version was not read. Results here are from the preprint and may differ from the
published paper.

The paper tests two assumptions of the Fosgerau and Karlström (2010) scheduling model of the
value of travel time variability. The first is that standardized travel time has the same
distribution at every time of day. The second, which makes adding links easy, is that it
follows a stable distribution.

## What was read

The preprint PDF: 35 pages, 1,522,363 bytes, sha256 914e8d8a217a8c0efb1a22474af3fcf34a2444a40ba27e9d48c6cf65e5eb3bee.
It was read in full from extracted text: sections 1–7, Tables 1–3 and the figure captions. The
figures are images; only their captions and the text describing them were read.

## What it establishes

- **Data** (section 4, Table 1). Licence-plate matching cameras of the Danish Road
  Directorate's TRIM system recorded the average travel time each minute on four consecutive
  links of Frederikssundsvej (11.263 km in total), toward Copenhagen. The data cover weekdays
  between 6 a.m. and 10 p.m., 16 January to 8 May 2007. There are 54,462–60,669 observations
  per link, and 24,271 for traffic over all four links ("link 5").
- **Summary statistics, minutes** (Table 2), pooled over all times of day:

  | Link | Mean | S.D. | Min. | Lower quartile | Median | Upper quartile | Max. |
  |---|---|---|---|---|---|---|---|
  | 1 | 2.967 | 0.957 | 0.98 | 2.49 | 2.69 | 3.14 | 24.6 |
  | 2 | 4.854 | 2.395 | 1.55 | 3.45 | 3.94 | 5.22 | 27.4 |
  | 3 | 3.037 | 1.074 | 0.1 | 2.38 | 2.66 | 3.3 | 19.5 |
  | 4 | 4.442 | 1.967 | 1.4 | 3.16 | 3.84 | 5.05 | 28.59 |
  | 5 (all four) | 15.399 | 4.543 | 8.76 | 12.15 | 13.83 | 17.67 | 47.5 |

- **Scale measured by the interquartile range** (sections 2 and 3.2). The authors standardize
  travel time as (T − mean)/IQR at each time of day. They do not use the standard deviation,
  because stable distributions "do not have a second moment in general". The empirical
  distribution does have a variance, since observed travel times are bounded (footnote 3).
- **Mean and spread move together** (5.1, Figures 2–3). The mean and the IQR both vary over
  the day and are positively correlated. The IQR rises more slowly than the mean, and peaks at
  about the same time.
- **Shape roughly independent of time of day** (5.2, 6.1, Figure 4). The 10%–90% quantile
  contours of standardized travel time are "roughly horizontal" across the day. They are least
  even at the highest quantiles, which the authors attribute to a few large incidents.
- **Stable fit** (5.3, 6.2, Table 3):

  | Link | α | β | γ | δ |
  |---|---|---|---|---|
  | 1 | 1.1585 | 0.8824 | 0.3265 | −0.528 |
  | 2 | 1.113 | 0.9089 | 0.2825 | −0.5181 |
  | 3 | 1.1385 | 0.9172 | 0.3153 | −0.484 |
  | 4 | 1.118 | 0.99 | 0.3043 | −0.4762 |
  | 5 | 1.3 | 1 | 0.3049 | −0.3785 |

  All α are significantly below 2 (the normal) and above 1, closer to the Cauchy than to the
  normal. All β are near 1, the maximum right skew. The fit is good around the mode. In the
  extreme right tail the data are thinner than the stable fit (Figures 6–7, Q–Q plots), so the
  fit "will predict too high probability of outrageously high travel times".
- **Mean lateness under three assumptions** (5.4, 6.3, Figure 8). Mean lateness in
  standardized units, H, depends on which distribution is assumed. On link 1 at η/λ = 0.5, H
  under a normal is 0.538, about 1.54 times the empirical value. At η/λ = 0.05 it is 0.140,
  below the empirical value. H under the stable fit is "notably larger" than the empirical. If
  the stable distribution is truncated so that travellers ignore the top 0.1%–1% of travel
  times, H comes close to the empirical values.
- **Adding links** (6.4, 7). α is similar across the four links, and standardized travel
  times on consecutive links look about independent (Figure 9). The authors judge a route's
  distribution can be built by convolving its links, "for practical purposes".

## What it does not establish

- **Percentiles beyond the quartiles.** No 80th or 90th percentile is tabulated. Figure 4 shows
  the 10%–90% contours only as an image, and they are standardized by the IQR.
- **Day-to-day variability at a given time of day, in standard deviations.** Table 2 pools all
  times of day, so its standard deviations include the systematic rise and fall of the mean
  across the day, as well as variation from one day to the next. The time-of-day spread is
  given only as IQR curves in figures.
- **Any value of reliability.** It computes the shape factor H, not a money value. There is no
  behavioural data in the paper.
- **Other roads.** It covers one urban radial road in Copenhagen, in one direction, in 2007.

## What else it holds, unread

The figures, as images: the mean and IQR curves over the day (Figure 2), the quantile contours
(Figure 4), the fitted densities (Figure 5), the P–P and Q–Q plots (Figures 6–7) and the H
curves (Figure 8). Also the journal version.

## Defects

- **The likelihood-ratio test is misreported.** The text says equality of α with the
  four-link mean "is rejected even at the 0.1% significance level (< χ² = 10.83), except for
  link 2". Table 3 shows the reverse. Only link 2's statistic (14.2) exceeds 10.83; links 1,
  3 and 4 give 9.43, 0.823 and 8.4.
- **Wrong cross-reference.** Section 5.4 says the stable parameters are "shown in Figure 3".
  They are in Table 3.
- **Typing errors.** "Figurs", "bacause", "an average average", and "Contril" for "Control" in
  the references.

## Access constraints

None: the preprint is open on MPRA. The journal version is behind the publisher's paywall.
That is an inference from where it is published, not checked.

## Currency

The data are from 2007 and the preprint from 2010. Newer Copenhagen data and later work by the
same authors exist and were not read.
