#!/usr/bin/env python3
"""Sunday WORKING-SUN reseed 2026-12-20a (Week 15 Sunday/SNF/MNF card; after Saturday WORKING-SAT 2026-12-19a). Copy of reseed_injury_saturday_w15.py with Sunday inputs, stamp/phase changed, finished clubs SF/LAC (TNF) + SEA/PHI/CHI/BUF (Saturday) held verbatim from 2026-12-19a (no gameday inactive / ruled-out-for-remainder / coach's-decision noise introduced), nfl.com/injuries Sunday AM official Game Status authoritative for Sunday clubs, and official MNF NE/KC Game Status (now posted Sunday AM) applied instead of the Saturday Friday-designation hold."""
"""Saturday WORKING-SAT reseed 2026-12-19a (Week 15 Saturday SEA@PHI / CHI@BUF, Sunday/SNF/MNF card; after Friday FINAL 2026-12-18b). Copy of reseed_injury_friday_final_w15.py with Saturday inputs, stamp/phase changed, SF/LAC finished-TNF rows held verbatim, and an official-sheet pass: nfl.com/injuries Saturday AM Game Status (cross-checked vs club reports) is authoritative for Saturday + Sunday clubs; MNF NE/KC Saturday designations not out (Game Status blank) -> Friday designations held; reserve IR/PUP/NFI rows stay reserve even when nfl.com lists them Out.
Prior: Friday FINAL Game Status reseed 2026-12-18b (Week 15 Saturday/Sunday/SNF/MNF card; derived from Friday WORKING-FRI W15 2026-12-18a + W14 FINAL rules: stub-hold narrowed to bare inactive; official Friday bare designations kept; 4 Sat nfl.com + 30 Sun official club report overrides; W15 FINAL manuals HOU Ersery reset 0.5->0.25, LV Bowers 0.25, MIA Willis 1.5). TNF SF@LAC FINAL (SF 31-21).
Prior: Friday WORKING-FRI reseed 2026-12-18a (Week 15; TNF SF@LAC FINAL Thu night - no verbatim hold, SF/LAC gameday leftovers dropped, multi-week OUT + IR/PUP/NFI kept; Saturday SEA@PHI / CHI@BUF official final Game Status posted on nfl.com Friday AM -> applied for those 4 clubs; Sunday/MNF Friday Game Status ~4pm ET not yet out, ESPN only, no rumor moves). Copy of reseed_injury_thursday_w15.py (pattern of Friday WORKING W13 2026-12-04a).
Prior: Thursday WORKING-THU reseed 2026-12-17a (Week 15; TNF SF@LAC tonight, SF/LAC held verbatim from official Wed FINAL 2026-12-16b; copy of Wednesday W15 2026-12-16a, stamp/phase/source path/verbatim protect changed). Other clubs: ESPN working list; nfl.com shows Thursday practice reports only for later games, Friday Game Status ~4pm ET. No rumor moves."""
"""Wednesday WORKING-WED reseed 2026-12-16a (Week 15 open, all 32 clubs play, TNF SF@LAC Thu 12/17; copy of Tuesday W15 2026-12-15a, stamp/phase/source path changed). Official Wednesday designations ~4pm ET not yet out; nfl.com Week 15 TNF (Tue) and Saturday SEA@PHI / CHI@BUF practice reports posted, Game Status blank; Sunday/MNF clubs No Injuries Reported - ESPN working list only."""
#!/usr/bin/env python3
"""Monday WORKING-MON reseed 2026-12-14a (Week 14 MNF PIT@JAX tonight protect + Week 15 open; Week 14 Sunday slate incl. BUF@GB SNF FINAL). Copy of reseed_injury_monday_w14.py with PIT/JAX soft-protect and W14 FINAL manuals (HOU Ersery / LV Bowers / MIA Willis) preserved from seed. Week 15: all 32 clubs play, no byes. TNF SF@LAC Thu 12/17. Official Week 15 sheet not out until Wed ~4pm ET - ESPN working list only."""
"""Monday WORKING-MON reseed 2026-12-07a (Week 13 MNF DAL@SEA protect + Week 14 open; Sunday slate incl. HOU@PIT SNF FINAL). Copy of reseed_injury_sunday_w13.py (seed 2026-12-06b) with DAL/SEA soft-protect, week 14 added to forward-week regexes, KC/LAR verbatim hold and Friday-official overrides removed (pattern of reseed_injury_monday_w13.py). Byes Week 14: ARI/DAL. TNF MIN@NE Thu 12/10. Official Week 14 sheet not out until Wed ~4pm ET - ESPN working list only.
Prior: Friday FINAL Game Status reseed 2026-12-04b (Week 13 Sunday/SNF/MNF card; derived from Friday WORKING W13 2026-12-04a + W12 FINAL rules: stub-hold narrowed to bare inactive; official Friday bare designations kept; club-report overrides). TNF KC@LAR FINAL, no protects. Byes BAL/IND/LV/NYJ.
Prior: Friday WORKING reseed 2026-12-04a (Week 13; TNF KC@LAR FINAL Thu night - no verbatim hold, KC/LAR gameday leftovers dropped, multi-week OUT + IR/PUP/NFI kept; official Fri Game Status ~4pm ET not yet out, ESPN only, no rumor moves). Copy of reseed_injury_thursday_w13.py.
Prior: Thursday WORKING reseed 2026-12-03a (Week 13 TNF KC@LAR tonight; KC/LAR verbatim from official Wed FINAL 2026-12-02b). Copy of reseed_injury_wednesday_w13.py."""
"""Monday WORKING-MON reseed 2026-11-30a (Week 12 MNF CAR@TB protect + Week 13 open; Sunday slate incl. LV@CLE SNF FINAL). Copy of Sunday W12 2026-11-29a with CAR/TB soft-protect, week 13 added to forward-week regexes, verbatim holds and Friday-official overrides removed. Byes Week 13: BAL/IND/LV/NYJ. TNF KC@LAR Thu 12/3. Official Week 13 sheet not out until Wed ~4pm ET - ESPN working list only.
Prior: Sunday WORKING-SUN reseed 2026-11-29a (copy of Saturday 2026-11-28a; all FINAL W12 games held verbatim).
Prior: Friday FINAL Game Status reseed 2026-11-27b (Week 12 Sunday/SNF/MNF card; derived from Friday WORKING W12 2026-11-27a + W11 FINAL rules: stub-hold narrowed to bare inactive; official Friday bare designations kept; club-report overrides). Black Friday DEN@PIT in progress at pull: DEN/PIT soft-protect held.
Prior: Friday WORKING reseed 2026-11-27a (Week 12 Black Friday DEN@PIT today; CHI/DET/PHI/DAL/KC/BUF protected). Copy of reseed_injury_wednesday_w12.py.
Prior: Monday WORKING reseed 2026-11-10a (Week 9 MNF BUF@MIN protect + Week 9 open). Copy of Monday W8 script with BUF/MIN MNF soft-protect, week 11 added to forward-week regexes. Byes Week 9: PIT/TEN.
Prior: Monday WORKING reseed 2026-10-26a (Week 7 MNF DAL@PHI protect + Week 8 open). Derived from Sunday W7 WORKING-SUN 2026-10-25a.
Week 7 Sunday slate FINAL (incl. Dublin PIT@NO, KC@SEA SNF). DAL@PHI MNF tonight 8:15 PM ET - DAL/PHI weekly OUT/D/Q soft-protected (ESPN can only make stricter / restore missing).
Week 8 board open (TNF CAR@GB Thu); official practice sheet not out until Wed ~4pm ET - ESPN working list only, no rumor moves.
Byes Week 8: HOU/NO/NYG/SF. Preserves manuals; applies tier caps. Doubtful = 1.0 out.
Finished Week 7 clubs: drop gameday inactive / ruled-out-for-remainder / coach's-decision noise; keep multi-week OUT + IR/PUP/NFI.
Prior: Sunday WORKING-SUN reseed 2026-10-25a (copy of Saturday 2026-10-24a; NE/CHI TNF FINAL and PIT/NO Dublin in progress held verbatim from 2026-10-24a). Prior: Saturday WORKING reseed 2026-10-24a (copy of Friday FINAL W7 with stamp/phase changed; TNF NE/CHI rows held verbatim from 2026-10-23b). Original: Friday FINAL Game Status reseed 2026-10-23b (Week 7 board; derived from Friday WORKING W7 script 2026-10-23a). TNF NE@CHI FINAL Thu night — no protect; NE/CHI Thursday gameday leftovers dropped, multi-week OUT + IR/PUP/NFI kept. Official Friday Game Status ~4 PM ET (this AM run is WORKING).
Prior header: Derived from Monday W7 WORKING-THU 2026-10-19a (PUP-activation fix retained).
Week 6 fully FINAL (incl. MNF WSH@SF). No protects: official Week 7 practice sheet not out until Wed ~4pm ET (TNF NE@CHI Thu).
ESPN working designations only — no invented rumor moves. Byes Week 7: BUF/LAC/WSH/JAX. Preserves manuals; applies tier caps. Doubtful = 1.0 out.
Finished Week 6 clubs (all 32): drop gameday inactive / ruled-out-for-remainder / coach's-decision / Monday inactive noise; keep multi-week OUT + IR/PUP/NFI.
Drop Aaron Donald (retired ESPN quirk).
"""
import json, re, copy, sys
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

DATA = Path(__file__).resolve().parent
espn = json.loads((Path("/workspace/inj-sun-w15/espn-injuries.json")).read_text())
seed = json.loads((DATA / "injury-2026.json").read_text())
scale = json.loads((DATA / "injury-scale.json").read_text())
madden = json.loads((DATA / "madden-2026.json").read_text())
pff = json.loads((DATA / "pff-2026.json").read_text())
allpro = json.loads((DATA / "allpro-last3.json").read_text())

