# Module 1. API testing foundations

**Goal:** Automate the seven basic checks for an AI service.

**Uses:** Lab A

## Do this

1. Open `http://localhost:8000/docs` and call `/v1/ml/no-show` and `/v1/agent/run` by hand.
2. Run the starter tests: `pytest modules/01-api-testing`.
3. Complete the three tests marked "Your turn".
4. Add tests until you have 15, with at least five kinds of bad input.
5. Let a tool look for odd cases: `schemathesis run http://localhost:8000/openapi.json -H "X-API-Key: key-asha" --checks not_a_server_error`. Until you train the blood cell network in Module 3, it reports one 503. Decide: is that a defect?
6. Point your tests at release 1.1: `BASE_URL=http://localhost:8001 pytest modules/01-api-testing`. What changed?

## Hand in

Your test file and one defect report.

## Check yourself

Would your tests still pass if the service returned the same risk for everybody?
