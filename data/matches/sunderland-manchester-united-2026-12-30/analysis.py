"""Shot-map splits: python3 analysis.py"""
import json, os
d = json.load(open(os.path.join(os.path.dirname(__file__), "shots_espn.json")))["shots"]
m = lambda s: int(s["minute"].split("'")[0])
for t in ("MAN", "SUN"):
    for name, f in (("all", lambda x: True), ("1st half", lambda x: x <= 45), ("2nd half", lambda x: x > 45)):
        x = [s for s in d if s["team"] == t and f(m(s))]
        print(t, name, len(x), "shots", sum(s["outcome"] in ("Goal", "Saved") for s in x), "on target", round(sum(s["xg"] for s in x), 2), "xG")
