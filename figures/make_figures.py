#!/usr/bin/env python3
"""Render 16 figures for Dynasties manuscript from frozen Phase 1 results.
Layout follows figure_refs_high/refNN.png (ChatGPT High references, layout only).
All plotted numbers come from data/results.json and analysis/analysis_results.json.
Assertions check headline values against PHASE1_REPORT.md.
"""
import json, os, random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

BASE = os.path.expanduser("~/workspace/papers-publication/dynasties_rebuild")
OUT = os.path.join(BASE, "figures")
os.makedirs(OUT, exist_ok=True)
A = json.load(open(os.path.join(BASE, "analysis/analysis_results.json")))
D = json.load(open(os.path.join(BASE, "data/results.json")))
YEARS = list(range(2015, 2026))
NAVY, GREYBLUE, BRICK, OLIVE, WARMGREY = "#1f4e79", "#7f9dbd", "#b34a3c", "#6a7f4f", "#8a8378"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 9,
                     "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
                     "legend.fontsize": 7.5, "figure.dpi": 200})

# ---- assertions against PHASE1_REPORT frozen values ----
assert A["coverage"]["n_medals"] == 306, A["coverage"]["n_medals"]
assert abs(A["concentration"]["entry_321_meta"][0]["hhi"] - 0.1108) < 5e-4
t = A["trends"]["entry_321_meta_2015-2025"]
assert abs(t["spearman_rho"] + 0.1091) < 1e-3, t["spearman_rho"]
assert abs(t["bootstrap_ci95"][0] + 0.644) < 0.01 and abs(t["bootstrap_ci95"][1] - 0.613) < 0.01
assert abs(A["persistence_entry"]["transitions"]["p_medal_t+1_given_medal_t"] - 0.5867) < 1e-3
assert abs(A["persistence_family"]["transitions"]["p_medal_t+1_given_medal_t"] - 0.7909) < 1e-3
assert len(A["conclusion_gates"]["dynasties_confirmed"]) == 12
assert A["conclusion_gates"]["concentration_trend_confirmed"] is False
medals = D["medals"]
overall_champs = sorted({m["entry"] for m in medals if m["harmonized"] == "Overall" and m["rank"] == 1})
assert len(overall_champs) == 4, overall_champs
turn = {r["year"]: r for r in A["turnover"]}
assert abs(turn[2016]["entrant_medal_rate_entry"] - 0.6111) < 1e-3
assert abs(turn[2025]["entrant_medal_rate_entry"] - 0.0588) < 2e-3

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)

def style(ax, xlabel=None, ylabel=None):
    ax.grid(True, color="#e6e6e6", linewidth=0.6)
    ax.set_axisbelow(True)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    if xlabel: ax.set_xlabel(xlabel)
    if ylabel: ax.set_ylabel(ylabel)

# ---- fig01 system framework (layout per ref01) ----
fig, ax = plt.subplots(figsize=(7.2, 3.2)); ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis("off")
boxes = [(0.1, 1.3, 2.1, 2.2, "Official SV-COMP\nresults\n2015--2025"),
         (2.6, 1.3, 2.1, 2.2, "Harmonization\nand eligibility\nrules"),
         (7.8, 1.3, 2.1, 2.2, "Conclusion gates\n(frozen in\nadvance)")]
for x, y, w, h, txt in boxes:
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0.02", fc="white", ec=NAVY, lw=1.6))
    ax.text(x + w/2, y + h/2, txt, ha="center", va="center", fontsize=8, color=NAVY, weight="bold")
