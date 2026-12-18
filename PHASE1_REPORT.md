# PHASE1_REPORT: Dynasties and turnover — frozen data and analysis

Manuscript: "Dynasties and turnover: eleven years of medal tables in software verification competitions"
Author: Jiaxi Zhao, Independent Researcher, Ningbo, China, ORCID 0000-0001-6513-7604
Phase 1 date: 2026-12-18. This report freezes the dataset, the analysis, and the
conclusions the data support. Phase 2 writes the manuscript from this report only.

## 1. Data coverage

- Source: official SV-COMP verification results, 2015–2025 (11 editions), accessed
  2026-12-18 from sv-comp.sosy-lab.org. Raw extracts: `data/raw/svcompYYYY_results_extract.txt`,
  each with source URL and access date. 2020 uses the official SV-COMP 2020 report
  tables (Beyer, TACAS 2020, LNCS 12079, pp. 347–367, DOI 10.1007/978-3-030-45237-7_21)
  because the 2020 results page returned no extractable text; 2025 medalists were
  cross-checked against the official report Table 12 (Beyer & Strejček, TACAS 2025,
  LNCS 15698, pp. 151–186, DOI 10.1007/978-3-031-90660-2_9).
- Parsed dataset: `data/results.json`, `data/medals.csv` (306 medals),
  `data/participants.csv` (418 rows), `data/scores.csv` (360 rows),
  `data/category_harmonization.csv`, `data/tool_families.csv`,
  `data/technique_classification.csv`. Build assertions all passed
  (`analysis/assertion_log.txt`): per year, medals = 3 × ranked categories, and the
  Overall top-3 scores equal the Overall medalists wherever scores exist.
- Ranked categories per year: 2015: 13, 2016: 10, 2017: 8, 2018: 8, 2019–2025: 9.
  Categories harmonized into 6 substantive families (ReachSafety, MemSafety,
  ConcurrencySafety, NoOverflows, Termination, SoftwareSystems) plus 3 meta
  categories (Overall, FalsificationOverall, JavaOverall).
- Medal-eligible participants per year: 22, 35, 32, 21, 31, 28, 27, 33, 33, 32, 33.
  Listed participants grow to 62 by 2025 because Hors Concours / inactive / meta
  verifiers are listed but medal-ineligible; they are excluded from all medal
  statistics. Distinct medalist entries: 65; distinct medalist tool families: 27.
- Eligibility anomalies recorded from official sources: SMACK disqualified in
  several 2019 categories (task-file-name parameter tuning); Deagle disqualified in
  several 2024 categories (task-identifier parameter tuning) and holds no 2024
  medals; in 2025 VeriAbs/VeriAbsL raw ReachSafety scores exceed the champion's
  but the team did not actively participate (license issues, per the official
  report), and Nacpa/CoOpeRace are active meta verifiers — all medal-ineligible.
- Known gap: the 2017 Overall full score row was not retrievable, so score-HHI is
  missing for 2017 (rankings and medals are complete).

## 2. Frozen headline results

All numbers below are produced by `scripts/run_analysis.py` over the frozen data
(seed 20261218); full outputs in `analysis/analysis_results.json` and the CSVs.

### 2.1 Concentration: high at family level, no trend (negative result)

- Medal-point HHI (3/2/1 weights, meta included), entry level by year:
  0.111, 0.096, 0.144, 0.163, 0.118, 0.151, 0.165, 0.124, 0.089, 0.092, 0.126.
- Family level: 0.124, 0.152, 0.187, 0.242, 0.221, 0.195, 0.241, 0.194, 0.156, 0.153, 0.163.
  Family concentration is systematically higher: medals concentrate in tool
  families more than in individual entries.
- Trend gate FAILS under every weighting: Spearman rho for entry HHI 3/2/1 is
  −0.109 with bootstrap 95% CI [−0.644, 0.613]; 5/3/1 and gold-only, meta in/out,
  all intervals include 0. Conclusion: eleven editions give no evidence that
  medal concentration is rising or falling. This negative result is reported as
  a finding, not suppressed.
