# Module 10. Testing on AWS

**Goal:** Learn to read cloud metrics correctly without spending money.

**Uses:** Sample data; an AWS account is optional

## Do this

1. Open `sample_metrics.csv`. The figures are invented, but use Amazon Bedrock's metric names.
2. Calculate the error rate for each minute from `Invocations` and the two error columns only.
3. Calculate it again with throttled requests included. In Bedrock they are not part of `Invocations`.
4. Which minute would you report, and what would you ask the team to change?
5. Build the package for the AWS load testing solution: `sh modules/10-aws/make_zip.sh`.
6. **Optional, costs money:** `locust_sagemaker.py` loads a SageMaker endpoint. Set a budget alert first and delete the endpoint straight afterwards.

## Hand in

Both error-rate tables and a three-sentence finding.

## Check yourself

Which figure would have hidden the problem?
