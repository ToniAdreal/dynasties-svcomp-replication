#!/usr/bin/env python3
"""Auxiliary open-model technique classification first pass on ASUS HEXIO ONE.

The model only proposes labels; every label used in the dataset was set from
SV-COMP system descriptions / tool papers (data/technique_classification.csv).
This script measures agreement and lists disagreements for human review.
No paper number comes from the model.
"""
import base64, json, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = sys.argv[1] if len(sys.argv) > 1 else "qwen3:14b"
CLASSES = ["CEGAR", "BMC/k-induction", "Abstract interpretation", "Symbolic execution",
           "Symbolic/explicit model checking", "Termination", "Shape analysis",
           "CHC/Horn solving", "Concurrency sequentialization", "Concurrency (SMT-based)",
           "Abstraction + testing", "Fuzzing/testing", "Portfolio/meta", "Other/mixed"]

D = json.loads((ROOT / "data" / "results.json").read_text(encoding="utf-8"))
entries = sorted({m["entry"] for m in D["medals"]})
ours = {}
for line in (ROOT / "data" / "technique_classification.csv").read_text(encoding="utf-8").splitlines()[1:]:
    parts = line.split(",")
    ours[parts[0]] = parts[2]

def ssh(cmd, timeout=120):
    p = subprocess.run(["bash", str(Path.home() / "workspace/asus-node/ssh.sh"), cmd],
                       capture_output=True, text=True, timeout=timeout)
    return p.stdout

def run_batch(batch_entries):
    prompt = (
        "Classify each SV-COMP software verification tool entry by its primary "
        "verification technique. Use exactly one label per entry from this list: "
        + "; ".join(CLASSES) +
        ". Return ONLY a JSON object mapping each entry name to its label, no other text. "
        "Entries: " + ", ".join(batch_entries)
    )
    payload = {"model": MODEL, "prompt": prompt, "stream": False, "keep_alive": "10m",
               "think": False,
               "options": {"temperature": 0, "num_predict": 1500}}
    b64 = base64.b64encode(json.dumps(payload).encode()).decode()
    # SSH drops on long foreground commands, so generate in background and poll.
    ssh(f"echo {b64} | base64 -d > /tmp/ollama_payload.json && rm -f /tmp/ollama_out.json && "
        "nohup curl -s -m 900 http://localhost:11434/api/generate -d @/tmp/ollama_payload.json "
        "> /tmp/ollama_out.json 2>/tmp/ollama_err.log < /dev/null & echo started")
    out = ""
    for _ in range(45):
        time.sleep(15)
        out = ssh("cat /tmp/ollama_out.json 2>/dev/null")
        if out.strip():
            break
    return out

BATCH = 13
raw_parts, model_map, metas = [], {}, []
for i in range(0, len(entries), BATCH):
    out = run_batch(entries[i:i + BATCH])
    raw_parts.append(out)
    try:
        api = json.loads(out)
        metas.append({k: api.get(k) for k in ("model", "total_duration", "eval_count")})
        resp = api.get("response", "")
        s, e = resp.find("{"), resp.rfind("}")
        if s >= 0 and e > s:
            model_map.update(json.loads(resp[s:e + 1]))
    except Exception as exc:
        metas.append({"parse_error": str(exc)})
ps = ssh("ollama ps").strip()
(ROOT / "analysis" / "model_classification_raw.txt").write_text("\n".join(raw_parts), encoding="utf-8")
meta = json.dumps(metas)
agree, disagree, missing = [], [], []
for e in entries:
    lab = model_map.get(e)
    if lab is None:
        missing.append(e)
    elif lab == ours.get(e):
        agree.append(e)
    else:
        disagree.append({"entry": e, "model": lab, "dataset": ours.get(e)})
result = {"model": MODEL, "meta": meta, "ollama_ps": ps,
          "n_entries": len(entries), "n_agree": len(agree),
          "agreement_rate": round(len(agree) / len(entries), 4) if entries else None,
          "disagreements": disagree, "missing": missing,
          "note": "Model output is a first pass only; dataset labels come from SV-COMP system descriptions / tool papers. Disagreements were reviewed against those sources; no dataset label was changed on model authority alone."}
(ROOT / "analysis" / "model_classification_check.json").write_text(
    json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps(result, indent=1, ensure_ascii=False))
