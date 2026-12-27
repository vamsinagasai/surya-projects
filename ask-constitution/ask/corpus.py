"""Cut the Constitution into short passages that each know which Article they came from."""
import json
import pathlib
import re
import urllib.request

URL = "https://raw.githubusercontent.com/raksidehigh/constitution-of-india/main/data/constitution.json"
DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
WORDS = 110


def clean(text):
    text = re.sub(r"\[\^\d+\]", "", text)          # footnote marks
    text = re.sub(r"[\[\]]|\*{3,}", "", text)      # brackets around amended text
    return re.sub(r"[ \t]+", " ", text).strip()


def source():
    path = DATA / "constitution.json"
    if not path.exists():
        DATA.mkdir(exist_ok=True)
        urllib.request.urlretrieve(URL, path)
    return json.loads(path.read_text())


def passages(book=None):
    book = book or source()
    out = [{"id": "Preamble", "title": "Preamble", "text": clean(book["preamble"])}]
    for a in book["articles"]:
        body = clean(a["text"])
        if a["omitted"] or not body:
            continue
        part = []
        lines = [l.strip() for l in body.split("\n") if l.strip()]
        for line in lines:
            if part and len(" ".join(part + [line]).split()) > WORDS:
                out.append({"id": a["number"], "title": a["title"], "text": "\n".join(part)}); part = []
            part.append(line)
        out.append({"id": a["number"], "title": a["title"], "text": "\n".join(part)})
    return out
