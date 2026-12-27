"""Compare searches on questions in everyday words, choose settings on one half, score once on the other.

Run: python -m ask.evaluate
"""
import base64
import json
import pathlib

import numpy as np

from .corpus import passages, source
from .embed import Embedder
from .search import Words, articles, mix

HERE = pathlib.Path(__file__).resolve().parent
WEB = HERE.parent / "web"
WEIGHTS = [.3, .4, .5, .6, .7, .8, .9]


def grade(rank, questions):
    real = [(rank(q), set(want)) for q, want in questions if want]
    return {f"top{k}": round(float(np.mean([bool(set(r[:k]) & want) for r, want in real])), 3) for k in (1, 3, 5)}


def main():
    book = source(); docs = passages(book); ids = [d["id"] for d in docs]
    texts = [f"{d['title']}. {d['text']}" for d in docs]
    sets = json.loads((HERE / "questions.json").read_text()); tune, test = sets["tune"], sets["test"]
    bm = Words(texts); name_of = lambda s: [ids[i] for i in articles(s, ids)]
    vec, ask, tried = {}, {}, {}
    for m in ("minilm", "bge"):
        e = Embedder(m); vec[m] = e(texts); ask[m] = {q: e.question(q) for q, _ in tune + test}
        for w in WEIGHTS + [1]:
            g = grade(lambda q: name_of(mix(bm.scores(q), vec[m] @ ask[m][q], w)), tune)
            tried[m, w] = (g["top1"] + g["top3"], g["top5"], w)
    model, weight = max(((m, w) for m, w in tried if w < 1), key=lambda k: tried[k])
    print("chosen on the tune questions:", model, weight, tried[model, weight])
    small = np.round(vec[model] * 127 / np.abs(vec[model]).max()).astype(np.int8)   # one byte per number
    back = small / np.linalg.norm(small, axis=1, keepdims=True)
    # Similarity below this line means "not in here". Halfway between the two groups of tune questions.
    best = lambda q: float((back @ ask[model][q]).max())
    yes, no = [best(q) for q, w in tune if w], [best(q) for q, w in tune if not w]
    lines = sorted(yes + no); line = max(lines, key=lambda t: sum(v >= t for v in yes) / len(yes) + sum(v < t for v in no) / len(no))
    line = round((line + max([v for v in lines if v < line], default=line)) / 2, 4)
    final = lambda q: name_of(mix(bm.scores(q), back @ ask[model][q], weight))
    report = {"passages": len(docs), "articles": len(set(ids)), "asked": sum(bool(w) for _, w in test), "off_topic": sum(not w for _, w in test),
              "words": grade(lambda q: name_of(bm.scores(q)), test), "meaning": grade(lambda q: name_of(back @ ask[model][q]), test), "both": grade(final, test),
              "refused_off_topic": sum(best(q) < line for q, w in test if not w), "refused_real": sum(best(q) < line for q, w in test if w)}
    print(json.dumps(report, indent=1)); print("line", line, "off-topic", sorted(round(best(q), 3) for q, w in test if not w), "real, lowest", sorted(round(best(q), 3) for q, w in test if w)[:8])
    for q, w in test:
        if w and not set(final(q)[:3]) & set(w): print("missed:", q, w, final(q)[:3])
    WEB.joinpath("index.json").write_text(json.dumps({"as_on": book["meta"].get("as_on"), "model": model, "weight": weight, "line": line,
        "docs": docs, "vectors": base64.b64encode(small.tobytes()).decode(), "report": report}, ensure_ascii=False, separators=(",", ":")))
    (HERE.parent / "tests/same-answers.json").write_text(json.dumps([{"q": q, "vector": ask[model][q].round(6).tolist(), "top": final(q)} for q, w in test[:6]]))


if __name__ == "__main__":
    main()
