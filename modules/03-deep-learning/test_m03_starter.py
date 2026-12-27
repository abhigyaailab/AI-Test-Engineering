import numpy as np, pytest
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from helpers import ROOT

d = load_digits()
_, X, _, y = train_test_split(d.data, d.target, test_size=0.3, random_state=0)
X, y = X[:200], y[:200]

def read(client, pixels):
    r = client.post("/v1/dl/digit", json={"pixels": np.clip(pixels, 0, 16).tolist()})
    assert r.status_code == 200
    return r.json()

def test_digit_accuracy(asha):
    assert np.mean([read(asha, i)["label"] == t for i, t in zip(X, y)]) >= 0.93

def test_wrong_size_is_refused(asha):
    assert asha.post("/v1/dl/digit", json={"pixels": [0] * 63}).status_code == 422

@pytest.mark.skip(reason="Your turn")
def test_faint_scans_lower_the_confidence(asha):
    """Make the digits four times fainter. What should happen to the confidence?"""

# ---- blood cells: train the network first ----
def cells(n=200):
    z = np.load(ROOT / "data/bloodmnist.npz")
    return z["test_images"][:n], z["test_labels"][:n].ravel()

def name_cell(client, image, build="full"):
    r = client.post("/v1/dl/blood-cell", json={"image": np.asarray(image).astype(int).tolist(), "build": build})
    assert r.status_code == 200, r.text
    return r.json()

@pytest.mark.skip(reason="Your turn")
def test_blood_cell_accuracy(blood):
    """The training script printed a test accuracy. Does the service agree with it?"""

@pytest.mark.skip(reason="Your turn")
def test_small_model_matches_full_model(blood):
    """Compare build="int8" with build="full" on the same images."""

@pytest.mark.skip(reason="Your turn")
def test_blur_and_noise(blood):
    """How many points of accuracy may a little noise cost?"""
