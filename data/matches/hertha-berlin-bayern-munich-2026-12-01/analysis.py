"""Bayern Munich 6-1 Hertha Berlin (DFB-Pokal R16, 1 Dec 2026). Web path, no shot map / xG.
Parses the cached ESPN player-stats page and BBC Opta block, derives per-player and per-half numbers.
Rerun: python3 analysis.py -> derived.json"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
def md(key):
    return json.load(open(os.path.join(ROOT, "data/research", f"scrape_{key}.json")))["data"]["markdown"]

PLAYER_STATS = "2e02c448a482"   # https://www.espn.co.uk/football/player-stats/_/gameId/401932935
BBC = "2f92c4564203"            # https://www.bbc.com/sport/football/live/ckpqrv52v8xyt
ESPN_MATCH = "ec1529c5bea4"     # https://www.espn.co.uk/football/match/_/gameId/401932935/...

# --- ESPN player stats: names per group, then stat rows in the same order ---
text = md(PLAYER_STATS)
text = text[text.find("Bayern Munich\n"):text.find("### Glossary")]
teams = {}
for team, block in (("BAY", text[:text.find("Hertha Berlin\n")]), ("BSC", text[text.find("Hertha Berlin\n"):])):
    names, rows, gk_rows, in_gk = [], [], [], False
    for line in block.splitlines():
        line = line.strip()
        if line.startswith("| Goalkeepers"): in_gk = True
        m = re.match(r"\| \[([^\]]+?)[A-Z]\. ?[^\]]*\]\(.*\)#(\d+) \|", line)
        if m:
            full = re.match(r"\| \[(.+?)\]", line).group(1)
            names.append((full, in_gk)); continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells and all(re.fullmatch(r"\d+%?", c) for c in cells) and len(cells) >= 7:
            (gk_rows if len(cells) == 7 else rows).append(cells)
    out = [n for n, g in names if not g]; gks = [n for n, g in names if g]
    assert len(out) == len(rows) and len(gks) == len(gk_rows), (team, len(out), len(rows), len(gks), len(gk_rows))
    keys = ["G", "A", "SOG", "SHOT", "AC.PASS", "PASS", "TKL", "CLR", "DINT", "FC"]
    gkeys = ["GA", "SV", "SOGA", "CLR", "AC.PASS", "PASS", "PASS%"]
    teams[team] = {"outfield": {n: dict(zip(keys, map(int, r))) for n, r in zip(out, rows)},
                   "keepers": {n: dict(zip(gkeys, r)) for n, r in zip(gks, gk_rows)}}

# ESPN doubles the display name ("Aleksandar PavlovicA. Pavlovic"): keep the full name
def clean(n): return re.sub(r"[A-Z]\. ?\S.*$", "", n).strip() or n
for t in teams.values():
    t["outfield"] = {clean(k): v for k, v in t["outfield"].items()}
    t["keepers"] = {clean(k): v for k, v in t["keepers"].items()}

out = {"players": teams}
tot = lambda team, k: sum(p[k] for p in teams[team]["outfield"].values())
out["check_vs_team_stats"] = {
    "BAY_shots": [tot("BAY", "SHOT"), 33], "BSC_shots": [tot("BSC", "SHOT"), 12],
    "BAY_sog": [tot("BAY", "SOG"), 20], "BSC_sog": [tot("BSC", "SOG"), 5],
    "BAY_goals_by_players": [tot("BAY", "G"), 6], "BSC_goals": [tot("BSC", "G"), 1],
    "BAY_passes": [tot("BAY", "PASS") + sum(int(g["PASS"]) for g in teams["BAY"]["keepers"].values()), 599],
    "BSC_passes": [tot("BSC", "PASS") + sum(int(g["PASS"]) for g in teams["BSC"]["keepers"].values()), 421],
}

pav = teams["BAY"]["outfield"]["Aleksandar Pavlovic"]
out["pavlovic"] = {**pav, "pass_pct": round(100 * pav["AC.PASS"] / pav["PASS"], 1)}
out["BAY_conversion_pct"] = round(100 * 6 / 33, 1)          # goals / shots (ESPN team stats)
out["BAY_sog_conversion_pct"] = round(100 * 6 / 20, 1)
out["BSC_conversion_pct"] = round(100 * 1 / 12, 1)
gers = teams["BSC"]["keepers"]["Marius Gersbeck"]
out["gersbeck"] = gers
out["BAY_non_pavlovic_shots"] = tot("BAY", "SHOT") - pav["SHOT"]

# goal minutes (ESPN header / key events)
goals = [("BAY", 2), ("BAY", 12), ("BAY", 22), ("BSC", 45), ("BAY", 67), ("BAY", 82), ("BAY", 91)]
out["goals_by_half"] = {"BAY_1H": sum(t == "BAY" and m <= 45 for t, m in goals),
                        "BAY_2H": sum(t == "BAY" and m > 45 for t, m in goals),
                        "BSC_1H": sum(t == "BSC" and m <= 45 for t, m in goals),
                        "BSC_2H": sum(t == "BSC" and m > 45 for t, m in goals)}
out["BAY_goals_first_22_min"] = sum(t == "BAY" and m <= 22 for t, m in goals)
out["BAY_goals_after_60_subs"] = sum(t == "BAY" and m > 60 for t, m in goals)
out["BAY_goals_before_60"] = sum(t == "BAY" and m <= 60 for t, m in goals)

# leaders across both teams (outfield)
allp = [(n, t, s) for t in teams for n, s in teams[t]["outfield"].items()]
out["most_fouls"] = sorted([[n, t, s["FC"]] for n, t, s in allp], key=lambda r: -r[2])[:3]
out["most_shots"] = sorted([[n, t, s["SHOT"], s["SOG"], s["G"]] for n, t, s in allp], key=lambda r: -r[2])[:4]
out["worst_pass_pct_10plus"] = sorted([[n, t, s["AC.PASS"], s["PASS"], round(100*s["AC.PASS"]/s["PASS"],1)] for n, t, s in allp if s["PASS"] >= 10], key=lambda r: r[4])[:4]

json.dump(out, open(os.path.join(HERE, "derived.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
