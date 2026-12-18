#!/usr/bin/env python3
"""Frozen analysis for Dynasties Phase 1. Reads data/results.json (built by
build_dataset.py from official extracts) and writes analysis/analysis_results.json
plus CSV tables. Every number derives from the frozen dataset; seed fixed."""
import csv, json, math, random
from collections import defaultdict, Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "analysis"
SEED = 20261218
random.seed(SEED)

D = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
MEDALS = D["medals"]; PARTS = D["participants"]; SCORES = D["scores"]
YEARS = list(range(2015, 2026))
WEIGHTS = {"321": {1: 3, 2: 2, 3: 1}, "531": {1: 5, 2: 3, 3: 1}, "gold": {1: 1, 2: 0, 3: 0}}

def points(m, scheme="321"):
    return WEIGHTS[scheme][m["rank"]]

def hhi(shares):
    return sum(s * s for s in shares)

def gini(values):
    xs = sorted(values)
    n = len(xs)
    if n == 0 or sum(xs) == 0:
        return 0.0
    cum = sum((i + 1) * x for i, x in enumerate(xs))
    return (2 * cum) / (n * sum(xs)) - (n + 1) / n

def spearman(xs, ys):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = ranks(xs), ranks(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else 0.0

def boot_spearman_ci(xs, ys, reps=2000):
    pairs = list(zip(xs, ys))
    vals = []
    for _ in range(reps):
        sample = [random.choice(pairs) for _ in pairs]
        if len({p[0] for p in sample}) < 3:
            continue
        vals.append(spearman([p[0] for p in sample], [p[1] for p in sample]))
    vals.sort()
    return [vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals))]]

