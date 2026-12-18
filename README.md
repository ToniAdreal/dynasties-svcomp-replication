# Dynasties and turnover: eleven years of medal tables in software verification competitions

Replication package for the manuscript by Jiaxi Zhao (Independent Researcher, Ningbo, China).

## Contents
- `data/raw/` — official SV-COMP results extracts 2015–2025 (source URL and access date in each file)
- `data/` — frozen parsed dataset (`results.json`, `medals.csv`, `participants.csv`, `scores.csv`, harmonization and classification tables)
- `scripts/build_dataset.py` — parses raw extracts into the frozen dataset with assertions
- `scripts/run_analysis.py` — frozen analysis producing `analysis/analysis_results.json` and CSVs (seed 20261218)
- `scripts/run_model_classification.py` — auxiliary open-model cross-check of technique labels (not used for any reported number)
- `figures/make_figures.py` — renders all manuscript figures from the frozen results
- `EXPERIMENT_CONTRACT.md`, `PHASE1_REPORT.md`, `LITERATURE_CHECK.md` — frozen design, results, and reference verification

## Reproduce
```
python3 scripts/build_dataset.py
python3 scripts/run_analysis.py
python3 figures/make_figures.py
```

Data source: official SV-COMP results at sv-comp.sosy-lab.org, accessed 2026-12-18. SV-COMP 2020 uses the official report tables (no extractable results page); SV-COMP 2018 has no report paper and cites the official results page.
