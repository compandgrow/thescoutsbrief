"""Paris Saint-Germain 2-0 Lorient (28 Nov 2026). Derived numbers from the ESPN shot map (shots_espn.json).
ESPN labels: 'PSG', 'LOR'. Rerun: python3 analysis.py"""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("shots_espn.json"))["shots"]

def minute(s):
    return int(re.match(r"(\d+)", s["minute"]).group(1))

def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "off_target": sum(s["outcome"] == "Off Target" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh),
            "xgot": round(sum(s["xgot"] for s in sh), 2)}

out = {"PSG_all": agg("PSG", 0, 99), "LOR_all": agg("LOR", 0, 99),
       "PSG_1H": agg("PSG", 0, 45), "PSG_2H": agg("PSG", 46, 99),
       "LOR_1H": agg("LOR", 0, 45), "LOR_2H": agg("LOR", 46, 99),
       # Lorient made 3 attacking subs 62'-76' (Balde, Bernardeau 62'; Le Bris, Kuzmic 71'; Mbamba 76')
       "LOR_before_80": agg("LOR", 0, 79), "LOR_80_on": agg("LOR", 80, 99),
       "PSG_80_on": agg("PSG", 80, 99)}
psg = [s for s in S if s["team"] == "PSG"]; lor = [s for s in S if s["team"] == "LOR"]
goals = [s for s in S if s["outcome"] == "Goal"]
out["goals"] = [[s["n"], s["player"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in goals]
out["PSG_xg_of_the_two_goals"] = round(sum(s["xg"] for s in goals if s["team"] == "PSG"), 2)
out["PSG_non_goal_xg"] = round(out["PSG_all"]["xg"] - out["PSG_xg_of_the_two_goals"], 2)
out["LOR_penalty"] = [[s["n"], s["player"], s["minute"], s["xg"], s["outcome"]] for s in lor if s["situation"] == "Penalty"]
out["LOR_xg_without_penalty"] = round(out["LOR_all"]["xg"] - sum(s["xg"] for s in lor if s["situation"] == "Penalty"), 2)
out["LOR_shot_minutes"] = [s["minute"] for s in lor]
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0, "xgot": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
    p["on_target"] += s["outcome"] in ("Goal", "Saved"); p["xgot"] = round(p["xgot"] + s["xgot"], 2)
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["goals"], v["on_target"], v["xgot"]] for k, v in players.items()), key=lambda r: -r[3])
for gk, opp in (("Safonov (PSG)", lor), ("Mvogo (LOR)", psg)):
    ot = [s for s in opp if s["outcome"] in ("Saved", "Goal")]
    out[f"GK {gk}"] = {"on_target_faced": len(ot), "saved": sum(s["outcome"] == "Saved" for s in ot),
                       "conceded": sum(s["outcome"] == "Goal" for s in ot), "xgot_faced": round(sum(s["xgot"] for s in ot), 2)}
best = lambda sh: max(sh, key=lambda s: s["xg"])
out["biggest_single_chance"] = {t: [b["n"], b["player"], b["minute"], b["xg"], b["outcome"], b["situation"]] for t, b in (("PSG", best(psg)), ("LOR", best(lor)))}
out["PSG_shots_before_first_goal"] = sum(1 for s in psg if s["n"] < goals[0]["n"])
out["check"] = {"PSG_shots_map_vs_team_stats": [out["PSG_all"]["shots"], 26], "LOR_shots": [out["LOR_all"]["shots"], 6],
                "PSG_on_target": [out["PSG_all"]["on_target"], 12], "LOR_on_target": [out["LOR_all"]["on_target"], 1],
                "PSG_blocked": [out["PSG_all"]["blocked"], 1], "LOR_blocked": [out["LOR_all"]["blocked"], 2],
                "xg_sum_vs_header": [[out["PSG_all"]["xg"], 2.70], [out["LOR_all"]["xg"], 1.39]]}
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
