import json, pathlib
from ask.corpus import passages, source, clean
from ask.search import Words, words

def test_every_live_article_is_covered():
    book = source(); have = {p["id"] for p in passages(book)}
    assert {a["number"] for a in book["articles"] if not a["omitted"] and clean(a["text"])} <= have

def test_no_text_is_lost_when_cutting():
    book = source(); a = next(a for a in book["articles"] if a["number"] == "19")
    whole = " ".join(clean(a["text"]).split()); parts = " ".join(" ".join(p["text"].split()) for p in passages(book) if p["id"] == "19")
    assert parts == whole

def test_expected_articles_exist():
    have = {p["id"] for p in passages()}
    sets = json.loads((pathlib.Path(__file__).parent.parent / "ask/questions.json").read_text())
    for q, want in sets["tune"] + sets["test"]:
        assert set(want) <= have, q
    assert not {q for q, _ in sets["tune"]} & {q for q, _ in sets["test"]}

def test_rare_words_count_more():
    s = Words(["law court law", "law river", "law law"]).scores("river law")
    assert s.argmax() == 1 and words("Rivers") == ["river"]
