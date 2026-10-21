#!/usr/bin/env python3
"""Day-to-day percentile spreads against standard deviations, 2008-2009 (SHRP 2 L02 data).

Reads five route travel-time files under .yidam/capabilities/l02/ (three San Diego Use Case 2
routes, I-8 westbound in San Diego and I-66 westbound in Northern Virginia) and writes
$YIDAM_OUT/.yidam/computed/percentile-sd-ratio.yml. For each route and each 5-minute slot it takes the
non-holiday weekdays' travel times as one day-to-day distribution and reports its
mean, standard deviation, 10th, 50th, 80th and 90th percentiles, and the ratios
(P80 - P50) / SD and (P90 - P10) / SD. For a normal distribution these are 0.8416 and 2.5631.

The method is decided in .yidam/decisions/percentile-sd-ratio.yml. Standard library only;
the output is deterministic for a given input tree.
"""

import csv
import datetime as dt
import gzip
import io
import math
import os
import random
import statistics as st

INPUT_DIR = ".yidam/capabilities/l02"
OUTPUT = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed", "percentile-sd-ratio.yml")

MIN_OBSERVED = 50  # the San Diego sensitivity run drops rows with PCT_Observed below this


def observed_enough(r):
    return float(r["PCT_Observed"]) >= MIN_OBSERVED


def no_event(r):
    return r["Event"] == "None"


# key, description, file, travel-time column, sensitivity (label, row filter) or None.
ROUTES = [
    ("route-1", "San Diego Use Case 2 Study Route 1, southbound via I-5", "route-1.csv.gz",
     "Mainline_Agg", ("PCT_Observed below 50 dropped", observed_enough)),
    ("route-2", "San Diego Use Case 2 Study Route 2, southbound via I-805, I-15 and I-5", "route-2.csv.gz",
     "Mainline_Agg", ("PCT_Observed below 50 dropped", observed_enough)),
    ("route-3", "San Diego Use Case 2 Study Route 3, southbound via I-805, SR-163 and I-5", "route-3.csv.gz",
     "Mainline_Agg", ("PCT_Observed below 50 dropped", observed_enough)),
    ("i8-westbound", "San Diego Use Case 1, I-8 westbound, La Mesa to I-5", "i8-westbound.csv.gz",
     "Travel_Time", ("rows whose Event is not None dropped", no_event)),
    ("i66-westbound", "I-66 westbound, Northern Virginia, 26 miles", "i66-westbound.csv.gz",
     "TRAVEL_TIME", None),
]

# US federal holidays falling on weekdays from November 2008 to November 2009.
HOLIDAYS = {
    dt.date(2008, 11, 11),
    dt.date(2008, 11, 27),
    dt.date(2008, 12, 25),
    dt.date(2009, 1, 1),
    dt.date(2009, 1, 19),
    dt.date(2009, 2, 16),
    dt.date(2009, 5, 25),
    dt.date(2009, 7, 3),
    dt.date(2009, 9, 7),
    dt.date(2009, 10, 12),
    dt.date(2009, 11, 11),
    dt.date(2009, 11, 26),
}

SLOTS_PER_DAY = 288  # a day with fewer rows (I-66's last, cut off mid-day) is dropped whole
NORMAL_R80 = 0.8416  # z(0.8)
NORMAL_R9010 = 2.5631  # 2 z(0.9)
NULL_SEED = 20090101
NULL_DRAWS = 2000


def pct(xs, p):
    """Percentile of sorted xs by linear interpolation between order statistics (type 7)."""
    k = (len(xs) - 1) * p
    f = math.floor(k)
    c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)


def slot_minutes(t):
    h, m = t.split(":")[:2]
    return int(h) * 60 + int(m)


def load(name, column, keep=None):
    by_day = {}
    with gzip.open(f"{INPUT_DIR}/{name}", "rb") as raw:
        for r in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8", newline="")):
            d = dt.datetime.strptime(r["DATE"], "%m/%d/%Y").date()
            if d.weekday() >= 5 or d in HOLIDAYS:
                continue
            by_day.setdefault(d, []).append(r)
    cells = {}
    days = set()
    for d, rs in by_day.items():
        if len(rs) < SLOTS_PER_DAY:
            continue
        days.add(d)
        for r in rs:
            if keep is None or keep(r):
                cells.setdefault(slot_minutes(r["TIME"]), []).append(float(r[column]))
    return days, cells


def describe(xs):
    xs = sorted(xs)
    sd = st.stdev(xs)
    p10, p50, p80, p90 = (pct(xs, p) for p in (0.1, 0.5, 0.8, 0.9))
    return {
        "n": len(xs),
        "mean": st.mean(xs),
        "sd": sd,
        "p10": p10,
        "p50": p50,
        "p80": p80,
        "p90": p90,
        "r80": (p80 - p50) / sd if sd > 0 else None,
        "r9010": (p90 - p10) / sd if sd > 0 else None,
        "cv": sd / st.mean(xs),
    }


