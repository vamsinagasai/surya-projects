"""Daily fund prices (NAV) from mfapi.in, which republishes the figures AMFI puts out."""
import json
import pathlib
import urllib.request
from concurrent.futures import ThreadPoolExecutor

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
INDEX = 120716  # UTI Nifty 50 Index Fund
FUNDS = {
    120716: "UTI Nifty 50 Index", 119528: "Aditya Birla Sun Life", 120465: "Axis", 118479: "Bandhan", 118269: "Canara Robeco",
    119250: "DSP", 118617: "Edelweiss", 118531: "Franklin India", 119018: "HDFC", 120586: "ICICI Prudential", 120152: "Kotak",
    118825: "Mirae Asset", 118632: "Nippon India", 119598: "SBI", 119160: "Tata"}


def fetch():
    folder = DATA / "nav"; folder.mkdir(parents=True, exist_ok=True)
    def one(code):
        path = folder / f"{code}.json"
        if not path.exists():
            urllib.request.urlretrieve(f"https://api.mfapi.in/mf/{code}", path)
        return code, json.loads(path.read_text())
    with ThreadPoolExecutor(5) as pool:
        return dict(pool.map(one, FUNDS))
