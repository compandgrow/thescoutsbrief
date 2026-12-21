"""Arsenal 3-2 Man United (20 Dec 2026, PL). Derived numbers from the ESPN shot map. Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2), "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh), "goals": sum(s["outcome"] == "Goal" for s in sh)}
out = {}
for t in ("ARS", "MAN"):
    out[t + "_1st"] = agg(t, 0, 45); out[t + "_2nd"] = agg(t, 46, 99)
    out[t + "_all"] = agg(t, 0, 99); out[t + "_xgot"] = round(sum(s["xgot"] for s in S if s["team"] == t), 2)
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "sot": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"; p["sot"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["sot"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["goals"] = [[s["minute"], s["player"], s["team"], s["xg"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["big_misses_xg_ge_0.2"] = [[s["minute"], s["player"], s["team"], s["outcome"], s["xg"]] for s in S if s["xg"] >= 0.2 and s["outcome"] != "Goal"]
# BBC/ESPN form (data/form/360.json, 359.json) is read in-place, not recomputed here.
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
