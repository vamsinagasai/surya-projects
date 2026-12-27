import numpy as np, pandas as pd
from godavari.features import build

def made_up(n=60):
    days = pd.date_range("2020-06-01", periods=n); rng = np.random.default_rng(0)
    return pd.Series(rng.uniform(100, 9000, n), days), pd.DataFrame({"a": rng.uniform(0, 40, n), "b": rng.uniform(0, 40, n)}, days)

def test_the_future_cannot_leak_in():
    flow, rain = made_up(); before = build(flow, rain).iloc[40]
    flow.iloc[41:] = 1e6; rain.iloc[41:] = 999
    pd.testing.assert_series_equal(before, build(flow, rain).iloc[40])

def test_first_month_is_left_out():
    flow, rain = made_up(); x = build(flow, rain)
    assert x.iloc[:29].isna().any(axis=1).all() and x.iloc[29:].notna().all().all()