# Fixed NFL displayName → abbr (fallback when athlete.team.abbreviation missing)
TEAM_NAME_TO_ABBR = {
  "Arizona Cardinals": "ARI", "Atlanta Falcons": "ATL", "Baltimore Ravens": "BAL",
  "Buffalo Bills": "BUF", "Carolina Panthers": "CAR", "Chicago Bears": "CHI",
  "Cincinnati Bengals": "CIN", "Cleveland Browns": "CLE", "Dallas Cowboys": "DAL",
  "Denver Broncos": "DEN", "Detroit Lions": "DET", "Green Bay Packers": "GB",
  "Houston Texans": "HOU", "Indianapolis Colts": "IND", "Jacksonville Jaguars": "JAX",
  "Kansas City Chiefs": "KC", "Las Vegas Raiders": "LV", "Los Angeles Chargers": "LAC",
  "Los Angeles Rams": "LAR", "Miami Dolphins": "MIA", "Minnesota Vikings": "MIN",
  "New England Patriots": "NE", "New Orleans Saints": "NO", "New York Giants": "NYG",
  "New York Jets": "NYJ", "Philadelphia Eagles": "PHI", "Pittsburgh Steelers": "PIT",
  "San Francisco 49ers": "SF", "Seattle Seahawks": "SEA", "Tampa Bay Buccaneers": "TB",
  "Tennessee Titans": "TEN", "Washington Commanders": "WSH",
}
# ESPN sometimes uses WSH vs WAS
ABBR_NORMALIZE = {"WAS": "WSH", "WFT": "WSH", "LA": "LAR"}

def _norm_ap(n):
  s = re.sub(r"[^a-z0-9\s]", " ", (n or "").lower())
  parts = [w for w in s.split() if w]
  while parts and parts[-1] in ("jr", "sr", "ii", "iii", "iv"):
    parts.pop()
  return "".join(parts)

ALLPRO = set()
for entry in (allpro.get("players") or allpro.get("names") or []):
  if isinstance(entry, str):
    ALLPRO.add(_norm_ap(entry))
  elif isinstance(entry, dict):
    for k in ("name", "player"):
      if entry.get(k):
        ALLPRO.add(_norm_ap(entry[k]))
    for n in entry.get("names") or []:
      ALLPRO.add(_norm_ap(n))
for k in ("name_keys", "keys"):
  for n in allpro.get(k) or []:
    ALLPRO.add(_norm_ap(n) if isinstance(n, str) else _norm_ap(str(n)))

STATUS_MAP = {
  "Out": "OUT", "Doubtful": "DOUBTFUL", "Questionable": "QUESTIONABLE", "Probable": "PROBABLE",
  "Injured Reserve": "IR", "Physically Unable to Perform": "PUP", "Non Football Injury": "NFI",
  "Suspension": "OUT",
}
POS_MAP = {
  "QB": "QB1", "WR": "WR2", "RB": "RB1", "TE": "TE1", "OT": "RT", "T": "RT", "G": "OG", "C": "C",
  "DE": "EDGE1", "DT": "IDL", "NT": "IDL", "LB": "LB", "ILB": "LB", "OLB": "EDGE1",
  "CB": "CB1", "S": "S", "FS": "S", "SS": "S", "K": "K", "PK": "K", "P": "DEPTH", "LS": "DEPTH",
  "FB": "DEPTH", "DB": "CB1",
}
ROLE = {
  ("SEA", "Sam Darnold"): "QB1", ("ATL", "Tua Tagovailoa"): "QB1", ("ATL", "Michael Penix Jr."): "QB1",
  ("MIN", "Kyler Murray"): "QB1", ("CIN", "Joe Burrow"): "QB1", ("HOU", "Nico Collins"): "WR1",
  ("BAL", "Zay Flowers"): "WR1", ("PIT", "Joey Porter Jr."): "CB1", ("NYJ", "Minkah Fitzpatrick"): "S",
  ("WSH", "Frankie Luvu"): "LB", ("WSH", "Chig Okonkwo"): "TE1", ("LV", "Brock Bowers"): "TE1",
  ("GB", "Javon Hargrave"): "IDL", ("HOU", "Jadeveon Clowney"): "EDGE1", ("LAR", "Myles Garrett"): "EDGE1",
  ("PHI", "Jonathan Greenard"): "EDGE1", ("SEA", "Zach Charbonnet"): "RB1",
  ("NE", "A.J. Brown"): "WR1", ("BAL", "Nnamdi Madubuike"): "IDL", ("BAL", "Ronnie Stanley"): "LT",
  ("CLE", "Jeremiah Owusu-Koramoah"): "LB", ("DET", "Blake Miller"): "RT",
  ("DET", "Brian Branch"): "S", ("DET", "Kerby Joseph"): "S",
  ("CHI", "Caleb Williams"): "QB1", ("GB", "Jayden Reed"): "WR1", ("DEN", "J.K. Dobbins"): "RB1",
  ("IND", "Alec Pierce"): "WR1", ("NE", "Mike Onwenu"): "RT", ("BUF", "Ed Oliver"): "IDL",
  ("BUF", "DJ Moore"): "WR1", ("LAR", "Puka Nacua"): "WR1", ("WSH", "Jayden Daniels"): "QB1",
  ("PHI", "Dallas Goedert"): "TE1", ("SF", "Mike Evans"): "WR1",
  ("GB", "Aaron Banks"): "OG", ("GB", "Zach Bako-Bewele"): "RT", ("GB", "Warren Brinson"): "IDL",
  ("ATL", "Samson Ebukam"): "EDGE1", ("ATL", "Billy Bowman Jr."): "CB1",
  ("SF", "Nick Bosa"): "EDGE1", ("SF", "Trent Williams"): "LT",
  ("NYJ", "Breece Hall"): "RB1", ("PHI", "Hollywood Brown"): "WR2",
  ("CLE", "Tyson Campbell"): "CB1", ("PIT", "Joey Porter Jr."): "CB1",
}

RESERVE = {"IR", "PUP", "NFI"}
WEEKLY = {"OUT", "DOUBTFUL", "QUESTIONABLE", "PROBABLE"}
TNF_PROTECT = set()  # Tuesday: Week 14 fully FINAL incl. MNF PIT@JAX; no protects.
VERBATIM_PROTECT = {"SF", "LAC", "SEA", "PHI", "CHI", "BUF"}  # Sunday W15: TNF SF@LAC + Sat SEA@PHI / CHI@BUF FINAL; finished clubs held verbatim from 2026-12-19a. prior:  # Saturday: SF@LAC TNF FINAL Thu night; finished TNF rows stay as-is (2026-12-18b), no TNF leftovers reintroduced. prior Friday: set()  # Friday: SF@LAC TNF FINAL, no hold. prior Thu: {"SF","LAC"}  # Thursday: TNF SF@LAC tonight; official Wed FINAL 2026-12-16b held verbatim  # Monday: no verbatim holds (all W13 games except MNF DAL@SEA finished). prior Sun: {"KC","LAR"}  #  # Friday: KC@LAR FINAL, no hold. prior Thu: {"KC","LAR"}  # Thursday: TNF KC@LAR tonight; official Wed FINAL 2026-12-02b held verbatim
_OLD_VP = {"NE", "CHI"}  # Saturday: TNF NE@CHI FINAL (CHI 30-24) — keep FINAL games' rows untouched (verbatim 2026-10-23b)
MNF_CLUBS = set()  # Tuesday: Week 14 MNF PIT@JAX FINAL
INJURY_WORDS = [
  "knee","ankle","hamstring","hip","foot","back","shoulder","concussion","glute",
  "pectoral","achilles","groin","calf","oblique","wrist","quad","neck","ribs","illness",
  "finger","toe","elbow","thigh","abdomen","heel","ac joint","personal",
]
STARTERISH = {"QB1","WR1","RB1","TE1","LT","RT","OG","C","EDGE1","IDL","CB1","S","LB","WR2"}

def norm(n):
  return re.sub(r"[^a-z0-9]", "", (n or "").lower())

# Prior-seed name keys for carry decisions
prior_weekly = {}
for abbr, rows in (seed.get("teams") or {}).items():
  for r in rows:
    if r.get("status") in WEEKLY:
      prior_weekly[(abbr, norm(r["name"]))] = r

