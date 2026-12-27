# Module 11. Testing on Azure

**Goal:** Turn a local Locust test into a cloud test plan without spending money.

**Uses:** Local files; an Azure account is optional

## Do this

1. Read `load-test.yaml` and `locust.conf`. Match each line to an option you used in Module 9.
2. The local script has separate limits for `rag`, `agent`, `ml` and first token. Rewrite `failureCriteria` so each has its own limit.
3. Change the plan to 4 engines. Each engine runs the script on its own. How do you keep the total at 20 users?
4. Explain why the pass/fail code inside `locustfile.py` cannot decide the overall result on 4 engines.
5. **Optional, costs money after any free allowance:** run it on Azure against a test address you own, then delete the resource group.

## Hand in

Your edited `load-test.yaml` and a short explanation.

## Check yourself

Would your criteria fail if only the chat service were slow?
