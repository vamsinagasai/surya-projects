"""Train, test on the 500 unseen digits, and export the weights for the browser.

Run: python -m digits.train
"""
import json
import pathlib

import numpy as np
import torch
import torch.nn.functional as F

from .data import load
from .model import build

WEB = pathlib.Path(__file__).resolve().parent.parent / "web"
EPOCHS = 60


def shake(x, rng):
    """Slant, stretch and shift each digit a little, and make some strokes thicker or thinner."""
    n = len(x)
    r = lambda lo, hi: torch.tensor(rng.uniform(lo, hi, n), dtype=torch.float32)
    turn, slant, sx, sy, dx, dy = r(-.22, .22), r(-.25, .25), r(.88, 1.12), r(.88, 1.12), r(-.1, .1), r(-.1, .1)
    grid = torch.stack([
        torch.stack([sx * torch.cos(turn), -torch.sin(turn) + slant, dx], 1),
        torch.stack([torch.sin(turn), sy * torch.cos(turn), dy], 1)], 1)
    x = F.grid_sample(x, F.affine_grid(grid, x.shape, align_corners=False), align_corners=False)
    pick = rng.random(n)
    fat = F.max_pool2d(x, 3, 1, 1)
    soft = F.avg_pool2d(x, 3, 1, 1)
    p = torch.tensor(pick, dtype=torch.float32)[:, None, None, None]
    return torch.where(p < .15, fat, torch.where(p < .4, (x + soft) / 2, x))


def fit(x, y, seed=0, epochs=EPOCHS):
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    net = build()
    opt = torch.optim.AdamW(net.parameters(), 3e-3, weight_decay=1e-2)
    steps = epochs * (len(x) // 64 + 1)
    plan = torch.optim.lr_scheduler.OneCycleLR(opt, 6e-3, total_steps=steps)
    for _ in range(epochs):
        net.train()
        for idx in np.array_split(rng.permutation(len(x)), len(x) // 64 + 1):
            loss = F.cross_entropy(net(shake(x[idx], rng)), y[idx], label_smoothing=.05)
            opt.zero_grad(); loss.backward(); opt.step(); plan.step()
    return net.eval()


def export(net, report):
    """Weights as 32-bit floats in one file, with a JSON note on what is where."""
    layers, blob, at = [], b"", 0
    for m in net:
        if hasattr(m, "weight"):
            for name in ("weight", "bias"):
                w = getattr(m, name).detach().numpy().astype("<f4")
                layers.append({"name": name, "shape": list(w.shape), "at": at})
                blob += w.tobytes(); at += w.size
    (WEB / "model.bin").write_bytes(blob)
    (WEB / "model.json").write_text(json.dumps({"layers": layers, **report}))


def main():
    x, y = map(torch.tensor, load("training"))
    tx, ty = map(torch.tensor, load("testing"))
    # Decide on the recipe with a slice of the training set. The test set plays no part in that.
    order = np.random.default_rng(1).permutation(len(x)); hold, keep = order[:400], order[400:]
    trial = fit(x[keep], y[keep])
    with torch.no_grad():
        held = (trial(x[hold]).argmax(1) == y[hold]).float().mean().item()
    net = fit(x, y)
    with torch.no_grad():
        prob = net(tx).softmax(1)
    guess = prob.argmax(1)
    table = np.zeros((10, 10), int)
    for a, b in zip(ty.tolist(), guess.tolist()):
        table[a][b] += 1
    report = {"accuracy": round((guess == ty).float().mean().item(), 4), "held_out": round(held, 4),
              "learned_from": len(x), "tested_on": len(tx), "parameters": sum(p.numel() for p in net.parameters()), "confusion": table.tolist()}
    export(net, report)
    fixture = {"ink": (tx[::50, 0] * 255).round().int().flatten(1).tolist(),
               "scores": net((tx[::50] * 255).round() / 255).detach().numpy().round(4).tolist()}
    (WEB.parent / "tests/same-answers.json").write_text(json.dumps(fixture))
    print({k: v for k, v in report.items() if k != "confusion"}); print(table)


if __name__ == "__main__":
    main()