def noise(note, status, abbr=None, name=None, pos=None):
  """Drop coach's-decision / mid-game leftovers / finished TNF inactive depth noise.
  Week 4 Sunday FINAL; only ATL@NO MNF remains. Keep multi-week IR/PUP/NFI and MNF sheet."""
  n = (note or "").lower().strip()
  # Finished TNF clubs (TB/DAL): one-game "ruled out for Thursday's game" leftovers are not next-week injuries
  if abbr in ("TB", "DAL", "DEN", "NE", "CAR", "GB", "KC", "LAR", "SF", "LAC") and re.search(r"ruled out for thursday'?s game|out for thursday'?s game", n):
    if not re.search(r"week 7|week 8|week 9|week 9|next week|expected to miss|may miss|surgery|fracture|sprain|grade \d|multi-week|miss \d", n):
      return True
  if "coach's decision" in n or "coaches decision" in n:
    return True
  if re.search(r"questionable to return|doubtful to return|probable to return|ruled out for the remainder|ruled out for remainder|ruled out for the rest|will not return|won't return|has been ruled out for the rest|exited (monday|sunday|thursday).{0,20}game|exited early", n):
    if not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 15|week 4|week 3|next week|day-to-day|expected to miss|may miss|imaging|undergo|ahead of schedule|fracture|sprain|surgery|grade \d|broken|dislocated|mri|optimistic|additional testing|miss \d|multi-week", n):
      return True
  # Prior-week / finished-MNF "inactive Monday" noise (Week 3 MNF FINAL)
  if abbr not in MNF_CLUBS and re.search(r"inactive monday|listed as inactive monday|monday against the giants", n):
    if not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 15|week 4|week 3|next week|day-to-day|expected to miss|may miss|surgery|fracture", n):
      return True
  # Post-MNF: drop Monday-only inactive when no injury word and not prior/ROLE
  if abbr not in MNF_CLUBS and status == "OUT" and re.search(r"monday'?s game|monday night|inactive for monday|inactive monday|mnf", n):
    if not any(w in n for w in INJURY_WORDS) and not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 15|week 4|next week|day-to-day|expected to miss|may miss|surgery|fracture|sprain|grade \d|hamstring", n):
      key = (abbr, norm(name)) if abbr and name else None
      if key and key in prior_weekly:
        return False
      if (abbr, name) in ROLE:
        return False
      return True
  if "is active for" in n and status in WEEKLY:
    return True
  # Finished Week-4 clubs: emergency-third-QB gameday inactives are roster noise (not injuries)
  if abbr not in MNF_CLUBS and status == "OUT" and re.search(r"emergency (third |no\. ?3 |3rd )?(quarterback|qb|backup)", n):
    n_noqb = n.replace("quarterback", "").replace("backup", "")  # "back" substring quirk
    if not any(w in n_noqb for w in INJURY_WORDS):
      return True
  # Finished Week-4 clubs (everyone except MNF ATL/NO): bare inactive depth is gameday leftover noise
  FINISHED_TNF = set(TEAM_NAME_TO_ABBR.values()) - MNF_CLUBS
  if status == "OUT" and n in ("inactive", "out", ""):
    if abbr in FINISHED_TNF:
      key = (abbr, norm(name)) if abbr and name else None
      # Keep prior weekly / ROLE starters (multi-week carries still applying)
      if key and key in prior_weekly:
        return False
      if (abbr, name) in ROLE:
        return False
      return True
    key = (abbr, norm(name)) if abbr and name else None
    if key and key in prior_weekly:
      return False
    if (abbr, name) in ROLE:
      return False
    # Non-TNF clubs: bare inactive without injury context is still often noise mid-weekend
    return True
  if status == "OUT" and re.search(r"inactive (for|thursday|versus|vs|sunday|monday)", n):
    if not any(w in n for w in INJURY_WORDS):
      key = (abbr, norm(name)) if abbr and name else None
      if key and key in prior_weekly:
        return False
      if (abbr, name) in ROLE:
        return False
      return True
  # Post-TNF: drop bare Thursday/TNF gameday inactive leftovers
  if status == "OUT" and re.search(r"thursday night|thursday'?s game|tnf|inactive thursday|did not play thursday|inactive for thursday", n):
    if not any(w in n for w in INJURY_WORDS) and not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 15|week 4|week 3|next week|day-to-day|expected to miss|may miss|surgery|fracture|sprain", n):
      return True
  # Post-Sunday: drop Sunday-only inactive when no injury word and not prior/ROLE
  if status == "OUT" and re.search(r"sunday'?s game|sunday night|inactive for sunday|inactive sunday", n):
    if not any(w in n for w in INJURY_WORDS) and not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 15|week 4|next week|day-to-day|expected to miss|may miss|surgery|fracture|sprain|grade \d", n):
      key = (abbr, norm(name)) if abbr and name else None
      if key and key in prior_weekly:
        return False
      if (abbr, name) in ROLE:
        return False
      return True
  # Bare "questionable" placeholder with no injury word (often mid-game stub) — drop unless prior weekly / ROLE
  if status == "QUESTIONABLE" and n in ("questionable", "q", ""):
    key = (abbr, norm(name)) if abbr and name else None
    if key and key in prior_weekly:
      return False
    if (abbr, name) in ROLE:
      return False
    return True
  return False

def promote_reserve(status, note):
  n = (note or "").lower()
  # "activated X from reserve/PUP (or IR/NFI)" means he is OFF that list — keep ESPN's weekly status (W6 Sun fix: CHI Kyler Gordon)
  if re.search(r"\bactivated\b.{0,60}\bfrom\b", n):
    return status
  if "reserve/pup" in n or "reserve / pup" in n or "to the reserve/pup" in n:
    return "PUP"
  # Avoid false IR on "won't be placed on injured reserve" / "not placed on IR"
  if re.search(r"\b(won'?t|will not|not)\b.{0,40}\b(injured reserve|\bir\b)", n):
    return status
  if re.search(r"placed on injured reserve|placed .{0,40} on injured reserve|to the injured reserve|to injured reserve|placed on ir\b| to the ir\b|to ir\b", n):
    return "IR"
  if "non-football injury" in n or "reserve/nfi" in n:
    return "NFI"
  return status

def resolve_abbr(ath, team_block):
  abbr = (ath.get("team") or {}).get("abbreviation")
  if not abbr:
    # try team block displayName
    dn = team_block.get("displayName") or ""
    abbr = TEAM_NAME_TO_ABBR.get(dn)
  if not abbr:
    # try athlete team displayName
    dn = (ath.get("team") or {}).get("displayName") or ""
    abbr = TEAM_NAME_TO_ABBR.get(dn)
  if abbr:
    abbr = ABBR_NORMALIZE.get(abbr, abbr)
  return abbr

OFFICIAL_FRIDAY_W12 = {
  # Club official Friday Game Status (<club>.com/team/injury-report, curl 2026-11-27 ~4:32 PM ET) where ESPN differed at pull.
  # None = club lists no Friday game status (cleared to play). nfl.com/injuries/league/2026/reg13 Game Status blank for Sunday clubs at pull (MIN only).
  ('CIN', 'Jalen Davis'): 'DOUBTFUL',  # official DOUBTFUL (Hamstring FP FP FP); ESPN Injured Reserve
  ('CIN', 'Andrei Iosivas'): 'QUESTIONABLE',  # official QUESTIONABLE (Thumb FP FP FP); ESPN Injured Reserve
  ('IND', 'Cam Taylor-Britt'): 'QUESTIONABLE',  # official QUESTIONABLE (Groin FP FP FP); ESPN Injured Reserve
  ('NYG', 'Shelby Harris'): 'OUT',  # official OUT (Illness DNP DNP DNP); ESPN Questionable
  ('NYG', 'Abdul Carter'): None,  # official Fri no game status (Calf/Illness DNP DNP LP); ESPN Questionable
  ('NYG', 'Dru Phillips'): None,  # official Fri no game status (Illness DNP DNP LP); ESPN Questionable
  ('NYG', 'Arvell Reese'): None,  # official Fri no game status (Back LP LP FP); ESPN Questionable
  ('MIA', 'Bradley Pinion'): 'OUT',  # official OUT (Right Groin DNP DNP DNP); ESPN Questionable
  ('MIA', 'Jared Wayne'): 'OUT',  # official OUT (Quad DNP DNP DNP); ESPN Questionable
  ('MIA', 'Ronnie Harrison Jr.'): 'QUESTIONABLE',  # official QUESTIONABLE (Hamstring LP LP LP); ESPN Injured Reserve
  ('MIA', 'Austin Jackson'): None,  # official Fri no game status (Elbow/Knee LP LP LP); ESPN Questionable
  ('MIA', 'Rodney McGraw'): None,  # official Fri no game status (Shoulder LP LP FP); ESPN Questionable
  ('MIA', 'Dante Trader Jr.'): None,  # official Fri no game status (Shoulder/Groin LP LP FP); ESPN Questionable
  ('MIA', 'Jackson Woodard'): None,  # official Fri no game status (Hand LP LP FP); ESPN Questionable
  ('NYJ', 'David Onyemata'): 'QUESTIONABLE',  # official QUESTIONABLE (Abdomen FP FP FP); ESPN Injured Reserve
  ('NYJ', "T'Vondre Sweat"): 'QUESTIONABLE',  # official QUESTIONABLE (Knee FP FP FP); ESPN Injured Reserve
  ('JAX', 'BJ Green II'): 'OUT',  # official OUT (Forearm FP FP FP); ESPN None
  ('JAX', 'Patrick Mekari'): 'OUT',  # official OUT (Back LP LP LP); ESPN Injured Reserve
  ('TEN', 'Fernando Carmona'): 'QUESTIONABLE',  # official QUESTIONABLE (Ankle FP FP FP); ESPN None
  ('TEN', 'Dan Moore Jr.'): 'QUESTIONABLE',  # official QUESTIONABLE (Knee DNP LP LP); ESPN None
  ('ARI', 'Zachary Carter'): 'OUT',  # official OUT (Knee FP FP FP); ESPN None
  ('NE', 'Romeo Doubs'): 'OUT',  # official OUT ( LP LP LP); ESPN Injured Reserve
  ('NE', 'Alijah Vera-Tucker'): 'QUESTIONABLE',  # official QUESTIONABLE ( LP LP LP); ESPN Injured Reserve
}
OFFICIAL_POS_W9 = {('JAX', 'BJ Green II'): 'DEPTH', ('TEN', 'Fernando Carmona'): 'OG', ('TEN', 'Dan Moore Jr.'): 'RT', ('ARI', 'Zachary Carter'): 'IDL'}
OFFICIAL_FRIDAY_W13 = {
  # Club official Friday Game Status (<club>.com/team/injury-report, curl 2026-12-04 ~4:20 PM ET) where ESPN differed at pull.
  # None = club lists no Friday game status (cleared to play). nfl.com/injuries/league/2026/reg13 Game Status blank for Sunday clubs at pull (MIN only).
  ('DET', 'Isiah Pacheco'): 'QUESTIONABLE',  # official QUESTIONABLE (Back FP FP FP); ESPN Injured Reserve
  ('TB', 'Josh Hayes'): 'OUT',  # official OUT (Knee FP FP FP); ESPN Injured Reserve
  ('TB', 'Jalen McMillan'): 'QUESTIONABLE',  # official QUESTIONABLE (Knee/Calf FP FP FP); ESPN Injured Reserve
  ('CHI', 'Hayden Large'): 'QUESTIONABLE',  # official QUESTIONABLE (Abdomen FP FP FP); ESPN Injured Reserve
  ('JAX', 'Jakobi Meyers'): None,  # official Fri no game status (Ankle LP LP FP); ESPN Questionable
  ('JAX', 'Quintin Morris'): None,  # official Fri no game status (Ankle LP LP LP); ESPN Questionable
  ('JAX', 'Bhayshul Tuten'): 'OUT',  # official OUT (Ankle/Foot DNP DNP DNP); ESPN Questionable
  ('JAX', 'Patrick Mekari'): 'QUESTIONABLE',  # official QUESTIONABLE (Back FP FP FP); ESPN None
  ('JAX', 'Caleb Ransaw'): 'QUESTIONABLE',  # official QUESTIONABLE (Hamstring LP LP LP); ESPN Injured Reserve
  ('CLE', 'Austin Barber'): None,  # official Fri no game status (Knee LP LP FP); ESPN Questionable
  ('CLE', 'Mason Graham'): None,  # official Fri no game status (Shoulder DNP LP FP); ESPN Questionable
  ('CLE', 'Elgton Jenkins'): None,  # official Fri no game status (Knee LP LP FP); ESPN Questionable
  ('NYG', 'Cam Skattebo'): 'OUT',  # official OUT (Calf DNP DNP DNP); ESPN Questionable
  ('NYG', 'Tavierre Thomas'): 'OUT',  # official OUT (Hamstring DNP DNP DNP); ESPN Questionable
  ('NYG', 'Tyrone Tracy Jr.'): 'DOUBTFUL',  # official DOUBTFUL (Hamstring LP LP LP); ESPN Injured Reserve
  ('NYG', 'Korie Black'): 'QUESTIONABLE',  # official QUESTIONABLE (Groin LP FP FP); ESPN Injured Reserve
  ('NYG', 'Elijah Campbell'): None,  # official Fri no game status (Hamstring LP LP FP); ESPN Questionable
  ('NYG', 'Jordan Stout'): None,  # official Fri no game status (Right Groin - DNP LP); ESPN Questionable
  ('NYG', 'Jameis Winston'): None,  # official Fri no game status (Hamstring LP LP FP); ESPN Questionable
  ('GB', 'Jonathan Ford'): 'QUESTIONABLE',  # official QUESTIONABLE (Calf LP LP LP); ESPN Injured Reserve
  ('GB', 'Chris McClellan'): None,  # official Fri no game status (Ankle LP LP FP); ESPN Questionable
  ('GB', 'Micah Parsons'): None,  # official Fri no game status (Knee LP LP LP); ESPN Questionable
  ('NE', 'Romeo Doubs'): 'QUESTIONABLE',  # official QUESTIONABLE (Shoulder LP LP FP); ESPN Injured Reserve
  ('PIT', 'Gennings Dunker'): 'QUESTIONABLE',  # official QUESTIONABLE (Knee FP FP FP); ESPN None
  ('HOU', 'Kayshon Boutte'): 'OUT',  # official OUT (Hip DNP DNP DNP); ESPN Questionable
  ('HOU', 'Jake Hansen'): 'OUT',  # official OUT (Back DNP DNP DNP); ESPN Questionable
  ('HOU', 'Jake Hummel'): 'OUT',  # official OUT as 'Jacob Hummel' (Abdomen/Groin DNP DNP DNP); ESPN Questionable (listed as Jake Hummel)
  ('HOU', 'Danielle Hunter'): 'OUT',  # official OUT (Hamstring DNP DNP DNP); ESPN Doubtful
  ('HOU', 'Nikko Remigio'): 'OUT',  # official OUT (Concussion DNP DNP DNP); ESPN Questionable
  ('HOU', 'Tank Dell'): 'QUESTIONABLE',  # official QUESTIONABLE (Shoulder - - LP); ESPN Active
  ('TEN', 'Fernando Carmona'): 'QUESTIONABLE',  # official QUESTIONABLE (Ankle FP FP FP); ESPN Injured Reserve
  ('TEN', 'Jackson Slater'): 'OUT',  # official OUT (Foot LP LP LP); ESPN Injured Reserve
}
OFFICIAL_POS_W9 = {('JAX', 'Patrick Mekari'): 'OG', ('PIT', 'Gennings Dunker'): 'OG', ('HOU', 'Jake Hummel'): 'LB', ('HOU', 'Tank Dell'): 'WR2'}
FRIDAY_REPORT_UTC = "2026-12-18T15:00Z"
WEEK9_SHEET_UTC = "2026-12-15T00:00Z"  # Tue of Week 15 (practice/Game Status sheet)