ax.add_patch(FancyBboxPatch((5.1, 1.1), 2.3, 2.6, boxstyle="square,pad=0.02", fc="white", ec=NAVY, lw=1.6))
ax.text(6.25, 3.45, "Measures", ha="center", fontsize=9, color=NAVY, weight="bold")
for i, (lab, c) in enumerate([("concentration", GREYBLUE), ("turnover", BRICK),
                              ("persistence", OLIVE), ("technique mix", WARMGREY)]):
    y = 2.85 - i * 0.42
    ax.add_patch(FancyBboxPatch((5.25, y), 2.0, 0.34, boxstyle="square,pad=0.01", fc="white", ec=c, lw=1.2))
    ax.text(6.25, y + 0.17, lab, ha="center", va="center", fontsize=7.5)
for x0, x1 in [(2.2, 2.6), (4.7, 5.1), (7.4, 7.8)]:
    ax.add_patch(FancyArrowPatch((x0, 2.4), (x1, 2.4), arrowstyle="->", color=NAVY, lw=1.4))
ax.add_patch(FancyBboxPatch((7.95, 0.25), 1.8, 0.7, boxstyle="square,pad=0.02", fc="white", ec=GREYBLUE, lw=1.2))
ax.text(8.85, 0.6, "Robustness\nbattery", ha="center", va="center", fontsize=7.5, color=NAVY)
ax.plot([8.85, 8.85], [0.95, 1.3], color=NAVY, lw=1.2)
save(fig, "fig01.pdf")

# ---- fig02 logic map (layout per ref02) ----
fig, ax = plt.subplots(figsize=(7.2, 3.6)); ax.set_xlim(0, 10); ax.set_ylim(0, 4.6); ax.axis("off")
rqs = ["RQ1 Dynasties?", "RQ2 Concentration\ntrend?", "RQ3 Turnover\nand entry?", "RQ4 Technique\ndiffusion?"]
meas = ["HHI / Gini\npersistence", "Spearman rho\nbootstrap CI", "Jaccard / entrant\nrate", "technique\nshares"]
gates = ["Gate passed:\nfamily level", "Negative result:\nno trend", "Gate passed:\nbreakthrough falls", "Gate passed:\n5 shifts"]
for i in range(4):
    y = 3.7 - i * 0.95
    for x, txt, c in [(0.2, rqs[i], NAVY), (3.9, meas[i], GREYBLUE), (7.4, gates[i], BRICK if i == 1 else OLIVE)]:
        ax.add_patch(FancyBboxPatch((x, y - 0.35), 2.3, 0.7, boxstyle="round,pad=0.03", fc="white", ec=c, lw=1.3))
        ax.text(x + 1.15, y, txt, ha="center", va="center", fontsize=7.5)
    ax.add_patch(FancyArrowPatch((2.5, y), (3.9, y), arrowstyle="->", color=NAVY, lw=1.1))
    ax.add_patch(FancyArrowPatch((6.2, y), (7.4, y), arrowstyle="->", color=NAVY, lw=1.1))
ax.text(1.35, 4.35, "Research questions", ha="center", fontsize=8, weight="bold", color=NAVY)
ax.text(5.05, 4.35, "Measures", ha="center", fontsize=8, weight="bold", color=NAVY)
ax.text(8.55, 4.35, "Conclusion gates", ha="center", fontsize=8, weight="bold", color=NAVY)
save(fig, "fig02.pdf")

# ---- fig03 participants stacked ----
listed = [A["coverage"]["listed_participants_per_year"][str(y)] for y in YEARS]
elig = [A["coverage"]["ranked_participants_per_year"][str(y)] for y in YEARS]
inelig = [l - e for l, e in zip(listed, elig)]
fig, ax = plt.subplots(figsize=(3.6, 2.8))
ax.bar(YEARS, elig, color=NAVY, label="Medal-eligible")
ax.bar(YEARS, inelig, bottom=elig, color="#cfcfcf", label="Listed but ineligible")
style(ax, "Edition year", "Participants"); ax.legend(frameon=False, loc="upper left")
ax.set_xticks(YEARS[::2])
save(fig, "fig03.pdf")

