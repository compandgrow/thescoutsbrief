"""Manchester United 3-1 Coventry City (Premier League, 5 Dec 2026, ESPN 401879210). Derived numbers. Rerun: python3 analysis.py
shots_espn.json = all 34 ESPN shots (cached ESPN match page data/research/scrape_522e6906341f.json).
On target = outcome Saved or Goal. Halves: first = minute <= 45 (incl. stoppage), second = 46+.
Team totals cross-checked against BBC Opta Match Stats (data/research/scrape_66aead5b235f.json): shots 24/10, on target 10/6.
BBC momentum table (team with most threat per minute) is parsed from the same BBC page."""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
S = json.load(open(os.path.join(HERE, "shots_espn.json")))["shots"]
assert len(S) == 34
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(sh):
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2), "xgot": round(sum(s["xgot"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh), "off_target": sum(s["outcome"] == "Off Target" for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh), "goals": sum(s["outcome"] == "Goal" for s in sh)}
out = {}
for t in ("MAN", "COV"):
    ts = [s for s in S if s["team"] == t]
    out[f"{t}_all"] = agg(ts)
    out[f"{t}_1st"] = agg([s for s in ts if minute(s) <= 45])
    out[f"{t}_2nd"] = agg([s for s in ts if minute(s) >= 46])
    out[f"{t}_first_10_min"] = agg([s for s in ts if minute(s) <= 10])
    out[f"{t}_non_penalty"] = agg([s for s in ts if s["situation"] != "Penalty"])
    out[f"{t}_after_69_cunha_off"] = agg([s for s in ts if minute(s) >= 69])
    out[f"{t}_46_to_68"] = agg([s for s in ts if 46 <= minute(s) <= 68])
out["goals"] = [[s["n"], s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0, "xgot": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["xgot"] = round(p["xgot"] + s["xgot"], 2)
    p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["xgot"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["finishing_goals_minus_xg"] = {t: round(out[f"{t}_all"]["goals"] - out[f"{t}_all"]["xg"], 2) for t in ("MAN", "COV")}
# COV xG on shots Lammens faced (on target, excl. none) vs MAN
out["COV_xgot_on_target_shots"] = round(sum(s["xgot"] for s in S if s["team"] == "COV" and s["outcome"] in ("Saved", "Goal")), 2)
out["COV_xgot_saved_by_lammens"] = round(sum(s["xgot"] for s in S if s["team"] == "COV" and s["outcome"] == "Saved"), 2)
out["MAN_xgot_saved_by_rushworth"] = round(sum(s["xgot"] for s in S if s["team"] == "MAN" and s["outcome"] == "Saved"), 2)
# BBC Opta momentum table: team with most threat per minute
bbc = json.load(open(os.path.join(ROOT, "research", "scrape_66aead5b235f.json")))["data"]["markdown"]
sec = bbc[bbc.index("## Match momentum"):bbc.index("## Match Stats")]
rows = re.findall(r"\|\s*(?:KOKick off<br>|HTHalf time<br>|FTFull time<br>)?(\d+)'(?:\+(\d+))?\s*\|\s*(Man Utd|Coventry)<br>", sec)
mom = [(int(m), int(a or 0), team) for m, a, team in rows]
def count(f): return {"Man Utd": sum(1 for m, a, t in mom if f(m) and t == "Man Utd"), "Coventry": sum(1 for m, a, t in mom if f(m) and t == "Coventry")}
out["BBC_momentum_minutes"] = {"all": count(lambda m: True), "1st": count(lambda m: m <= 45), "2nd": count(lambda m: m >= 46),
                               "46_68": count(lambda m: 46 <= m <= 68), "69_end": count(lambda m: m >= 69), "rows": len(mom)}
out["BBC_momentum_COV_minutes_list"] = [f"{m}'" + (f"+{a}" if a else "") for m, a, t in mom if t == "Coventry"]
json.dump(out, open(os.path.join(HERE, "derived.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
