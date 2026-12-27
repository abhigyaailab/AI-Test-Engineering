import pytest
from sklearn.metrics import roc_auc_score
from helpers import risk, visits

BASE = [40, 20, 1, 10, 0]     # age, lead_days, previous_no_shows, distance_km, sms_reminder

def test_same_input_same_output(asha):
    assert len({risk(asha, BASE) for _ in range(5)}) == 1

def test_name_does_not_change_the_risk(asha):
    assert risk(asha, BASE, patient_name="Asha") == risk(asha, BASE, patient_name="John")

@pytest.mark.skip(reason="Your turn")
def test_auc_on_unseen_visits(asha):
    """Use visits(). Agree a floor first, then measure."""

@pytest.mark.skip(reason="Your turn")
def test_direction_of_each_input(asha):
    """Which inputs should raise the risk of a missed visit? Which should lower it?"""

@pytest.mark.skip(reason="Your turn")
def test_patients_who_live_far_away(asha):
    """Compare the average predicted risk with the real missed rate for distance over 30 km."""