# ---- fig04 HHI entry vs family with bootstrap band ----
def hhi_ci(year, unit, reps=800, seed=20261218):
    pts = {}
    for m in medals:
        if m["year"] == year:
            k = m["entry"] if unit == "entry" else m["family"]
            pts[k] = pts.get(k, 0) + m["points_321"]
    vals = list(pts.values()); tot = sum(vals)
    rng = random.Random(seed + year + (0 if unit == "entry" else 100))
    boots = []
    for _ in range(reps):
        s = [rng.choice(vals) for _ in vals]; st = sum(s)
        boots.append(sum((v / st) ** 2 for v in s))
    boots.sort()
    return boots[int(0.025 * reps)], boots[int(0.975 * reps)]

fig, ax = plt.subplots(figsize=(3.6, 2.8))
for unit, color, lab in [("entry", NAVY, "Entry level"), ("family", BRICK, "Family level")]:
    rows = A["concentration"][f"{unit}_321_meta"]
    ys = [r["year"] for r in rows]; hs = [r["hhi"] for r in rows]
    lo, hi = zip(*[hhi_ci(y, unit) for y in ys])
    ax.plot(ys, hs, color=color, lw=1.6, marker="o", ms=3, label=lab)
    ax.fill_between(ys, lo, hi, color=color, alpha=0.15, lw=0)
style(ax, "Edition year", "Medal HHI (3/2/1)"); ax.legend(frameon=False, loc="upper left")
save(fig, "fig04.pdf")

# ---- fig05 Gini and top shares ----
rows = A["concentration"]["entry_321_meta"]
fig, ax = plt.subplots(figsize=(3.6, 2.8))
ax.plot(YEARS, [r["gini_participants"] for r in rows], color=NAVY, marker="o", ms=3, label="Gini")
ax.plot(YEARS, [r["top1_share"] for r in rows], color=GREYBLUE, marker="s", ms=3, label="Top-1 share")
ax.plot(YEARS, [r["top3_share"] for r in rows], color=OLIVE, marker="^", ms=3, label="Top-3 share")
style(ax, "Edition year", "Share / index"); ax.legend(frameon=False, loc="lower left", ncol=3)
save(fig, "fig05.pdf")

# ---- fig06 score-HHI vs medal-HHI scatter ----
fig, ax = plt.subplots(figsize=(3.6, 2.8))
medal_hhi = {r["year"]: r["hhi"] for r in A["concentration"]["entry_321_meta"]}
xs, ys2, labs = [], [], []
for r in A["score_hhi"]:
    if r["score_hhi"] is None: continue
    xs.append(medal_hhi[r["year"]]); ys2.append(r["score_hhi"]); labs.append(str(r["year"]))
ax.scatter(xs, ys2, color=NAVY, s=28, zorder=3)
for x, y, l in zip(xs, ys2, labs):
    ax.annotate(l, (x, y), fontsize=6.5, xytext=(3, 3), textcoords="offset points")
lim = [min(xs + ys2) * 0.9, max(xs + ys2) * 1.05]
ax.plot(lim, lim, "--", color=WARMGREY, lw=1)
ax.text(0.97, 0.04, "2017: score data missing", transform=ax.transAxes, ha="right", fontsize=7, color=WARMGREY)
style(ax, "Medal HHI (entry, 3/2/1)", "Score HHI (Overall)")
save(fig, "fig06.pdf")

# ---- fig07 turnover series ----
fig, ax = plt.subplots(figsize=(3.6, 2.8))
ty = sorted(turn)
ax.plot(ty, [turn[y]["new_podium_rate_entry"] for y in ty], color=NAVY, marker="o", ms=3, label="New-podium rate")
ax.plot(ty, [turn[y]["entrant_medal_rate_entry"] for y in ty], color=BRICK, marker="s", ms=3, label="Entrant-medal rate")
style(ax, "Edition year", "Rate"); ax.legend(frameon=False, loc="upper right"); ax.set_ylim(-0.03, 0.7)
save(fig, "fig07.pdf")

