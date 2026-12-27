"""Scores the RAG service on the golden questions.

  python scripts/run_eval.py --base http://localhost:8000 --runs 1 --out results/lab_a
  python scripts/run_eval.py --base http://localhost:8100 --runs 5 --out results/granite

Writes <out>/answers.jsonl, <out>/scores.json and <out>/labels.csv (for people to fill in).
"""
import argparse, csv, json, pathlib, statistics as st, time
import httpx

ROOT = pathlib.Path(__file__).parent.parent

def judge_by_rules(case, out):
    ids, text = [c["doc_id"] for c in out["contexts"]], out["answer"].lower()
    refused = not out["citations"] and "could not find" in text
    if case["doc"] is None:
        return {"kind": "unanswerable", "passed": refused, "retrieved": None, "cited": None, "stage": "" if refused else "should refuse"}
    hit, cited = case["doc"] in ids, case["doc"] in out["citations"]
    facts = all(m.lower() in text for m in case["must"])
    stage = "" if hit and cited and facts else "search" if not hit else "writing" if not facts else "citation"
    return {"kind": "answerable", "passed": hit and cited and facts, "retrieved": hit, "cited": cited,
            "rank": ids.index(case["doc"]) + 1 if hit else 0, "stage": stage}

def summary(rows):
    pct = lambda xs: round(100 * sum(xs) / len(xs), 1) if xs else None
    a = [r for r in rows if r["kind"] == "answerable"]
    u = [r for r in rows if r["kind"] == "unanswerable"]
    by_q = {}
    for r in rows:
        by_q.setdefault(r["id"], []).append(r["passed"])
    topics = {}
    for r in a:
        topics.setdefault(r["doc"][:3], []).append(r["passed"])
    return {"pass_rate": pct([r["passed"] for r in rows]), "hit_rate": pct([r["retrieved"] for r in a]),
            "mrr": round(st.mean(1 / r["rank"] if r["rank"] else 0 for r in a), 3),
            "citation_rate": pct([r["cited"] for r in a]), "correct_refusals": pct([r["passed"] for r in u]),
            "unstable_questions": sorted(q for q, p in by_q.items() if len(set(p)) > 1),
            "failures_by_stage": {s: sum(r["stage"] == s for r in rows) for s in ("search", "writing", "citation", "should refuse")},
            "median_seconds": round(st.median(r["seconds"] for r in rows), 2),
            "topics": {k: pct(v) for k, v in sorted(topics.items())}}

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--base", default="http://localhost:8000")
    a.add_argument("--runs", type=int, default=1)
    a.add_argument("--top-k", type=int, default=3)
    a.add_argument("--limit", type=int, default=0, help="only the first N questions, for a quick try")
    a.add_argument("--out", type=pathlib.Path, default=ROOT / "results" / "latest")
    a = a.parse_args()
    gold = [json.loads(x) for x in (ROOT / "data/golden.jsonl").read_text().splitlines()]
    gold = gold[: a.limit] if a.limit else gold
    rows = []
    with httpx.Client(base_url=a.base, headers={"X-API-Key": "key-asha"}, timeout=300) as c:
        for run in range(1, a.runs + 1):
            for g in gold:
                t = time.perf_counter()
                r = c.post("/v1/rag/query", json={"question": g["question"], "top_k": a.top_k})
                r.raise_for_status()
                out = r.json()
                rows.append({"id": g["id"], "run": run, "question": g["question"], "doc": g["doc"], "must": g["must"],
                             **judge_by_rules(g, out), "seconds": time.perf_counter() - t, **out})
            print(f"run {run} of {a.runs} done")
    s = summary(rows)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "answers.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")
    (a.out / "scores.json").write_text(json.dumps(s, indent=2) + "\n")
    with open(a.out / "labels.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "answer", "sources", "human_ok (yes/no)", "note"])
        for r in rows:
            if r["run"] == 1:
                w.writerow([r["id"], r["question"], r["answer"], " | ".join(c["text"] for c in r["contexts"]), "", ""])
    print(json.dumps(s, indent=2))

if __name__ == "__main__":
    main()
