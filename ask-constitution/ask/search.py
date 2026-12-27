"""Two ways to search, and one that mixes them. web/search.js does the same, and a test compares them."""
import math
import re
from collections import Counter

import numpy as np

STOP = set("a an and are as at be by can could did do does for from has have how i if in is it its me my of on or our shall "
           "should so such that the their them then there these they this those to us was we were what when where which who "
           "whom why will with would you your happens get am any about".split())


def stem(w):
    for end, new in (("ies", "y"), ("sses", "ss"), ("ing", ""), ("ed", ""), ("es", "e"), ("s", "")):
        if w.endswith(end) and len(w) - len(end) >= 3 and not w.endswith("ss"):
            return w[:-len(end)] + new
    return w


def words(text):
    return [stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


class Words:
    """BM25: rare words that match count for more."""
    def __init__(self, texts, k=1.4, b=.7):
        self.docs = [Counter(words(t)) for t in texts]
        self.size = [sum(d.values()) for d in self.docs]
        self.mean = sum(self.size) / len(self.size)
        self.k, self.b = k, b
        seen = Counter(w for d in self.docs for w in d)
        self.idf = {w: math.log(1 + (len(texts) - n + .5) / (n + .5)) for w, n in seen.items()}

    def scores(self, query):
        out = np.zeros(len(self.docs))
        for w in set(words(query)) & self.idf.keys():
            for i, d in enumerate(self.docs):
                if w in d:
                    out[i] += self.idf[w] * d[w] * (self.k + 1) / (d[w] + self.k * (1 - self.b + self.b * self.size[i] / self.mean))
        return out


def mix(word_scores, meaning_scores, weight):
    """weight is how much the meaning counts. Word scores are squeezed to 0..1 first."""
    top = max(float(word_scores.max()), 8.0)
    return (1 - weight) * word_scores / top + weight * meaning_scores


def articles(scores, ids, k=5):
    """Best passages, one per Article."""
    out = []
    for i in np.argsort(-scores, kind="stable"):
        if ids[i] not in [ids[j] for j in out]:
            out.append(int(i))
        if len(out) == k:
            return out
    return out