# ---- fig08 Jaccard heatmap family x transition ----
fams = ["ReachSafety", "MemSafety", "ConcurrencySafety", "NoOverflows", "Termination",
        "SoftwareSystems", "Overall", "FalsificationOverall", "JavaOverall"]
def podium(year, fam):
    return {m["entry"] for m in medals if m["year"] == year and m["harmonized"] == fam}
J = np.full((len(fams), len(YEARS) - 1), np.nan)
for i, f in enumerate(fams):
    for j in range(len(YEARS) - 1):
        a, b = podium(YEARS[j], f), podium(YEARS[j + 1], f)
        if a and b: J[i, j] = len(a & b) / len(a | b)
fig, ax = plt.subplots(figsize=(3.6, 3.0))
im = ax.imshow(J, cmap="Blues", vmin=0, vmax=1, aspect="auto")
ax.set_xticks(range(len(YEARS) - 1)); ax.set_xticklabels([f"{str(y)[2:]}-{str(y+1)[2:]}" for y in YEARS[:-1]], fontsize=6.5)
ax.set_yticks(range(len(fams))); ax.set_yticklabels(fams, fontsize=6.5)
ax.set_xlabel("Transition"); fig.colorbar(im, ax=ax, shrink=0.9, label="Jaccard")
save(fig, "fig08.pdf")

# ---- fig09 persistence curves (computed from medals, k=0..5) ----
def persist(unit, kmax=5):
    by = {}
    for m in medals:
        by.setdefault(m[unit], set()).add(m["year"])
    out = []
    for k in range(kmax + 1):
        n = hit = 0
        for yrs in by.values():
            for y in yrs:
                if y + k <= 2025:
                    n += 1; hit += (y + k) in yrs
        out.append(hit / n)
    return out
pe, pf = persist("entry"), persist("family")
assert abs(pe[1] - 0.5867) < 0.01 and abs(pf[1] - 0.7909) < 0.01, (pe[1], pf[1])
fig, ax = plt.subplots(figsize=(3.6, 2.8))
ax.plot(range(6), pe, color=NAVY, marker="o", ms=3, label="Entry level")
ax.plot(range(6), pf, color=BRICK, marker="s", ms=3, label="Family level")
style(ax, "Lag k (editions)", "P(medal at t+k | medal at t)"); ax.legend(frameon=False, loc="upper right")
save(fig, "fig09.pdf")

# ---- fig10 Kaplan-Meier ----
fig, ax = plt.subplots(figsize=(3.6, 2.8))
for key, color, lab in [("persistence_entry", NAVY, "Entry spells"), ("persistence_family", BRICK, "Family spells")]:
    km = A[key]["kaplan_meier"]
    xs = [0] + [r["duration"] for r in km]; ys3 = [1.0] + [r["survival"] for r in km]
    ax.step(xs, ys3, where="post", color=color, lw=1.6, label=lab)
    cens = [s for s in A[key]["spells"] if not s["event_observed"]]
    for s in cens:
        surv = next((r["survival"] for r in km if r["duration"] == s["duration"]), None)
        if surv is not None: ax.plot(s["duration"], surv, "|", color=color, ms=7)
style(ax, "Medal spell length (editions)", "Survival probability"); ax.legend(frameon=False, loc="upper right")
save(fig, "fig10.pdf")

# ---- fig11 dynasty Gantt ----
dyn_fams = sorted({v["family"] for v in A["dynasty_verdicts"] if v["dynasty_confirmed"]})
assert len(dyn_fams) == 9, dyn_fams
gold_years, medal_years = {}, {}
for m in medals:
    medal_years.setdefault(m["family"], set()).add(m["year"])
    if m["rank"] == 1: gold_years.setdefault(m["family"], set()).add(m["year"])
