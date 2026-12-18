# Experiment Contract: Dynasties and Turnover in SV-COMP Medal Tables, 2015–2025

Author: Jiaxi Zhao, Independent Researcher, Ningbo, China. ORCID 0000-0001-6513-7604.
Contract date: 2026-12-18. This contract is written before data collection and analysis.
The manuscript EMSE-D-26-01908 was rejected by Empirical Software Engineering with four
reasons. Every design choice below maps to one of those reasons.

## 1. Positioning against prior work (rejection reason 1: unclear contribution)

Prior work falls into three groups, none of which answers the question of this study:

1. Annual SV-COMP competition reports (TACAS, 2012–2025). Each report documents one
   edition: rules, categories, participants, scores, medalists. They are descriptive
   snapshots. They do not construct a longitudinal panel, define dynasty or turnover
   measures, or test whether dominance persists or decays across editions.
2. Benchmarking-infrastructure work (BenchExec and reliable-benchmarking studies).
   These establish that SV-COMP results are reproducible and precisely measured. They
   justify treating the medal tables as trustworthy observations, but they do not
   analyze competitive dynamics.
3. Comparative competition studies (for example SV-COMP versus Test-Comp). These
   compare two competitions at a point in time or over a short window. They do not
   model eleven years of within-competition concentration, champion retention, and
   technique diffusion.

Contribution of this study: the first longitudinal, measurement-defined analysis of
competitive structure in SV-COMP over eleven editions (2015–2025), quantifying
(a) concentration of medals and scores, (b) champion retention and podium turnover,
(c) persistence of medal-winning tools (survival analysis), and (d) association
between medal success and verification technique families. The unit of analysis is
the tool-edition-category observation, not the single edition snapshot.

## 2. Software-engineering focus (rejection reason 4)

The study treats SV-COMP as the software-verification tool ecosystem's public
selection environment. Medal dynamics are interpreted as ecosystem phenomena:
technique diffusion (which verification approaches spread or recede), incumbent
advantage (whether mature tools entrench), entry barriers (how often first-time
participants reach the podium), and specialization (whether categories develop
distinct local dynasties). Findings are framed as evidence about how verification
technology evolves in practice, which is a software-engineering question about
tool ecosystems, not a sports-style ranking exercise.

## 3. Research questions

- RQ1 (concentration): How concentrated are medals and top scores across tools in
  each edition, and does concentration rise or fall over 2015–2025?
- RQ2 (retention): How often do category champions retain their title in the next
  edition, and how much podium churn occurs year to year?
- RQ3 (persistence): How long do medal-winning tools keep winning medals
  (survival/hazard), and what predicts exit from the podium?
- RQ4 (technique): Which verification technique families hold medals over time,
  and do technique shares shift in ways consistent with diffusion or displacement?
- RQ5 (structure): Do categories differ systematically (for example reachability
  versus concurrency versus termination) in concentration and turnover?

## 4. Data

- Source: official SV-COMP results pages at sv-comp.sosy-lab.org, editions
  2015–2025 (11 editions). Verification results only; witness-validation tracks
  are excluded from the primary panel and recorded separately if at all.
- Per edition: ranked categories with gold/silver/bronze medalists (official
  "Ranking by Category"), participant list, and category scores from the official
  results table for meta categories. Affiliation/country recorded when the
  official page lists it.
- Every record carries source URL and access date (2026-12-18). Raw fetched page
  text is archived under data/raw/. If an edition's official data is unavailable,
  the gap is recorded and the scope adjusted; no value is invented.
- Category harmonization: category names changed over editions (for example
  Overflows to NoOverflows, Overall to C-Overall/Overall). A mapping table in the
  analysis script maps each edition's ranked categories to harmonized families:
  ReachSafety, MemSafety, ConcurrencySafety, NoOverflows, Termination,
  SoftwareSystems, FalsificationOverall, Overall, JavaOverall, and early-edition
  fine categories (Arrays, BitVectors, ControlFlow, Floats, HeapManipulation,
  DeviceDrivers64, Sequentialized, Recursive, Simple, IntegersControlFlow,
  Concurrency, Heap) mapped to their nearest family or kept as early-only
  categories for descriptive counts. Retention analyses use only harmonized
  families present in both adjacent editions.