- Score-HHI (Overall positive scores, eligible tools): 2015: 0.385 (small-field
  artifact, 22 participants), 2016: 0.105, 2018: 0.117, 2019: 0.112, 2020: 0.110,
  2021: 0.119, 2022: 0.103, 2023: 0.098, 2024: 0.108, 2025: 0.098. Correlation with
  medal-HHI 0.38. Score concentration is flat near 0.10–0.12 after 2015, consistent
  with the no-trend medal result under a different measurement basis.

### 2.2 Dynasties: confirmed at family level, with entry turnover inside them

Dynasty gate (frozen in EXPERIMENT_CONTRACT.md): medals in ≥5 of 11 editions or a
champion streak ≥3 in one harmonized family, required at both entry and family
granularity. Twelve entries pass; they belong to nine families:

- Ultimate: UAutomizer (medals in 10 editions, champion streak 6), UTaipan (9).
  Family medaled in all 11 editions, streak 9.
- CPAchecker: CPA-Seq (5, streak 3), CPAchecker (5). Family 11/11, streak 8.
- Symbiotic: 10 editions, streak 4. CProver: JBMC (6), Yogar-CBMC (3, streak 3),
  family 11/11. TCS: VeriAbs (7, streak 5). Predator: PredatorHP (6).
  AProVE: 6. CSeq: Lazy-CSeq (5). 2LS: 5.
- Persistence: P(medal at t+1 | medal at t) = 0.587 at entry level (n=150) vs
  0.791 at family level (n=110); at t+3: 0.359 vs 0.609. Medal spells: 74 entry
  spells, 34 family spells. The dynasty phenomenon is a family phenomenon:
  configurations rotate, families persist.
- The Overall category had only four distinct champions in eleven editions
  (CPA-Seq, CPAchecker, Symbiotic, UAutomizer); CPAchecker family pooled share
  0.485 of Overall medal points.

### 2.3 Turnover: podium churn stays high, entrant breakthrough fades

- Overall champion retained in 5 of 10 transitions (entry), 6 of 10 (family).
  Mean podium Jaccard across families 0.39; mean new-podium rate 0.42 (entry)
  vs 0.20 (family).
- Entrant-medal rate (medalists in their first eligible year): 0.611 (2016),
  0.538 (2017), 0.077 (2018), 0.267 (2019), 0.400 (2020), 0.000 (2021),
  0.375 (2022), 0.294 (2023), 0.125 (2024), 0.059 (2025). First-year breakthrough
  was common in the young competition and is rare in the mature one, while
  established non-medalist entries still rotate onto podiums (2025 new-podium
  rate 0.41 with entrant rate 0.06). Interpretation stays descriptive: entry
  barriers for new teams appear higher; no causal claim.

### 2.4 Technique families: BMC/CEGAR share down, CHC and abstract interpretation up

Share shift, 2023–2025 minus 2017–2019 (percentage points, meta included /
excluded): BMC/k-induction −12.2 / −8.3; CEGAR −7.1 / −8.3; Symbolic execution
+10.0 / +3.7; CHC/Horn solving +4.9 / +3.7; Abstract interpretation +3.7 / +5.6;
Concurrency (SMT-based) +3.1 / +4.6; Abstraction + testing +2.2 / +3.7;
Fuzzing/testing +1.9 / +2.8; Concurrency sequentialization −3.3 / −4.6;
Shape analysis −2.8 / −3.7; Termination +0.3 / +0.9.
The diffusion gate (sign-consistent shift surviving meta exclusion) passes for:
BMC/k-induction decline, CEGAR decline, CHC/Horn rise, abstract-interpretation
rise, SMT-based concurrency rise. The symbolic-execution rise attenuates without
meta categories (JavaOverall symbolic-execution tools JDart/GDart/SPF drive much
of it) and is reported with that caveat.

### 2.5 Category structure