order = sorted(dyn_fams, key=lambda f: -len(medal_years[f]))
fig, ax = plt.subplots(figsize=(3.6, 3.0))
for i, f in enumerate(order):
    for y in medal_years[f]:
        c = BRICK if y in gold_years.get(f, set()) else NAVY
        ax.add_patch(plt.Rectangle((y - 0.4, i - 0.3), 0.8, 0.6, fc=c, ec="white"))
ax.set_yticks(range(len(order))); ax.set_yticklabels(order, fontsize=7)
ax.set_xlim(2014.4, 2025.6); ax.set_xticks(YEARS[::2]); ax.set_xlabel("Edition year")
ax.legend(handles=[mpatches.Patch(color=NAVY, label="Medal"), mpatches.Patch(color=BRICK, label="Champion (any category)")],
          frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2, fontsize=6.5)
ax.invert_yaxis(); ax.grid(True, axis="x", color="#e6e6e6", linewidth=0.6)
save(fig, "fig11.pdf")

# ---- fig12 Overall champion timeline ----
champ, runner = {}, {}
for m in medals:
    if m["harmonized"] == "Overall" and m["rank"] == 1: champ[m["year"]] = m["entry"]
    if m["harmonized"] == "Overall" and m["rank"] == 2: runner[m["year"]] = m["entry"]
colors = {c: col for c, col in zip(overall_champs, [NAVY, BRICK, OLIVE, WARMGREY])}
fig, ax = plt.subplots(figsize=(3.6, 2.6)); ax.set_xlim(2014.4, 2025.6); ax.set_ylim(-0.6, 1.1); ax.axis("off")
ax.plot([2015, 2025], [0.4, 0.4], color=NAVY, lw=1.4)
for y in YEARS:
    c = champ[y]
    ax.add_patch(FancyBboxPatch((y - 0.42, 0.52), 0.84, 0.42, boxstyle="round,pad=0.02", fc=colors[c], ec="none"))
    ax.text(y, 0.73, c.replace("UAutomizer", "UAuto-\nmizer"), ha="center", va="center", fontsize=5.2, color="white")
    ax.text(y, 0.28, str(y), ha="center", fontsize=6.5)
    if y in runner: ax.text(y, 0.02, runner[y], ha="center", fontsize=5, color=WARMGREY, rotation=30)
ax.text(2025.6, 0.02, "runner-up", fontsize=6, color=WARMGREY, ha="right")
save(fig, "fig12.pdf")

# ---- fig13 technique shares stacked ----
tech_order = ["BMC/k-induction", "CEGAR", "CHC/Horn solving", "Abstract interpretation",
              "Symbolic execution", "Concurrency (SMT-based)", "Concurrency sequentialization",
              "Shape analysis", "Abstraction + testing", "Fuzzing/testing", "Termination",
              "Symbolic/explicit model checking"]
tech_colors = [NAVY, BRICK, OLIVE, GREYBLUE, "#4a7fb5", "#8a6d3b", WARMGREY, "#5b8a72", "#a05a7a", "#7a8a3b", "#3b6d8a", "#b5b5b5"]
per_year = A["technique"]["per_year"]
fig, ax = plt.subplots(figsize=(3.6, 2.9))
bottom = np.zeros(len(YEARS))
for tname, c in zip(tech_order, tech_colors):
    vals = [per_year[str(y)].get(tname, 0.0) for y in YEARS]
    if max(vals) == 0: continue
    ax.bar(YEARS, vals, bottom=bottom, color=c, label=tname, width=0.8)
    bottom += np.array(vals)
style(ax, "Edition year", "Medal-point share")
ax.legend(frameon=False, loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=5.5)
save(fig, "fig13.pdf")