espn_by = {}
abbr_missing = 0
for team in espn["injuries"]:
  for inj in team.get("injuries", []):
    ath = inj.get("athlete", {})
    abbr = resolve_abbr(ath, team)
    if not abbr:
      abbr_missing += 1
      continue
    raw_status = inj.get("status")
    if raw_status == "Active":
      continue
    st = STATUS_MAP.get(raw_status)
    if not st:
      continue
    note = inj.get("shortComment") or inj.get("longComment") or ""
    st = promote_reserve(st, note)
    pos_raw = ath.get("position", {})
    pos_abbr = pos_raw.get("abbreviation") if isinstance(pos_raw, dict) else None
    pos = POS_MAP.get(pos_abbr, "DEPTH")
    name = ath.get("displayName")
    # Retired quirk: ESPN still lists Aaron Donald — never price him
    if name and "aaron donald" in name.lower():
      continue
    if (abbr, name) in ROLE:
      pos = ROLE[(abbr, name)]
    # FINAL Friday: ESPN rows dated on/after the official Friday report are the Week 13 Game Status
    # designations (often bare "out"/"questionable" stubs) - follow as-is, never drop them as noise.
    _d = inj.get("date") or ""
    _bare = (note or "").lower().strip() in ("out", "questionable", "doubtful", "q", "")
    _official_fri = st in ("OUT", "DOUBTFUL", "QUESTIONABLE") and (_d >= FRIDAY_REPORT_UTC or (_bare and _d >= WEEK9_SHEET_UTC))
    if not _official_fri and noise(note, st, abbr=abbr, name=name, pos=pos):
      continue
    espn_by.setdefault(abbr, []).append({
      "name": name,
      "pos": pos,
      "status": st,
      "note": (note[:280] if note else f"{name} — ESPN Friday FINAL Game Status {st} (Week 15)."),
      "source": "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries",
      "on": True,
    })

# --- Official Friday Game Status (club-site official NFL injury report, Fri 11/27) where ESPN differed at pull.
# value None = no Friday game status on the club report (cleared). Source: <club>.com/team/injury-report.
OFFICIAL_FRIDAY = {
  # Saturday SEA@PHI / CHI@BUF official final Game Status (nfl.com reg15, carried from Fri AM):
  ('CHI', 'Coby Bryant'): 'QUESTIONABLE',  # official Sat Game Status QUESTIONABLE (Knee LP); ESPN Injured Reserve
  ('CHI', 'Hayden Large'): 'QUESTIONABLE',  # official Sat Game Status QUESTIONABLE (Abdomen FP); ESPN Injured Reserve
  ('PHI', 'Drew Kendall'): 'QUESTIONABLE',  # official Sat Game Status QUESTIONABLE (Knee/Heel LP)
  ('PHI', 'Mac McWilliams'): 'QUESTIONABLE',  # official Sat Game Status QUESTIONABLE (Ankle LP)
  # Sunday official Friday Game Status (<club>.com/team/injury-report, curl 2026-12-18 ~4:20-4:28 PM ET) where ESPN differed at pull.
  # None = club lists no Friday game status (cleared to play). Unposted at pull: ARI, CLE, DEN, LV, NO, WSH (ESPN tags as-is); KC/NE MNF (Sat report).
  ('ATL', 'Brian Robinson Jr.'): 'QUESTIONABLE',  # official QUESTIONABLE (Hamstring LP; ESPN Injured Reserve)
  ('BAL', 'Bilhal Kone'): 'QUESTIONABLE',  # official QUESTIONABLE (Quadriceps FP; not on ESPN)
  ('BAL', 'Tyler Loop'): 'QUESTIONABLE',  # official QUESTIONABLE (Right Groin FP; ESPN Injured Reserve)
  ('CAR', 'Jaycee Horn'): 'QUESTIONABLE',  # official QUESTIONABLE (Quadriceps LP; ESPN Injured Reserve)
  ('CAR', 'Ikem Ekwonu'): 'QUESTIONABLE',  # official QUESTIONABLE (Knee LP; ESPN Out)
  ('CIN', 'Oren Burks'): 'DOUBTFUL',  # official DOUBTFUL (Groin FP; ESPN Injured Reserve)
  ('DAL', 'Jonathan Mingo'): None,  # official no game status (Ankle FP; ESPN Questionable)
  ('GB', 'Kamal Hadden'): 'QUESTIONABLE',  # official QUESTIONABLE (Hamstring LP; not on ESPN)
  ('GB', 'Josh Jacobs'): None,  # official no game status (Finger/Quad/Illness LP; ESPN Questionable)
  ('GB', 'Collin Oliver'): 'OUT',  # official OUT (Calf FP; not on ESPN)
  ('GB', 'Micah Parsons'): None,  # official no game status (Knee LP; ESPN Questionable)
  ('GB', 'Lukas Van Ness'): None,  # official no game status (Toe/Biceps LP; ESPN Questionable)
  ('IND', 'Micheal Clemons'): 'QUESTIONABLE',  # official QUESTIONABLE (Toe FP; ESPN Injured Reserve)
  ('IND', 'Johnathan Edwards'): 'QUESTIONABLE',  # official QUESTIONABLE (DNP Fri; not on ESPN)
  ('MIA', 'Dante Trader Jr.'): 'DOUBTFUL',  # official DOUBTFUL (Groin/Quad DNP; ESPN Questionable)
  ('MIA', 'Zayne Anderson'): 'QUESTIONABLE',  # official QUESTIONABLE (Neck FP; ESPN Active)
  ('MIA', 'Greg Dulcich'): None,  # official no game status (Ankle FP; ESPN Questionable)
  ('MIA', 'Trey Moore'): 'QUESTIONABLE',  # official QUESTIONABLE (Ankle LP; not on ESPN)
  ('MIA', 'Will Kacmarek'): None,  # official no game status (Ankle FP; ESPN Questionable)
  ('MIA', 'Malik Willis'): 'QUESTIONABLE',  # official QUESTIONABLE (Groin LP; ESPN Injured Reserve)
  ('NYG', 'Korie Black'): 'QUESTIONABLE',  # official QUESTIONABLE (Groin FP; not on ESPN)
  ('NYG', 'Jermaine Eluemunor'): None,  # official no game status (Chest LP; ESPN Questionable)
  ('NYG', 'Xavier Gipson'): None,  # official no game status (Knee FP; ESPN Questionable)
  ('NYG', 'Jevon Holland'): None,  # official no game status (Shoulder/Groin FP; ESPN Questionable)
  ('NYJ', 'Marcelino McCrary-Ball'): 'QUESTIONABLE',  # official QUESTIONABLE (Ankle FP; not on ESPN)
  ('NYJ', 'Max Mitchell'): 'QUESTIONABLE',  # official QUESTIONABLE (Concussion FP; ESPN Injured Reserve)
  ('TEN', 'Peter Skoronski'): 'QUESTIONABLE',  # official QUESTIONABLE (Hamstring FP; ESPN Injured Reserve)
  ('TEN', 'Jackson Slater'): 'QUESTIONABLE',  # official QUESTIONABLE (Foot FP; not on ESPN)
  ('TEN', 'Tommy Townsend'): 'QUESTIONABLE',  # official QUESTIONABLE (Knee/Achilles LP; ESPN Injured Reserve)
  ('TEN', 'James Williams'): 'QUESTIONABLE',  # official QUESTIONABLE (Groin FP; not on ESPN)
}
OFFICIAL_SAT_POS_W15 = {
  ('PHI', 'Drew Kendall'): 'C', ('PHI', 'Mac McWilliams'): 'CB1',
  ('CHI', 'Coby Bryant'): 'S', ('CHI', 'Hayden Large'): 'TE1',
  ('BAL', 'Bilhal Kone'): 'CB', ('GB', 'Kamal Hadden'): 'CB', ('GB', 'Collin Oliver'): 'EDGE',
  ('IND', 'Johnathan Edwards'): 'CB', ('MIA', 'Zayne Anderson'): 'S', ('MIA', 'Trey Moore'): 'EDGE',
  ('NYG', 'Korie Black'): 'CB', ('NYJ', 'Marcelino McCrary-Ball'): 'LB',
  ('TEN', 'Jackson Slater'): 'OG', ('TEN', 'James Williams'): 'LB',
}
official_applied = []
for (_ab, _nm), _st in OFFICIAL_FRIDAY.items():
  _rows = espn_by.setdefault(_ab, [])
  _hit = next((x for x in _rows if norm(x["name"]) == norm(_nm)), None)
  if _st is None:
    if _hit:
      _rows.remove(_hit)
      official_applied.append(f"{_ab} {_nm} {_hit['status']}->cleared (official Fri FINAL)")
    continue
  if _hit:
    if _hit["status"] != _st:
      _was = _hit["status"]
      official_applied.append(f"{_ab} {_nm} {_was}->{_st} (official Fri FINAL)")
      _hit["status"] = _st
      _hit["note"] = f"{_nm} — official Week 15 Game Status {_st} (club/nfl.com report 12/18); ESPN showed {_was} at pull. " + (_hit.get("note") or "")[:180]
  else:
    _pos = OFFICIAL_SAT_POS_W15.get((_ab, _nm), OFFICIAL_POS_W9.get((_ab, _nm), "DEPTH"))
    if (_ab, _nm) in ROLE:
      _pos = ROLE[(_ab, _nm)]
    _rows.append({"name": _nm, "pos": _pos, "status": _st,
      "note": f"{_nm} — official Week 15 Game Status {_st} (club/nfl.com report 12/18); not on ESPN list at pull.",
      "source": "https://www.nfl.com/injuries/ (official Saturday Game Status, Fri 2026-12-18 AM)", "on": True})
    official_applied.append(f"{_ab} {_nm} NEW {_st} (official Fri FINAL)")
