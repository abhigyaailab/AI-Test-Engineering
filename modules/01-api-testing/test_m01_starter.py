import httpx, pytest

GOOD = {"age": 40, "lead_days": 10, "previous_no_shows": 0, "distance_km": 5, "sms_reminder": True}

def test_happy_path_matches_contract(asha):
    r = asha.post("/v1/ml/no-show", json=GOOD)
    assert r.status_code == 200
    assert set(r.json()) == {"risk", "action", "model_version"}
    assert 0 <= r.json()["risk"] <= 1

def test_missing_key_is_rejected(asha):
    assert httpx.post(f"{asha.base_url}/v1/ml/no-show", json=GOOD).status_code == 401

@pytest.mark.parametrize("change", [{"age": "forty"}, {"lead_days": -1}, {"distance_km": None}, {"extra": 1}])
def test_bad_input_gives_422(asha, change):
    assert asha.post("/v1/ml/no-show", json={**GOOD, **change}).status_code == 422

@pytest.mark.skip(reason="Your turn")
def test_age_limits(asha):
    """The service promises ages 0 to 120. Test both limits and one step beyond each."""

@pytest.mark.skip(reason="Your turn")
def test_every_required_field(asha):
    """Remove one required field at a time."""

@pytest.mark.skip(reason="Your turn")
def test_agent_message_length(asha):
    """/v1/agent/run accepts 1 to 2,000 characters."""
