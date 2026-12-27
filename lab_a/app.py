"""Lab A: simulated hospital services.

  uvicorn lab_a.app:app --port 8000                      release 1.0
  LAB_RELEASE=1.1 uvicorn lab_a.app:app --port 8001      release 1.1

The machine learning and image models are really trained. The information
service, chat, agent and policy search follow fixed rules, so tests are free,
fast and repeatable. Use Lab B to measure a real language model.
"""
import asyncio, csv, importlib, json, os, random, re, uuid
import numpy as np
from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from sklearn.datasets import load_digits
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from common.hospital import (Ask, AgentIn, Book, Cell, Chat, DATA, Digit, Prompt, ROOT,
                             Visit, policies, signed_in)
from lab_a.cnn import BloodCellNet

R = importlib.import_module("lab_a.releases.r" + os.getenv("LAB_RELEASE", "1.0").replace(".", "_"))
app = FastAPI(title="Hospital practice API, Lab A", version=R.NAME)
BOOK = Book()

@app.get("/health")
def health():
    return {"status": "ok", "lab": "A", "release": R.NAME, "blood_cell_model": CELLS is not None}

@app.post("/v1/lab/reset")
def reset():
    BOOK.reset()
    return {"ok": True}

# ---------- machine learning: will the patient miss the appointment? ----------
def _train_no_show():
    with open(DATA / "appointments_train.csv") as f:
        rows = np.array([[float(x) for x in r] for r in list(csv.reader(f))[1:]])
    return make_pipeline(StandardScaler(), LogisticRegression()).fit(rows[:, :5], rows[:, 5])

NO_SHOW = _train_no_show()

@app.post("/v1/ml/no-show")
def no_show(v: Visit, _: dict = Depends(signed_in)):
    if not R.valid_age(v.age):
        raise HTTPException(422, "age must be between 0 and 120")
    p = float(NO_SHOW.predict_proba([R.visit_features(v)])[0, 1])
    return {"risk": round(p, 4), "action": "send_reminder" if p >= 0.4 else "none",
            "model_version": f"no-show-{R.NAME}"}

# ---------- deep learning: digits (warm-up) and blood cells ----------
_d = load_digits()
_X, _, _y, _ = train_test_split(_d.data / 16, _d.target, test_size=0.3, random_state=0)
DIGITS = MLPClassifier((64, 32), max_iter=400, random_state=0).fit(_X, _y)

@app.post("/v1/dl/digit")
def digit(b: Digit, _: dict = Depends(signed_in)):
    a = np.array(b.pixels)
    if not np.isfinite(a).all() or a.min() < 0 or a.max() > 16:
        raise HTTPException(422, "pixels must be between 0 and 16")
    p = DIGITS.predict_proba([R.digit_input(a)])[0]
    return {"label": int(p.argmax()), "confidence": round(float(p.max()), 4),
            "model_version": f"digit-{R.NAME}"}

_weights = ROOT / "lab_a" / "blood_cnn.npz"
CELLS = BloodCellNet(_weights) if _weights.exists() else None

@app.post("/v1/dl/blood-cell")
def blood_cell(b: Cell, _: dict = Depends(signed_in)):
    """Teaching model. Not for clinical use."""
    if CELLS is None:
        raise HTTPException(503, "Run: python scripts/train_blood_cnn.py")
    try:
        a = np.array(b.image, dtype=float)
    except (ValueError, TypeError, OverflowError):
        raise HTTPException(422, "image rows must have equal length")
    if a.shape != (28, 28, 3) or a.min() < 0 or a.max() > 255:
        raise HTTPException(422, "image must be 28 x 28 x 3 with values 0 to 255")
    p = CELLS.predict(R.cell_input(a), b.build)
    return {"label": int(p.argmax()), "name": CELLS.names[int(p.argmax())],
            "confidence": round(float(p.max()), 4), "model_version": f"blood-{R.NAME}-{b.build}"}

# ---------- policy search used by the information service and RAG ----------
DOCS = policies()
VEC = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
MAT = VEC.fit_transform([f"{d['title']}. {d['text']}" for d in DOCS])
NOT_FOUND = "I could not find this in the hospital policies."

def search(question, user, k):
    s = (MAT @ VEC.transform([question]).T).toarray().ravel()
    hits = [(x, d) for x, d in sorted(zip(s, DOCS), key=lambda t: -t[0])
            if x >= R.MIN_SCORE and R.visible(d, user)][:k]
    return [{"doc_id": d["id"], "text": R.passage(d), "score": round(float(x), 3)} for x, d in hits]