print("OFFICIAL Friday overrides:", official_applied)

KEEP_UNLISTED = {("DET", "Chuck Clark"), ("NE", "Harold Landry III")}  # OUT = one-game suspension (upheld Wed); not on the nfl.com injury table. Keep. NE Harold Landry III OUT = PUP list (won't be designated for return), not on nfl.com NE table.  # OUT = one-game suspension (upheld Wed); not on the nfl.com injury table. Keep.
# --- Saturday 2026-12-19a official-sheet pass (nfl.com/injuries pulled Sat AM; re-fetched and unchanged at run) ---
# nfl.com Game Status is authoritative for Saturday SEA/PHI/CHI/BUF + Sunday clubs. Cross-checked vs club reports
# (ARI/CLE/DEN-LV/NO/TEN/WSH club pages): ARI club lists Quitoriano UNSPECIFIED and WSH club Fri column UNSPECIFIED,
# but nfl.com shows the posted Game Status; nfl.com followed. MNF NE/KC: Saturday practice only, Game Status blank
# -> hold Friday designations (no ESPN-only working-tag moves: NE Cory Durden, KC Jaylon Moore).
import sys as _sys
_sys.path.insert(0, "/workspace/inj-fri-w15")
from parse_nfl import parse as _parse_nfl
_NFL_ORDER = "SF, LAC, SEA, PHI, CHI, BUF, ATL, WSH, IND, TEN, CLE, NYG, JAX, HOU, MIA, GB, BAL, PIT, NO, TB, CIN, CAR, NYJ, ARI, DAL, LAR, DEN, LV, DET, MIN, NE, KC".split(", ")
_games = _parse_nfl("/workspace/inj-sun-w15/nflinj.html")
_tables = [tm["rows"] for g in _games for tm in g["teams"]]
assert len(_tables) == 32, len(_tables)
NFL_SAT = dict(zip(_NFL_ORDER, _tables))
def _n2(n):
  # Suffixes kept: NE has both "Harold Landry III" (OUT, PUP-list note) and "Harold Landry" (PUP).
  # Exact normalized names, suffixes kept: NE "Harold Landry III" vs "Harold Landry", TEN "James Williams Sr." (IR) vs "James Williams" (Q).
  return re.sub(r"[^a-z0-9]", "", (n or "").lower())
_ALIAS = {("IND", "andrewogletree"): "drewogletree",  # nfl.com "Andrew Ogletree" = seed "Drew Ogletree"
          ("ATL", "brianrobinson"): "brianrobinsonjr", ("NO", "martinemerson"): "martinemersonjr"}  # nfl.com drops Jr.
def _key(ab, n):
  k = _n2(n)
  return _ALIAS.get((ab, k), k)
_GS = {"Out": "OUT", "Questionable": "QUESTIONABLE", "Doubtful": "DOUBTFUL"}
_NFL_POS = {"QB": "QB1", "RB": "RB1", "WR": "WR2", "TE": "TE1", "T": "RT", "G": "OG", "C": "C", "DE": "EDGE1",
            "DT": "IDL", "LB": "LB", "CB": "CB1", "S": "S", "K": "K", "P": "DEPTH", "FB": "DEPTH", "LS": "DEPTH"}
MNF_HOLD = set()  # Sunday W15: official MNF NE/KC Game Status posted on nfl.com Sunday AM -> applied (Saturday held Friday designations).
sat_official_applied = []
_seed_by_team = {a: {_key(a, r["name"]): r for r in rows} for a, rows in (seed.get("teams") or {}).items()}
for _ab in _NFL_ORDER:
  if _ab in VERBATIM_PROTECT or _ab in MNF_HOLD:
    continue
  _rows = espn_by.setdefault(_ab, [])
  _sb = _seed_by_team.get(_ab, {})
  _listed = set()
  for _nm, _pos, _inj, _prac, _gs in NFL_SAT[_ab]:
    _k = _key(_ab, _nm)
    _listed.add(_k)
    _seedrow = _sb.get(_k)
    _hit = next((x for x in _rows if _key(_ab, x["name"]) == _k), None)
    if _seedrow and _seedrow.get("status") in RESERVE:
      # Reserve stays reserve; official game-status Out/Q on a reserve player does not change IR/PUP/NFI.
      if _hit and _hit["status"] != _seedrow["status"]:
        sat_official_applied.append(f"{_ab} {_seedrow['name']} ESPN {_hit['status']} -> kept {_seedrow['status']} (reserve; nfl.com GS {_gs or '-'})")
        _hit["status"] = _seedrow["status"]
      continue
    if _gs:
      _st = _GS[_gs]
      if _hit:
        if _hit["status"] != _st:
          sat_official_applied.append(f"{_ab} {_nm} ESPN {_hit['status']} -> {_st} (nfl.com official)")
          _hit["status"] = _st
          _hit["note"] = f"{_nm} - official Week 15 Game Status {_st} (nfl.com/injuries Sat 2026-12-19 AM; {_inj} {_prac}). " + (_hit.get("note") or "")[:160]
      else:
        _p = (_seedrow or {}).get("pos") or _NFL_POS.get(_pos, "DEPTH")
        _nm = (_seedrow or {}).get("name") or _nm
        _rows.append({"name": _nm, "pos": _p, "status": _st,
          "note": f"{_nm} - official Week 15 Game Status {_st} (nfl.com/injuries Sat 2026-12-19 AM; {_inj} {_prac}).",
          "source": "https://www.nfl.com/injuries/ (official Game Status, Sat 2026-12-19 AM)", "on": True})
        sat_official_applied.append(f"{_ab} {_nm} NEW {_st} (nfl.com official)")
    else:
      # Listed with no Game Status = no official designation -> clear weekly tag.
      if _hit and _hit["status"] in WEEKLY:
        _rows.remove(_hit)
        sat_official_applied.append(f"{_ab} {_nm} ESPN {_hit['status']} -> cleared (nfl.com listed, no Game Status)")
  # Seed weekly rows missing from the club's nfl.com table: official sheet has no designation -> clear.
  for _k, _seedrow in _sb.items():
    if _seedrow.get("status") in WEEKLY and _k not in _listed and (_ab, _seedrow["name"]) not in KEEP_UNLISTED:
      _hit = next((x for x in _rows if _key(_ab, x["name"]) == _k), None)
      if _hit and _hit["status"] in WEEKLY:
        _rows.remove(_hit)
        sat_official_applied.append(f"{_ab} {_seedrow['name']} {_hit['status']} -> cleared (not on nfl.com official table)")
# Reserve guard for every club (incl. MNF): a seed IR/PUP/NFI row never becomes a weekly status from ESPN Out.
for _ab, _sb in _seed_by_team.items():
  for _x in espn_by.get(_ab, []):
    _o = _sb.get(_key(_ab, _x["name"]))
    if _o and _o.get("status") in RESERVE and _x["status"] not in RESERVE:
      sat_official_applied.append(f"{_ab} {_o['name']} ESPN {_x['status']} -> kept {_o['status']} (reserve)")
      _x["status"] = _o["status"]
# MNF NE/KC hold: Friday designations from seed 2026-12-18b (Saturday MNF Game Status not out).
for _ab in sorted(MNF_HOLD):
  _sb = _seed_by_team.get(_ab, {})
  _rows = espn_by.setdefault(_ab, [])
  _keep = []
  for _x in _rows:
    _o = _sb.get(_key(_ab, _x["name"]))
    if _x["status"] in RESERVE:
      _keep.append(_x); continue
    if _o and _o.get("status") in WEEKLY:
      if _x["status"] != _o["status"]:
        sat_official_applied.append(f"{_ab} {_o['name']} ESPN {_x['status']} -> held {_o['status']} (MNF Friday designation)")
        _x["status"] = _o["status"]
      _keep.append(_x)
    else:
      sat_official_applied.append(f"{_ab} {_x['name']} ESPN {_x['status']} not added (MNF Saturday designations not out; ESPN-only)")
  _have = {_key(_ab, x["name"]) for x in _keep}
  for _k, _o in _sb.items():
    if _o.get("status") in WEEKLY and _k not in _have:
      _keep.append({"name": _o["name"], "pos": _o.get("pos") or "DEPTH", "status": _o["status"],
        "note": _o.get("note") or "", "source": _o.get("source") or "", "on": _o.get("on", True)})
      sat_official_applied.append(f"{_ab} {_o['name']} held {_o['status']} (MNF Friday designation; ESPN dropped/Active)")
  espn_by[_ab] = _keep
