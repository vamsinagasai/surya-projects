"""Learn from 1997 to 2018, choose a model on 2019 to 2021, and grade it on 2022 onwards.

Run: python -m godavari.train
"""
import json
import pathlib

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import RidgeCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from . import data
from .features import build

WEB = pathlib.Path(__file__).resolve().parent.parent / "web"
DAYS = range(1, 8)
CHOOSE, TEST = "2019-01-01", "2022-01-01"
MODELS = {
    "ridge": lambda: make_pipeline(StandardScaler(), RidgeCV(np.logspace(-1, 4, 12))),
    "trees": lambda: HistGradientBoostingRegressor(max_iter=120, learning_rate=.08, max_leaf_nodes=15,
                                                   min_samples_leaf=40, l2_regularization=5, random_state=0)}


def tree_rows(model):
    """Each tree as rows of [feature, threshold, left, right], or [-1, value] for a leaf."""
    trees = [[[-1, round(float(n["value"]), 5)] if n["is_leaf"] else
              [int(n["feature_idx"]), round(float(n["num_threshold"]), 5), int(n["left"]), int(n["right"])]
              for n in stage[0].nodes] for stage in model._predictors]
    return {"base": round(float(np.ravel(model._baseline_prediction)[0]), 6), "trees": trees}


class Both:
    """The plain average of the two models."""
    def __init__(self, a, b): self.a, self.b = a, b
    def predict(self, x): return (self.a.predict(x) + self.b.predict(x)) / 2


def monsoon(index):
    return np.isin(index.month, [6, 7, 8, 9, 10])


def main():
    flow = data.flow(); x = build(flow, data.rain()); lq = np.log(flow)
    weights, table, past = [], [], {}
    for h in DAYS:
        # The model predicts the change from today, so "nothing changes" is where it starts from.
        y = lq.shift(-h) - lq
        ok = x.notna().all(axis=1) & y.notna()
        lands = pd.Series(x.index + pd.Timedelta(days=h), x.index)  # a target must fall inside its own period
        learn, pick, test = ok & (lands < CHOOSE), ok & (x.index >= CHOOSE) & (lands < TEST), ok & (x.index >= TEST)
        real = flow.shift(-h)
        miss = lambda guess, rows: float((guess - real[rows]).abs()[monsoon(guess.index + pd.Timedelta(days=h))].mean())
        say = lambda m, rows: flow[rows] * np.exp(m.predict(x[rows]))
        fitted = {name: make().fit(x[learn], y[learn]) for name, make in MODELS.items()}
        fitted["both"] = Both(fitted["ridge"], fitted["trees"])
        chosen = {name: round(miss(say(m, pick), pick)) for name, m in fitted.items()}
        # The band is measured on 2019 to 2021, which the model did not learn from.
        name = min(chosen, key=chosen.get); best, ridge = fitted[name], fitted["ridge"]
        err = y[pick] - best.predict(x[pick])
        wet = monsoon(err.index + pd.Timedelta(days=h))
        band = {"wet": np.quantile(err[wet], [.1, .9]).round(4).tolist(), "dry": np.quantile(err[~wet], [.1, .9]).round(4).tolist()}
        guess = say(best, test); r = real[test]
        season = monsoon(guess.index + pd.Timedelta(days=h))
        lo, hi = (np.where(season, band["wet"][i], band["dry"][i]) for i in (0, 1))
        inside = ((r >= guess * np.exp(lo)) & (r <= guess * np.exp(hi)))
        table.append({"day": h, "model": round(miss(guess, test)), "same_as_today": round(miss(flow[test], test)),
                      "average_flow": round(float(r[season].mean())), "in_band": round(float(inside[season].mean()), 3), "chose": name, "choice": chosen})
        scale, reg = ridge[0], ridge[1]
        w = reg.coef_ / scale.scale_
        weights.append({"w": np.round(w, 6).tolist(), "b": round(float(reg.intercept_ - (w * scale.mean_).sum()), 6), "use": name,
                        **(tree_rows(fitted["trees"]) if name != "ridge" else {}), **band})
        for d, v in guess.items():
            past.setdefault(d, []).append(round(float(v)))
        print(table[-1])
    WEB.joinpath("model.json").write_text(json.dumps({
        "features": list(x), "places": data.RAIN, "river": data.RIVER, "days": weights, "table": table,
        "usual": {"high": round(float(np.quantile(flow.groupby(flow.index.year).max(), .5))), "record": round(float(flow.max())), "record_day": str(flow.idxmax().date())}}, separators=(",", ":")))
    first = pd.Timestamp(TEST) - pd.Timedelta(days=30)
    WEB.joinpath("history.json").write_text(json.dumps({
        "start": str(first.date()), "flow": flow[first:].round().astype(int).tolist(),
        "from": TEST, "guess": [past[d] if len(past.get(d, [])) == 7 else None for d in flow[TEST:].index]}))
    day = pd.Timestamp("2024-09-04"); back = data.rain()[:day].tail(30)
    (WEB.parent / "tests/same-answers.json").write_text(json.dumps({"day": str(day.date()), "flow": flow[:day].tail(30).tolist(),
        "rain": {p: back[p].tolist() for p in back}, "features": x.loc[day].round(6).tolist(), "guess": past[day]}))


if __name__ == "__main__":
    main()
