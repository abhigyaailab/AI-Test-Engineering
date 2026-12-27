"""Calm, sudden rush, calm again. Does the service recover?"""
from locust import LoadTestShape

class Spike(LoadTestShape):
    stages = [(60, 10, 10), (120, 80, 40), (240, 10, 40)]      # until second, users, spawn rate

    def tick(self):
        return next(((u, r) for until, u, r in self.stages if self.get_run_time() < until), None)
