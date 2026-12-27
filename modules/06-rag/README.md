# Module 6. RAG system testing

**Goal:** Separate search failures from writing failures.

**Uses:** Lab A, then Lab B

## Do this

1. Score Lab A: `python scripts/run_eval.py --out results/lab_a`. It will not reach 100%, because its search only matches words.
2. Read `failures_by_stage`. Which stage should be fixed first?
3. Complete the tests in `test_m06_starter.py` and run them on release 1.1.
4. Score Lab B five times: `python scripts/run_eval.py --base http://localhost:8100 --runs 5 --out results/granite`.
5. Fill in `human_ok` in `results/granite/labels.csv` by hand. Answer yes or no for all 50.
6. Check the judge: `ollama pull qwen3:4b`, then `python scripts/judge.py results/granite`. Where do you and the judge disagree?
7. Change `MIN_SCORE` on Lab B and find a value that improves refusals without losing good answers.

## Hand in

Two scorecards, your 50 labels, the agreement figure, and the first thing you would fix.

## Check yourself

If an answer is right but the right document was not retrieved, is that a pass?
