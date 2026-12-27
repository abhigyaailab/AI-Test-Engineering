"""Prints one line per load step from Locust's CSV history.
  python modules/08-09-locust/steps.py step_stats_history.csv --name "chat TTFT"
"""
import argparse, collections, csv

a = argparse.ArgumentParser()
a.add_argument("file")
a.add_argument("--name", default="chat TTFT")
a.add_argument("--step", type=int, default=60)
a = a.parse_args()
rows = [r for r in csv.DictReader(open(a.file))]
start, groups = int(rows[0]["Timestamp"]), collections.defaultdict(list)
for r in rows:
    t = int(r["Timestamp"]) - start
    if r["Name"] == a.name and t % a.step >= a.step * 0.4 and r["95%"] not in ("N/A", ""):   # skip the settling time
        groups[t // a.step].append(r)
mean = lambda g, k: sum(float(r[k]) for r in g) / len(g)
print("users  per second  median ms  p95 ms")
for _, g in sorted(groups.items()):
    print(f"{g[-1]['User Count']:>5}  {mean(g, 'Requests/s'):>10.1f}  {mean(g, '50%'):>9.0f}  {mean(g, '95%'):>6.0f}")
