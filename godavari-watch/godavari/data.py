"""Daily river flow and rain from Open-Meteo. The flow comes from GloFAS, a computer model of the world's rivers."""
import json
import pathlib
import urllib.request

import pandas as pd

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
RIVER = (17.25, 81.65)  # just upstream of Rajahmundry, before the river splits
RAIN = {  # six places the water comes from, nearest first
    "Bhadrachalam": (17.7, 80.9), "Sukma": (18.3, 81.3), "Peddapalli": (18.8, 79.9),
    "Bastar": (19.0, 81.9), "Chandrapur": (19.9, 79.3), "Balaghat": (21.0, 80.0)}
START, END = "1997-01-01", "2026-12-18"


def _get(name, url):
    path = DATA / name
    if not path.exists():
        DATA.mkdir(exist_ok=True)
        urllib.request.urlretrieve(url, path)
    return json.loads(path.read_text())


def flow():
    d = _get("river.json", "https://flood-api.open-meteo.com/v1/flood?daily=river_discharge"
             f"&latitude={RIVER[0]}&longitude={RIVER[1]}&start_date={START}&end_date={END}")["daily"]
    return pd.Series(d["river_discharge"], pd.to_datetime(d["time"]), dtype=float).dropna()


def rain():
    lat = ",".join(str(p[0]) for p in RAIN.values()); lon = ",".join(str(p[1]) for p in RAIN.values())
    rows = _get("rain.json", "https://archive-api.open-meteo.com/v1/archive?daily=precipitation_sum&timezone=GMT"
                f"&latitude={lat}&longitude={lon}&start_date={START}&end_date={END}")
    return pd.DataFrame({name: pd.Series(r["daily"]["precipitation_sum"], pd.to_datetime(r["daily"]["time"]), dtype=float)
                         for name, r in zip(RAIN, rows)})
