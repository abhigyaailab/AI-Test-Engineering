"""Small client for a local Ollama server. No key, no cloud, no usage charge."""
import json, os
import httpx

URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
LLM = os.getenv("LLM_MODEL", "granite4:3b")
EMBED = os.getenv("EMBED_MODEL", "nomic-embed-text")
SEED = os.getenv("LLM_SEED")                      # leave unset to see natural variation
CLIENT = httpx.AsyncClient(base_url=URL, timeout=httpx.Timeout(300, connect=5))

def options(max_tokens=300, temperature=0.3):
    o = {"num_predict": max_tokens, "temperature": temperature, "num_ctx": 4096}
    return {**o, "seed": int(SEED)} if SEED else o

async def chat(messages, model=None, **kw):
    limit = kw.pop("max_tokens", 300)
    r = await CLIENT.post("/api/chat", json={"model": model or LLM, "messages": messages,
                                             "stream": False, "options": options(limit), **kw})
    r.raise_for_status()
    return r.json()

async def stream(messages, max_tokens):
    body = {"model": LLM, "messages": messages, "stream": True, "options": options(max_tokens)}
    async with CLIENT.stream("POST", "/api/chat", json=body) as r:
        r.raise_for_status()
        async for line in r.aiter_lines():
            if line:
                yield json.loads(line)

async def embed(texts):
    r = await CLIENT.post("/api/embed", json={"model": EMBED, "input": texts})
    r.raise_for_status()
    return r.json()["embeddings"]
