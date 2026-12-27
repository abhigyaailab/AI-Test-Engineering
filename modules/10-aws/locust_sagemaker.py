"""Load a SageMaker real-time endpoint through boto3.
pip install boto3
ENDPOINT_NAME=my-endpoint AWS_REGION=ap-south-1 locust -f modules/10-aws/locust_sagemaker.py --headless -u 10 -r 2 -t 2m
Uses your normal AWS credentials. Every call costs money: start small.
"""
import json, os, time
import boto3
from botocore.config import Config
from locust import User, constant_pacing, task

# retries off: otherwise boto3 hides throttling from your results
CFG = Config(retries={"total_max_attempts": 1}, max_pool_connections=200, read_timeout=65)
SM = boto3.client("sagemaker-runtime", region_name=os.getenv("AWS_REGION", "ap-south-1"), config=CFG)

class SageMakerUser(User):
    wait_time = constant_pacing(1)              # at most one call per second per user

    @task
    def invoke(self):
        start, error, size = time.perf_counter(), None, 0
        try:
            out = SM.invoke_endpoint(EndpointName=os.environ["ENDPOINT_NAME"],
                ContentType="application/json",
                Body=json.dumps({"instances": [[40, 10, 0, 5.0, 1]]}))
            size = len(out["Body"].read())
        except Exception as e:                  # throttles and model errors become failures
            error = e
        self.environment.events.request.fire(request_type="AWS", name="invoke_endpoint",
            response_time=(time.perf_counter() - start) * 1000,
            response_length=size, exception=error, context={})
