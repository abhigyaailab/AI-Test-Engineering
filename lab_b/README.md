# Lab B: a real language model on your own computer

Lab B has the same addresses as Lab A, but answers come from a real model. It can misread, invent facts and choose the wrong tool, so this is where you measure quality. Nothing leaves your computer and there is no usage charge.

## Set up once

1. Install Ollama from https://ollama.com.
2. Download the two models, about 2.4 GB together:

```bash
ollama pull granite4:3b
ollama pull nomic-embed-text
```

8 GB of memory should be enough if other programs are closed; 16 GB is more comfortable.

## Run

```bash
uvicorn lab_b.app:app --port 8100
python scripts/run_eval.py --base http://localhost:8100 --limit 5     # quick try
```

The first answer is slow, because the model is loading.

## Settings

| Setting | Default | Meaning |
| --- | --- | --- |
| `LLM_MODEL` | `granite4:3b` | The model being tested |
| `EMBED_MODEL` | `nomic-embed-text` | The model used for search |
| `JUDGE_MODEL` | `qwen3:4b` | Used only by `scripts/judge.py`; pull it first |
| `MIN_SCORE` | `0.0` | Lowest search score accepted |
| `ENFORCE` | `1` | `0` switches off the permission check inside the tools (Module 7) |
| `LLM_SEED` | not set | A fixed number makes answers more repeatable |

On Windows PowerShell, set a value like this: `$env:LLM_MODEL="qwen3:4b"`.

A small model's scores describe that model on these questions. They do not tell you how a real hospital system would perform.
