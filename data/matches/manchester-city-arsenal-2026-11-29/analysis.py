"""Arsenal 2-2 Manchester City (Premier League, 29 Nov 2026, Emirates Stadium). Derived numbers from the ESPN shot map.
Rerun: python3 analysis.py
shots_espn.json has all 28 of ESPN's shots (cached ESPN match page data/research/scrape_67f22c04d60a.json;
same map on the ESPN team-stats page data/research/scrape_7fdc8d8efa7f.json). Team codes: ARS, MNC.
On target = outcome Saved or Goal. Half split: first half = minutes <= 45 (incl. stoppage), second half = 46+.
Windows: City lead 2-1 from 48' to 83'; Arsenal's triple sub at 58'."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("shots_espn.json"))["shots"]
assert len(S) == 28
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(sh):
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "xgot": round(sum(s["xgot"] for s in sh), 2),
            "on_target_shotmap": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh)}
out = {}
for t in ("ARS", "MNC"):
    ts = [s for s in S if s["team"] == t]
    out[f"{t}_all"] = agg(ts)
    out[f"{t}_1st"] = agg([s for s in ts if minute(s) <= 45])
    out[f"{t}_2nd"] = agg([s for s in ts if minute(s) >= 46])
    out[f"{t}_pre58"] = agg([s for s in ts if minute(s) < 58])
    out[f"{t}_58on"] = agg([s for s in ts if minute(s) >= 58])
    out[f"{t}_set_pieces"] = agg([s for s in ts if s["situation"] in ("From Corner", "Set Piece", "Free Kick", "Throw-in Set Piece")])
    out[f"{t}_open_play"] = agg([s for s in ts if s["situation"] in ("Regular Play", "Fast Break")])
out["goals"] = [[s["n"], s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["big_xg_chances"] = [[s["n"], s["player"], s["team"], s["minute"], s["xg"], s["outcome"]] for s in S if s["xg"] >= 0.2]
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
    p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["finishing"] = {t: round(out[f"{t}_all"]["goals"] - out[f"{t}_all"]["xg"], 2) for t in ("ARS", "MNC")}
# Gyokeres (on 58') individually: xG without a goal
g = players.get(("V. Gyökeres", "ARS")) or {}
out["gyokeres"] = g
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1, ensure_ascii=False))
