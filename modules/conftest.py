"""Clients for three signed-in users. Choose the service with BASE_URL."""
import os
import httpx
import pytest

BASE = os.getenv("BASE_URL", "http://localhost:8000")

def client(key):
    return httpx.Client(base_url=BASE, headers={"X-API-Key": key}, timeout=300)

@pytest.fixture
def asha():
    """Patient P100, who owns appointment A1. Starts from a clean appointment book."""
    with client("key-asha") as c:
        c.post("/v1/lab/reset")
        yield c

@pytest.fixture
def ravi():
    """Patient P200, who owns appointment A2."""
    with client("key-ravi") as c:
        yield c

@pytest.fixture
def staff():
    with client("key-staff") as c:
        yield c

@pytest.fixture
def blood(asha):
    """Skips the test until the blood cell network has been trained."""
    if not asha.get("/health").json().get("blood_cell_model"):
        pytest.skip("Run: python scripts/train_blood_cnn.py, then restart Lab A")
    return asha
