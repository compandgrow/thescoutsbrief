"""Manchester United 0-4 Brentford (Premier League, 28 Nov 2026). Derived numbers from the ESPN shot map. Rerun: python3 analysis.py
shots_espn.json has all 37 of ESPN's shots (cached ESPN match page data/research/scrape_4316c884d912.json).
On target = outcome Saved or Goal (every such shot has xGOT > 0; no other shot does).
Half split: first half = minutes <= 45 (incl. stoppage), second half = 46+."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("shots_espn.json"))["shots"]
assert len(S) == 37
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(sh):
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "xgot": round(sum(s["xgot"] for s in sh), 2),
            "on_target_shotmap": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh)}
out = {}
for t in ("MAN", "BRE"):
    ts = [s for s in S if s["team"] == t]
    out[f"{t}_all"] = agg(ts)
    out[f"{t}_1st"] = agg([s for s in ts if minute(s) <= 45])
    out[f"{t}_2nd"] = agg([s for s in ts if minute(s) >= 46])
    out[f"{t}_set_pieces"] = agg([s for s in ts if s["situation"] in ("From Corner", "Set Piece", "Free Kick", "Throw-in Set Piece")])
    out[f"{t}_open_play"] = agg([s for s in ts if s["situation"] in ("Regular Play", "Fast Break")])
out["goals"] = [[s["n"], s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["BRE_goal_xg_sum"] = round(sum(s["xg"] for s in S if s["outcome"] == "Goal"), 2)
out["MAN_saved"] = [[s["n"], s["player"], s["minute"], s["xg"], s["xgot"]] for s in S if s["team"] == "MAN" and s["outcome"] == "Saved"]
out["MAN_big_xg_misses"] = [[s["n"], s["player"], s["minute"], s["xg"], s["outcome"]] for s in S if s["team"] == "MAN" and s["xg"] >= 0.2]
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
    p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
# Finishing: goals minus xG
out["finishing"] = {t: round(out[f"{t}_all"]["goals"] - out[f"{t}_all"]["xg"], 2) for t in ("MAN", "BRE")}
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