- Tool identity: primary analysis at competition-entry level (name as listed).
  Sensitivity analysis at tool-family level (for example CPA-Seq, CPA-BAM-BnB,
  CPA-BAM-Slicing, CPA-Lockator grouped as CPAchecker family; Ultimate Automizer
  normalized to UAutomizer; ESBMC variants grouped as ESBMC family). The mapping
  is explicit in the script.

## 5. Measures

- Medal points per tool-edition: gold 3, silver 2, bronze 1 (primary);
  sensitivity: 5/3/1 and gold-only counts.
- Concentration per edition: HHI over medal-point shares; Gini over medal points
  among participants; top-1 and top-3 medal-point shares. Score concentration:
  HHI over positive Overall-category scores (robustness only, because score
  scales change across editions).
- Retention: champion-retention rate per adjacent edition pair over harmonized
  families; podium Jaccard similarity between adjacent editions; share of podium
  slots taken by tools absent from the previous edition's podium (new-podium rate)
  and by first-time participants (entrant medal rate).
- Persistence: medal-spell survival. A spell starts at a tool's first medal in the
  window (left-truncation noted for 2015 incumbents) and ends at the last medal
  before a gap of at least two medal-less editions or window end (right-censoring
  at 2025). Kaplan–Meier-style discrete survival curve and per-year hazard;
  median spell length with the censoring rule stated.
- Technique families: each medal-winning tool classified into one primary family
  (BMC, k-induction, CEGAR/abstraction-refinement, abstract interpretation,
  symbolic execution/slicing hybrids, concurrency-specific, termination-specific,
  other) from the tool's own published description; classification source recorded
  per tool. Medal-point share by family per edition; family entry/exit counts.
- Category structure: per-family concentration and retention, compared across
  families with counts of supporting edition-pairs.

## 6. Validation and robustness (rejection reason 2: empirical basis)

- Double-entry check: medalists parsed from "Ranking by Category" are cross-checked
  against the score table (medalist must hold the top scores in that category row
  where scores are available); mismatches are flagged and resolved against the
  competition report's medalist table.
- Sensitivity battery: (i) medal weights 3/2/1 vs 5/3/1 vs gold-only; (ii) entry
  level vs family level; (iii) including vs excluding Overall/FalsificationOverall
  meta categories (they double-count subcategories); (iv) full window vs
  2017–2025 (stable category structure after the 2017 reorganization);
  (v) score-based HHI vs medal-based HHI. A conclusion is reported as robust only
  if its direction holds across the battery; otherwise the divergence is reported.
- Uncertainty: bootstrap confidence intervals (tool-resampled, 2000 replicates,
  fixed seed) for headline concentration and retention statistics. Trend claims
  use Spearman correlation with edition year plus the bootstrap interval; no
  causal language.
- Negative results are reported as findings (for example no significant trend).

## 7. Depth commitments (rejection reason 3)

The rebuilt manuscript will be a full journal article: related work against the
three prior-work groups, methods with the harmonization and classification tables,
results per RQ with effect sizes and intervals, robustness section, threats to
validity (category restructuring, score-scale changes, entry naming, left
truncation, meta-category double counting), and ecosystem interpretation.
Phase 1 freezes: the panel dataset, all headline statistics with intervals, the
robustness battery outcomes, a 15–16 figure plan, and at least 45 verified
references.

## 8. Conclusion gates

- A dynasty claim for a tool requires: medal points in at least 5 of 11 editions
  or a champion streak of at least 3 consecutive editions in one harmonized
  family, under both entry and family granularity.
- A concentration-trend claim requires Spearman |rho| >= 0.5 with bootstrap 95%
  interval excluding 0 under at least two medal weightings.
- A technique-diffusion claim requires a monotone-consistent share shift across
  the 2017–2025 subwindow and survival of the meta-category exclusion check.
- Anything failing its gate is reported as descriptive only.
