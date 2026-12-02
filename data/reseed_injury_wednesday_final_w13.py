#!/usr/bin/env python3
"""Wednesday FINAL for Week 13 TNF KC@LAR (2026-12-02b). Copy of reseed_injury_wednesday_final_w11.py pattern.
Official Wed Game Status: chiefs.com reg-13 table (KC Mon/Tue/Wed + Game Status) + nfl.com Week 13 injury report article
(game statuses both clubs). therams.com reg-13 table showed LAR Game Status UNSPECIFIED at pull, so LAR statuses come
from the nfl.com article (RAMS OUT: Coleman Shelton only; everyone else on the LAR sheet has no designation).
Pulled 2026-12-02 ~4:20 PM ET. Only KC and LAR rows change; other clubs stay on 2026-12-02a WORKING-WED (ESPN tags as-is).
Probable/no game status off the number (dropped); Out/Doubtful on (Doubtful 1.0); Q only with expected-impact judgment.
No invented injuries. Full valuation: data/injury-valuation/weeks/2026-W13-kc-lar.json (+ 2026-W13-kc-lar-official-raw.md).
"""
import json
from pathlib import Path
DATA = Path(__file__).resolve().parent
P = DATA / "injury-2026.json"
seed = json.loads(P.read_text())
NFL_ART = "https://www.nfl.com/news/nfl-week-13-injury-report-2026-season"
SRC = {"KC": "https://www.chiefs.com/team/injury-report/week/reg-13", "LAR": NFL_ART}
def find(team, name):
  for r in seed["teams"][team]:
    if r["name"] == name: return r
  raise KeyError(name)
def drop(team, name):
  n = len(seed["teams"][team]); seed["teams"][team] = [r for r in seed["teams"][team] if r["name"] != name]
  assert len(seed["teams"][team]) == n - 1, name
def add(team, row):
  assert not any(r["name"] == row["name"] for r in seed["teams"][team]), row["name"]
  row.setdefault("source", SRC[team]); row.setdefault("on", True)
  seed["teams"][team].append(row)
def upd(team, name, status, injury, note, impact=None, pos=None):
  r = find(team, name); r.update(status=status, injury=injury, source=SRC[team], on=True, note=note)
  if pos: r["pos"] = pos
  if impact is not None: r.update(impact=impact, impact_source="manual")
  return r

# ---- KC ----
upd("KC","Trey Smith","OUT","Ankle","Official Wed FINAL Out (DNP/DNP/DNP). Starting RG, Madden 93 (elite). Replacement Mike Caliendo (65) or Joshua Ezeudu (67, himself Q). Faces LAR interior of Kobie Turner (85)/Braden Fiske (79) with Garrett (no status) on the edge. Manual 0.5 vs auto cap 0.25.", impact=0.5)
upd("KC","Jaylon Moore","OUT","Ankle","Official Wed FINAL Out (LP/LP/LP). Starting RT (Madden 72) with Simmons (LT) on IR: two OL starters plus Simmons gone. Replacement Ezeudu (67, Q) / Fred Johnson (65). Manual 0.35 (was 0.3 Q).", impact=0.35)
upd("KC","Jalen Royals","OUT","Ankle","Official Wed FINAL Out (DNP x3). WR Madden 71, depth behind Rice 86/Downs 81/Worthy 79 (all healthy). Small drop-off; manual 0.1 vs auto 0.25.", impact=0.1)
upd("KC","Omarr Norman-Lott","OUT","NIR (Personal) / Knee","Official Wed FINAL Out (DNP/LP/DNP). Rotational DT, Madden 71; Tonga full. Standing manual 0.1.", impact=0.1)
add("KC", {"name":"Joshua Ezeudu","pos":"OG","status":"QUESTIONABLE","injury":"Foot","impact":0.15,"impact_source":"manual",
  "note":"Official Wed FINAL Questionable (LP/LP/LP). Backup OL (Madden 67) who matters as the Smith/Moore fill-in. P(play) ~0.7; manual 0.15 x Q 0.35 = 0.05 expected."})
add("KC", {"name":"Peter Woods","pos":"IDL","status":"QUESTIONABLE","injury":"Neck / Ankle","impact":0.2,"impact_source":"manual",
  "note":"Official Wed FINAL Questionable (FP/LP/LP). Rookie DT Madden 75, rotation starter next to Chris Jones. P(play) ~0.75; manual 0.2 x Q 0.35 = 0.07 expected."})

# ---- LAR (no designation = plays -> off the number) ----
upd("LAR","Coleman Shelton","OUT","Hamstring","Official Wed FINAL Out (DNP/DNP). Starting C Madden 81; McMahon (C) on IR so snaps go to depth (Dedich 67). Standing manual 0.4.", impact=0.4)
for n in ["Tyler Higbee","Kyren Williams","Kam Curl","Myles Garrett"]:
  drop("LAR", n)  # limited in practice but no game status on the official Wed sheet -> plays, off the number

seed["pulled"]="2026-12-02b"; seed["stamp"]="2026-12-02b"
seed["pulled_et"]="2026-12-02 4:20 PM ET (America/New_York)"; seed["phase"]="FINAL"
seed["sources"]=[SRC["KC"], "https://www.therams.com/team/injury-report/week/reg-13", NFL_ART, "https://www.nfl.com/injuries/league/2026/reg13", "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries"]
prior = seed.get("note","")
seed["note"]=("FINAL 2026-12-02b Week 13 TNF KC@LAR after official Wed Game Status (chiefs.com reg-13 table + nfl.com Week 13 report; therams.com Game Status UNSPECIFIED at pull, LAR from nfl.com article). "
 "KC OUT: Trey Smith RG (manual 0.5), Jaylon Moore RT (manual 0.35), Jalen Royals WR (manual 0.1), Norman-Lott DT (manual 0.1); Q: Ezeudu OG (manual 0.15), Peter Woods DT (manual 0.2). "
 "LAR OUT: Shelton C (manual 0.4); Higbee, Kyren Williams, Curl, Garrett no game status -> off. "
 "KC/LAR rows TNF-protected: later ESPN reseeds must not soften them. Other clubs unchanged from 2026-12-02a WORKING-WED (ESPN tags as-is). Doubtful 1.0. Standing manuals preserved."
 " | prior: " + prior[:600])
P.write_text(json.dumps(seed, indent=2, ensure_ascii=False)+"\n"); print("ok")