def spread(values):
    v = sorted(x for x in values if x is not None)
    return {
        "slots": len(v),
        "min": v[0],
        "p10": pct(v, 0.1),
        "median": pct(v, 0.5),
        "p90": pct(v, 0.9),
        "max": v[-1],
    }


def summarise(rows):
    out = {
        "r80_across_slots": spread(r["r80"] for r in rows),
        "r9010_across_slots": spread(r["r9010"] for r in rows),
        "pooled_r80": sum(r["p80"] - r["p50"] for r in rows) / sum(r["sd"] for r in rows),
    }
    bands = [("cv_below_0.05", 0, 0.05), ("cv_0.05_to_0.10", 0.05, 0.10), ("cv_0.10_and_above", 0.10, 99)]
    out["by_cv_band"] = {}
    for label, lo, hi in bands:
        sel = [r for r in rows if lo <= r["cv"] < hi]
        if not sel:
            out["by_cv_band"][label] = {"slots": 0}
            continue
        b = spread(r["r80"] for r in sel)
        b["pooled_r80"] = sum(r["p80"] - r["p50"] for r in sel) / sum(r["sd"] for r in sel)
        out["by_cv_band"][label] = b
    return out


def null_band(n):
    """(P80 - P50)/SD in NULL_DRAWS normal samples of size n: what sampling alone gives."""
    rng = random.Random(NULL_SEED + n)
    rs = []
    for _ in range(NULL_DRAWS):
        xs = sorted(rng.gauss(0.0, 1.0) for _ in range(n))
        rs.append((pct(xs, 0.8) - pct(xs, 0.5)) / st.stdev(xs))
    rs.sort()
    return {"n": n, "draws": NULL_DRAWS, "p5": pct(rs, 0.05), "median": pct(rs, 0.5), "p95": pct(rs, 0.95)}


def fmt(v):
    if v is None:
        return "null"
    if isinstance(v, int):
        return str(v)
    return f"{v:.4f}"


def emit_map(lines, d, indent):
    pad = " " * indent
    for k, v in d.items():
        if isinstance(v, dict):
            lines.append(f"{pad}{k}:")
            emit_map(lines, v, indent + 2)
        else:
            lines.append(f"{pad}{k}: {fmt(v)}")


SLOT_COLUMNS = ["time", "n", "mean", "sd", "p10", "p50", "p80", "p90", "r80", "r9010", "cv"]


def main():
    lines = [
        "# Written by .yidam/capabilities/percentile-sd-ratio.py; method in",
        "# .yidam/decisions/percentile-sd-ratio.yml. Every figure here is computed, not measured",
        "# by a source, and enters the corpus only as [inference].",
        "input_commit: " + os.environ.get("YIDAM_INPUT_COMMIT", ""),
        "source: .yidam/catalog/shrp2-l02-2016-supporting-datasets-san-diego-routes.md",
        "travel_time: minutes, from the column each route names",
        "distribution: one value per complete non-holiday weekday for a fixed 5-minute slot",
        "percentile_rule: linear interpolation between order statistics (type 7)",
        "sd_rule: sample standard deviation, n - 1",
        "holidays_excluded: [" + ", ".join(d.isoformat() for d in sorted(HOLIDAYS)) + "]",
        f"normal_r80: {NORMAL_R80}",
        f"normal_r9010: {NORMAL_R9010}",
        "slot_columns: [" + ", ".join(SLOT_COLUMNS) + "]",
        "routes:",
    ]
    ns = set()
    for key, what, name, column, sensitivity in ROUTES:
        days, cells = load(name, column)
        rows = []
        for m in sorted(cells):
            r = describe(cells[m])
            r["time"] = f"{m // 60:02d}:{m % 60:02d}"
            rows.append(r)
            ns.add(r["n"])
        lines.append(f"  {key}:")
        lines.append(f"    route: {what}")
        lines.append(f"    column: {column}")
        lines.append(f"    days: {len(days)}")
        lines.append(f"    first: {min(days).isoformat()}")
        lines.append(f"    last: {max(days).isoformat()}")
        lines.append("    summary:")
        emit_map(lines, summarise(rows), 6)
        if sensitivity is not None:
            label, keep = sensitivity
            _, cells_s = load(name, column, keep)
            rows_s = [describe(cells_s[m]) for m in sorted(cells_s) if len(cells_s[m]) > 2]
            lines.append(f"    sensitivity: {label}")
            lines.append("    sensitivity_summary:")
            emit_map(lines, summarise(rows_s), 6)
        lines.append("    slots:")
        for r in rows:
            lines.append("      - [" + ", ".join(r["time"] if c == "time" else fmt(r[c]) for c in SLOT_COLUMNS) + "]")
    lines.append("null_band_normal:")
    lines.append(f"  seed_base: {NULL_SEED}")
    lines.append("  bands:")
    for n in sorted(ns):
        b = null_band(n)
        lines.append(f"    - {{n: {b['n']}, draws: {b['draws']}, p5: {fmt(b['p5'])}, median: {fmt(b['median'])}, p95: {fmt(b['p95'])}}}")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
