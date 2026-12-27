# Module 12. CI/CD gates and production monitoring

**Goal:** Block a bad change automatically and decide what to watch after release.

**Uses:** GitHub Actions

## Do this

1. Copy this repository to your own GitHub account and open the Actions tab. `.github/workflows/quality.yml` runs on every change.
2. Run the answer gate locally against release 1.1: `python scripts/run_eval.py --base http://localhost:8001 --out results/r11`, then `python scripts/compare.py baseline/lab_a_scores.json results/r11/scores.json`.
3. In a new branch, make a change that lowers quality, such as `MIN_SCORE = 0.4` in release 1.0. Open a pull request and show that it is blocked.
4. Add your own tests from Modules 1 to 7 to the pipeline.
5. Write a monitoring plan: five measures, their alert limits and who responds.

## Hand in

A link to a blocked pull request and your monitoring plan.

## Check yourself

Can one topic get much worse while the overall score hardly moves?
