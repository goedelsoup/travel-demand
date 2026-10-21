#!/usr/bin/env python3
"""Day-to-day percentile spreads against standard deviations, San Diego 2009 (SHRP 2 L02 data).

Reads the three Use Case 2 route files under .yidam/capabilities/l02-san-diego/ and writes
$YIDAM_OUT/.yidam/computed/percentile-sd-ratio.yml. For each route and each 5-minute slot it takes the
non-holiday weekdays' aggregate travel times as one day-to-day distribution and reports its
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

INPUT_DIR = ".yidam/capabilities/l02-san-diego"
OUTPUT = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed", "percentile-sd-ratio.yml")

ROUTES = [
    ("route-1", "I-5", "route-1.csv.gz"),
    ("route-2", "I-805, I-15 and I-5", "route-2.csv.gz"),
    ("route-3", "I-805, SR-163 and I-5", "route-3.csv.gz"),
]

# US federal holidays falling on weekdays in January-October 2009.
HOLIDAYS = {
    dt.date(2009, 1, 1),
    dt.date(2009, 1, 19),
    dt.date(2009, 2, 16),
    dt.date(2009, 5, 25),
    dt.date(2009, 7, 3),
    dt.date(2009, 9, 7),
}

MIN_OBSERVED = 50  # the sensitivity run drops rows with PCT_Observed below this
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
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def load(name, min_observed):
    cells = {}
    days = set()
    with gzip.open(f"{INPUT_DIR}/{name}", "rb") as raw:
        for r in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8", newline="")):
            d = dt.datetime.strptime(r["DATE"], "%m/%d/%Y").date()
            if d.weekday() >= 5 or d in HOLIDAYS:
                continue
            if float(r["PCT_Observed"]) < min_observed:
                continue
            days.add(d)
            cells.setdefault(slot_minutes(r["TIME"]), []).append(float(r["Mainline_Agg"]))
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
        "travel_time: Mainline_Agg, minutes, all lanes",
        "distribution: one value per non-holiday weekday for a fixed 5-minute slot",
        "percentile_rule: linear interpolation between order statistics (type 7)",
        "sd_rule: sample standard deviation, n - 1",
        "holidays_excluded: [" + ", ".join(d.isoformat() for d in sorted(HOLIDAYS)) + "]",
        f"normal_r80: {NORMAL_R80}",
        f"normal_r9010: {NORMAL_R9010}",
        "sensitivity: the same, dropping rows with PCT_Observed below " + str(MIN_OBSERVED),
        "slot_columns: [" + ", ".join(SLOT_COLUMNS) + "]",
        "routes:",
    ]
    ns = set()
    for key, via, name in ROUTES:
        days, cells = load(name, 0)
        rows = []
        for m in sorted(cells):
            r = describe(cells[m])
            r["time"] = f"{m // 60:02d}:{m % 60:02d}"
            rows.append(r)
            ns.add(r["n"])
        _, cells_obs = load(name, MIN_OBSERVED)
        rows_obs = [describe(cells_obs[m]) for m in sorted(cells_obs) if len(cells_obs[m]) > 2]
        lines.append(f"  {key}:")
        lines.append(f"    via: {via}")
        lines.append(f"    days: {len(days)}")
        lines.append(f"    first: {min(days).isoformat()}")
        lines.append(f"    last: {max(days).isoformat()}")
        lines.append("    summary:")
        emit_map(lines, summarise(rows), 6)
        lines.append("    sensitivity_summary:")
        emit_map(lines, summarise(rows_obs), 6)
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
