"""Shot-map splits: python3 analysis.py"""
import json, os
d = json.load(open(os.path.join(os.path.dirname(__file__), "shots_espn.json")))["shots"]
def mins(s):
    a = s["minute"].replace("'", "").split("+")
    return int(a[0]) + (int(a[1]) * 0.01 if len(a) > 1 else 0)
for t in ("CHE", "AVL"):
    for name, f in (("all", lambda m: True), ("before_55", lambda m: m < 55), ("from_55", lambda m: m >= 55)):
        x = [s for s in d if s["team"] == t and f(mins(s))]
        print(t, name, len(x), "shots", round(sum(s["xg"] for s in x), 2), "xG", "best", max(s["xg"] for s in x))
