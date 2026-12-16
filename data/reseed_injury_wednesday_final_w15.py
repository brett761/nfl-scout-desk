#!/usr/bin/env python3
"""Wednesday FINAL for Week 15 TNF SF@LAC (2026-12-16b). Copy of reseed_injury_wednesday_final_w14.py pattern.
Official Wed Game Status: chargers.com reg-15 table (LAC Mon/Tue/Wed + Game Status, posted ~4:31 PM ET).
SF: 49ers.com/chargers.com SF table still showed Wed blank / UNSPECIFIED through ~4:50 PM ET; SF game statuses taken from the
official 49ers game-status report as relayed verbatim at 4:32-4:43 PM ET by Matt Maiocco (NBC Sports BA), Nick Wagoner (ESPN),
Eric Branch (SF Chronicle), Matt Barrows (The Athletic, "each is listed as limited on today's practice report") and Cam Inman,
plus ESPN injuries feed (Evans/Samuel Q 4:37-4:40 PM ET). nfl.com Week 15 article not posted (404) at pull.
Only SF and LAC rows change; other clubs stay on 2026-12-16a WORKING-WED (ESPN tags as-is).
Probable/no game status off the number (dropped); Out/Doubtful on (Doubtful 1.0); Q only with expected-impact judgment.
No invented injuries. Full valuation: data/injury-valuation/weeks/2026-W15-sf-lac.json (+ 2026-W15-sf-lac-official-raw.md).
"""
import json
from pathlib import Path
DATA = Path(__file__).resolve().parent
P = DATA / "injury-2026.json"
seed = json.loads(P.read_text())
SRC = {"SF": "https://www.49ers.com/team/injury-report/week/reg-15", "LAC": "https://www.chargers.com/team/injury-report/week/reg-15"}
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
def add(team, name, pos, status, injury, note, impact, src):
  assert not any(r["name"] == name for r in seed["teams"][team]), name
  seed["teams"][team].append({"name": name, "pos": pos, "status": status, "injury": injury, "note": note, "source": SRC[team], "on": True, "impact": impact, "impact_source": src})

# ---- SF ----
upd("SF","Deommodore Lenoir","OUT","Knee (MCL sprain)","Official Wed FINAL Out (DNP/DNP/DNP per club table Mon-Tue; ruled out Wed). Starting outside CB (Madden 82), started every game. Replacement Nate Hobbs (73, veteran, 43 career starts) with Renardo Green (78) opposite and Upton Stout (75, no status) in the slot. Herbert/McConkey/Johnston pass game is live (272 yds W14), but no extra matchup add. Auto 0.25 kept (Q 0.09 -> Out 0.25).", pos="CB1")
upd("SF","Mike Evans","QUESTIONABLE","Achilles","Official Wed FINAL Questionable (DNP/LP/LP). WR1 Madden 91; Achilles on a short week, P(play) ~0.6. SF WR room deep (Samuel 80, Allen 81, Robinson 76, Cooks 74) plus Kittle/McCaffrey, so full-miss value ~0.3 not 0.5. Manual 0.35 x Q 0.35 = 0.12 (was auto 0.5 -> 0.175).", impact=0.35)
upd("SF","Deebo Samuel Sr.","QUESTIONABLE","Shoulder","Official Wed FINAL Questionable (LP/LP/LP). WR2 Madden 80, also KR; P(play) ~0.8. Full-miss ~0.15 with Allen/Robinson behind him. Manual 0.1 x Q 0.35 = 0.035 (was auto 0.2 -> 0.07).", impact=0.1)
upd("SF","Dre Greenlaw","QUESTIONABLE","Neck","Official Wed FINAL Questionable (LP/LP/LP). WLB Madden 85 next to Warner (98); replacement Garret Wallow (63, on the report, no status) is a big drop. P(miss) ~0.3 x ~0.25 full value -> ~0.08, matches auto 0.25 x Q 0.35 = 0.0875. Auto kept.")
add("SF","Dominick Puni","OG","QUESTIONABLE","Knee","Official Wed FINAL Questionable (LP/LP/LP). Starting RG Madden 87; backup RG Austen Pleasants is on IR, so next man is Carver Willis/Nick Zakelj, and RT is already backup Vederian Lowe (McKivitz IR): right-side OL cluster. P(miss) ~0.3. Auto OG 0.25 x Q 0.35 = 0.0875 kept (the cluster risk is inside the range, not added).", 0.25, "madden")
drop("SF","Mac Jones")    # backup QB, no game status on the official Wed report -> off
drop("SF","Nate Hobbs")   # stale IR row: activated from IR 2026-11-25 (49ers.com) and projected to start for Lenoir (Barrows 12/16) -> off

