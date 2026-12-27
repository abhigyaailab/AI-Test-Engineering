# AI Test Engineering: Part 1 labs

Learn to test machine learning, deep learning, LLM, agent and RAG systems through their APIs. Everything here runs on your own computer with free tools. By [Abhigya AI Lab](https://abhigyaailab.github.io/).

## Two labs, one API

| | Lab A: simulated | Lab B: real model |
| --- | --- | --- |
| Purpose | Learn to write correct tests | Measure real quality |
| Answers from | Fixed rules, plus small trained ML and image models | A language model running in Ollama |
| Results | Fast and repeatable | Slower, and they vary |
| Address | `http://localhost:8000` | `http://localhost:8100` |

## Set up

You need Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn lab_a.app:app --port 8000    # leave this running
```

In a second terminal, in the same folder with `.venv` active:

```bash
pytest -q
```

Some tests pass. The rest say "Your turn". Set up Lab B when you reach Module 4: see [lab_b/README.md](lab_b/README.md).

## Modules

They follow the *AI/ML QA test engineer training guide*.

| Module | Topic | Lab |
| --- | --- | --- |
| [1](modules/01-api-testing) | API testing foundations | A |
| [2](modules/02-machine-learning) | Traditional machine learning | A |
| [3](modules/03-deep-learning) | Deep learning | A |
| [4](modules/04-llm) | LLM endpoints | A and B |
| [5](modules/05-agents) | AI agents | A and B |
| [6](modules/06-rag) | RAG systems | A and B |
| [7](modules/07-security) | Security and safety | A and B |
| [8 and 9](modules/08-09-locust) | Performance testing with Locust | A and B |
| [10](modules/10-aws) | AWS | Sample data |
| [11](modules/11-azure) | Azure | Local files |
| [12](modules/12-ci-monitoring) | CI/CD gates and monitoring | GitHub Actions |
| [Capstone](capstone) | Decide: release or not? | A and B |

## Release 1.1 has faults

The team has shipped release 1.1 of Lab A with **10 planted faults**. Run it beside release 1.0:

```bash
LAB_RELEASE=1.1 uvicorn lab_a.app:app --port 8001
BASE_URL=http://localhost:8001 pytest -q
```

On Windows PowerShell, set the variable first: `$env:LAB_RELEASE="1.1"`.

Test it from the outside, as you would a real product. Reading `lab_a/releases` before you finish spoils the exercise.

## Good to know

- All patients, appointments and policies are invented. Nothing here gives medical advice.
- AWS and Azure accounts are optional and can cost money. No exercise needs them.
- You may use this for your own learning. For anything else, see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).
