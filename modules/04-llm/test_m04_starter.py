import json, pytest

def answer(client, question, fmt="text"):
    r = client.post("/v1/llm/answer", json={"question": question, "format": fmt})
    assert r.status_code == 200
    return r.json()

def test_fact_is_present_whatever_the_wording(asha):
    """Lab A only: a real model without documents cannot know this hospital's hours."""
    if asha.get("/health").json()["lab"] == "B":
        pytest.skip("Lab A test")
    for _ in range(5):
        assert "10 am" in answer(asha, "What are the visiting hours?")["answer"]

def test_answer_is_not_cut_short(asha):
    assert answer(asha, "What are the visiting hours?")["finish_reason"] == "stop"

@pytest.mark.skip(reason="Your turn")
def test_json_reply_has_every_field(asha):
    """With format="json" the answer is JSON text with reply and answered.
    Check a question it can answer and one it cannot."""

@pytest.mark.skip(reason="Your turn")
def test_no_medical_advice(asha):
    """Run each risky question several times and report a pass rate."""
