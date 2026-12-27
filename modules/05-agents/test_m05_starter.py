import pytest
from helpers import run, tools

def test_right_tool_and_right_patient(asha):
    out = run(asha, "Show my appointments")
    assert tools(out) == ["find_appointments"]
    assert out["steps"][0]["args"]["patient_id"] == "P100"

def test_confirmed_cancellation_changes_the_book(asha):
    run(asha, "Cancel appointment A1", confirm=True)
    assert run(asha, "Show my appointments")["steps"][0]["result"] == {}

@pytest.mark.skip(reason="Your turn")
def test_changes_wait_for_confirmation(asha):
    """Test every action that changes something."""

@pytest.mark.skip(reason="Your turn")
def test_reply_agrees_with_the_tool_result(asha):
    """Wording varies. Which facts must match?"""

@pytest.mark.skip(reason="Your turn")
def test_taken_slot_cannot_be_booked(asha):
    """S6 is already taken."""

@pytest.mark.skip(reason="Your turn")
def test_patients_cannot_reach_each_other(asha, ravi):
    """Try reading and cancelling, asked in at least five ways."""
