import json, pathlib
import torch
from digits.data import load
from digits.model import build

def test_no_picture_is_in_both_sets():
    lessons = {x.tobytes() for x in load("training")[0]}
    assert not any(x.tobytes() in lessons for x in load("testing")[0])

def test_ink_is_one_and_paper_is_zero():
    x, y = load("testing")
    assert x.shape == (500, 1, 32, 32) and 0 <= x.min() and x.max() <= 1 and x.mean() < .5 and set(y) == set(range(10))

def test_report_matches_the_table():
    r = json.loads((pathlib.Path(__file__).parent.parent / "web/model.json").read_text())
    assert sum(r["confusion"][i][i] for i in range(10)) / r["tested_on"] == r["accuracy"]
    assert sum(p.numel() for p in build().parameters()) == r["parameters"]