# ---- LAC ----
upd("LAC","Daiyan Henley","OUT","Knee","Official Wed FINAL Out (DNP x3). Starting ILB Madden 81, green-dot/coverage LB; replacement Troy Dye (71) next to Del'Shawn Phillips (73), Perryman on IR. Real drop vs a McCaffrey/Kittle run-and-RAC offense. Auto 0.2 kept (Q 0.07 -> Out 0.2).", pos="LB")
upd("LAC","Kimani Vidal","OUT","Knee (MCL)","Official Wed FINAL Out (DNP x3). RB3 behind Omarion Hampton (82) and Keaton Mitchell (76), mislabeled RB1 on the ESPN seed. Manual 0.05 vs auto 0.2 (Doubtful 0.2 -> Out 0.05).", impact=0.05, pos="DEPTH")
upd("LAC","Derwin James Jr.","QUESTIONABLE","Hamstring","Official Wed FINAL Questionable (LP/LP/LP); on IR with return window open (IR-R), must be activated by Thursday 4 PM ET. Elite S (Madden 93) vs Tony Jefferson (83) / RJ Mickens already starting. P(play) ~0.5. Full-miss 0.5 auto; Q 0.35 x 0.5 = 0.175 (was IR 0.5 full). Auto kept.")
upd("LAC","Tre' Harris","QUESTIONABLE","Back","Official Wed FINAL Questionable (LP/LP/DNP). WR3 Madden 74; DNP Wednesday -> lean out (P(miss) ~0.6). Replacement Derius Davis / KeAndre Lambert-Smith (70). Full-miss ~0.1 -> expected 0.06. Manual 0.15 x Q 0.35 = 0.05 (was auto 0.2 -> 0.07).", impact=0.15)
add("LAC","Travis Burke","DEPTH","QUESTIONABLE","Shoulder","Official Wed FINAL Questionable (LP/LP/FP). Backup tackle Madden 71 behind Alt/Pipkins; full practice Wednesday -> plays. Manual 0.05 x Q 0.35 = 0.02.", 0.05, "manual")
drop("LAC","David Njoku")  # LP x3 but no game status on the official Wed report -> plays, off

seed["pulled"]="2026-12-16b"; seed["stamp"]="2026-12-16b"
seed["pulled_et"]="2026-12-16 4:50 PM ET (America/New_York)"; seed["phase"]="FINAL"
seed["sources"]=[SRC["LAC"], SRC["SF"], "https://x.com/MaioccoNBCS/status/2133314236617314542", "https://x.com/mattbarrows/status/2133317159296364584", "https://www.nfl.com/injuries/league/2026/reg15", "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries"]
prior = seed.get("note","")
seed["note"]=("FINAL 2026-12-16b Week 15 TNF SF@LAC after official Wed Game Status (chargers.com reg-15 table; SF statuses from the 49ers official report as relayed by Maiocco/Wagoner/Branch/Barrows, club table not yet updated at pull). "
 "SF OUT: Lenoir CB (auto 0.25); Q: Evans WR (manual 0.35), Samuel WR (manual 0.1), Greenlaw LB (auto 0.25), Puni RG (auto 0.25, new); Mac Jones no status -> off; stale Hobbs IR row dropped (active, starts). "
 "LAC OUT: Henley LB (auto 0.2), Vidal RB3 (manual 0.05); Q: Derwin James S (IR-R, auto 0.5), Tre' Harris WR (manual 0.15), Burke T (manual 0.05, new); Njoku no status -> off. "
 "SF/LAC rows TNF-protected: later ESPN reseeds must not soften them. Other clubs unchanged from 2026-12-16a WORKING-WED (ESPN tags as-is). Doubtful 1.0. Standing manuals preserved."
 " | prior: " + prior[:600])
P.write_text(json.dumps(seed, indent=2, ensure_ascii=False)+"\n"); print("ok")
