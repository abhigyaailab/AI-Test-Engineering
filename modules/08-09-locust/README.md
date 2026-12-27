# Modules 8 and 9. Performance testing with Locust

**Goal:** Find how many users the chat service can serve, and say why it stops there.

**Uses:** Lab A, then Lab B

## Do this

1. Before testing, write down your targets and predict the limit. Release 1.0 can write 16 answers at once and one takes about 1.2 seconds.
2. Check the script with one user: `locust -f modules/08-09-locust/locustfile.py --headless -u 1 -r 1 -t 30s --host http://localhost:8000`.
3. Find the knee with the step test. The command is at the top of `shape_step.py`.
4. Print one line per step: `python modules/08-09-locust/steps.py step_stats_history.csv`.
5. Repeat on release 1.1 (`http://localhost:8001`). Is it slower at writing, or at starting?
6. Run `shape_spike.py`. How long does recovery take?
7. Try Lab B with 1, 2 and 4 users, chat only. Use `TTFT_LIMIT_MS=10000`. You are now measuring your own laptop.

## Hand in

A one-page capacity report using `templates/capacity_report.md`.

## Check yourself

Did the load generator itself run out of processor time?
