"""Atlético de Madrid 5-6 Real Betis (LaLiga, 6 Dec 2026). Derived numbers from the ESPN shot map
and ESPN player stats. Rerun: python3 analysis.py  (from this folder)
Key event: Atlético triple substitution at 56' at 2-4 down (Koke for Barrios, Mendoza for Cardoso,
Álvarez for Lee Kang-In; BBC lineups / ESPN subs) -> split shots 0-55' vs 56'-end."""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def stoppage(s): return "+" in s["minute"]
ON = ("Saved", "Goal")
def agg(team, lo, hi, first_half_stoppage_in=True):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2), "xgot": round(sum(s["xgot"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ON for s in sh), "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "off_target": sum(s["outcome"] == "Off Target" for s in sh), "goals": sum(s["outcome"] == "Goal" for s in sh),
            "fast_break_shots": sum(s["situation"] == "Fast Break" for s in sh),
            "fast_break_goals": sum(s["situation"] == "Fast Break" and s["outcome"] == "Goal" for s in sh),
            "corner_shots": sum(s["situation"] == "From Corner" for s in sh)}
# no first-half stoppage-time shots exist in the map (last 1st-half shot 39'; next 46'), so 0-45 / 46-99 is a clean split
out = {f"{t}_{k}": agg(t, lo, hi) for t in ("ATM", "BET") for k, (lo, hi) in
       {"1st": (0, 45), "2nd": (46, 99), "all": (0, 99), "pre_triple_sub_0_55": (0, 55), "post_triple_sub_56_end": (56, 99),
        "after_betis_subs_70_end": (70, 99)}.items()}

# shot-map totals vs ESPN team stats (Team Stats / Shots block, scrape_27da2cac834c.json): shots 15/13, on goal 7/9, blocked 3/1, xG 3.21/1.85
out["check_vs_team_stats"] = {"team_stats": {"ATM": {"shots": 15, "on_target": 7, "blocked": 3, "xg": 3.21},
                                             "BET": {"shots": 13, "on_target": 9, "blocked": 1, "xg": 1.85}},
                              "shot_map": {t: {k: out[f"{t}_all"][k] for k in ("shots", "on_target", "blocked", "xg")} for t in ("ATM", "BET")}}

players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ON
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
goals = [s for s in S if s["outcome"] == "Goal"]
out["goals"] = [[s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in goals]
# running score after each goal
h = a = 0; run = []
for s in goals:
    h += s["team"] == "ATM"; a += s["team"] == "BET"; run.append(f"{s['minute']} {s['player']} {h}-{a}")
out["running_score"] = run
low = [s for s in goals if s["team"] == "BET" and s["xg"] <= 0.13]
out["BET_goals_xg_le_0.13"] = {"count": len(low), "xg_sum": round(sum(s["xg"] for s in low), 2),
                              "shots": [[s["player"], s["minute"], s["xg"], s["xgot"]] for s in low]}
out["BET_goals_minus_xg"] = round(out["BET_all"]["goals"] - out["BET_all"]["xg"], 2)
out["ATM_goals_minus_xg"] = round(out["ATM_all"]["goals"] - out["ATM_all"]["xg"], 2)
out["BET_shots_per_goal"] = round(out["BET_all"]["shots"] / out["BET_all"]["goals"], 2)

# Scout's pick score (no ratings on the web path). ESPN player-stats rows (scrape_221fe9d99e19.json), outfield:
# TCH, G, A, xG, xA, SOG, SHOT, BCC, DINT, DUELW; minutes from BBC/ESPN subs.
P = {  # name: (team, mins, TCH, G, A, xG, xA, SOG, SHOT, BCC, DINT, DUELW)
 "G. Simeone": ("ATM", 87, 70, 1, 1, .34, .09, 1, 3, 0, 7, 3), "J. David": ("ATM", 90, 36, 1, 1, 1.30, .16, 1, 2, 1, 4, 5),
 "J. Álvarez": ("ATM", 34, 22, 0, 1, .02, .67, 0, 1, 1, 0, 0), "A. Ortiz": ("ATM", 3, 12, 0, 0, 0, .04, 0, 0, 0, 1, 2),
 "Á. Baena": ("ATM", 90, 92, 1, 0, .46, .05, 2, 3, 0, 5, 0), "M. Llorente": ("ATM", 90, 80, 0, 0, .03, .54, 1, 1, 1, 3, 2),
 "J. Cardoso": ("ATM", 56, 68, 0, 0, 0, .01, 0, 0, 0, 7, 3), "Koke": ("ATM", 34, 67, 0, 0, .10, .17, 0, 1, 0, 4, 2),
 "P. Barrios": ("ATM", 56, 55, 0, 0, .03, .31, 0, 1, 1, 1, 1), "L. Kang-In": ("ATM", 56, 46, 0, 1, 0, .10, 0, 0, 0, 1, 3),
 "R. Mendoza": ("ATM", 34, 38, 0, 0, 0, .01, 0, 0, 0, 3, 1), "M. Pubill": ("ATM", 90, 109, 1, 0, .15, .01, 1, 2, 0, 11, 7),
 "D. Hancko": ("ATM", 90, 101, 0, 0, 0, .04, 0, 0, 0, 9, 1), "D. Martinez": ("ATM", 73, 50, 0, 0, 0, .01, 0, 0, 0, 8, 4),
 "A. Grimaldo": ("ATM", 17, 23, 1, 0, .79, .01, 1, 1, 0, 2, 1),
 "A. Ezzalzouli": ("BET", 90, 60, 2, 0, .75, .03, 3, 3, 0, 3, 5), "C. Hernández": ("BET", 70, 32, 1, 0, .16, .09, 1, 2, 0, 5, 2),
 "Antony": ("BET", 20, 21, 0, 1, 0, .02, 0, 0, 1, 2, 1), "T. Parrott": ("BET", 20, 11, 1, 0, .48, 0, 1, 1, 0, 1, 2),
 "M. Roca": ("BET", 90, 61, 0, 0, 0, .02, 0, 0, 0, 5, 2), "N. Deossa": ("BET", 90, 54, 1, 1, .03, .02, 2, 2, 1, 12, 8),
 "Isco": ("BET", 58, 49, 1, 0, .13, .23, 1, 1, 1, 3, 2), "P. Fornals": ("BET", 70, 47, 0, 2, .01, .30, 0, 1, 1, 7, 8),
 "D. Ceballos": ("BET", 32, 26, 0, 1, 0, .23, 0, 0, 1, 5, 1), "F. García": ("BET", 90, 77, 0, 0, .01, .02, 0, 1, 0, 13, 8),
 "M. Bartra": ("BET", 90, 64, 0, 0, .01, .01, 0, 1, 0, 11, 3), "H. Bellerín": ("BET", 77, 56, 0, 1, .28, .06, 1, 1, 0, 13, 1),
 "Natan": ("BET", 90, 47, 0, 0, 0, .01, 0, 0, 0, 9, 1), "Á. Ortiz": ("BET", 13, 12, 0, 0, 0, 0, 0, 0, 0, 3, 1)}
def score(v):
    _, _, tch, g, a, xg, xa, sog, sh, bcc, dint, duelw = v
    return round(3 * g + 2 * a + xg + xa + 0.5 * sog + 0.5 * bcc + 0.15 * dint + 0.15 * duelw + 0.01 * tch, 2)
out["scout_score_formula"] = "3*G + 2*A + xG + xA + 0.5*SOG + 0.5*BCC + 0.15*DINT + 0.15*DUELW + 0.01*TCH (outfield; ESPN player stats)"
out["scout_score"] = sorted(([k, v[0], v[1], score(v)] for k, v in P.items()), key=lambda r: -r[3])
# goalkeepers (ESPN player stats GK rows): GA, SV, SOGA, xGC, xGOTC, GP
out["goalkeepers"] = {"J. Oblak": {"GA": 6, "SV": 3, "SOGA": 9, "xGC": 1.85, "xGOTC": 3.32, "GP": -2.68},
                      "Á. Valles": {"GA": 5, "SV": 2, "SOGA": 7, "xGC": 3.21, "xGOTC": 4.04, "GP": -0.96}}
out["BET_xgot_on_target"] = round(sum(s["xgot"] for s in S if s["team"] == "BET" and s["outcome"] in ON), 2)
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