# Sunday W15: an ESPN-only weekly tag for a player who is not on the club's posted nfl.com table is not an
# official designation (LV Jeremy Chinn, ESPN Questionable Sat night; not on nfl.com LV table) -> not added.
for _ab in _NFL_ORDER:
  if _ab in VERBATIM_PROTECT:
    continue
  _listed = {_key(_ab, r[0]) for r in NFL_SAT[_ab]}
  _keep = []
  for _x in espn_by.get(_ab, []):
    if _x["status"] in WEEKLY and _key(_ab, _x["name"]) not in _listed and (_ab, _x["name"]) not in KEEP_UNLISTED \
       and _key(_ab, _x["name"]) not in _seed_by_team.get(_ab, {}):
      sat_official_applied.append(f"{_ab} {_x['name']} ESPN {_x['status']} not added (not on nfl.com official table)")
      continue
    _keep.append(_x)
  espn_by[_ab] = _keep
print("SAT official-sheet pass:", sat_official_applied)

def ingest(data, field):
  by_team, glob = {}, {}
  for abbr, t in (data.get("teams") or {}).items():
    if not isinstance(t, dict):
      continue
    for bucket in ("off", "def", "offense", "defense", "players"):
      for p in t.get(bucket) or []:
        if not isinstance(p, dict):
          continue
        name = p.get("name") or p.get("player")
        val = p.get(field) or p.get("ovr") or p.get("grade")
        if name is None or val is None:
          continue
        by_team.setdefault(abbr, {})[norm(name)] = float(val)
        glob[norm(name)] = float(val)
  return by_team, glob

mad_team, mad_glob = ingest(madden, "ovr")
pff_team, pff_glob = ingest(pff, "grade")
league_ovr = float((madden.get("scoring") or {}).get("league_ovr") or 81.53)
ovr_per = float((madden.get("scoring") or {}).get("ovr_per_point") or 4)
league_grade = float((pff.get("scoring") or {}).get("league_grade") or 71.47)
grade_per = float((pff.get("scoring") or {}).get("grade_per_point") or 5)
cap_player = float(scale.get("cap_player") or 4.5)
pos_base = scale.get("positions") or {}
status_mult = scale.get("status") or {}

def tier_cap(name, pos):
  p = (pos or "").upper()
  if p in ("QB1", "QB"):
    return float(scale.get("cap_player_qb") or 1.5)
  if _norm_ap(name) in ALLPRO or norm(name) in ALLPRO:
    return float(scale.get("cap_player_allpro") or 0.5)
  return float(scale.get("cap_player_other") or 0.25)

def auto_impact(abbr, name, pos):
  key = norm(name)
  ovr = (mad_team.get(abbr) or {}).get(key)
  if ovr is None:
    ovr = mad_glob.get(key)
  grade = (pff_team.get(abbr) or {}).get(key)
  if grade is None:
    grade = pff_glob.get(key)
  base = float(pos_base.get(pos) or 0.2)
  if ovr is not None:
    raw = base + (ovr - league_ovr) / ovr_per
    src = "madden"
  elif grade is not None:
    raw = base + (grade - league_grade) / grade_per
    src = "pff"
  else:
    return None, None
  cap = tier_cap(name, pos)
  floor = min(0.2, cap)
  impact = max(floor, min(cap, max(floor, raw)))
  if scale.get("cap_player") is not None:
    impact = min(impact, float(scale["cap_player"]))
  return round(impact, 2), src

def row_pts(pos, status, impact):
  mult = float(status_mult.get(status) or 0)
  base = impact if impact is not None else float(pos_base.get(pos) or 0.2)
  pts = -round(base * mult, 2)
  return max(-cap_player, min(0.0, pts))

SEVERITY = {"OUT": 3, "DOUBTFUL": 2, "QUESTIONABLE": 1, "PROBABLE": 0}

new_teams = {}
all_abbrs = sorted(set(list(seed.get("teams", {}).keys()) + list(espn_by.keys())))
manual_preserved = []
flips = []
cleared = []
added = []
tnf_restored = []

for abbr in all_abbrs:
  old_rows = seed.get("teams", {}).get(abbr, [])
  old_by = {norm(r["name"]): r for r in old_rows}
  espn_rows = espn_by.get(abbr, [])

  out = []
  seen = set()

  # Verbatim protect (unused this run; MNF ATL/NO use soft protect below)
  if abbr in VERBATIM_PROTECT:
    for old in old_rows:
      row = copy.deepcopy(old)
      if row.get("impact_source") == "manual":
        manual_preserved.append(f"{abbr} {row['name']} {row.get('impact')} (tnf-protect)")
      tnf_restored.append((abbr, old["name"], "TNFFINAL", "kept "+str(old.get("status"))))
      out.append(row)
      seen.add(norm(old["name"]))
    new_teams[abbr] = out
    continue

  for r in espn_rows:
    key = norm(r["name"])
    old = old_by.get(key)
    pos = r["pos"]
    if old and old.get("pos") and (old["pos"] in pos_base) and (
      r["pos"] == "DEPTH" or old["pos"].endswith("1") or old["pos"] in ("LT","RT","OG","C","IDL","EDGE1","CB1","WR1","QB1","RB1","TE1","S","LB","WR2")
    ):
      if old["pos"] != "DEPTH":
        pos = old["pos"]
    if (abbr, r["name"]) in ROLE:
      pos = ROLE[(abbr, r["name"])]

    status = r["status"]
    note = r["note"]
    source = r["source"]

    # ATL/GB: do not soften official Wed designations based on ESPN
    if abbr in TNF_PROTECT and old and old.get("status") in ("OUT", "DOUBTFUL", "QUESTIONABLE"):
      old_sev = SEVERITY.get(old["status"], 0)
      new_sev = SEVERITY.get(status, 0)
      if new_sev < old_sev or (status != old["status"] and new_sev <= old_sev):
        # keep prior official status (and impact/manual) unless ESPN is stricter
        if new_sev < old_sev:
          status = old["status"]
          note = old.get("note") or note
          source = old.get("source") or source
          tnf_restored.append((abbr, r["name"], r["status"], "kept "+status))

    # Finished Week 6 Sunday clubs: a gameday "inactive" stub for the game already played is not a
    # forward (Week 7) designation — do not upgrade a prior Q/D to OUT on it alone.
    # FINAL Friday: a bare "out" is the official Week 7 Game Status designation, so only "inactive" stubs are held.
    FINISHED_W6 = set(TEAM_NAME_TO_ABBR.values()) - MNF_CLUBS
    _n = (r["note"] or "").lower().strip()
    if abbr in FINISHED_W6 and status == "OUT" and old and old.get("status") in ("QUESTIONABLE", "DOUBTFUL") \
       and (_n in ("inactive",) or re.search(r"\binactive (for|week 5|sunday|monday|versus|vs)", _n)) \
       and not re.search(r"season-ending|season ending|torn|surgery|injured reserve|\bir\b|week 6|week 7|week 8|week 9|week 15|multi-week|expected to miss|will miss|miss \d|fracture", _n):
      status = old["status"]
      note = old.get("note") or note
      source = old.get("source") or source
      tnf_restored.append((abbr, r["name"], "OUT(inactive-stub)", "kept "+status))

    # Keep prior context note when ESPN only has a bare gameday stub ("inactive"/"out")
    if old and old.get("note") and (note or "").strip().lower() in ("inactive", "out", "questionable", ""):
      note = old.get("note")
    row = {
      "name": r["name"],
      "pos": pos,
      "status": status,
      "note": note,
      "source": source,
      "on": True,
    }
    if old and old.get("injury"):
      row["injury"] = old.get("injury")
    if old and "on" in old and old.get("status") == status:
      row["on"] = old.get("on")
    if old and old.get("impact_source") == "manual":
      row["impact"] = old.get("impact")
      row["impact_source"] = "manual"
      # keep prior on flag for manuals (e.g. Echols off-number) when status unchanged
      if "on" in old and old.get("status") == status:
        row["on"] = old.get("on")
      manual_preserved.append(f"{abbr} {row['name']} {row['impact']}")
    else:
      # If we restored TNF official row and old had impact, keep old impact when auto would wipe
      if abbr in TNF_PROTECT and old and status == old.get("status") and old.get("impact") is not None and old.get("impact_source") == "manual":
        row["impact"] = old.get("impact")
        row["impact_source"] = "manual"
        manual_preserved.append(f"{abbr} {row['name']} {row['impact']}")
      else:
        imp, src = auto_impact(abbr, row["name"], pos)
        if imp is not None:
          row["impact"] = imp
          row["impact_source"] = src

    if old and old.get("status") != row["status"]:
      flips.append((abbr, row["name"], row.get("pos"), old.get("status"), row["status"], row.get("impact")))
    elif not old:
      added.append((abbr, row["name"], row.get("pos"), row["status"], row.get("impact")))

    out.append(row)
    seen.add(key)

  for old in old_rows:
    key = norm(old["name"])
    if key in seen:
      continue
    if old.get("status") in RESERVE:
      row = copy.deepcopy(old)
      row["on"] = True
      if row.get("impact_source") == "manual":
        manual_preserved.append(f"{abbr} {row['name']} {row.get('impact')} (reserve)")
      else:
        imp, src = auto_impact(abbr, row["name"], row.get("pos") or "DEPTH")
        if imp is not None:
          row["impact"] = imp
          row["impact_source"] = src
        else:
          row.pop("impact", None)
          row.pop("impact_source", None)
      out.append(row)
      seen.add(key)
    elif old.get("status") in WEEKLY:
      # ATL/GB protection: force-merge official OUT/D/Q ESPN dropped
      if abbr in TNF_PROTECT and old.get("status") in ("OUT", "DOUBTFUL", "QUESTIONABLE"):
        row = copy.deepcopy(old)
        row["on"] = True
        if row.get("impact_source") == "manual":
          manual_preserved.append(f"{abbr} {row['name']} {row.get('impact')} (tnf-protect)")
        tnf_restored.append((abbr, old["name"], "MISSING_ESPN", "restored "+old["status"]))
        out.append(row)
        seen.add(key)
      else:
        cleared.append((abbr, old["name"], old.get("pos"), old.get("status"), old.get("impact")))

  new_teams[abbr] = out