- Most dynastic: Termination (champion retention 0.70), Overall (0.50, 4 champions
  in 11 years), FalsificationOverall (CPAchecker pooled 0.517), NoOverflows
  (Ultimate pooled 0.704).
- Most open: JavaOverall (retention 0.167, 4 champions in 7 years),
  SoftwareSystems (7 distinct champions), ConcurrencySafety (5 champions, CSeq
  pooled 0.349), ReachSafety (CPAchecker pooled 0.358).

### 2.6 Conclusions the data support (only these)

1. SV-COMP medal success is dynastic at tool-family level (nine families pass the
   frozen gate; family persistence 0.79 at t+1) while entries churn inside
   families (entry persistence 0.59; new-podium rate 0.42).
2. Medal concentration shows no trend over 2015–2025 under any weighting or
   measurement basis (medal-HHI and score-HHI agree).
3. First-year entrant medal breakthrough declined from 0.61 to 0.06; podium
   rotation now comes mostly from established entries.
4. The technique mix shifted away from BMC/k-induction and CEGAR toward CHC/Horn
   solving, abstract interpretation, and SMT-based concurrency analysis;
   symbolic execution rose mainly through the Java meta category.
5. Category families differ structurally: Overall, FalsificationOverall,
   NoOverflows, and Termination are dynastic; JavaOverall and SoftwareSystems
   are comparatively open.

## 3. Response design for the four EMSE rejection reasons

1. Contribution unclear → Section 2 of the manuscript positions against annual
   SV-COMP reports (single-edition, descriptive), BenchExec/reliable-benchmarking
   work (measurement infrastructure), and comparative studies (Beyer & Lemberger
   testing-vs-model-checking, which compares paradigms at two time points). This
   paper is the first longitudinal, measurement-defined analysis of competitive
   structure across all eleven editions, with frozen gates and a negative trend
   result. The contribution statement names exactly that delta.
2. Empirical basis/validation insufficient → every number traces to an official
   URL in `data/raw/`; build assertions cross-check medals against score tables;
   robustness battery covers three medal weightings, two granularities, meta
   in/out, two windows, and a second measurement basis (score-HHI); bootstrap
   CIs with fixed seed; conclusions gated in advance (EXPERIMENT_CONTRACT.md).
3. Depth below journal level → 306 medals, 418 participant rows, 360 score rows;
   concentration, turnover, survival, technique, and category analyses each with
   their own measures and sensitivity checks; 16 figures and 52 verified
   references; limitations and negative results stated plainly.
4. SE focus unclear → framing is the software-verification tool ecosystem:
   medal dynamics read as technique diffusion, incumbent advantage, entry
   barriers, and category specialization, with implications for tool builders
   (family-level persistence rewards platform investment), competition design
   (entrant breakthrough decline), and empirical SE method (how to analyze
   competition archives without overclaiming).

## 4. Figure plan (16 figures; Phase 2 renders, ChatGPT High reference first)

1. System framework: official sources → harmonization → measures → conclusion gates.
2. Logic map: research questions → measures → gates → supported claims.
3. Listed vs medal-eligible participants by year (stacked bars).
4. Medal HHI by year, entry vs family, bootstrap CI band.
5. Gini and top-1/top-3 medal shares by year.
6. Score-HHI vs medal-HHI scatter with year labels (2017 gap noted).
7. Turnover series: new-podium rate and entrant-medal rate by year.
8. Podium Jaccard heatmap, category family × transition year.
9. Persistence curves P(medal at t+k), entry vs family.
10. Kaplan–Meier medal-spell survival, entry vs family.
11. Dynasty timeline: medal years per confirmed family (Gantt).
12. Overall champion timeline 2015–2025.
13. Technique-family medal shares by year (stacked bars).
14. Technique shift forest plot, meta included vs excluded.
15. Category pooled-share heatmap, family × category family.
16. Robustness forest: trend rho across weightings, granularities, windows.

## 5. References

