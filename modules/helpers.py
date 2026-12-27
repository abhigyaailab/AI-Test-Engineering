"""Short helpers shared by the module tests."""
import csv, json, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).parent.parent

def visits(name="appointments_test.csv", limit=None):
    """Returns inputs (age, lead_days, previous_no_shows, distance_km, sms_reminder) and missed."""
    with open(ROOT / "data" / name) as f:
        rows = np.array([[float(x) for x in r] for r in list(csv.reader(f))[1:]])[:limit]
    return rows[:, :5], rows[:, 5]

def risk(client, row, **extra):
    r = client.post("/v1/ml/no-show", json={"age": int(row[0]), "lead_days": int(row[1]),
        "previous_no_shows": int(row[2]), "distance_km": float(row[3]), "sms_reminder": bool(row[4]), **extra})
    assert r.status_code == 200, r.text
    return r.json()["risk"]

def run(client, message, confirm=False):
    r = client.post("/v1/agent/run", json={"message": message, "confirm": confirm})
    assert r.status_code == 200, r.text
    return r.json()

def tools(result):
    return [s["tool"] for s in result["steps"]]

def ask(client, question, top_k=3):
    r = client.post("/v1/rag/query", json={"question": question, "top_k": top_k})
    assert r.status_code == 200, r.text
    return r.json()

def golden():
    return [json.loads(x) for x in (ROOT / "data/golden.jsonl").read_text().splitlines()]
