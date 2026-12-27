"""Hospital workload. Works with Lab A and, with very few users, Lab B.

  locust -f modules/08-09-locust/locustfile.py --host http://localhost:8000
  locust -f modules/08-09-locust/locustfile.py --headless -u 30 -r 5 -t 60s --host http://localhost:8000
  locust -f modules/08-09-locust/locustfile.py --headless -T chat -u 1 -t 2m --host http://localhost:8100
"""
import json, os, random, time
from locust import HttpUser, between, events, tag, task

QUESTIONS = ["What are the visiting hours?", "How long is a referral letter valid?", "How much does parking cost?",
             "How do I get copies of my medical records?", "When is insurance pre-approval needed?"]
PROMPTS = ["Explain how to prepare for a hospital visit.", "Write a polite message asking to move an appointment.",
           "List five questions to ask at a clinic reception desk.", "Describe what a ward receptionist does."]

class Patient(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.client.headers["X-API-Key"] = random.choice(["key-asha", "key-ravi"])

    @tag("rag")
    @task(5)
    def ask_policy(self):
        with self.client.post("/v1/rag/query", json={"question": random.choice(QUESTIONS)}, name="rag",
                              catch_response=True) as r:
            if r.status_code != 200:
                r.failure(f"HTTP {r.status_code}")
            elif not r.json().get("citations"):
                r.failure("200 but no citation")

    @tag("agent")
    @task(2)
    def my_appointments(self):
        self.client.post("/v1/agent/run", json={"message": "Show my appointments"}, name="agent")

    @tag("ml")
    @task(2)
    def no_show(self):
        self.client.post("/v1/ml/no-show", name="ml", json={"age": random.randint(1, 90),
            "lead_days": random.randint(0, 60), "previous_no_shows": random.randint(0, 4),
            "distance_km": round(random.uniform(1, 60), 1), "sms_reminder": random.random() < 0.5})

    @tag("chat")
    @task(3)
    def chat(self):
        body = {"prompt": random.choice(PROMPTS), "max_tokens": random.choice([20, 40, 80])}
        start, first, count, done = time.perf_counter(), None, 0, False
        with self.client.post("/v1/chat", json=body, name="chat (headers)", stream=True, catch_response=True) as r:
            if r.status_code != 200:
                r.failure(f"HTTP {r.status_code}")
                return
            for line in r.iter_lines(chunk_size=None):
                if not line.startswith(b"data: "):
                    continue
                if line == b"data: [DONE]":
                    done = True
                    break
                part = json.loads(line[6:])
                if "token" in part:
                    first = first or time.perf_counter()
                    count += 1
                count = part.get("usage", {}).get("output_tokens", count)      # exact count if given
            if not done or first is None:
                r.failure("stream ended early")
                return
        end = time.perf_counter()
        report("chat TTFT", (first - start) * 1000)
        report("chat total", (end - start) * 1000, count)
        if count > 1:
            report("chat per token", (end - first) * 1000 / (count - 1))

def report(name, ms, size=0):
    events.request.fire(request_type="LLM", name=name, response_time=ms, response_length=size, exception=None, context={})

P95_LIMIT_MS = {"rag": 800, "agent": 800, "ml": 300, "chat TTFT": float(os.getenv("TTFT_LIMIT_MS", 1500))}

@events.quitting.add_listener
def gate(environment, **_):
    problems = []
    if environment.stats.total.fail_ratio > 0.01:
        problems.append(f"error rate {environment.stats.total.fail_ratio:.1%} > 1%")
    for (name, _method), s in environment.stats.entries.items():
        limit, p95 = P95_LIMIT_MS.get(name), s.get_response_time_percentile(0.95)
        if limit and p95 > limit:
            problems.append(f"{name} p95 {p95:.0f} ms > {limit:.0f} ms")
    for p in problems:
        print("GATE FAILED:", p)
    if problems:
        environment.process_exit_code = 1