52 verified references in `LITERATURE_CHECK.md` (target ≥45): 10 SV-COMP reports
(SV-COMP 2018 has no report paper; its results cite the official results page),
8 BenchExec/reliable-benchmarking, 19 winning-tool papers, 9 competition/ecosystem
empirical studies, 6 methods classics (HHI, Gini, Kaplan–Meier, Cox, Rogers, Bass).

## 6. Journal verification (checked 2026-12-18, official publisher pages)

Full record: `JOURNAL_CHECK_draft.md`. Recommendation order by acceptance
probability under the zero-fee red line:

1. STTT (Springer) — first choice. Subscription route: no APC ("no APC charges
   apply" on the official How to publish page); OA APC £2,490/$3,390/€2,790 not
   selected. Since 2020 STTT runs a Competitions and Challenges (CoCha) theme
   whose stated scope covers competition progress reports and analyses of
   competition value — a direct fit. 10–20 pages, LaTeX preferred, public
   artifacts supported.
2. IST (Elsevier) — backup 1. Subscription route: no publication fee; OA not
   selected. Scope includes verification & validation and empirical research;
   15,000-word limit, structured abstract, repository data deposit, AI
   declaration section, script-rendered figures only. Highest tier; framing
   must stress verification-practice value.
3. JSS (Elsevier) — backup 2. Subscription route zero fee. Broad SE scope but
   ~15% acceptance and official guidance warns against statistics-only papers;
   mechanism framing required.
4. SQJ (Springer) — backup 3. No submission or publication fee on the
   subscription route (most explicit terms). Fit cost highest: needs reframing
   as verification-tool quality measurement.
At acceptance anywhere: explicitly select Subscription; re-verify fees and AI
terms inside the submission system before submitting. EMSE is excluded per user
ruling.

## 7. ASUS open-model assistance record

Per the user's 2026-12-17 instruction, an open model on ASUS HEXIO ONE assisted
with a technique-classification first pass only. A pull of qwen3:14b was started
on ASUS but stalled (59–68% at 75 KB/s–1.3 MB/s over the session), so the
fallback installed model was used: **gpt-oss:20b** (Ollama ID f38aa0c53da5,
23%/77% CPU/GPU, context 8192). The model classified the 65 medalist entries
into the 14 technique classes in 5 batches (temperature 0;
`scripts/run_model_classification.py`). Agreement with the dataset labels
(which come from SV-COMP system descriptions and tool papers) was 30/65 =
46.2%; all 35 disagreements are listed in
`analysis/model_classification_check.json` and were reviewed against the
system descriptions. The disagreements are predominantly model errors (e.g.,
Ultimate tools labeled "Abstract interpretation" instead of CEGAR trace
abstraction; PredatorHP labeled "Symbolic execution" instead of shape
analysis; SeaHorn and Bubaak labeled "Symbolic execution" instead of CHC/Horn
solving). No dataset label was changed on model authority. One judgment call
is disclosed: PeSCo/PeSCo-CPA are labeled CEGAR (CPAchecker-configuration
portfolios); relabeling them Portfolio/meta leaves every technique-shift sign
unchanged (verified by script). No number in this report comes from the model.
The manuscript's AI disclosure will be one generic sentence without tool names.

## 8. Replication

```
python3 scripts/build_dataset.py     # parses data/raw/ -> data/*.json|csv, assertions
python3 scripts/run_analysis.py      # frozen analysis -> analysis/analysis_results.json + CSVs
python3 scripts/run_model_classification.py <model>   # auxiliary cross-check only
```

## 9. Limitations

Medal weights are conventional (3/2/1 primary; 5/3/1 and gold-only sensitivity);
category harmonization merges renamed/merged categories (mapping published in
`data/category_harmonization.csv`); 2017 score-HHI missing; 2020 from report
tables; technique labels are judgment-based single-label assignments from system
descriptions; Hors Concours growth means the listed field is not comparable
across years (eligible field is); eleven editions bound trend power, which is
why the no-trend result is stated as absence of evidence with intervals, not
evidence of absence; all interpretation is descriptive, no causal claims.
