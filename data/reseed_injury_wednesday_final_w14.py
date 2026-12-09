#!/usr/bin/env python3
"""Wednesday FINAL for Week 14 TNF MIN@NE (2026-12-09b). Copy of reseed_injury_wednesday_final_w13.py pattern.
Official Wed Game Status: vikings.com reg-14 + patriots.com reg-14 tables (both clubs, Mon/Tue/Wed + Game Status) and
nfl.com Week 14 injury report article (game statuses both clubs). Pulled 2026-12-09 ~4:25 PM ET.
patriots.com/vikings.com NE table shows DeMario Douglas and Tommy DeVito as UNSPECIFIED (Douglas Wed practice blank);
the nfl.com article lists only Drake Maye OUT for NE, so Douglas has no designation -> off.
Only MIN and NE rows change; other clubs stay on 2026-12-09a WORKING-WED (ESPN tags as-is).
Probable/no game status off the number (dropped); Out/Doubtful on (Doubtful 1.0); Q only with expected-impact judgment.
No invented injuries. Full valuation: data/injury-valuation/weeks/2026-W14-min-ne.json (+ 2026-W14-min-ne-official-raw.md).
"""
import json
from pathlib import Path
DATA = Path(__file__).resolve().parent
P = DATA / "injury-2026.json"
seed = json.loads(P.read_text())
NFL_ART = "https://www.nfl.com/news/nfl-week-14-injury-report-2026-season"
SRC = {"MIN": "https://www.vikings.com/team/injury-report/week/reg-14", "NE": "https://www.patriots.com/team/injury-report/week/reg-14"}
def find(team, name):
  for r in seed["teams"][team]:
    if r["name"] == name: return r
  raise KeyError(name)
def drop(team, name):
  n = len(seed["teams"][team]); seed["teams"][team] = [r for r in seed["teams"][team] if r["name"] != name]
  assert len(seed["teams"][team]) == n - 1, name
def upd(team, name, status, injury, note, impact=None, pos=None):
  r = find(team, name); r.update(status=status, injury=injury, source=SRC[team], on=True, note=note)
  if pos: r["pos"] = pos
  if impact is not None: r.update(impact=impact, impact_source="manual")
  return r

# ---- MIN ----
upd("MIN","Andrew Van Ginkel","OUT","Shoulder","Official Wed FINAL Out (DNP x3); season-ending shoulder surgery next week. Starting OLB/EDGE, Madden 85. Replacement Kyle Van Noy (80, no status, FP Wed) with Dallas Turner (84) on the other side: strong backup, but Flores pressure scheme leans on the OLB pair. Manual 0.35 vs auto 0.5.", impact=0.35, pos="EDGE")
upd("MIN","Isaiah Rodgers","OUT","Thigh","Official Wed FINAL Out (DNP x3). CB2 Madden 87 next to Byron Murphy Jr. (90). Replacement James Pierre (77) / Charles Demmings (69, no status). Real drop-off but NE passing game is DeVito with A.J. Brown on IR, so no matchup bump. Auto 0.25 kept (Q 0.09 -> Out 0.25).", pos="CB1")
upd("MIN","Myles Price","OUT","Groin","Official Wed FINAL Out (DNP x3). Depth WR / returner, Madden 66; Jefferson 96 and Addison 83 (no status, FP) healthy, Tai Felton 71 next. Manual 0.05 vs auto 0.25.", impact=0.05, pos="WR")
upd("MIN","Blake Cashman","QUESTIONABLE","Back","Official Wed FINAL Questionable (LP/LP/FP). MIKE LB Madden 91, defensive signal-caller; full practice Wednesday -> likely plays (P(play) ~0.85). Manual 0.15 x Q 0.35 = 0.05 expected (was auto 0.25 -> 0.09).", impact=0.15)

# ---- NE (no designation = plays -> off the number) ----
upd("NE","Drake Maye","OUT","Fibula","Official Wed FINAL Out (DNP x3; fractured right fibula). Tommy DeVito (Madden 64, FP, 4th start: W10/W12/W13) starts. Auto QB 1.5 kept; postmortems W12-W13 say the Maye term ran too big with DeVito, flagged but no weight change without Brett.")
for n in ["DeMario Douglas","Carlton Davis III","Christian Barmore","Christian Elliss"]:
  drop("NE", n)  # no game status on the official Wed sheet -> plays, off the number

seed["pulled"]="2026-12-09b"; seed["stamp"]="2026-12-09b"
seed["pulled_et"]="2026-12-09 4:25 PM ET (America/New_York)"; seed["phase"]="FINAL"
seed["sources"]=[SRC["MIN"], SRC["NE"], NFL_ART, "https://www.nfl.com/injuries/league/2026/reg14", "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries"]
prior = seed.get("note","")
seed["note"]=("FINAL 2026-12-09b Week 14 TNF MIN@NE after official Wed Game Status (vikings.com + patriots.com reg-14 tables + nfl.com Week 14 report). "
 "MIN OUT: Van Ginkel EDGE (manual 0.35), Isaiah Rodgers CB (auto 0.25), Myles Price WR (manual 0.05); Q: Cashman LB (manual 0.15, FP Wed). "
 "NE OUT: Drake Maye QB (auto 1.5, DeVito starts); Douglas, C. Davis, Barmore, Elliss no game status -> off. "
 "MIN/NE rows TNF-protected: later ESPN reseeds must not soften them. Other clubs unchanged from 2026-12-09a WORKING-WED (ESPN tags as-is). Doubtful 1.0. Standing manuals preserved."
 " | prior: " + prior[:600])
P.write_text(json.dumps(seed, indent=2, ensure_ascii=False)+"\n"); print("ok")
