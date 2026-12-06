"""Tottenham Hotspur 1-1 Arsenal (6 Dec 2026). Derived numbers from the ESPN shot map and the BBC match-momentum table.
Rerun from this folder: python3 analysis.py
Key event: Arsenal triple substitution 61'-62' (Gyökeres for Havertz 61', Hincapié for Calafiori 61', Merino for Ødegaard 62';
BBC line-ups / ESPN Formations & Lineups) -> split shots and momentum minutes before (0-60') and after (61'-end)."""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
BBC = "../../research/scrape_6f69040fcd84.json"  # https://www.bbc.com/sport/football/live/c820qgwwkp40t
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
SP = ("From Corner", "Set Piece", "Free Kick")
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    xg = round(sum(s["xg"] for s in sh), 2)
    return {"shots": len(sh), "xg": xg, "xg_per_shot": round(xg / len(sh), 2) if sh else 0,
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh), "off_target": sum(s["outcome"] == "Off Target" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh), "xgot": round(sum(s["xgot"] for s in sh), 2),
            "set_piece_shots": sum(s["situation"] in SP for s in sh), "set_piece_xg": round(sum(s["xg"] for s in sh if s["situation"] in SP), 2)}
W = {"1st": (0, 45), "2nd": (46, 99), "all": (0, 99), "pre_sub_0_60": (0, 60), "post_sub_61_end": (61, 99)}
out = {f"{t}_{k}": agg(t, lo, hi) for t in ("TOT", "ARS") for k, (lo, hi) in W.items()}

# BBC "Match momentum" table view: one row per minute, "Team with most threat"
md = json.load(open(BBC))["data"]["markdown"]
rows = re.findall(r"^\| (?:KOKick off<br>|HTHalf time<br>|FTFull time<br>)?(\d+)'(?:\+(\d+))? \| (Spurs|Arsenal)<br>", md, re.M)
mom = [(int(m), int(x or 0), "TOT" if t == "Spurs" else "ARS") for m, x, t in rows]
def mcount(lo, hi):
    sel = [t for m, x, t in mom if lo <= m <= hi]
    return {"TOT": sel.count("TOT"), "ARS": sel.count("ARS"), "rows": len(sel)}
out["momentum_rows_total"] = len(mom)
out["momentum"] = {k: mcount(lo, hi) for k, (lo, hi) in W.items()}
out["momentum"]["opening_10_32"] = mcount(10, 32)
out["momentum"]["kudus_goal_spell_36_44"] = mcount(36, 44)

players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["goals"] = [[s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["TOT_best_chance"] = max(([s["player"], s["minute"], s["xg"], s["outcome"]] for s in S if s["team"] == "TOT"), key=lambda r: r[2])
out["ARS_best_chance"] = max(([s["player"], s["minute"], s["xg"], s["outcome"]] for s in S if s["team"] == "ARS"), key=lambda r: r[2])
out["TOT_67min_sequence"] = [[s["player"], s["xg"], s["outcome"]] for s in S if s["team"] == "TOT" and minute(s) == 67]
out["ARS_starters_with_0_shots"] = [p for p in ["K. Havertz", "R. Calafiori", "E. Konsa", "D. Raya"] if not any(s["player"] == p for s in S)]
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
