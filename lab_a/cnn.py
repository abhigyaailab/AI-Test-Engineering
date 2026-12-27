"""Runs the trained blood cell network with NumPy only, so serving needs no PyTorch."""
import numpy as np

def _conv(x, w, b):                              # x: channels, height, width; 3x3 kernel, padding 1
    x = np.pad(x, ((0, 0), (1, 1), (1, 1)))
    win = np.lib.stride_tricks.sliding_window_view(x, (3, 3), axis=(1, 2))
    return np.einsum("chwij,ocij->ohw", win, w, optimize=True) + b[:, None, None]

def _pool(x):
    c, h, w = x.shape
    return x[:, : h // 2 * 2, : w // 2 * 2].reshape(c, h // 2, 2, w // 2, 2).max(axis=(2, 4))

class BloodCellNet:
    def __init__(self, path):
        z = np.load(path)
        self.full = {k: z[k].astype(np.float64) for k in z.files if k != "names"}
        self.names = [str(n) for n in z["names"]]
        self.int8 = {}
        for k, v in self.full.items():           # one scale per weight table, like simple int8 export
            s = max(np.abs(v).max() / 127, 1e-12)
            self.int8[k] = np.round(v / s) * s

    def predict(self, image, build="full"):
        w = self.full if build == "full" else self.int8
        x = image.transpose(2, 0, 1)
        for i in (1, 2, 3):
            x = _pool(np.maximum(_conv(x, w[f"c{i}w"], w[f"c{i}b"]), 0))
        z = w["fw"] @ x.ravel() + w["fb"]
        p = np.exp(z - z.max())
        return p / p.sum()