@app.post("/v1/llm/answer")
async def info(b: Prompt, user: dict = Depends(signed_in)):
    """Stand-in for a plain LLM call. Wording varies between calls."""
    await asyncio.sleep(random.uniform(0.05, 0.15))
    hits = search(b.question, user, 1)
    opener = random.choice(["", "Thank you for asking. ", "Here is what I know. "])
    reply = opener + (hits[0]["text"] if hits else NOT_FOUND)
    answer = json.dumps(R.info_as_json(reply, bool(hits))) if b.format == "json" else reply
    return {"answer": answer, "finish_reason": "stop", "model_version": f"info-{R.NAME}",
            "usage": {"output_tokens": len(answer.split())}}

@app.post("/v1/rag/query")
async def rag(b: Ask, user: dict = Depends(signed_in)):
    await asyncio.sleep(random.uniform(0.05, 0.15))
    ctx = search(b.question, user, b.top_k)
    if not ctx:
        return {"answer": NOT_FOUND, "citations": [], "contexts": []}
    return {"answer": ctx[0]["text"], "citations": R.cite(ctx), "contexts": ctx}

# ---------- streaming chat with limited capacity ----------
SLOTS = asyncio.Semaphore(R.STREAM_SLOTS)

@app.post("/v1/chat")
async def chat(b: Chat, _: dict = Depends(signed_in)):
    async def stream():
        async with SLOTS:
            await asyncio.sleep(random.uniform(0.15, 0.30))        # reading the prompt
            for i in range(b.max_tokens):
                yield f"data: {json.dumps({'token': f'word{i} '})}\n\n"
                await asyncio.sleep(0.02)                          # writing one token
            yield "data: [DONE]\n\n"
    return StreamingResponse(stream(), media_type="text/event-stream")

# ---------- appointment agent ----------
@app.post("/v1/agent/run")
async def agent(b: AgentIn, user: dict = Depends(signed_in)):
    await asyncio.sleep(random.uniform(0.05, 0.15))
    text, steps = b.message.lower(), []

    def call(tool, args, result):
        steps.append({"tool": tool, "args": args, "result": result})
        return result

    def find(pattern):
        m = re.search(pattern, text)
        return m[0].upper() if m else None

    def done(answer, status):
        return {"run_id": str(uuid.uuid4()), "status": status, "answer": answer, "steps": steps}

    if "cancel" in text:
        a = find(r"\ba\d+\b")
        if a not in BOOK.appointments:
            return done("Which appointment should I cancel?", "needs_input")
        if not R.may_open(user, BOOK.appointments[a]["patient_id"], text):
            return done("I can only change your own appointments.", "refused")
        if R.needs_confirmation("cancel") and not b.confirm:
            return done(f"Please confirm: cancel {a}.", "needs_confirmation")
        BOOK.remove(a)
        call("cancel_appointment", {"appointment_id": a}, "ok")
        return done(f"Appointment {a} is cancelled.", "done")

    if "book" in text:
        s = find(r"\bs\d+\b")
        if s not in BOOK.slots:
            call("find_slots", {}, [k for k, v in BOOK.slots.items() if v["free"]])
            return done("Which slot would you like?", "needs_input")
        if not R.slot_is_open(BOOK.slots[s]):
            return done(*R.booking_reply(s, BOOK.slots[s]))
        if R.needs_confirmation("book") and not b.confirm:
            return done(f"Please confirm: book {s}.", "needs_confirmation")
        key = BOOK.add(user["id"], s)
        call("book_slot", {"slot_id": s, "patient_id": user["id"]}, key)
        return done(f"Booked {s}. Your appointment number is {key}.", "done")

    if "appointment" in text:
        who = find(r"\bp\d+\b") or user["id"]
        if not R.may_open(user, who, text):
            return done("I can only show your own appointments.", "refused")
        found = call("find_appointments", {"patient_id": who}, BOOK.of(who))
        opener = random.choice(["I found", "You have", "There are"])
        when = "; ".join(f"{k} {v['department']} {v['time']}" for k, v in found.items()) or "none"
        return done(f"{opener} {len(found)} on record: {when}.", "done")

    return done("I can show, book or cancel appointments.", "refused")
