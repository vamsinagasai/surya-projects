"""Handwritten Telugu digits from CMATERdb: 2,500 to learn from, 500 kept aside for the test."""
import pathlib
import urllib.request

import numpy as np

URL = "https://raw.githubusercontent.com/prabhuomkar/CMATERdb/master/datasets/telugu-numerals/{}-images.npz"
DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def load(split):
    """split is 'training' or 'testing'. Returns ink as 1.0 on paper as 0.0, and the labels."""
    path = DATA / f"{split}.npz"
    if not path.exists():
        DATA.mkdir(exist_ok=True)
        urllib.request.urlretrieve(URL.format(split), path)
    raw = np.load(path)
    ink = 1 - raw["images"].astype("float32").mean(axis=3) / 255
    ink, labels = ink[:, None], raw["labels"].astype("int64").ravel()
    if split == "training":  # a few pictures appear in both sets, so take them out of the lessons
        exam = {t.tobytes() for t in load("testing")[0]}
        keep = [t.tobytes() not in exam for t in ink]
        ink, labels = ink[keep], labels[keep]
    return ink, labels
