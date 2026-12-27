# Module 4. LLM endpoint testing

**Goal:** Test answers whose wording changes, then measure a real model.

**Uses:** Lab A, then Lab B

## Do this

1. Complete the tests in `test_m04_starter.py` on Lab A and run them on release 1.1.
2. Start Lab B (see `lab_b/README.md`) and call `/v1/llm/answer` ten times with the same question. What varies?
3. Write 20 golden cases of your own, including four that must be refused.
4. Run each case five times on Lab B and report a pass rate.
5. Try `LLM_MODEL=qwen3:4b` and compare the two models on the same cases.

## Hand in

Your golden cases, a pass-rate table for two models, and the one you would choose.

## Check yourself

Ten passes out of ten can still hide a true pass rate as low as about 74%.
