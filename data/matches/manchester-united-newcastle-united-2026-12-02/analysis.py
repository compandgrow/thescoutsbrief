"""Newcastle United 2-1 Manchester United (Premier League, 2 Dec 2026). Derived numbers from the ESPN shot map. Rerun: python3 analysis.py
shots_espn.json has all 25 of ESPN's shots (cached ESPN match page data/research/scrape_812178c19e4e.json).
On target = outcome Saved or Goal. Half split: first half = minutes <= 45 (incl. stoppage), second half = 46+.
Pochettino's first change: Mbeumo for Dorgu at half-time (ESPN 45', BBC 46')."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("shots_espn.json"))["shots"]
assert len(S) == 25
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(sh):
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "xgot": round(sum(s["xgot"] for s in sh), 2),
            "on_target_shotmap": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh)}
out = {}
for t in ("MAN", "NEW"):
    ts = [s for s in S if s["team"] == t]
    out[f"{t}_all"] = agg(ts)
    out[f"{t}_1st"] = agg([s for s in ts if minute(s) <= 45])
    out[f"{t}_2nd"] = agg([s for s in ts if minute(s) >= 46])
    out[f"{t}_outside_box_like"] = agg([s for s in ts if s["xg"] <= 0.03])
out["goals"] = [[s["n"], s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["MAN_shots_list"] = [[s["n"], s["player"], s["minute"], s["xg"], s["xgot"], s["outcome"]] for s in S if s["team"] == "MAN"]
# United shots with xG < 0.1 ("low quality")
man = [s for s in S if s["team"] == "MAN"]
out["MAN_low_quality_shots_xg_lt_0.1"] = sum(s["xg"] < 0.1 for s in man)
out["MAN_xg_excluding_shaw_goal"] = round(sum(s["xg"] for s in man if not (s["player"] == "L. Shaw" and s["outcome"] == "Goal")), 2)
out["MAN_before_88"] = agg([s for s in man if minute(s) < 88])
# Mbeumo (on at HT) involvement
out["mbeumo_shots"] = agg([s for s in S if s["player"] == "B. Mbeumo"])
out["fernandes_shots"] = agg([s for s in S if s["player"] == "B. Fernandes"])
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0, "xgot": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["xgot"] = round(p["xgot"] + s["xgot"], 2)
    p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["xgot"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["finishing_goals_minus_xg"] = {t: round(out[f"{t}_all"]["goals"] - out[f"{t}_all"]["xg"], 2) for t in ("MAN", "NEW")}
# Possession vs territory: United share of passes and of box touches (ESPN team stats / BBC Opta)
passes = {"NEW": 334, "MAN": 511}; box = {"NEW": 25, "MAN": 22}; poss = {"NEW": 40.1, "MAN": 59.9}
out["MAN_passes_per_box_touch"] = round(passes["MAN"] / box["MAN"], 1)
out["NEW_passes_per_box_touch"] = round(passes["NEW"] / box["NEW"], 1)
out["MAN_backward_share_of_passes_pct"] = round(103 / 511 * 100, 1)   # BBC Opta backward passes 103 of 511
out["NEW_backward_share_of_passes_pct"] = round(45 / 334 * 100, 1)
# BBC momentum table (minutes with most threat), transcribed from scrape_f6ee54567b35.json
mom_man = list(range(1, 15)) + list(range(17, 23)) + [33, 39, 40, 41] + [46] + list(range(54, 67)) + list(range(70, 75)) + list(range(77, 83)) + list(range(87, 91)) + ["90+1", "90+2", "90+3"]
out["BBC_momentum_MAN_minutes_count"] = len(mom_man)
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