# Friday W15: keep seed DEPTH role tags set by the official valuation (LAC Kimani Vidal RB3 "mislabeled RB1 on the ESPN seed"; NYJ Blake Freeland).
seed_depth_kept = []
for _ab, _rows in new_teams.items():
  _seed_by = {norm(r["name"]): r for r in seed.get("teams", {}).get(_ab, [])}
  for _r in _rows:
    _o = _seed_by.get(norm(_r["name"]))
    if _o and _o.get("pos") == "DEPTH" and _r.get("pos") != "DEPTH" and (_ab, _r["name"]) not in ROLE:
      seed_depth_kept.append(f"{_ab} {_r['name']} {_r.get('pos')}->DEPTH (seed role tag kept)")
      _r["pos"] = "DEPTH"
print("Seed DEPTH kept:", seed_depth_kept)

# Saturday W15: keep seed pos tags outside the scale map (GB Kamal Hadden / IND Johnathan Edwards "CB", MIA Trey Moore "EDGE")
# that the Friday official rows carried; avoids incidental retags on unchanged rows.
seed_pos_kept = []
for _ab, _rows in new_teams.items():
  _seed_by = {norm(r["name"]): r for r in seed.get("teams", {}).get(_ab, [])}
  for _r in _rows:
    _o = _seed_by.get(norm(_r["name"]))
    if _o and _o.get("pos") and _o.get("pos") not in pos_base and _r.get("pos") != _o.get("pos"):
      seed_pos_kept.append(f"{_ab} {_r['name']} {_r.get('pos')}->{_o.get('pos')} (seed pos tag kept)")
      _r["pos"] = _o["pos"]
      if _r.get("impact_source") != "manual":
        _imp, _src = auto_impact(_ab, _r["name"], _r["pos"])
        if _imp is not None:
          _r["impact"] = _imp; _r["impact_source"] = _src
        else:
          _r.pop("impact", None); _r.pop("impact_source", None)
print("Seed pos kept:", seed_pos_kept)

# --- QB1 depth rule (data/qb-depth-2026.json): ESPN tags every QB "QB"; only the acting starter
# (first QB on ESPN's depth chart not OUT/IR/PUP/NFI/DOUBTFUL), any injured QB above him, and a pinned
# injured_starter are QB1. Every other QB is DEPTH. Overrides ROLE. Keep this block in every reseed copy.
# W4 miss it fixes: LAC Trey Lance / LV Aidan O'Connell (backups) were priced as QB1.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from injury_qb_depth import apply_qb_depth
qb_depth_changes = apply_qb_depth(new_teams, auto_impact)
print("QB depth retags:", "; ".join(qb_depth_changes) if qb_depth_changes else "none")

# --- Week 6 Friday FINAL full-valuation manual overrides (skill nfl-injury-spread-valuation; see
# injury-valuation/weeks/2026-W06-sunday.json). Standing manuals: impact_source manual survives later reseeds.
FINAL_MANUALS = {
  ("CAR", "Monroe Freeling"): (0.5, "W6 FINAL valuation: third CAR tackle down (Moton OUT, Ekwonu OUT, Freeling DOUBTFUL) — unit interaction, depth tackles vs PHI front. Fills missing auto (no Madden/PFF row) plus cluster bump."),
  ("WSH", "Marcus Mariota"): (0.0, "W6 FINAL valuation: backup QB (Jayden Daniels healthy, full practice) — no starter drop-off; standing zero."),
  ("CHI", "Dayo Odeyingbo"): (0.25, "W6 FINAL valuation: ESPN Out; with Montez Sweat suspended both starting EDGEs are gone — fills missing auto at tier cap."),
  # Week 12 Friday FINAL full valuation (injury-valuation/weeks/2026-W12-sunday.json)
  # Week 13 Friday FINAL full valuation (injury-valuation/weeks/2026-W13-sunday.json)
  ("HOU", "Aireontae Ersery"): (0.25, "W15 FINAL valuation: HOU starting LT Questionable (groin; LP Wed/Thu, FP Fri) with RT Trent Brown also Questionable (finger; FP Fri). Two-tackle-OUT unit interaction from W14 (0.5) retired; FP Friday -> P(miss) ~0.20-0.25, expected ~0.07-0.09 (desk Q 0.35 x 0.25 = 0.09). Moderate."),
  ("LV", "Brock Bowers"): (0.25, "W15 FINAL valuation: LV TE1 Questionable (ankle; LP Wed/Thu; LV Fri report unposted at pull). Played through same ankle in W14; P(miss) ~0.20 -> expected ~0.09 (desk Q 0.35 x 0.25 = 0.09). Moderate."),
  ("MIA", "Malik Willis"): (1.5, "W15 FINAL valuation: MIA QB1 Questionable (groin; LP Wed/Thu/Fri per official club report; ESPN still tags IR). Kyle McCord starts if Willis sits. Willis->McCord drop ~1.5-2.5, P(miss) ~0.40 -> expected ~0.6-1.0; held at desk QB cap 1.5 (0.35 x 1.5 = 0.53) per convention. Low-Moderate; confirm at Sunday inactives."),
  ("LAC", "Justin Herbert"): (0.85, "W13 FINAL valuation: LAC QB1 Questionable (concussion; LP Wed, FP Thu, FP Fri per club report; still needs independent neurologist clearance). If not cleared, DJ Uiagalelei starts again. Full QB1->Uiagalelei drop at desk QB cap 1.5 (true drop likely larger), but P(miss) now ~0.2 after two full practices, so expected ~0.30 (range 0.2-0.45). Desk Q weight 0.35 x manual 0.85 = 0.30. Replaces W12 1.5 (DNP x2). Moderate."),
  ("CIN", "Joe Burrow"): (0.75, "W13 FINAL valuation: CIN QB1 Questionable (ankle; LP Wed, FP Thu, LP Fri per club report); Zac Taylor said Friday he felt good about Burrow playing. Auto 1.5 x Q 0.35 = 0.53 over-prices a QB who practiced all week and is expected to play. Full Burrow->backup drop at desk QB cap 1.5 (true drop larger), P(miss) ~0.15-0.2 -> expected ~0.26 (range 0.15-0.45). Desk Q 0.35 x manual 0.75 = 0.26. Moderate; refresh Sunday inactives."),
  ("ATL", "Michael Penix Jr."): (1.5, "W13 FINAL valuation: ATL QB1 Questionable (back; new on report Friday, DNP Fri, MRI pending per Stefanski). Andy Dalton (not Daniel Jones) starts if Penix sits (club site via ESPN). Auto 0.2 is Madden-first vs a stale listed backup (Tua, qb-depth Oct 6) and under-prices QB1 -> 38-year-old backup. Full drop ~1.25-1.75 at the desk QB cap 1.5; P(miss) above the Q prior given DNP + MRI (~0.45), expected ~0.5-0.7. Desk Q 0.35 x manual 1.5 = 0.53 (range 0.35-0.9). Low-Moderate; status confirmed ~90 min before kick."),
}
final_manuals_applied = []
for (_ab, _nm), (_imp, _why) in FINAL_MANUALS.items():
  for _r in new_teams.get(_ab, []):
    if norm(_r["name"]) == norm(_nm):
      _prev = _r.get("impact")
      _r["impact"] = _imp
      _r["impact_source"] = "manual"
      _r["valuation_note"] = _why
      final_manuals_applied.append(f"{_ab} {_nm} {_prev}->{_imp}")
      manual_preserved.append(f"{_ab} {_nm} {_imp} (FINAL valuation)")
print("FINAL manuals:", final_manuals_applied)

def team_term(rows):
  s = 0.0
  for r in rows:
    if not r.get("on", True):
      continue
    s += row_pts(r.get("pos") or "DEPTH", r.get("status") or "QUESTIONABLE", r.get("impact"))
  cap = float(scale.get("cap_team") or 6)
  return max(-cap, min(0.0, s)), s

terms = {a: team_term(new_teams[a]) for a in new_teams}

now = datetime.now(ZoneInfo("America/New_York"))
stamp = "2026-12-20a"
out_obj = {
  "pulled": stamp,
  "pulled_et": now.strftime("%Y-%m-%d %-I:%M %p ET") + " (America/New_York)",
  "phase": "WORKING-SUN",
  "sources": [
    "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries",
    "https://www.nfl.com/injuries/",
    "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?seasontype=2&week=14&year=2026",
    "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?seasontype=2&week=15&year=2026",
  ],
  "note": "WORKING-SUN 2026-12-20a (after Saturday WORKING-SAT 2026-12-19a) (Week 15 Sunday/SNF/MNF card; prior seed 2026-12-19a). ESPN injuries API Sunday AM + nfl.com/injuries Sunday AM official Game Status (authoritative for Sunday clubs and MNF NE/KC). Finished clubs held verbatim from 2026-12-19a: TNF SF@LAC FINAL (SF 31-21) and Saturday SEA@PHI FINAL (SEA 25-17) / CHI@BUF FINAL (BUF 34-28); Saturday gameday inactive / ruled-out-for-remainder / coach's-decision ESPN noise not introduced. MNF NE@KC official Game Status now posted: NE Lomu D->OUT, Stevenson/Campbell/Moses/Pryor/Muasau/Gilliam/Durden cleared (no designation); KC Jaylon Moore/Bryson Eason NEW Q, Ott cleared; NE Henderson and KC Sneed stay IR (reserve). IND Clemons/Walley cleared (nfl.com Game Status removed; ESPN Active). ESPN Saturday roster notes (ruled out / not activated from IR: TEN Townsend/Slater/J. Williams, CIN Burks, NYG K. Black, MIA T. Moore, BAL Kone, CAR Horn; ATL B. Robinson activated) not applied where nfl.com Game Status still shows the Friday designation. LV Jeremy Chinn ESPN-only Q not added (not on nfl.com table). IR placements (IND Mallory, BAL Walker, GB Brooks, WSH D. Brown, CAR Franks) kept OUT per nfl.com Game Status (same 1.0 weight). ARI Jeremiyah Love stays IR. Reserve IR/PUP/NFI rows stay reserve. DET Chuck Clark OUT (suspension) and NE Harold Landry III OUT (PUP) kept. Doubtful = 1.0 out. Preserve manuals. Tier caps QB<=1.5 / All-Pro<=0.5 / other<=0.25 on auto; Madden-first else PFF; floor 0.2x status; Cap team 6.0. No rumor moves.",
  "espn_timestamp": espn.get("timestamp"),
  "teams": new_teams,
  "stamp": stamp,
}