# ---- fig14 technique shift forest ----
def shift_ci(unit_meta=True, reps=600, seed=7):
    rng = random.Random(seed)
    pool_a = [m for m in medals if 2017 <= m["year"] <= 2019 and (unit_meta or not m["is_meta"])]
    pool_b = [m for m in medals if 2023 <= m["year"] <= 2025 and (unit_meta or not m["is_meta"])]
    def shares(pool):
        tot = sum(m["points_321"] for m in pool); s = {}
        for m in pool: s[m["technique"]] = s.get(m["technique"], 0) + m["points_321"]
        return {k: v / tot for k, v in s.items()}
    techs = sorted({m["technique"] for m in pool_a + pool_b})
    boots = {t: [] for t in techs}
    for _ in range(reps):
        sa = shares([rng.choice(pool_a) for _ in pool_a]); sb = shares([rng.choice(pool_b) for _ in pool_b])
        for t in techs: boots[t].append(sb.get(t, 0) - sa.get(t, 0))
    out = {}
    for t in techs:
        b = sorted(boots[t]); out[t] = (b[int(0.025 * reps)], b[int(0.975 * reps)])
    return out

fig, ax = plt.subplots(figsize=(3.6, 3.4))
shifts_in = A["technique"]["shift_2023_25_minus_2017_19"]
shifts_ex = A["technique_no_meta"]["shift_2023_25_minus_2017_19"]
ci_in, ci_ex = shift_ci(True), shift_ci(False)
techs14 = sorted(shifts_in, key=lambda t: shifts_in[t])
for i, tname in enumerate(techs14):
    for shift, ci, c, dy in [(shifts_in, ci_in, NAVY, 0.18), (shifts_ex, ci_ex, GREYBLUE, -0.18)]:
        v = shift[tname] * 100; lo, hi = ci.get(tname, (shift[tname], shift[tname]))[0] * 100, ci.get(tname, (shift[tname], shift[tname]))[1] * 100
        ax.errorbar(v, i + dy, xerr=[[v - lo], [hi - v]], fmt="o", ms=3, color=c, ecolor=c, elinewidth=1, capsize=2)
ax.axvline(0, color=WARMGREY, ls="--", lw=1)
ax.set_yticks(range(len(techs14))); ax.set_yticklabels(techs14, fontsize=6.5)
style(ax, "Share shift 2023--2025 minus 2017--2019 (pp)")
ax.legend(handles=[plt.Line2D([], [], marker="o", color=NAVY, ls="", label="Meta included"),
                   plt.Line2D([], [], marker="o", color=GREYBLUE, ls="", label="Meta excluded")],
          frameon=False, loc="upper left")
save(fig, "fig14.pdf")

# ---- fig15 pooled-share heatmap family x category ----
top_fams = [r["unit"] for r in sorted(A["dynasty_family"], key=lambda r: -r["points_321"])[:8]]
P = np.zeros((len(top_fams), len(fams)))
for j, cf in enumerate(fams):
    tot = sum(m["points_321"] for m in medals if m["harmonized"] == cf)
    for i, f in enumerate(top_fams):
        P[i, j] = sum(m["points_321"] for m in medals if m["harmonized"] == cf and m["family"] == f) / tot
fig, ax = plt.subplots(figsize=(3.6, 3.0))
im = ax.imshow(P, cmap="Blues", vmin=0, vmax=0.75, aspect="auto")
ax.set_xticks(range(len(fams))); ax.set_xticklabels(fams, rotation=35, ha="right", fontsize=6)
ax.set_yticks(range(len(top_fams))); ax.set_yticklabels(top_fams, fontsize=7)
fig.colorbar(im, ax=ax, shrink=0.9, label="Pooled medal-point share")
save(fig, "fig15.pdf")

# ---- fig16 robustness forest (trend rho) ----
fig, ax = plt.subplots(figsize=(3.6, 3.6))
items = []
for key, r in A["trends"].items():
    lab = f"{r['unit']} {r['scheme']} {'meta' if r['include_meta'] else 'no-meta'} {r['years'][0]}-{r['years'][-1]}"
    items.append((lab, r["spearman_rho"], r["bootstrap_ci95"]))
