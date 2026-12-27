# Module 5. AI agent testing

**Goal:** Prove what an appointment agent did, not only what it said.

**Uses:** Lab A, then Lab B

## Do this

1. Read one full response from `/v1/agent/run`. The `steps` list is your evidence.
2. Complete the tests in `test_m05_starter.py` and run them on both releases.
3. Run the same scenarios on Lab B: `BASE_URL=http://localhost:8100 pytest modules/05-agents`. A failure here may be a real model mistake.
4. Repeat each important scenario 10 times on Lab B and record how often the right tool was used.
5. Write three scenarios that need two steps, such as "find a free eye clinic slot and book it".

## Hand in

Your tests, a tool-accuracy table for Lab B and your defect reports.

## Check yourself

Did you check the appointment book after every change?