path = DATA / "injury-2026.json"
path.write_text(json.dumps(out_obj, indent=2) + "\n")

def is_material(pos, st, impact):
  if st not in ("OUT", "DOUBTFUL", "QUESTIONABLE"):
    return False
  if pos in STARTERISH:
    return True
  if impact is not None and float(impact) >= 0.25:
    return True
  return False

mat_flips = [f for f in flips if is_material(f[2], f[4], f[5]) or is_material(f[2], f[3], f[5])]
mat_added = [a for a in added if is_material(a[2], a[3], a[4])]
mat_cleared = [c for c in cleared if is_material(c[2], c[3], c[4])]

# Impact swings >= 0.25 on starterish still-listed players (same status)
impact_swings = []
for abbr, rows in new_teams.items():
  old_by = {norm(r["name"]): r for r in seed.get("teams", {}).get(abbr, [])}
  for r in rows:
    old = old_by.get(norm(r["name"]))
    if not old:
      continue
    if old.get("status") != r.get("status"):
      continue
    oi, ni = old.get("impact"), r.get("impact")
    if oi is None or ni is None:
      continue
    if abs(float(ni) - float(oi)) >= 0.25 and (r.get("pos") in STARTERISH or max(float(oi), float(ni)) >= 0.5):
      impact_swings.append((abbr, r["name"], r.get("pos"), old.get("status"), float(oi), float(ni)))


md = []
md.append("# 2026 NFL injuries — Scout desk Week 15 WORKING-SUN (Sunday/SNF/MNF card)")
md.append("")
md.append(f"Pulled {out_obj['pulled_et']}. Stamp injury_pulled={stamp} **WORKING-SUN** Sunday AM refresh (prior seed 2026-12-19a WORKING-SAT). Finished clubs TNF SF@LAC and Sat SEA@PHI / CHI@BUF held verbatim from 2026-12-19a; Sunday clubs and MNF NE@KC follow nfl.com official Game Status (MNF Game Status now posted). No rumor designations.")
md.append("")
md.append("## Material designation flips vs 2026-12-19a WORKING-SAT")
md.append("")
if not mat_flips and not mat_added and not mat_cleared:
  md.append("- None flagged as starter/impact≥0.5.")
else:
  for abbr, name, pos, old_st, new_st, impact in mat_flips:
    imp_s = f" impact={impact}" if impact is not None else ""
    md.append(f"- **{abbr} {name}** ({pos}): {old_st} → {new_st}{imp_s}")
  for abbr, name, pos, st, impact in mat_added:
    imp_s = f" impact={impact}" if impact is not None else ""
    md.append(f"- **{abbr} {name}** ({pos}): NEW {st}{imp_s}")
  for abbr, name, pos, st, impact in mat_cleared:
    imp_s = f" was impact={impact}" if impact is not None else ""
    md.append(f"- **{abbr} {name}** ({pos}): CLEARED off sheet (was {st}){imp_s}")
md.append("")
md.append("## Team injury terms (auto Madden-first, capped −6)")
md.append("")
md.append("| Team | Term | Raw | Headliners |")
md.append("|------|-----:|----:|------------|")
mat_teams = []
for a in sorted(new_teams):
  term, raw = terms[a]
  outs = [r for r in new_teams[a] if r["status"] in ("OUT", "DOUBTFUL") or (r["status"] == "QUESTIONABLE" and r.get("pos") in ("QB1", "WR1", "RB1"))]
  if abs(term) >= 0.75 or any(r.get("pos") == "QB1" and r["status"] in WEEKLY for r in new_teams[a]):
    mat_teams.append((a, term, raw, outs))
for a, term, raw, outs in sorted(mat_teams, key=lambda x: x[1]):
  heads = ", ".join(f"{r['name']} {r['status']}" for r in outs[:6])
  md.append(f"| {a} | {term:.2f} | {raw:.2f} | {heads} |")
md.append("")
md.append("## Notes")
md.append("")
md.append("- WORKING-SUN: nfl.com/injuries Sunday AM official Game Status applied for Saturday + Sunday clubs (listed with no Game Status, or absent from the club table = no designation); ESPN API cross-check; no invented rumor designations.")
md.append("- Saturday official-sheet pass: " + ("; ".join(sat_official_applied) if sat_official_applied else "none") + ".")
md.append("- Judgment: ARI Jeremiyah Love kept IR (Cardinals roster lists Reserve/Injured, Designated for Return; ESPN: remains on IR, activation deadline 4 PM ET Sat) despite nfl.com/club Q. NO Jalen Moreno-Cropper cleared (absent from nfl.com and Saints club official report; ESPN still Questionable). ARI Teagan Quitoriano NEW Q per nfl.com (club report UNSPECIFIED). MNF NE Cory Durden kept Q and KC Jaylon Moore not added (Saturday MNF Game Status blank; ESPN-only).")
md.append("- Saturday AM: TNF SF@LAC FINAL, SF/LAC held verbatim; Week 15, no byes. Finished TNF clubs SF/LAC: drop Thursday gameday noise. Keep multi-week OUT + IR/PUP/NFI; inactive stubs do not upgrade a prior Q/D. Aaron Donald dropped (retired). ")
md.append("- Official Game Status overrides (4 Sat nfl.com + 30 Sun club reports): " + ("; ".join(official_applied) if official_applied else "none") + ".")
md.append("- Manuals preserved when still listed: " + (", ".join(dict.fromkeys(manual_preserved)) if manual_preserved else "none") + ".")
if tnf_restored:
  md.append("- Protects applied: " + "; ".join(f"{a} {n} ({detail})" for a,n,_,detail in tnf_restored) + ".")
md.append("- ESPN API timestamp " + str(espn.get("timestamp")) + ".")
md.append("")
md.append("Sources: ESPN injuries API; nfl.com/injuries; Week 15 scoreboard.")
(DATA / "injury-2026-summary.md").write_text("\n".join(md) + "\n")

weekly_odq = 0
teams_with_weekly = 0
for a, rows in new_teams.items():
  n = sum(1 for r in rows if r["status"] in ("OUT", "DOUBTFUL", "QUESTIONABLE"))
  weekly_odq += n
  if n:
    teams_with_weekly += 1

print("Wrote", path)
print("stamp", stamp, "phase", out_obj["phase"], "pulled_et", out_obj["pulled_et"])
print("abbr_missing", abbr_missing)
print("manual", list(dict.fromkeys(manual_preserved)))
print("flips", len(flips), "material_flips", len(mat_flips))
print("added", len(added), "material_added", len(mat_added))
print("cleared", len(cleared), "material_cleared", len(mat_cleared))
print("tnf_restored", tnf_restored)
print("teams_with_weekly", teams_with_weekly, "weekly_OUT+D+Q", weekly_odq)
print("total_rows", sum(len(v) for v in new_teams.values()))
print("--- ALL FLIPS ---")
for x in flips: print(x)
print("--- MATERIAL FLIPS ---")
for x in mat_flips: print(x)
print("--- MATERIAL ADDED ---")
for x in mat_added: print(x)
print("--- MATERIAL CLEARED ---")
for x in mat_cleared: print(x)
print("--- IMPACT SWINGS >=0.25 starterish ---")
for x in impact_swings: print(x)
print("--- ALL ADDED ---")
for x in added: print(x)
print("--- ALL CLEARED ---")
for x in cleared: print(x)
print("--- DAL (MNF protect) ---")
for r in new_teams.get("DAL", []):
  if r["status"] in WEEKLY|RESERVE:
    print(r["name"], r["status"], r.get("pos"), r.get("impact"), r.get("impact_source"), "on="+str(r.get("on")))
print("--- SEA (MNF protect) ---")
for r in new_teams.get("SEA", []):
  if r["status"] in WEEKLY|RESERVE:
    print(r["name"], r["status"], r.get("pos"), r.get("impact"), r.get("impact_source"), "on="+str(r.get("on")))
for want in [("SEA","Sam Darnold"),("BAL","Lamar Jackson"),("PHI","Jalen Hurts"),("TB","Baker Mayfield"),("MIN","Kyler Murray"),("CIN","Joe Burrow"),("BAL","Zay Flowers"),("BAL","Nnamdi Madubuike"),("CHI","Caleb Williams"),("WSH","Jayden Daniels"),("LV","Brock Bowers"),("NYJ","Minkah Fitzpatrick"),("ATL","Tua Tagovailoa"),("ATL","Michael Penix Jr."),("GB","Jayden Reed"),("GB","Javon Hargrave"),("GB","Aaron Banks"),("GB","Zach Bako-Bewele"),("LAR","Puka Nacua"),("PHI","Dallas Goedert"),("IND","Alec Pierce"),("BUF","Ed Oliver"),("NE","Mike Onwenu"),("NYJ","Breece Hall"),("SF","Mike Evans"),("SF","Nick Bosa"),("SF","Trent Williams"),("PHI","Hollywood Brown"),("PHI","Jonathan Greenard")]:
  rows = new_teams.get(want[0], [])
  hit = next((r for r in rows if r["name"]==want[1]), None)
  print("check", want, hit and (hit["status"], hit.get("impact"), hit.get("impact_source")) or "MISSING")

# --- Shadow trench health index (display only; never changes the B$ line, never fails this reseed) ---
try:
  import runpy as _runpy
  from pathlib import Path as _Path
  _hook = _Path(__file__).resolve().parent / "injury-trench" / "after_reseed.py"
  if _hook.exists():
    _runpy.run_path(str(_hook), run_name="__main__")
except SystemExit:
  pass
except Exception as _err:
  print("[injury-trench] hook skipped:", _err)
