"""Barcelona 2-1 Manchester City (UCL league phase, 8 Dec 2026). Derived numbers from ESPN shot data (shots_espn.json, 24 shots).
Rerun: python3 analysis.py  (writes derived.json)
Note: ESPN shot-map outcomes for City's two woodwork hits are inconsistent (Fernandez 23' listed 'Saved', Khusanov 90'+2' 'Blocked',
both reported as hitting the post by ESPN/BBC). Use team-stats totals (8 shots, 6 on target, 2 woodwork) for City outcomes; use the
shot map only for xG, minutes and shot counts."""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s):
    m = re.match(r"(\d+)'(?:\+(\d+))?", s["minute"]); return int(m.group(1)) + (int(m.group(2)) / 100 if m.group(2) else 0)
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) < hi + 1]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "goals": sum(s["outcome"] == "Goal" for s in sh), "xgot": round(sum(s["xgot"] for s in sh), 2)}
out = {}
for t in ("BAR", "MNC"):
    out[f"{t}_all"] = agg(t, 0, 99)
    out[f"{t}_1H"] = agg(t, 0, 45)
    out[f"{t}_2H"] = agg(t, 46, 99)
    out[f"{t}_0_65"] = agg(t, 0, 65)      # before City's triple change at 66'
    out[f"{t}_66_on"] = agg(t, 66, 99)
    out[f"{t}_set_piece_xg"] = round(sum(s["xg"] for s in S if s["team"] == t and s["situation"] in ("From Corner", "Set Piece", "Free Kick", "Throw-in Set Piece")), 2)
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[3])
out["goals"] = [[s["n"], s["minute"], s["player"], s["team"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["BAR_xgot_faced_by_Donnarumma"] = round(sum(s["xgot"] for s in S if s["team"] == "BAR" and s["outcome"] in ("Saved", "Goal")), 2)
# BBC match momentum table (scrape_a0a0778ed19e.json): minutes where each team had most threat, 1' to 90'+4 (95 rows incl. HT 45'+1)
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
