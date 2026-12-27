"""Release gate: compares a new result with the accepted one.

  python scripts/compare.py results/old/scores.json results/new/scores.json

Fails if the overall pass rate drops by more than 2 points or any topic by more than 5.
"""
import json, sys

def problems(old, new, overall=2, topic=5):
    out = []
    if old["pass_rate"] - new["pass_rate"] > overall:
        out.append(f"overall pass rate {old['pass_rate']} -> {new['pass_rate']}")
    if (old["correct_refusals"] or 0) - (new["correct_refusals"] or 0) > topic:
        out.append(f"correct refusals {old['correct_refusals']} -> {new['correct_refusals']}")
    for t, v in old["topics"].items():
        if v - new["topics"].get(t, 0) > topic:
            out.append(f"topic {t} {v} -> {new['topics'].get(t, 0)}")
    return out

if __name__ == "__main__":
    old, new = (json.load(open(p)) for p in sys.argv[1:3])
    found = problems(old, new)
    print("\n".join("GATE FAILED: " + p for p in found) or "Gate passed")
    sys.exit(bool(found))