items.sort(key=lambda x: x[1])
for i, (lab, rho, ci) in enumerate(items):
    ax.errorbar(rho, i, xerr=[[rho - ci[0]], [ci[1] - rho]], fmt="o", ms=3, color=NAVY, ecolor=NAVY, elinewidth=1, capsize=2)
ax.axvline(0, color=WARMGREY, ls="--", lw=1)
ax.set_yticks(range(len(items))); ax.set_yticklabels([i[0] for i in items], fontsize=5.5)
style(ax, "Spearman rho (HHI vs year), bootstrap 95% CI")
save(fig, "fig16.pdf")
print("ALL FIGURES DONE")

# ===== Readability fixes merged 2026-12-18 (fig06/fig12/fig14, layout only) =====
# ---- fig06 fixed: manual label offsets, zoomed axes, 2015 annotated ----
fig, ax = plt.subplots(figsize=(3.6, 2.9))
medal_hhi = {r["year"]: r["hhi"] for r in A["concentration"]["entry_321_meta"]}
pts = []
for r in A["score_hhi"]:
    if r["score_hhi"] is None: continue
    pts.append((r["year"], medal_hhi[r["year"]], r["score_hhi"]))
xs = [p[1] for p in pts]; ys = [p[2] for p in pts]
ax.scatter(xs, ys, color=NAVY, s=30, zorder=3)
offsets = {2015:(6,4), 2016:(-22,-10), 2018:(6,4), 2019:(-24,5), 2020:(6,-9),
           2021:(-10,7), 2022:(7,3), 2023:(-26,-11), 2024:(6,5), 2025:(-8,-12)}
for yr, x, y in pts:
    dx, dy = offsets.get(yr, (4,4))
    ax.annotate(str(yr), (x, y), fontsize=6.8, xytext=(dx, dy), textcoords="offset points",
                arrowprops=dict(arrowstyle="-", color="#bbbbbb", lw=0.5) if abs(dx)>14 else None)
ax.set_xlim(0.075, 0.175); ax.set_ylim(0.085, 0.415)
ax.plot([0.075,0.175],[0.075,0.175], "--", color=WARMGREY, lw=1)
ax.annotate("2015: small scored\nfield (6 tools)", xy=(medal_hhi[2015], [p[2] for p in pts if p[0]==2015][0]),
            xytext=(0.128, 0.30), fontsize=6.8, color="#555555",
            arrowprops=dict(arrowstyle="->", color=WARMGREY, lw=0.8))
ax.text(0.98, 0.04, "2017: score data missing", transform=ax.transAxes, ha="right", fontsize=7, color=WARMGREY)
style(ax, "Medal HHI (entry, 3/2/1)", "Score HHI (Overall)")
save(fig, "fig06.pdf")

# ---- fig12 fixed: full-width, vertical champion names inside tall bars, runner-up row below ----
champ, runner = {}, {}
for m in medals:
    if m["harmonized"] == "Overall" and m["rank"] == 1: champ[m["year"]] = m["entry"]
    if m["harmonized"] == "Overall" and m["rank"] == 2: runner[m["year"]] = m["entry"]
colors = {c: col for c, col in zip(overall_champs, [NAVY, BRICK, OLIVE, WARMGREY])}
fig, ax = plt.subplots(figsize=(7.2, 2.7)); ax.set_xlim(2014.3, 2025.7); ax.set_ylim(-0.85, 1.25); ax.axis("off")
for y in YEARS:
    c = champ[y]
    ax.add_patch(FancyBboxPatch((y-0.40, 0.30), 0.80, 0.85, boxstyle="round,pad=0.02", fc=colors[c], ec="none"))
    ax.text(y, 0.725, c, ha="center", va="center", fontsize=7.5, color="white", rotation=90, weight="bold")
    ax.text(y, 0.12, str(y), ha="center", fontsize=7.5, weight="bold")
    if y in runner:
        ax.text(y, -0.08, runner[y], ha="center", va="top", fontsize=6.2, color="#666666", rotation=38)
