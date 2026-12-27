"""Replay the same monthly investment from every possible start month.

Run: python -m sip.replay
"""
import json
import pathlib

import duckdb
import numpy as np
import pandas as pd

from .data import FUNDS, INDEX, fetch

HERE = pathlib.Path(__file__).resolve().parent
WEB = HERE.parent / "web"
YEARS = (3, 5, 7, 10)


def monthly(raw):
    rows = pd.DataFrame([(c, r["date"], r["nav"]) for c, d in raw.items() for r in d["data"]], columns=["code", "date", "nav"])
    con = duckdb.connect(); con.register("raw", rows)
    return con.execute((HERE / "monthly.sql").read_text()).df().pivot(index="month", columns="code", values="nav")


def yearly_return(worth):
    """worth[i] is what one rupee put in at month i has become. Finds the steady yearly rate that explains the total."""
    n = len(worth); total = float(np.sum(worth)); lo, hi = -.05, .1
    ages = np.arange(n, 0, -1)
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if np.sum((1 + mid) ** ages) < total else (lo, mid)
    return (1 + lo) ** 12 - 1


def replay(nav, years):
    """A table of yearly returns: one row for each start month, one column for each fund."""
    n = years * 12; out = {}
    for s in range(len(nav) - n):
        window = nav.iloc[s:s + n + 1].to_numpy()
        out[nav.index[s]] = [yearly_return(window[-1, i] / window[:-1, i]) for i in range(window.shape[1])]
    return pd.DataFrame(out, index=nav.columns).T


def main():
    nav = monthly(fetch()); assert not nav.isna().any().any(), nav.isna().sum()
    print(nav.index[0], nav.index[-1], nav.shape)
    summary = {}
    for y in YEARS:
        r = replay(nav, y); rest = r.drop(columns=INDEX); wins = rest.gt(r[INDEX], axis=0)
        summary[y] = {"starts": len(r), "beat": round(float(wins.to_numpy().mean()), 4), "per_fund": {str(c): round(float(wins[c].mean()), 4) for c in rest},
                      "index_low": round(float(r[INDEX].min()), 4), "index_mid": round(float(r[INDEX].median()), 4), "index_high": round(float(r[INDEX].max()), 4)}
        print(y, {k: v for k, v in summary[y].items() if k != "per_fund"}, {FUNDS[int(k)]: v for k, v in summary[y]["per_fund"].items()})
    # Does a good first five years tell you anything about the next five?
    r = replay(nav, 5); gap = r.drop(columns=INDEX).sub(r[INDEX], axis=0)
    links = [float(gap.iloc[i].rank().corr(gap.iloc[i + 60].rank())) for i in range(len(gap) - 60)]
    summary["repeat"] = {"low": round(min(links), 2), "mid": round(float(np.median(links)), 2), "high": round(max(links), 2), "pairs": len(links)}
    print("rank link between back-to-back 5 year stretches", summary["repeat"])
    WEB.joinpath("data.json").write_text(json.dumps({"months": list(nav.index), "index": INDEX, "funds": [
        {"code": c, "name": n, "nav": nav[c].round(4).tolist()} for c, n in FUNDS.items()], "summary": summary}, separators=(",", ":")))
    (HERE.parent / "tests/same-answers.json").write_text(json.dumps([{"start": r.index[i], "years": 5, "returns": {str(c): round(float(v), 6) for c, v in r.iloc[i].items()}} for i in (0, 40, len(r) - 1)]))


if __name__ == "__main__":
    main()
