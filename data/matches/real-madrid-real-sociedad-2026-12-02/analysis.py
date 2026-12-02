"""Real Sociedad 0-4 Real Madrid (2 Dec 2026). Derived numbers from the ESPN shot map. Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2), "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh), "goals": sum(s["outcome"] == "Goal" for s in sh),
            "xgot": round(sum(s["xgot"] for s in sh), 2), "set_piece_shots": sum(s["situation"] in ("From Corner", "Set Piece", "Free Kick") for s in sh)}
# halves, and before/after Real Sociedad's triple substitution at 59'
out = {f"{t}_{k}": agg(t, lo, hi) for t in ("RMA", "RSO") for k, (lo, hi) in
       {"1st": (0, 45), "2nd": (46, 99), "all": (0, 99), "pre59": (0, 58), "post59": (59, 99)}.items()}
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["RMA_goals"] = [[s["player"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["RMA_goals_xg_sum"] = round(sum(s["xg"] for s in S if s["outcome"] == "Goal"), 2)
out["RSO_best_chance_xg"] = max(s["xg"] for s in S if s["team"] == "RSO")
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