ax.text(2014.35, -0.62, "runner-up:", fontsize=6.5, color="#666666", ha="left")
handles = [mpatches.Patch(color=colors[c], label=c) for c in overall_champs]
ax.legend(handles=handles, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.18), ncol=4, fontsize=7)
save(fig, "fig12.pdf")

# ---- fig14 fixed: short labels, taller, short x label ----
def shift_ci(unit_meta=True, reps=600, seed=7):
    rng = random.Random(seed)
    pool_a = [m for m in medals if 2017 <= m["year"] <= 2019 and (unit_meta or not m["is_meta"])]
    pool_b = [m for m in medals if 2023 <= m["year"] <= 2025 and (unit_meta or not m["is_meta"])]
    def shares(pool):
        tot = sum(m["points_321"] for m in pool); s = {}
        for m in pool: s[m["technique"]] = s.get(m["technique"], 0) + m["points_321"]
        return {k: v/tot for k, v in s.items()}
    techs = sorted({m["technique"] for m in pool_a+pool_b})
    boots = {t: [] for t in techs}
    for _ in range(reps):
        sa = shares([rng.choice(pool_a) for _ in pool_a]); sb = shares([rng.choice(pool_b) for _ in pool_b])
        for t in techs: boots[t].append(sb.get(t,0)-sa.get(t,0))
    return {t: (sorted(b)[int(0.025*reps)], sorted(b)[int(0.975*reps)]) for t,b in boots.items()}

SHORT = {"BMC/k-induction":"BMC/k-induction","CEGAR":"CEGAR","CHC/Horn solving":"CHC/Horn",
 "Abstract interpretation":"Abstract interp.","Symbolic execution":"Symbolic exec.",
 "Concurrency (SMT-based)":"Concurrency (SMT)","Concurrency sequentialization":"Concurrency seq.",
 "Shape analysis":"Shape analysis","Abstraction + testing":"Abstraction+test",
 "Fuzzing/testing":"Fuzzing/testing","Termination":"Termination",
 "Symbolic/explicit model checking":"Symb./explicit MC"}
fig, ax = plt.subplots(figsize=(3.6, 4.0))
shifts_in = A["technique"]["shift_2023_25_minus_2017_19"]
shifts_ex = A["technique_no_meta"]["shift_2023_25_minus_2017_19"]
ci_in, ci_ex = shift_ci(True), shift_ci(False)
techs14 = sorted(shifts_in, key=lambda t: shifts_in[t])
for i, tname in enumerate(techs14):
    for shift, ci, c, dy in [(shifts_in, ci_in, NAVY, 0.18), (shifts_ex, ci_ex, GREYBLUE, -0.18)]:
        v = shift[tname]*100; lo, hi = ci.get(tname,(shift[tname],shift[tname]))[0]*100, ci.get(tname,(shift[tname],shift[tname]))[1]*100
        ax.errorbar(v, i+dy, xerr=[[v-lo],[hi-v]], fmt="o", ms=3.2, color=c, ecolor=c, elinewidth=1, capsize=2)
ax.axvline(0, color=WARMGREY, ls="--", lw=1)
ax.set_yticks(range(len(techs14))); ax.set_yticklabels([SHORT.get(t,t) for t in techs14], fontsize=7)
ax.set_ylim(-0.7, len(techs14)-0.3)
style(ax, "Shift (pp), 2023-25 minus 2017-19")
ax.legend(handles=[plt.Line2D([],[],marker="o",color=NAVY,ls="",label="Meta included"),
                   plt.Line2D([],[],marker="o",color=GREYBLUE,ls="",label="Meta excluded")],
          frameon=False, loc="lower right", fontsize=7)
save(fig, "fig14.pdf")
print("done")

