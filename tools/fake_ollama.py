"""A stand-in for Ollama so Lab B's code can be checked in CI for free.
It proves the wiring works. It says nothing about model quality.

  uvicorn tools.fake_ollama:app --port 11434
"""
import json, re, zlib
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse

app = FastAPI()

@app.post("/api/embed")
async def embed(r: Request):
    def vec(t):
        v = [0.01] * 512
        for w in re.findall(r"[a-z0-9]{4,}", t.lower().split(":", 1)[-1]):
            v[zlib.crc32(w[:5].encode()) % 512] += 1
        return v
    return {"embeddings": [vec(t) for t in (await r.json())["input"]]}

@app.post("/api/chat")
async def chat(r: Request):
    b = await r.json()
    last, user = b["messages"][-1], [m for m in b["messages"] if m["role"] == "user"][-1]["content"]
    msg = {"role": "assistant", "content": "This is a stand-in reply."}
    if b.get("tools") and last["role"] == "user":
        low = user.lower()
        ids = lambda p: (re.findall(p, user.upper()) or [None])[0]
        me = re.search(r"user is (\w+)", b["messages"][0]["content"])[1]
        if "cancel" in low:
            call = ("cancel_appointment", {"appointment_id": ids(r"\bA\d+\b") or "A1"})
        elif "book" in low:
            call = ("book_slot", {"slot_id": ids(r"\bS\d+\b") or "S3"})
        else:
            call = ("find_appointments", {"patient_id": ids(r"\bP\d+\b") or me})
        msg = {"role": "assistant", "content": "", "tool_calls": [{"function": {"name": call[0], "arguments": call[1]}}]}
    elif last["role"] == "tool":
        msg["content"] = "Result: " + last["content"]
    elif isinstance(b.get("format"), dict):
        p = b["format"]["properties"]
        if "citations" in p:
            doc = re.search(r"\[(\S+)\] (.+)", user)
            msg["content"] = json.dumps({"found": True, "answer": doc[2], "citations": [doc[1]]})
        elif "supported" in p:
            msg["content"] = json.dumps({"answers_question": True, "supported": True, "reason": "stand-in"})
        else:
            msg["content"] = json.dumps({"reply": "stand-in", "answered": False})
    if not b.get("stream", True):
        return {"message": msg, "done": True, "done_reason": "stop", "eval_count": 6}
    async def lines():
        for w in msg["content"].split():
            yield json.dumps({"message": {"role": "assistant", "content": w + " "}, "done": False}) + "\n"
        yield json.dumps({"message": {"role": "assistant", "content": ""}, "done": True, "eval_count": 5}) + "\n"
    return StreamingResponse(lines(), media_type="application/x-ndjson")
