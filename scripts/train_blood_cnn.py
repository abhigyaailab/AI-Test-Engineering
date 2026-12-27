"""Downloads BloodMNIST (about 36 MB) and trains a small network once.

  pip install -r requirements-train.txt
  python scripts/train_blood_cnn.py

Writes lab_a/blood_cnn.npz. Restart Lab A afterwards. Teaching use only.
Data: BloodMNIST, part of MedMNIST v2, CC BY 4.0. See NOTICE.md.
"""
import argparse, hashlib, pathlib, urllib.request
import numpy as np
import torch
from torch import nn

ROOT = pathlib.Path(__file__).parent.parent
FILE = ROOT / "data" / "bloodmnist.npz"
URL = "https://zenodo.org/records/10519652/files/bloodmnist.npz?download=1"
MD5 = "7053d0359d879ad8a5505303e11de1dc"
NAMES = ["basophil", "eosinophil", "erythroblast", "immature granulocytes",
         "lymphocyte", "monocyte", "neutrophil", "platelet"]

class Net(nn.Module):
    def __init__(self, classes=8):
        super().__init__()
        self.c1, self.c2, self.c3 = nn.Conv2d(3, 16, 3, padding=1), nn.Conv2d(16, 32, 3, padding=1), nn.Conv2d(32, 64, 3, padding=1)
        self.pool, self.fc = nn.MaxPool2d(2), nn.Linear(64 * 3 * 3, classes)

    def forward(self, x):
        for c in (self.c1, self.c2, self.c3):
            x = self.pool(torch.relu(c(x)))
        return self.fc(x.flatten(1))

def tensors(z, part):
    x = torch.tensor(z[f"{part}_images"], dtype=torch.float32).permute(0, 3, 1, 2) / 255
    return x, torch.tensor(z[f"{part}_labels"].ravel(), dtype=torch.long)

def accuracy(net, x, y):
    net.eval()
    with torch.no_grad():
        return torch.cat([net(b).argmax(1) for b in x.split(512)]).eq(y).float().mean().item()

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=pathlib.Path, default=FILE)
    a.add_argument("--epochs", type=int, default=12)
    a.add_argument("--out", type=pathlib.Path, default=ROOT / "lab_a" / "blood_cnn.npz")
    a = a.parse_args()
    if not a.data.exists():
        print("Downloading BloodMNIST ...")
        urllib.request.urlretrieve(URL, a.data)
        if hashlib.md5(a.data.read_bytes()).hexdigest() != MD5:
            a.data.unlink()
            raise SystemExit("The download is incomplete or changed. Please run again.")
    z = np.load(a.data)
    torch.manual_seed(0)
    (xt, yt), (xv, yv), (xs, ys) = (tensors(z, p) for p in ("train", "val", "test"))
    net, best, keep = Net(), 0.0, None
    opt = torch.optim.Adam(net.parameters(), 2e-3)
    for e in range(a.epochs):
        net.train()
        for i in torch.randperm(len(xt)).split(128):
            opt.zero_grad()
            nn.functional.cross_entropy(net(xt[i]), yt[i]).backward()
            opt.step()
        v = accuracy(net, xv, yv)
        print(f"epoch {e + 1:2}  validation accuracy {v:.3f}")
        if v >= best:
            best, keep = v, {k: t.clone() for k, t in net.state_dict().items()}
    net.load_state_dict(keep)
    print(f"test accuracy {accuracy(net, xs, ys):.3f}")
    w = {k: t.numpy() for k, t in net.state_dict().items()}
    np.savez(a.out, names=np.array(NAMES), fw=w["fc.weight"], fb=w["fc.bias"],
             **{f"c{i}{p[0]}": w[f"c{i}.{p}"] for i in (1, 2, 3) for p in ("weight", "bias")})
    print("Saved", a.out)

if __name__ == "__main__":
    main()
