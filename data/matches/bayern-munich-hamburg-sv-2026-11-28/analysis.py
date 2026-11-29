"""Hamburg SV 0-0 Bayern Munich (28 Nov 2026). Derived numbers from the ESPN shot map (shots_espn.json).
ESPN labels Bayern 'MUN', Hamburg 'HSV'. Kimmich (Bayern) sent off 44' (ESPN header, BBC lineups).
Rerun: python3 analysis.py  -> derived.json"""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("shots_espn.json"))["shots"]

def minute(s):  # 45'+1' -> 45 (stoppage stays in its half)
    return int(re.match(r"(\d+)", s["minute"]).group(1))

def half(s):    # first half = minute <= 45 (incl. 45'+x); second = 46+
    return 1 if minute(s) <= 45 else 2

def agg(team, cond=lambda s: True):
    sh = [s for s in S if s["team"] == team and cond(s)]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "off_target": sum(s["outcome"] == "Off Target" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh),
            "xgot": round(sum(s["xgot"] for s in sh), 2)}

RED = 44  # Kimmich straight red 44'
# shots before the red card: minute < 44 (no shot at 44'); shot 9 at 45'+1' is after it
before_red = lambda s: minute(s) < RED and not s["minute"].startswith("45'+")
after_red = lambda s: not before_red(s)
out = {
    "BAY_all": agg("MUN"), "HSV_all": agg("HSV"),
    "BAY_1H": agg("MUN", lambda s: half(s) == 1), "BAY_2H": agg("MUN", lambda s: half(s) == 2),
    "HSV_1H": agg("HSV", lambda s: half(s) == 1), "HSV_2H": agg("HSV", lambda s: half(s) == 2),
    "BAY_before_red": agg("MUN", before_red), "BAY_after_red": agg("MUN", after_red),
    "HSV_before_red": agg("HSV", before_red), "HSV_after_red": agg("HSV", after_red),
}
bay = [s for s in S if s["team"] == "MUN"]
hsv = [s for s in S if s["team"] == "HSV"]
out["BAY_best_single_chance"] = max(([s["xg"], s["player"], s["minute"], s["outcome"]] for s in bay), key=lambda r: r[0])
out["HSV_best_single_chance"] = max(([s["xg"], s["player"], s["minute"], s["outcome"]] for s in hsv), key=lambda r: r[0])
out["HSV_best_xgot"] = max(([s["xgot"], s["player"], s["minute"], s["outcome"]] for s in hsv), key=lambda r: r[0])
out["BAY_shots_under_0.10_xg"] = sum(s["xg"] < 0.10 for s in bay)
out["BAY_xg_per_shot"] = round(out["BAY_all"]["xg"] / out["BAY_all"]["shots"], 3)
out["HSV_xg_per_shot"] = round(out["HSV_all"]["xg"] / out["HSV_all"]["shots"], 3)
out["HSV_set_piece"] = agg("HSV", lambda s: s["situation"] != "Regular Play")
out["BAY_set_piece"] = agg("MUN", lambda s: s["situation"] != "Regular Play")
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "on_target": 0, "blocked": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2)
    p["on_target"] += s["outcome"] in ("Goal", "Saved"); p["blocked"] += s["outcome"] == "Blocked"
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["on_target"], v["blocked"]] for k, v in players.items()),
                              key=lambda r: -r[3])
# cross-checks against ESPN team stats (data/research/scrape_e27c7e8613d6.json):
# shots 9 v 11, on goal 3 v 0, blocked 1 v 7 ; Match Leaders: Bischof 5 shots 0.11 xG, Groenbaek 2 shots 0.07 xG, Urbig 0.62 xGC
out["check"] = {"HSV_shots": [out["HSV_all"]["shots"], 9], "BAY_shots": [out["BAY_all"]["shots"], 11],
                "HSV_on_target": [out["HSV_all"]["on_target"], 3], "BAY_on_target": [out["BAY_all"]["on_target"], 0],
                "HSV_blocked": [out["HSV_all"]["blocked"], 1], "BAY_blocked": [out["BAY_all"]["blocked"], 7],
                "bischof": [players[("T. Bischof", "MUN")], "5 shots, 0.11 xG"],
                "groenbaek": [players[("A. Grønbaek", "HSV")], "2 shots, 0.07 xG"],
                "HSV_xg_vs_urbig_xgc": [out["HSV_all"]["xg"], 0.62]}
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
