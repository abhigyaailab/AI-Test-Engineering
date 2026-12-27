"""Adds 10 users a minute, up to 60. Use it to find the knee.
  locust -f modules/08-09-locust/locustfile.py,modules/08-09-locust/shape_step.py --headless -T chat \
         --host http://localhost:8000 --csv step --csv-full-history
"""
import os
from locust import LoadTestShape

class StepLoad(LoadTestShape):
    step_users, step_seconds, steps, spawn_rate = 10, int(os.getenv("STEP_SECONDS", 60)), 6, 10

    def tick(self):
        step = int(self.get_run_time() // self.step_seconds) + 1
        return None if step > self.steps else (step * self.step_users, self.spawn_rate)
