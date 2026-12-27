import pandas as pd
from sip.replay import monthly, replay, yearly_return

def test_uses_the_first_price_on_or_after_the_fifth():
    raw = {1: {"data": [{"date": d, "nav": n} for d, n in (("04-03-2020", "10"), ("07-03-2020", "12"), ("06-03-2020", "11"), ("30-03-2020", "9"))]}}
    assert monthly(raw).loc["2020-03", 1] == 11

def test_steady_growth():
    assert abs(yearly_return([1.01 ** (24 - i) for i in range(24)]) - (1.01 ** 12 - 1)) < 1e-6

def test_number_of_start_months():
    nav = pd.DataFrame({1: range(100, 150)}, index=[str(i) for i in range(50)]).astype(float)
    assert len(replay(nav, 3)) == 50 - 36
