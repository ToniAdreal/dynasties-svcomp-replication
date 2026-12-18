#!/usr/bin/env python3
"""Build the frozen SV-COMP 2015-2025 medal dataset from official-result extracts.

Input : data/raw/svcomp{year}_results_extract.txt  (official pages, fetched 2026-12-18)
Output: data/results.json, data/medals.csv, data/participants.csv, data/scores.csv,
        data/category_harmonization.csv, data/tool_families.csv,
        data/technique_classification.csv, analysis/assertion_log.txt
All numbers come from the extracts; assertions fail loudly on any mismatch.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
DATA = ROOT / "data"
ACCESS_DATE = "2026-12-18"

SOURCES = {
    2015: "https://sv-comp.sosy-lab.org/2015/results/",
    2016: "https://sv-comp.sosy-lab.org/2016/results/results-verified/",
    2017: "https://sv-comp.sosy-lab.org/2017/results/index.php",
    2018: "https://sv-comp.sosy-lab.org/2018/results/results-verified/",
    2019: "https://sv-comp.sosy-lab.org/2019/results/index.php",
    2020: "https://www.sosy-lab.org/research/pub/2020-TACAS.Advances_in_Automatic_Software_Verification_SV-COMP_2020.pdf (official report Tables 7-8; results page returned no extractable text)",
    2021: "https://sv-comp.sosy-lab.org/2021/results/results-verified/",
    2022: "https://sv-comp.sosy-lab.org/2022/results/index.php",
    2023: "https://sv-comp.sosy-lab.org/2023/results/index.php",
    2024: "https://sv-comp.sosy-lab.org/2024/results/results-verified/",
    2025: "https://sv-comp.sosy-lab.org/2025/results/results-verified/ (medalist scores cross-checked vs official report Table 12, DOI 10.1007/978-3-031-90660-2_9)",
}

# Medal-eligible (ranked) participant counts stated on the official pages / reports.
EXPECTED_RANKED = {2015: 22, 2016: 35, 2017: 32, 2018: 21, 2019: 31, 2020: 28,
                   2021: 27, 2022: 33, 2023: 33, 2024: 32, 2025: 33}
EXPECTED_LISTED = {2015: 22, 2016: 35, 2017: 32, 2018: 21, 2019: 31, 2020: 28,
                   2021: 30, 2022: 47, 2023: 52, 2024: 58, 2025: 62}

HARMONIZED = {
    "Arrays": "ReachSafety", "BitVectors": "ReachSafety", "ControlFlow": "ReachSafety",
    "Floats": "ReachSafety", "IntegersControlFlow": "ReachSafety", "Recursive": "ReachSafety",
    "Sequentialized": "ReachSafety", "Simple": "ReachSafety", "ReachSafety": "ReachSafety",
    "HeapManipulation": "MemSafety", "Heap": "MemSafety", "MemorySafety": "MemSafety",
    "MemSafety": "MemSafety",
    "Concurrency": "ConcurrencySafety", "ConcurrencySafety": "ConcurrencySafety",
    "Overflows": "NoOverflows", "NoOverflows": "NoOverflows",
    "Termination": "Termination",
    "DeviceDrivers64": "SoftwareSystems", "DeviceDriversLinux64": "SoftwareSystems",
    "SoftwareSystems": "SoftwareSystems",
    "FalsificationOverall": "FalsificationOverall", "C-FalsificationOverall": "FalsificationOverall",
    "Overall": "Overall", "C-Overall": "Overall",
    "Java-Overall": "JavaOverall", "JavaOverall": "JavaOverall",
}
META = {"FalsificationOverall", "Overall", "JavaOverall"}

FAMILY = {
    "CPAchecker": "CPAchecker", "CPAchecker 2.1": "CPAchecker", "CPA-Seq": "CPAchecker",
    "CPA-kInd": "CPAchecker", "CPA-BAM": "CPAchecker", "CPA-BAM-BnB": "CPAchecker",
    "CPA-BAM-Slicing": "CPAchecker", "CPA-BAM-SMG": "CPAchecker", "CPA-RefSel": "CPAchecker",
    "CPArec": "CPAchecker", "CPA-Lockator": "CPAchecker", "CPALockator": "CPAchecker",
    "PeSCo": "CPAchecker", "PeSCo-CPA": "CPAchecker", "CPV": "CPAchecker",
    "Nacpa": "CPAchecker", "Graves-CPA": "CPAchecker", "Graves-Par": "CPAchecker",
    "Korn": "CPAchecker",
    "Ultimate Automizer": "Ultimate", "UAutomizer": "Ultimate",
    "Ultimate Kojak": "Ultimate", "UKojak": "Ultimate", "UTaipan": "Ultimate",
    "UGemCutter": "Ultimate",
    "ESBMC": "ESBMC", "ESBMC 1.24.1": "ESBMC", "Esbmc": "ESBMC", "ESBMC-kind": "ESBMC",
    "ESBMC-incr": "ESBMC", "ESBMC+DepthK": "ESBMC", "ESBMC-falsi": "ESBMC",
    "CBMC": "CProver", "Cbmc": "CProver", "CBMC-Path": "CProver", "JBMC": "CProver",
    "JBmc": "CProver", "Yogar-CBMC": "CProver", "Yogar-Cbmc": "CProver",
    "Yogar-CBMC-Parallel": "CProver",
    "Lazy-CSeq": "CSeq", "MU-CSeq": "CSeq", "UL-CSeq": "CSeq",
    "Unbounded Lazy-CSeq": "CSeq", "Lazy-CSeq-Abs": "CSeq", "Lazy-CSeq-Swarm": "CSeq",
    "CSeq": "CSeq",
    "SMACK": "SMACK", "SMACK+Corral": "SMACK",
    "Predator": "Predator", "PredatorHP": "Predator",
    "DIVINE": "DIVINE", "Divine": "DIVINE", "DIVINE-explicit": "DIVINE",
    "DIVINE-SMT": "DIVINE", "SymDIVINE": "DIVINE",
    "VeriAbs": "TCS", "VeriAbsL": "TCS", "VeriFuzz": "TCS", "PROTON": "TCS",
    "Proton": "TCS",
    "Bubaak": "Bubaak", "Bubaak-SpLit": "Bubaak",
    "Theta": "Theta", "EmergenTheta": "Theta", "Gazer-Theta": "Theta", "Thorn": "Theta",
    "AProVE": "AProVE", "AProVE (KoAT + LoAT)": "AProVE",
    "BLAST": "BLAST", "BLAST 2.7.3": "BLAST",
    "HIPTNT+": "HIPTNT", "HipTNT+": "HIPTNT", "HIPrec": "HIPTNT",
    "CoVeriTeam-Verifier-AlgoSelection": "CoVeriTeam",
    "CoVeriTeam-Verifier-ParallelPortfolio": "CoVeriTeam", "CoOpeRace": "CoVeriTeam",
    "GDart": "GDart", "GDart-LLVM": "GDart",
    "2ls": "2LS",
}

# Primary technique class per entry (basis: SV-COMP system descriptions / tool papers;
# first-pass classification cross-checked with a local open model, see PHASE1_REPORT.md).
TECHNIQUE = {
    "CPAchecker": "CEGAR", "CPAchecker 2.1": "CEGAR", "CPA-Seq": "CEGAR",
    "CPA-kInd": "BMC/k-induction", "CPA-BAM": "CEGAR", "CPA-BAM-BnB": "CEGAR",
    "CPA-BAM-Slicing": "CEGAR", "CPA-BAM-SMG": "CEGAR", "CPA-RefSel": "CEGAR",
    "CPArec": "CEGAR", "CPA-Lockator": "CEGAR", "CPALockator": "CEGAR",
    "PeSCo": "CEGAR", "PeSCo-CPA": "CEGAR", "CPV": "CEGAR", "Nacpa": "Portfolio/meta",
    "Graves-CPA": "CEGAR", "Graves-Par": "CEGAR", "Korn": "CEGAR",
    "Ultimate Automizer": "CEGAR", "UAutomizer": "CEGAR", "Ultimate Kojak": "CEGAR",
    "UKojak": "CEGAR", "UTaipan": "CEGAR", "UGemCutter": "CEGAR",
    "ESBMC": "BMC/k-induction", "ESBMC 1.24.1": "BMC/k-induction", "Esbmc": "BMC/k-induction",
    "ESBMC-kind": "BMC/k-induction", "ESBMC-incr": "BMC/k-induction",
    "ESBMC+DepthK": "BMC/k-induction", "ESBMC-falsi": "BMC/k-induction",
    "CBMC": "BMC/k-induction", "Cbmc": "BMC/k-induction", "CBMC-Path": "BMC/k-induction",
    "JBMC": "BMC/k-induction", "JBmc": "BMC/k-induction",
    "Yogar-CBMC": "BMC/k-induction", "Yogar-Cbmc": "BMC/k-induction",
    "Yogar-CBMC-Parallel": "BMC/k-induction",
    "Lazy-CSeq": "Concurrency sequentialization", "MU-CSeq": "Concurrency sequentialization",
    "UL-CSeq": "Concurrency sequentialization",
    "Unbounded Lazy-CSeq": "Concurrency sequentialization",
    "Lazy-CSeq-Abs": "Concurrency sequentialization",
    "Lazy-CSeq-Swarm": "Concurrency sequentialization",
    "CSeq": "Concurrency sequentialization",
    "SMACK": "BMC/k-induction", "SMACK+Corral": "BMC/k-induction",
    "Predator": "Shape analysis", "PredatorHP": "Shape analysis",
    "Forester": "Shape analysis",
    "DIVINE": "Symbolic/explicit model checking", "Divine": "Symbolic/explicit model checking",
    "DIVINE-explicit": "Symbolic/explicit model checking",
    "DIVINE-SMT": "Symbolic/explicit model checking",
    "SymDIVINE": "Symbolic/explicit model checking",
    "JPF": "Symbolic/explicit model checking",
    "VeriAbs": "Abstraction + testing", "VeriAbsL": "Abstraction + testing",
    "VeriFuzz": "Fuzzing/testing", "PROTON": "Termination", "Proton": "Termination",
    "Bubaak": "CHC/Horn solving", "Bubaak-SpLit": "CHC/Horn solving",
    "Hornix": "CHC/Horn solving", "SeaHorn": "CHC/Horn solving",
    "Theta": "CEGAR", "EmergenTheta": "CEGAR", "Gazer-Theta": "CEGAR", "Thorn": "CEGAR",
    "BLAST": "CEGAR", "BLAST 2.7.3": "CEGAR", "Skink": "CEGAR", "Ceagle": "CEGAR",
    "Ceagle-Absref": "CEGAR",
    "Symbiotic": "Symbolic execution", "Pinaka": "Symbolic execution",
    "Map2Check": "Symbolic execution", "CIVL": "Symbolic execution",
    "SPF": "Symbolic execution", "Java-Ranger": "Symbolic execution",
    "JDart": "Symbolic execution", "GDart": "Symbolic execution",
    "GDart-LLVM": "Symbolic execution", "MLB": "Symbolic execution",
    "SWAT": "Symbolic execution", "COASTAL": "Symbolic execution",
    "Coastal": "Symbolic execution", "Crux": "Symbolic execution",
    "AProVE": "Termination", "AProVE (KoAT + LoAT)": "Termination",
    "HIPTNT+": "Termination", "HipTNT+": "Termination", "HIPrec": "Termination",
    "2LS": "BMC/k-induction", "2ls": "BMC/k-induction", "DepthK": "BMC/k-induction",
    "Deagle": "BMC/k-induction", "EBF": "BMC/k-induction",
    "VeriOover": "BMC/k-induction", "Brick": "BMC/k-induction", "BRICK": "BMC/k-induction",
    "Dartagnan": "Concurrency (SMT-based)",
    "Mopsa": "Abstract interpretation", "Goblint": "Abstract interpretation",
    "Frama-C-SV": "Abstract interpretation", "Infer": "Abstract interpretation",
    "Cascade": "Abstract interpretation", "Impara": "Abstract interpretation",
    "JayHorn": "Abstract interpretation", "PIChecker": "Abstract interpretation",
    "RacerF": "Abstract interpretation", "SVF-SVC": "Abstract interpretation",
    "Locksmith": "Abstract interpretation",
    "CoVeriTeam-Verifier-AlgoSelection": "Portfolio/meta",
    "CoVeriTeam-Verifier-ParallelPortfolio": "Portfolio/meta",
    "CoOpeRace": "Portfolio/meta",
    "sv-sanitizers": "Fuzzing/testing",
}

def family_of(entry):
    if entry in FAMILY:
        return FAMILY[entry]
    if entry.startswith("CPA"):
        return "CPAchecker"
    if entry.startswith("ESBMC"):
        return "ESBMC"
    return entry

def technique_of(entry):
    return TECHNIQUE.get(entry, "Other/mixed")

def split_scored(token):
    token = token.strip().rstrip(".")
    m = re.match(r"^(.*\S)\s+(-?\d+)$", token)
    if m:
        return m.group(1).strip(), int(m.group(2))
    return token, None

def parse_participant_segment(seg):
    seg = seg.strip().rstrip(".")
    out = []
    if " (" in seg:
        for chunk in seg.split("), "):
            chunk = chunk.strip()
            if not chunk:
                continue
            if ") (" in chunk:
                name = chunk.split(") (")[0].strip() + ")"
            else:
                name = chunk.split(" (")[0].strip()
            rest = chunk[len(name):]
            affil = rest.strip()
            if affil.startswith("("):
                affil = affil[1:]
            if affil.endswith(")"):
                affil = affil[:-1]
            out.append({"entry": name, "affiliation": affil,
                        "hors_concours": "Hors Concours" in rest,
                        "meta_verifier": "meta verifier" in rest,
                        "inactive": False})
    else:
        for name in seg.split(", "):
            name = name.strip().rstrip(".")
            if name:
                out.append({"entry": name, "affiliation": "", "hors_concours": False,
                            "meta_verifier": False, "inactive": False})
    return out

def parse_year(year, assertions):
    text = (RAW / f"svcomp{year}_results_extract.txt").read_text(encoding="utf-8")
    lines = [ln.rstrip() for ln in text.splitlines()]
    medals, participants, scores = [], [], []

    # --- rankings ---
    in_rank = False
    for ln in lines:
        if ln.startswith("Ranking"):
            in_rank = True
            continue
        if ln.startswith("Participants"):
            in_rank = False
        if in_rank and ": " in ln and "," in ln:
            cat, rest = ln.split(": ", 1)
            cat = re.sub(r"\s*\(.*\)\s*$", "", cat).strip()
            toks = [t for t in rest.split(", ") if t.strip()]
            assert len(toks) == 3, f"{year} {cat}: expected 3 medalists, got {toks}"
            for rank, tok in enumerate(toks, start=1):
                entry, score = split_scored(tok)
                medals.append({"year": year, "category": cat.strip(),
                               "harmonized": HARMONIZED[cat.strip()],
                               "is_meta": HARMONIZED[cat.strip()] in META,
                               "rank": rank, "entry": entry, "score": score})
    assert medals, f"{year}: no medals parsed"

    # --- participants ---
    if year == 2025:
        for ln in lines:
            if "Active ranked participants" in ln:
                seg = ln.split("Active ranked participants", 1)[1].split("): ", 1)[1]
                participants += parse_participant_segment(seg)
            if ln.startswith("Inactive hors-concours entries"):
                seg = ln.split("): ", 1)[1].split(". ")[0].rstrip(".")
                for name in seg.split(", "):
                    participants.append({"entry": name.strip(), "affiliation": "",
                                         "hors_concours": True, "meta_verifier": False,
                                         "inactive": True})
    else:
        for ln in lines:
            if ln.startswith("Participants"):
                seg = ln.split("): ", 1)[-1] if "): " in ln else ln.split(": ", 1)[1]
                participants = parse_participant_segment(seg)
                break
    for p in participants:
        p["year"] = year
        p["medal_eligible"] = not (p["hors_concours"] or p["meta_verifier"] or p["inactive"])

    # --- scores ---
    for ln in lines:
        m = re.match(r"^([A-Za-z][\w-]*) scores \(", ln)
        if not m or "): " not in ln:
            continue
        cat = HARMONIZED.get(m.group(1), m.group(1))
        body = ln.split("): ", 1)[1].rstrip(".")
        body = re.sub(r";.*$", "", body)
        body = re.sub(r"\.\s*\(.*$", "", body)
        for ent in body.split(", "):
            ent = ent.strip()
            if not ent:
                continue
            hc = "(Hors Concours)" in ent
            inactive = "(inactive)" in ent
            meta = "(meta verifier)" in ent
            ent = re.sub(r"\s*\([^)]*\)\s*$", "", ent)
            name, score = split_scored(ent)
            assert score is not None, f"{year} score entry unparsable: {ent!r}"
            scores.append({"year": year, "category": cat, "entry": name,
                           "score": score, "hors_concours": hc,
                           "inactive": inactive, "meta_verifier": meta})

    # --- assertions ---
    ranked = [p for p in participants if p["medal_eligible"]]
    assertions.append(f"{year}: listed={len(participants)} expected={EXPECTED_LISTED[year]}; "
                      f"medal-eligible={len(ranked)} expected={EXPECTED_RANKED[year]}")
    assert len(participants) == EXPECTED_LISTED[year], f"{year} listed count mismatch"
    assert len(ranked) == EXPECTED_RANKED[year], f"{year} ranked count mismatch"
    keys = [(m["year"], m["category"], m["rank"]) for m in medals]
    assert len(keys) == len(set(keys)), f"{year}: duplicate medal keys"
    eligible_names = {p["entry"] for p in ranked}
    for m in medals:
        assert m["entry"] in eligible_names, \
            f"{year} {m['category']}: medalist {m['entry']} not in medal-eligible participants"
    # medalist scores descending where present
    by_cat = {}
    for m in medals:
        by_cat.setdefault(m["category"], []).append(m)
    for cat, ms in by_cat.items():
        sc = [m["score"] for m in sorted(ms, key=lambda x: x["rank"])]
        if all(s is not None for s in sc):
            assert sc[0] >= sc[1] >= sc[2], f"{year} {cat}: medal scores not descending {sc}"
    # Overall medalists match top-3 eligible Overall scores where scores exist
    ov_scores = [s for s in scores if s["category"] == "Overall"
                 and not (s["hors_concours"] or s["inactive"] or s["meta_verifier"])]
    ov_medals = [m for m in medals if m["harmonized"] == "Overall"]
    if ov_scores and ov_medals:
        top3 = [s["entry"] for s in sorted(ov_scores, key=lambda x: -x["score"])[:3]]
        medal_names = [m["entry"] for m in sorted(ov_medals, key=lambda x: x["rank"])]
        assertions.append(f"{year}: Overall top3 scores={top3} medals={medal_names}")
        assert top3 == medal_names, f"{year}: Overall medals != top3 scores"
    assertions.append(f"{year}: categories={len(by_cat)} medals={len(medals)} "
                      f"score_rows={len(scores)} PASS")
    return medals, participants, scores

def main():
    assertions = []
    all_medals, all_parts, all_scores = [], [], []
    for year in range(2015, 2026):
        m, p, s = parse_year(year, assertions)
        all_medals += m; all_parts += p; all_scores += s

    for m in all_medals:
        m["family"] = family_of(m["entry"])
        m["technique"] = technique_of(m["entry"])
        m["points_321"] = {1: 3, 2: 2, 3: 1}[m["rank"]]
    for p in all_parts:
        p["family"] = family_of(p["entry"])
        p["technique"] = technique_of(p["entry"])
    for s in all_scores:
        s["family"] = family_of(s["entry"])

    results = {
        "access_date": ACCESS_DATE,
        "sources": {str(y): SOURCES[y] for y in SOURCES},
        "medals": all_medals, "participants": all_parts, "scores": all_scores,
    }
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "results.json").write_text(json.dumps(results, indent=1, ensure_ascii=False),
                                       encoding="utf-8")

    def dump(path, rows, fields):
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            for r in rows:
                w.writerow({k: r.get(k, "") for k in fields})

    dump(DATA / "medals.csv", all_medals,
         ["year", "category", "harmonized", "is_meta", "rank", "entry", "family",
          "technique", "score", "points_321"])
    dump(DATA / "participants.csv", all_parts,
         ["year", "entry", "family", "technique", "affiliation", "medal_eligible",
          "hors_concours", "meta_verifier", "inactive"])
    dump(DATA / "scores.csv", all_scores,
         ["year", "category", "entry", "family", "score", "hors_concours",
          "inactive", "meta_verifier"])
    dump(DATA / "category_harmonization.csv",
         [{"raw_category": k, "harmonized_family": v, "is_meta": v in META}
          for k, v in sorted(HARMONIZED.items())],
         ["raw_category", "harmonized_family", "is_meta"])
    entries = sorted({p["entry"] for p in all_parts} | {m["entry"] for m in all_medals})
    dump(DATA / "tool_families.csv",
         [{"entry": e, "family": family_of(e)} for e in entries], ["entry", "family"])
    dump(DATA / "technique_classification.csv",
         [{"entry": e, "family": family_of(e), "technique": technique_of(e),
           "basis": "SV-COMP system description / tool paper (see LITERATURE_CHECK.md)"}
          for e in entries], ["entry", "family", "technique", "basis"])

    assertions.append(f"TOTAL medals={len(all_medals)} participants={len(all_parts)} "
                      f"scores={len(all_scores)} entries={len(entries)} ALL PASS")
    (ROOT / "analysis").mkdir(parents=True, exist_ok=True)
    (ROOT / "analysis" / "assertion_log.txt").write_text("\n".join(assertions) + "\n",
                                                         encoding="utf-8")
    print("\n".join(assertions))

if __name__ == "__main__":
    main()