def ols_slope(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    den = sum((x - mx) ** 2 for x in xs)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den if den else 0.0

def year_medals(year, include_meta=True):
    return [m for m in MEDALS if m["year"] == year and (include_meta or not m["is_meta"])]

def concentration(year, unit="entry", scheme="321", include_meta=True):
    ms = year_medals(year, include_meta)
    pts = Counter()
    for m in ms:
        pts[m[unit]] += points(m, scheme)
    total = sum(pts.values())
    shares = sorted((v / total for v in pts.values()), reverse=True) if total else []
    eligible = [p for p in PARTS if p["year"] == year and p["medal_eligible"]]
    units = sorted({p[unit] for p in eligible})
    gini_vals = [pts.get(u, 0) for u in units]
    return {
        "year": year, "unit": unit, "scheme": scheme, "include_meta": include_meta,
        "n_categories": len({m["category"] for m in ms}),
        "n_medals": len(ms), "total_points": total,
        "n_medalists": len(pts),
        "hhi": round(hhi(shares), 4) if shares else None,
        "hhi_normalized": round((hhi(shares) - 1 / len(shares)) / (1 - 1 / len(shares)), 4)
        if len(shares) > 1 else None,
        "gini_participants": round(gini(gini_vals), 4),
        "top1_share": round(shares[0], 4) if shares else None,
        "top3_share": round(sum(shares[:3]), 4) if shares else None,
        "leader": max(pts, key=pts.get) if pts else None,
        "leader_points": max(pts.values()) if pts else None,
    }

def score_hhi(year):
    rows = [s for s in SCORES if s["year"] == year and s["category"] == "Overall"
            and not (s["hors_concours"] or s["inactive"] or s["meta_verifier"])]
    if not rows:
        return {"year": year, "score_hhi": None, "n_scored": 0, "note": "no Overall score row in official extract"}
    pos = {s["entry"]: max(s["score"], 0) for s in rows}
    total = sum(pos.values())
    shares = sorted((v / total for v in pos.values() if v > 0), reverse=True)
    fam = Counter()
    for s in rows:
        fam[s["family"]] += max(s["score"], 0)
    fshares = sorted((v / total for v in fam.values() if v > 0), reverse=True)
    return {"year": year, "score_hhi": round(hhi(shares), 4),
            "score_hhi_family": round(hhi(fshares), 4),
            "score_top1_share": round(shares[0], 4), "n_scored": len(rows)}

def family_champions(year, unit="entry"):
    """harmonized family -> set of champion units (max 3/2/1 points in family-year)."""
    by_fam = defaultdict(Counter)
    for m in year_medals(year):
        by_fam[m["harmonized"]][m[unit]] += points(m)
    out = {}
    for fam, cnt in by_fam.items():
        best = max(cnt.values())
        out[fam] = {u for u, v in cnt.items() if v == best}
    return out

def medalist_set(year, unit="entry"):
    return {m[unit] for m in year_medals(year)}

def turnover():
    rows = []
    first_part = {}
    for p in PARTS:
        if p["medal_eligible"]:
            u = p["entry"]
            if u not in first_part or p["year"] < first_part[u]:
                first_part[u] = p["year"]
    for t in YEARS[1:]:
        cur, prev = medalist_set(t), medalist_set(t - 1)
        cur_f, prev_f = medalist_set(t, "family"), medalist_set(t - 1, "family")
        ch_cur, ch_prev = family_champions(t), family_champions(t - 1)
        fams = sorted(set(ch_cur) & set(ch_prev))
        retained = sum(1 for f in fams if ch_cur[f] & ch_prev[f])
        jac = []
        for f in fams:
            a = {m["entry"] for m in year_medals(t) if m["harmonized"] == f}
            b = {m["entry"] for m in year_medals(t - 1) if m["harmonized"] == f}
            jac.append(len(a & b) / len(a | b))
        ov_cur = [m["entry"] for m in MEDALS if m["year"] == t and m["harmonized"] == "Overall" and m["rank"] == 1]
        ov_prev = [m["entry"] for m in MEDALS if m["year"] == t - 1 and m["harmonized"] == "Overall" and m["rank"] == 1]
        ov_cur_f = [m["family"] for m in MEDALS if m["year"] == t and m["harmonized"] == "Overall" and m["rank"] == 1]
        ov_prev_f = [m["family"] for m in MEDALS if m["year"] == t - 1 and m["harmonized"] == "Overall" and m["rank"] == 1]
        entrants = [u for u in cur if first_part.get(u) == t]
        rows.append({
            "year": t,
            "overall_champion_retained_entry": bool(ov_cur and ov_prev and ov_cur[0] == ov_prev[0]),
            "overall_champion_retained_family": bool(ov_cur_f and ov_prev_f and ov_cur_f[0] == ov_prev_f[0]),
            "family_champion_retention_rate": round(retained / len(fams), 4) if fams else None,
            "families_compared": len(fams),
            "podium_jaccard_mean": round(sum(jac) / len(jac), 4) if jac else None,
            "new_podium_rate_entry": round(len(cur - prev) / len(cur), 4),
            "new_podium_rate_family": round(len(cur_f - prev_f) / len(cur_f), 4),
            "entrant_medal_rate_entry": round(len(entrants) / len(cur), 4),
            "n_medalists": len(cur), "n_new_podium": len(cur - prev),
            "n_entrant_medalists": len(entrants),
        })
    return rows

def persistence(unit="entry"):
    medal_years = defaultdict(set)
    for m in MEDALS:
        medal_years[m[unit]].add(m["year"])
    trans = {}
    for k in (1, 2, 3):
        num = den = 0
        for u, ys in medal_years.items():
            for y in ys:
                if y + k <= 2025:
                    den += 1
                    if y + k in ys:
                        num += 1
        trans[f"p_medal_t+{k}_given_medal_t"] = round(num / den, 4) if den else None
        trans[f"n_t+{k}"] = den
    # spells: end after 2 consecutive non-medal editions
    spells = []
    for u, ys in sorted(medal_years.items()):
        ys = sorted(ys)
        start = prev = ys[0]
        for y in ys[1:]:
            if y - prev >= 3:  # >=2 missed editions -> new spell
                spells.append((u, start, prev))
                start = y
            prev = y
        spells.append((u, start, prev))
    spell_rows = []
    for u, s, e in spells:
        duration = e - s + 1
        observed_end = e + 2 <= 2025  # two non-medal editions observed after e
        spell_rows.append({"unit": u, "start": s, "last_medal": e,
                           "duration": duration, "event_observed": observed_end})
    km = []
    maxd = max(r["duration"] for r in spell_rows)
    surv = 1.0
    for d in range(1, maxd + 1):
        at_risk = sum(1 for r in spell_rows if r["duration"] >= d)
        events = sum(1 for r in spell_rows if r["duration"] == d and r["event_observed"])
        hazard = events / at_risk if at_risk else 0.0
        surv *= (1 - hazard)
        km.append({"duration": d, "at_risk": at_risk, "events": events,
                   "hazard": round(hazard, 4), "survival": round(surv, 4)})
    return {"unit": unit, "transitions": trans, "n_spells": len(spell_rows),
            "spells": spell_rows, "kaplan_meier": km}

def dynasty(unit="entry"):
    medal_years = defaultdict(set); golds = Counter(); medals_n = Counter()
    pts = Counter(); overall_golds = Counter()
    for m in MEDALS:
        u = m[unit]
        medal_years[u].add(m["year"]); medals_n[u] += 1; pts[u] += points(m)
        if m["rank"] == 1:
            golds[u] += 1
            if m["harmonized"] == "Overall":
                overall_golds[u] += 1
    # champion streaks per harmonized family
    streaks = defaultdict(int)
    fams = sorted({m["harmonized"] for m in MEDALS})
    for fam in fams:
        run = defaultdict(int)
        for y in YEARS:
            champs = family_champions(y, unit).get(fam, set())
            for u in list(run):
                if u not in champs:
                    run[u] = 0
            for u in champs:
                run[u] += 1
                streaks[u] = max(streaks[u], run[u])
    rows = []
    for u in sorted(medal_years, key=lambda x: -pts[x]):
        gate = len(medal_years[u]) >= 5 or streaks[u] >= 3
        rows.append({"unit": u, "medal_years": len(medal_years[u]),
                     "years": sorted(medal_years[u]), "medals": medals_n[u],
                     "golds": golds[u], "overall_golds": overall_golds[u],
                     "points_321": pts[u], "max_champion_streak": streaks[u],
                     "dynasty_gate": gate})
    return rows

def technique_shares(include_meta=True):
    per_year = {}
    for y in YEARS:
        pts = Counter(); total = 0
        for m in year_medals(y, include_meta):
            pts[m["technique"]] += points(m); total += points(m)
        per_year[y] = {k: round(v / total, 4) for k, v in sorted(pts.items())}
    periods = {"2015-2016": [2015, 2016], "2017-2019": [2017, 2018, 2019],
               "2020-2022": [2020, 2021, 2022], "2023-2025": [2023, 2024, 2025]}
    per_period = {}
    for name, ys in periods.items():
        pts = Counter(); total = 0
        for y in ys:
            for m in year_medals(y, include_meta):
                pts[m["technique"]] += points(m); total += points(m)
        per_period[name] = {k: round(v / total, 4) for k, v in sorted(pts.items())}
    techs = sorted({m["technique"] for m in MEDALS})
    shift = {t: round(per_period["2023-2025"].get(t, 0) - per_period["2017-2019"].get(t, 0), 4)
             for t in techs}
    return {"per_year": {str(k): v for k, v in per_year.items()},
            "per_period": per_period, "shift_2023_25_minus_2017_19": shift}

def category_stats():
    rows = []
    for fam in sorted({m["harmonized"] for m in MEDALS}):
        ys = sorted({m["year"] for m in MEDALS if m["harmonized"] == fam})
        champs = []
        for y in ys:
            champs.append(family_champions(y).get(fam, set()))
        retained = sum(1 for a, b in zip(champs, champs[1:]) if a & b)
        distinct_champs = sorted(set().union(*champs)) if champs else []
        pts = Counter()
        for m in MEDALS:
            if m["harmonized"] == fam:
                pts[m["family"]] += points(m)
        total = sum(pts.values())
        rows.append({"family": fam, "years": ys, "n_years": len(ys),
                     "distinct_champions_entry": distinct_champs,
                     "champion_retention_rate": round(retained / (len(ys) - 1), 4) if len(ys) > 1 else None,
                     "top_family_pooled": max(pts, key=pts.get),
                     "top_family_share_pooled": round(max(pts.values()) / total, 4),
                     "is_meta": fam in {"FalsificationOverall", "Overall", "JavaOverall"}})
    return rows

def trend_block(unit, scheme, include_meta, years):
    rows = [concentration(y, unit, scheme, include_meta) for y in years]
    xs = [r["year"] for r in rows]; ys = [r["hhi"] for r in rows]
    rho = spearman(xs, ys)
    return {"unit": unit, "scheme": scheme, "include_meta": include_meta,
            "years": years, "hhi": ys, "spearman_rho": round(rho, 4),
            "bootstrap_ci95": [round(v, 4) for v in boot_spearman_ci(xs, ys)],
            "ols_slope_per_year": round(ols_slope(xs, ys), 5)}

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    conc = {}
    for unit in ("entry", "family"):
        for scheme in ("321", "531", "gold"):
            for meta in (True, False):
                key = f"{unit}_{scheme}_{'meta' if meta else 'nometa'}"
                conc[key] = [concentration(y, unit, scheme, meta) for y in YEARS]
    trends = {}
    for unit in ("entry", "family"):
        for scheme in ("321", "531", "gold"):
            for meta in (True, False):
                for label, years in (("2015-2025", YEARS), ("2017-2025", list(range(2017, 2026)))):
                    key = f"{unit}_{scheme}_{'meta' if meta else 'nometa'}_{label}"
                    trends[key] = trend_block(unit, scheme, meta, years)
    sh = [score_hhi(y) for y in YEARS]
    medal_hhi = {r["year"]: r["hhi"] for r in conc["entry_321_meta"]}
    pairs = [(r["year"], r["score_hhi"], medal_hhi[r["year"]]) for r in sh if r["score_hhi"] is not None]
    score_corr = round(spearman([p[1] for p in pairs], [p[2] for p in pairs]), 4)

    dyn_e = dynasty("entry"); dyn_f = dynasty("family")
    fam_gate = {r["unit"]: r for r in dyn_f}
    verdicts = []
    for r in dyn_e:
        fam = next(m["family"] for m in MEDALS if m["entry"] == r["unit"])
        fr = fam_gate.get(fam)
        if r["dynasty_gate"] or (fr and fr["dynasty_gate"]):
            verdicts.append({"entry": r["unit"], "family": fam,
                             "entry_gate": r["dynasty_gate"],
                             "family_gate": bool(fr and fr["dynasty_gate"]),
                             "dynasty_confirmed": bool(r["dynasty_gate"] and fr and fr["dynasty_gate"]),
                             "entry_medal_years": r["medal_years"],
                             "family_medal_years": fr["medal_years"] if fr else None,
                             "entry_streak": r["max_champion_streak"],
                             "family_streak": fr["max_champion_streak"] if fr else None})
    # concentration trend gate: |rho|>=0.5 and CI excludes 0 under >=2 weightings
    gate_hits = []
    for scheme in ("321", "531", "gold"):
        t = trends[f"entry_{scheme}_meta_2015-2025"]
        ci = t["bootstrap_ci95"]
        if abs(t["spearman_rho"]) >= 0.5 and (ci[0] > 0 or ci[1] < 0):
            gate_hits.append(scheme)
    tech = technique_shares(True); tech_nm = technique_shares(False)

    results = {
        "coverage": {
            "years": YEARS, "n_medals": len(MEDALS),
            "categories_per_year": {str(y): len({m["category"] for m in year_medals(y)}) for y in YEARS},
            "ranked_participants_per_year": {str(y): sum(1 for p in PARTS if p["year"] == y and p["medal_eligible"]) for y in YEARS},
            "listed_participants_per_year": {str(y): sum(1 for p in PARTS if p["year"] == y) for y in YEARS},
            "distinct_medalist_entries": len({m["entry"] for m in MEDALS}),
            "distinct_medalist_families": len({m["family"] for m in MEDALS}),
            "score_hhi_missing_years": [r["year"] for r in sh if r["score_hhi"] is None],
        },
        "concentration": conc, "trends": trends,
        "score_hhi": sh, "score_vs_medal_hhi_spearman": score_corr,
        "turnover": turnover(),
        "persistence_entry": persistence("entry"),
        "persistence_family": persistence("family"),
        "dynasty_entry": dyn_e, "dynasty_family": dyn_f,
        "dynasty_verdicts": verdicts,
        "technique": tech, "technique_no_meta": tech_nm,
        "category_stats": category_stats(),
        "conclusion_gates": {
            "concentration_trend_weightings_passing": gate_hits,
            "concentration_trend_confirmed": len(gate_hits) >= 2,
            "dynasties_confirmed": [v["entry"] for v in verdicts if v["dynasty_confirmed"]],
        },
        "seed": SEED,
    }
    (OUT / "analysis_results.json").write_text(
        json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")

    def dump(name, rows, fields):
        with open(OUT / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
            for r in rows:
                w.writerow({k: r.get(k, "") for k in fields})

    dump("concentration_entry_321.csv", conc["entry_321_meta"],
         ["year", "n_categories", "n_medals", "n_medalists", "hhi", "hhi_normalized",
          "gini_participants", "top1_share", "top3_share", "leader", "leader_points"])
    dump("concentration_family_321.csv", conc["family_321_meta"],
         ["year", "n_categories", "n_medals", "n_medalists", "hhi", "hhi_normalized",
          "gini_participants", "top1_share", "top3_share", "leader", "leader_points"])
    dump("score_hhi.csv", sh, ["year", "score_hhi", "score_hhi_family", "score_top1_share", "n_scored"])
    dump("turnover.csv", results["turnover"],
         ["year", "overall_champion_retained_entry", "overall_champion_retained_family",
          "family_champion_retention_rate", "podium_jaccard_mean", "new_podium_rate_entry",
          "new_podium_rate_family", "entrant_medal_rate_entry", "n_medalists",
          "n_new_podium", "n_entrant_medalists"])
    dump("dynasty_entry.csv", dyn_e,
         ["unit", "medal_years", "medals", "golds", "overall_golds", "points_321",
          "max_champion_streak", "dynasty_gate"])
    dump("dynasty_family.csv", dyn_f,
         ["unit", "medal_years", "medals", "golds", "overall_golds", "points_321",
          "max_champion_streak", "dynasty_gate"])
    dump("kaplan_meier_entry.csv", results["persistence_entry"]["kaplan_meier"],
         ["duration", "at_risk", "events", "hazard", "survival"])
    dump("category_stats.csv", results["category_stats"],
         ["family", "n_years", "champion_retention_rate", "top_family_pooled",
          "top_family_share_pooled", "is_meta"])
    tech_rows = []
    for period, shares in tech["per_period"].items():
        for t, v in shares.items():
            tech_rows.append({"period": period, "technique": t, "share": v})
    dump("technique_shares_period.csv", tech_rows, ["period", "technique", "share"])

    print("coverage:", json.dumps(results["coverage"]))
    print("entry HHI 321:", [r["hhi"] for r in conc["entry_321_meta"]])
    print("family HHI 321:", [r["hhi"] for r in conc["family_321_meta"]])
    print("trends entry meta:", {k: (v["spearman_rho"], v["bootstrap_ci95"]) for k, v in trends.items() if k.startswith("entry") and "meta_2015" in k})
    print("score_hhi:", [(r["year"], r["score_hhi"]) for r in sh], "corr:", score_corr)
    print("turnover:", json.dumps(results["turnover"]))
    print("persistence entry:", results["persistence_entry"]["transitions"], "spells:", results["persistence_entry"]["n_spells"])
    print("persistence family:", results["persistence_family"]["transitions"], "spells:", results["persistence_family"]["n_spells"])
    print("dynasty verdicts:", json.dumps(verdicts))
    print("gates:", json.dumps(results["conclusion_gates"]))
    print("technique shift:", json.dumps(tech["shift_2023_25_minus_2017_19"]))
    print("technique shift nometa:", json.dumps(tech_nm["shift_2023_25_minus_2017_19"]))
    print("category stats:", json.dumps(results["category_stats"]))

if __name__ == "__main__":
    main()
