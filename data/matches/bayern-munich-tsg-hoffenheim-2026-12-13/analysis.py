"""TSG Hoffenheim 3-1 Bayern Munich (13 Dec 2026). Derived numbers from the ESPN shot map (shots_espn.json).
ESPN labels Bayern 'MUN', Hoffenheim 'TSG'. Rerun: python3 analysis.py -> derived.json"""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("shots_espn.json"))["shots"]
minute = lambda s: int(re.match(r"(\d+)", s["minute"]).group(1))
half = lambda s: 1 if minute(s) <= 45 else 2

def agg(team, cond=lambda s: True):
    sh = [s for s in S if s["team"] == team and cond(s)]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh), "goals": sum(s["outcome"] == "Goal" for s in sh),
            "xgot": round(sum(s["xgot"] for s in sh), 2)}
out = {"TSG_all": agg("TSG"), "BAY_all": agg("MUN"),
       "TSG_1H": agg("TSG", lambda s: half(s) == 1), "TSG_2H": agg("TSG", lambda s: half(s) == 2),
       "BAY_1H": agg("MUN", lambda s: half(s) == 1), "BAY_2H": agg("MUN", lambda s: half(s) == 2),
       "TSG_open_play": agg("TSG", lambda s: s["situation"] != "Penalty"),
       "TSG_penalties": agg("TSG", lambda s: s["situation"] == "Penalty"),
       "BAY_after_goal29": agg("MUN", lambda s: minute(s) > 29),
       "BAY_shots_after_HT": [s["player"] + " " + s["minute"] for s in S if s["team"] == "MUN" and half(s) == 2]}
tsg = [s for s in S if s["team"] == "TSG"]; bay = [s for s in S if s["team"] == "MUN"]
out["TSG_xg_per_shot"] = round(out["TSG_all"]["xg"] / out["TSG_all"]["shots"], 3)
out["BAY_xg_per_shot"] = round(out["BAY_all"]["xg"] / out["BAY_all"]["shots"], 3)
out["BAY_shots_under_0.10"] = sum(s["xg"] < 0.10 for s in bay)
out["goals_xg"] = [[s["player"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["tsg_first_xg_order"] = [[s["minute"], s["player"], s["xg"]] for s in tsg if s["xg"] >= 0.3]
pl = {}
for s in S:
    p = pl.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0.0, "on_target": 0, "goals": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["on_target"] += s["outcome"] in ("Goal", "Saved"); p["goals"] += s["outcome"] == "Goal"
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["on_target"], v["goals"]] for k, v in pl.items()), key=lambda r: -r[3])
out["check"] = {"TSG_shots": [out["TSG_all"]["shots"], 19], "BAY_shots": [out["BAY_all"]["shots"], 8],
                "TSG_on_target": [out["TSG_all"]["on_target"], 9], "BAY_on_target": [out["BAY_all"]["on_target"], 2],
                "TSG_blocked": [out["TSG_all"]["blocked"], 0], "BAY_blocked": [out["BAY_all"]["blocked"], 2],
                "TSG_xg_vs_ESPN_header": [out["TSG_all"]["xg"], 4.11], "BAY_xg_vs_ESPN_header": [out["BAY_all"]["xg"], 1.07],
                "hlozek": [pl[("A. Hlozek", "TSG")], "ESPN leaders: 7 shots, 3 SOG, 1.65 xG"],
                "diaz": [pl[("L. Díaz", "MUN")], "ESPN leaders: 3 shots, 1 SOG, 0.28 xG"]}
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
