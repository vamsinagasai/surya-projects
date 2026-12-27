"""What the model gets to see on a given day. web/model.js builds the same list, and a test compares them."""
import numpy as np
import pandas as pd

FLOW_DAYS, RAIN_DAYS, LONG = 7, 5, 30


def build(flow, rain):
    """Only today and the past. Nothing from tomorrow can leak in."""
    lq = np.log(flow)
    cols = {f"flow-{k}": lq.shift(k) for k in range(FLOW_DAYS)}
    for place in rain:
        r = rain[place].reindex(flow.index)
        for k in range(RAIN_DAYS):
            cols[f"{place}-{k}"] = np.log1p(r.shift(k))
        cols[f"{place}-month"] = np.log1p(r.rolling(LONG).sum())
    turn = np.asarray(flow.index.day_of_year) * 2 * np.pi / 365.25
    cols["sin"], cols["cos"] = pd.Series(np.sin(turn), flow.index), pd.Series(np.cos(turn), flow.index)
    return pd.DataFrame(cols)
