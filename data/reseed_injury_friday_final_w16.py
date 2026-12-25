"""Friday WORKING-FRI reseed 2026-12-25a (Week 16; TNF HOU@PHI FINAL Thu night - no verbatim hold, HOU/PHI Thursday gameday leftovers dropped, multi-week OUT + IR/PUP/NFI kept; Friday Christmas GB@CHI/BUF@DEN/LAR@SEA & Saturday CIN@IND/WSH@MIN official final Game Status posted on nfl.com -> applied; Sunday/MNF clubs Thursday practice reports only, Game Status blank until Friday ~4pm ET; no rumor moves). Copy of reseed_injury_thursday_w16.py (pattern of Friday WORKING W15 2026-12-18a)."""
"""Thursday WORKING-THU reseed 2026-12-24a (Week 16; TNF HOU@PHI tonight: PHI held verbatim from official Wed FINAL 2026-12-23b; HOU updated to newly-posted official Wed FINAL from houstontexans.com / nfl.com — Ingram/Togiai/To'oTo'o/Klein OUT, Dell Q, Hall cleared; Fri Christmas Day GB@CHI, BUF@DEN, LAR@SEA & Sat CIN@IND, WSH@MIN Game Statuses release Thu ~4pm ET; Sun/MNF clubs ESPN working list; copy of reseed_injury_wednesday_am_w16.py)."""
"""Wednesday AM WORKING reseed 2026-12-23a (pre official sheet; copy of reseed_injury_tuesday_w16.py)."""
"""Tuesday WORKING-TUE reseed 2026-12-22a (Week 15 fully FINAL incl. MNF NE@KC; Week 16 open, all 32 clubs play, TNF HOU@PHI Thu 12/24; official sheet Wed ~4pm ET). Copy of reseed_injury_monday_w16.py with protects cleared."""
"""Monday WORKING-MON reseed 2026-12-21a (Week 15 MNF NE@KC tonight protect + Week 16 open; Week 15 Sunday slate incl. DET@MIN SNF FINAL). Copy of reseed_injury_monday_w15.py with NE/KC soft-protect and weeks 15/16 added to forward-week regexes. Week 16: all 32 clubs play, no byes. TNF HOU@PHI Thu 12/24. Official Week 16 sheet not out until Wed ~4pm ET - ESPN working list only."""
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
espn = json.loads((Path("/workspace/nfl-w16-fri/espn_injuries.json")).read_text())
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
TNF_PROTECT = set()  # Tuesday: Week 15 fully FINAL; no protects
VERBATIM_PROTECT = {"GB", "CHI", "BUF", "DEN", "LAR", "SEA", "CIN", "IND", "WSH", "MIN"}  # Friday W16: TNF HOU@PHI FINAL  # Monday: no verbatim holds (all W13 games except MNF DAL@SEA finished). prior Sun: {"KC","LAR"}  #  # Friday: KC@LAR FINAL, no hold. prior Thu: {"KC","LAR"}  # Thursday: TNF KC@LAR tonight; official Wed FINAL 2026-12-02b held verbatim
_OLD_VP = {"NE", "CHI"}  # Saturday: TNF NE@CHI FINAL (CHI 30-24) — keep FINAL games' rows untouched (verbatim 2026-10-23b)
MNF_CLUBS = set()  # Tuesday: Week 15 MNF NE@KC FINAL
INJURY_WORDS = [
  "knee","ankle","hamstring","hip","foot","back","shoulder","concussion","glute",
  "pectoral","achilles","groin","calf","oblique","wrist","quad","neck","ribs","illness",
  "finger","hand","toe","elbow","thigh","abdomen","heel","ac joint","personal",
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

PRACTICE = {}
PRACTICE_KEEP = set()

def noise(note, status, abbr=None, name=None, pos=None):
  """Drop coach's-decision / mid-game leftovers / finished TNF inactive depth noise.
  Week 4 Sunday FINAL; only ATL@NO MNF remains. Keep multi-week IR/PUP/NFI and MNF sheet."""
  # Tuesday W16: on the official Tue 12/22 practice report (houstontexans.com week-16 report), or dropped by the "Monday against the Giants" regex
  if (abbr, name) in PRACTICE_KEEP or (abbr, name) == ("DET", "Amon-Ra St. Brown"):
    return False
  n = (note or "").lower().strip()
  # Finished TNF clubs (TB/DAL): one-game "ruled out for Thursday's game" leftovers are not next-week injuries
  if abbr in ("TB", "DAL", "DEN", "NE", "CAR", "GB", "KC", "LAR") and re.search(r"ruled out for thursday'?s game|out for thursday'?s game", n):
    if not re.search(r"week 7|week 8|week 9|week 9|next week|expected to miss|may miss|surgery|fracture|sprain|grade \d|multi-week|miss \d", n):
      return True
  if "coach's decision" in n or "coaches decision" in n:
    return True
  if re.search(r"questionable to return|doubtful to return|probable to return|ruled out for the remainder|ruled out for remainder|ruled out for the rest|will not return|won't return|has been ruled out for the rest|exited (monday|sunday|thursday).{0,20}game|exited early", n):
    if not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 16|week 4|week 3|next week|day-to-day|expected to miss|may miss|imaging|undergo|ahead of schedule|fracture|sprain|surgery|grade \d|broken|dislocated|mri|optimistic|additional testing|miss \d|multi-week", n):
      return True
  # Prior-week / finished-MNF "inactive Monday" noise (Week 3 MNF FINAL)
  if abbr not in MNF_CLUBS and re.search(r"inactive monday|listed as inactive monday|monday against the giants", n):
    if not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 16|week 4|week 3|next week|day-to-day|expected to miss|may miss|surgery|fracture", n):
      return True
  # Post-MNF: drop Monday-only inactive when no injury word and not prior/ROLE
  if abbr not in MNF_CLUBS and status == "OUT" and re.search(r"monday'?s game|monday night|inactive for monday|inactive monday|mnf", n):
    if not any(w in n for w in INJURY_WORDS) and not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 16|week 4|next week|day-to-day|expected to miss|may miss|surgery|fracture|sprain|grade \d|hamstring", n):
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
    if not any(w in n for w in INJURY_WORDS) and not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 16|week 4|week 3|next week|day-to-day|expected to miss|may miss|surgery|fracture|sprain", n):
      return True
  # Post-Sunday: drop Sunday-only inactive when no injury word and not prior/ROLE
  if status == "OUT" and re.search(r"sunday'?s game|sunday night|inactive for sunday|inactive sunday", n):
    if not any(w in n for w in INJURY_WORDS) and not re.search(r"week 5|week 6|week 7|week 8|week 9|week 10|week 11|week 12|week 13|week 14|week 16|week 4|next week|day-to-day|expected to miss|may miss|surgery|fracture|sprain|grade \d", n):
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
FRIDAY_REPORT_UTC = "2099-01-01T00:00Z"  # disabled Monday
WEEK9_SHEET_UTC = "2099-01-01T00:00Z"  # disabled Monday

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
      "note": (note[:280] if note else f"{name} — ESPN Friday FINAL Game Status {st} (Week 13)."),
      "source": "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries",
      "on": True,
    })

# --- Official Friday Game Status (club-site official NFL injury report, Fri 11/27) where ESPN differed at pull.
# value None = no Friday game status on the club report (cleared). Source: <club>.com/team/injury-report.
OFFICIAL_FRIDAY = {
  # Verified official club Friday FINAL Game Status (<club>.com/team/injury-report, Fri 2026-12-25 ~4:25 PM ET)
  # for 10 posted FINAL Sunday clubs (BAL, CAR, CLE, LAC, MIA, NE, NO, NYJ, TB, TEN) where ESPN differed at pull.
  # Fri Christmas (GB/CHI/BUF/DEN/LAR/SEA) & Sat (CIN/IND/WSH/MIN) held verbatim from 2026-12-25a (already official nfl.com FINAL).
  # Unposted at pull (ESPN Friday tags used): ARI, ATL, DAL, JAX, KC, LV, PIT (Fri col blank), SF. MNF (NYG, DET): Sat final.
  # BAL (FINAL)
  ('BAL', 'Bilhal Kone'): 'QUESTIONABLE',       # club QUESTIONABLE (FP/FP/FP)
  ('BAL', 'Roger Rosengarten'): None,           # club (-) cleared (LP/FP/FP)
  ('BAL', 'Josh Cuevas'): None,                 # club (-) cleared (LP/FP/FP)
  # CAR (FINAL)
  ('CAR', 'Patrick Jones II'): 'OUT',           # club OUT (DNPx3)
  ('CAR', 'Darren Waller'): 'DOUBTFUL',         # club DOUBTFUL (DNPx3)
  ('CAR', 'Devin Lloyd'): None,                 # club (-) cleared (LPx3)
  ('CAR', 'Damien Lewis'): None,                # club (-) cleared (DNP/DNP/LP)
  ('CAR', 'Ikem Ekwonu'): 'QUESTIONABLE',       # club QUESTIONABLE (LPx3; ESPN OUT)
  ('CAR', 'Jaycee Horn'): 'QUESTIONABLE',       # club QUESTIONABLE (LPx3)
  # CLE (FINAL)
  ('CLE', 'Quinshon Judkins'): None,            # club (-) cleared (FPx3)
  ('CLE', 'Malachi Corley'): None,              # club (-) cleared (LP/LP/FP)
  ('CLE', 'KC Concepcion'): None,               # club (-) cleared (LP/LP/FP)
  # LAC (FINAL)
  ('LAC', "Tre' Harris"): 'OUT',                # club OUT (DNPx3; ESPN Q)
  ('LAC', 'Daiyan Henley'): 'OUT',              # club OUT (DNPx3; ESPN Q)
  ('LAC', 'David Njoku'): 'QUESTIONABLE',       # club QUESTIONABLE (LP/FP/FP; ESPN Active)
  ('LAC', 'R.J. Mickens'): 'QUESTIONABLE',      # club QUESTIONABLE (DNP/LP/FP)
  # MIA (FINAL)
  ('MIA', 'Zayne Anderson'): 'OUT',             # club OUT (DNPx3; ESPN Q)
  ('MIA', 'Jalen Reagor'): 'OUT',               # club OUT (DNPx3; ESPN D)
  ('MIA', 'Jonah Savaiinaea'): 'OUT',           # club OUT (DNPx3; ESPN Q)
  ('MIA', 'Ollie Gordon II'): None,             # club (-) cleared (LP/LP/FP)
  ('MIA', 'Dante Trader Jr.'): None,            # club (-) cleared (LP/LP/FP)
  ('MIA', 'Jaylen Wright'): None,               # club (-) cleared (LP/LP/FP)
  # NE (FINAL)
  ('NE', 'Reggie Gilliam'): 'OUT',              # club OUT (DNPx3; ESPN D)
  ('NE', 'TreVeyon Henderson'): 'OUT',          # club OUT (DNPx3)
  ('NE', 'Morgan Moses'): None,                 # club (-) cleared (LP/LP/FP)
  ('NE', 'DeMario Douglas'): None,              # club (-) cleared (LP/FP/FP)
  # NO (FINAL)
  ('NO', 'Martin Emerson Jr.'): 'OUT',          # club OUT (DNPx3; ESPN Q)
  ('NO', 'Anfernee Jennings'): 'OUT',           # club OUT (DNPx3; ESPN Q)
  ('NO', 'Pete Werner'): None,                  # club (-) cleared (LP/LP/FP)
  ('NO', 'Christian Braswell'): None,           # club (-) cleared
  # NYJ (FINAL)
  ('NYJ', 'Anez Cooper'): 'OUT',                # club OUT (FPx3)
  # TB (FINAL)
  ('TB', 'Antoine Winfield Jr.'): 'OUT',        # club OUT (LP/LP/DNP; ESPN Q)
  ('TB', 'Bucky Irving'): 'OUT',                # club OUT (DNPx3)
  # TEN (FINAL)
  ('TEN', 'John Franklin-Myers'): 'OUT',        # club OUT (DNPx3)
  ('TEN', 'Truman Jones'): 'OUT',               # club OUT (DNPx3; ESPN Q)
  ('TEN', 'Carnell Tate'): 'OUT',               # club OUT (DNPx3)
}
OFFICIAL_GS_POS_W16 = {
  ('BAL', 'Bilhal Kone'): 'CB1',
  ('CAR', 'Jaycee Horn'): 'CB1',
  ('LAC', 'David Njoku'): 'TE1',
  ('LAC', 'R.J. Mickens'): 'S',
  ('NE', 'TreVeyon Henderson'): 'RB1',
  ('NO', 'Anfernee Jennings'): 'EDGE1',
  ('NYJ', 'Anez Cooper'): 'OG',
  ('TEN', 'John Franklin-Myers'): 'IDL',
}
official_applied = []
for (_ab, _nm), _st in OFFICIAL_FRIDAY.items():
  _rows = espn_by.setdefault(_ab, [])
  _hit = next((x for x in _rows if norm(x["name"]) == norm(_nm)), None)
  if _st is None:
    if _hit:
      _rows.remove(_hit)
      official_applied.append(f"{_ab} {_nm} {_hit['status']}->cleared (official Fri/Sat GS)")
    continue
  if _hit:
    if _hit["status"] != _st:
      _was = _hit["status"]
      official_applied.append(f"{_ab} {_nm} {_was}->{_st} (official Fri/Sat GS)")
      _hit["status"] = _st
      _hit["note"] = f"{_nm} — official Week 16 Game Status {_st} (nfl.com, Fri 12/25 AM); ESPN showed {_was} at pull. " + (_hit.get("note") or "")[:180]
  else:
    _pos = OFFICIAL_GS_POS_W16.get((_ab, _nm), OFFICIAL_POS_W9.get((_ab, _nm), "DEPTH"))
    if (_ab, _nm) in ROLE:
      _pos = ROLE[(_ab, _nm)]
    _rows.append({"name": _nm, "pos": _pos, "status": _st,
      "note": f"{_nm} — official Week 16 Game Status {_st} (nfl.com, Fri 12/25 AM); not on ESPN list at pull.",
      "source": "https://www.nfl.com/injuries/league/2026/reg16 (official Game Status, Fri 2026-12-25 AM)", "on": True})
    official_applied.append(f"{_ab} {_nm} NEW {_st} (official Fri/Sat GS)")
print("OFFICIAL Friday overrides:", official_applied)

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
       and (_n in ("inactive", "out", "") or re.search(r"\binactive (for|week 5|sunday|monday|versus|vs)", _n)) \
       and not re.search(r"season-ending|season ending|torn|surgery|injured reserve|\bir\b|week 6|week 7|week 8|week 9|multi-week|expected to miss|will miss|miss \d|fracture", _n):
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
  # Week 16 Friday FINAL full-valuation manual overrides (skill nfl-injury-spread-valuation; data/injury-valuation/weeks/2026-W16-sunday.json)
  ("ATL", "Drake London"): (0.45, "W16 FINAL valuation: ATL WR1 OUT (ESPN Fri 3:38 PM ET; Madden 93.0, PFF 88.0). Auto tagged WR2 capped at 0.25 under-prices true WR1 OUT + skill-position cluster with Bijan Robinson OUT and Michael Penix Jr. IR."),
  ("SF", "Deebo Samuel Sr."): (0.35, "W16 FINAL valuation: SF WR2 OUT (ESPN Thu/Fri) alongside Mike Evans WR1 OUT (Fri 4:15 PM ET). Replaces stale Q manual 0.10; WR1+WR2 dual-out unit interaction."),
  ("CAR", "Darren Waller"): (0.30, "W16 FINAL valuation: CAR TE1 DOUBTFUL (club FINAL, DNPx3; Madden 79.0, PFF 82.8). Doubtful = 1.0 in live B$ pricing; elite PFF TE grade warrants 0.30 over 0.20 auto."),
  ("LAC", "Tre' Harris"): (0.20, "W16 FINAL valuation: LAC WR2 OUT (club FINAL, DNPx3; PFF 63.7). Replaces stale Q manual 0.15 with standard WR2 OUT drop-off."),
  ("MIA", "Jonah Savaiinaea"): (0.10, "W16 FINAL valuation: MIA starting G OUT (club FINAL, DNPx3; PFF 28.3). Low replacement drop-off below 0.20 auto floor."),
  ("TB", "David Sills V"): (0.0, "Standing manual override: depth WR on IR, zero spread impact."),

  ("CAR", "Monroe Freeling"): (0.5, "W6 FINAL valuation: third CAR tackle down (Moton OUT, Ekwonu OUT, Freeling DOUBTFUL) — unit interaction, depth tackles vs PHI front. Fills missing auto (no Madden/PFF row) plus cluster bump."),
  ("WSH", "Marcus Mariota"): (0.0, "W6 FINAL valuation: backup QB (Jayden Daniels healthy, full practice) — no starter drop-off; standing zero."),
  ("CHI", "Dayo Odeyingbo"): (0.25, "W6 FINAL valuation: ESPN Out; with Montez Sweat suspended both starting EDGEs are gone — fills missing auto at tier cap."),
  # Week 12 Friday FINAL full valuation (injury-valuation/weeks/2026-W12-sunday.json)
  # Week 13 Friday FINAL full valuation (injury-valuation/weeks/2026-W13-sunday.json)
  ("HOU", "Aireontae Ersery"): (0.5, "W14 FINAL valuation: HOU starting tackle OUT; standing manual carried."),
  ("LV", "Brock Bowers"): (0.25, "W14 FINAL valuation: LV TE1 Questionable; standing manual carried."),
  ("MIA", "Malik Willis"): (1.5, "W14 FINAL valuation: MIA QB1 Questionable; standing manual carried."),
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
stamp = "2026-12-25b"
# Wed AM: ESPN dropped Landry's OUT row but he has not been designated to return from PUP; keep it. Bateman is exempt list, not injury.
_prev = seed["teams"]["NE"]  # Friday W16: carry from Thursday seed
_prev = _prev if isinstance(_prev, list) else _prev.get("players", _prev.get("rows", []))
if not any(r["name"] == "Harold Landry III" for r in new_teams["NE"]):
  new_teams["NE"] += [r for r in _prev if r["name"] == "Harold Landry III"]
for r in new_teams.get("BAL", []):
  if r["name"] == "Rashod Bateman":
    r["note"] = "Rashod Bateman: placed on the Commissioner's Exempt List following indictment (NFL.com); not an injury."

out_obj = {
  "pulled": stamp,
  "pulled_et": now.strftime("%Y-%m-%d %-I:%M %p ET") + " (America/New_York)",
  "phase": "FINAL",
  "sources": [
    "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries",
    "https://www.nfl.com/injuries/league/2026/reg16",
    "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?seasontype=2&week=16&year=2026",
  ],
  "note": "FINAL Friday Game Status 2026-12-25b (Week 16 Sat/Sun/SNF/MNF card; prior seed 2026-12-25a WORKING-FRI). TNF HOU@PHI FINAL (HOU 17-13) & Fri Christmas GB@CHI FINAL (CHI 21-19); Fri/Sat clubs GB/CHI/BUF/DEN/LAR/SEA/CIN/IND/WSH/MIN held verbatim from official nfl.com FINAL 2026-12-25a. 10 posted Sunday club official Friday FINAL reports applied (BAL, CAR, CLE, LAC, MIA, NE, NO, NYJ, TB, TEN); 8 unposted Sun/SNF clubs follow live ESPN Friday tags (ARI, ATL [Bijan/London OUT], DAL, JAX [Lawrence cleared], KC, LV, PIT [Fri col blank], SF [Evans/Deebo OUT]); MNF NYG/DET final posts Saturday. W16 FINAL manual overrides: ATL London 0.45, SF Deebo 0.35, CAR Waller 0.30, LAC Tre Harris 0.20, MIA Savaiinaea 0.10; standing manuals kept (TB Sills 0.0). Doubtful = 1.0 out. Preserve manuals. Tier caps QB<=1.5 / All-Pro<=0.5 / other<=0.25 on auto",
  "espn_timestamp": espn.get("timestamp"),
  "teams": new_teams,
  "stamp": stamp,
}

# Friday W16: TNF HOU@PHI FINAL (HOU 17-13) Thu night. Finished TNF clubs: drop Thursday gameday weekly leftovers
# (OUT/D/Q tied to Thursday's game, incl. gameday inactives); keep multi-week OUT + IR/PUP/NFI (pattern of Fri W15 AM SF/LAC).
tnf_dropped = []
for _ab in ("HOU", "PHI"):
  _keep = []
  for _r in new_teams.get(_ab, []):
    if _r.get("status") in WEEKLY:
      _n = (_r.get("note") or "").lower()
      if re.search(r"multi-week|expected to miss|will miss \d|out for the season|season-ending", _n):
        _keep.append(_r)
      else:
        tnf_dropped.append(f"{_ab} {_r['name']} {_r['status']} (Thursday gameday leftover dropped)")
      continue
    _keep.append(_r)
  new_teams[_ab] = _keep
print("TNF finished leftovers dropped:", tnf_dropped)
terms = {a: team_term(new_teams[a]) for a in new_teams}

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
md.append("# 2026 NFL injuries — Scout desk Week 16 Friday FINAL")
md.append("")
md.append(f"Pulled {out_obj['pulled_et']}. Stamp `injury_pulled={stamp}` **FINAL** Friday Game Status refresh (prior seed 2026-12-25a WORKING-FRI). Week 16, all 32 clubs play. TNF HOU@PHI FINAL Thu night (HOU 17-13): HOU/PHI Thursday gameday leftovers dropped, multi-week OUT + IR/PUP/NFI kept. Friday Christmas (GB@CHI, BUF@DEN, LAR@SEA) & Saturday (CIN@IND, WSH@MIN) official final Game Status from nfl.com applied where ESPN differed. Sunday/MNF clubs: Thursday practice reports / ESPN working list; Friday Game Status ~4pm ET. No rumor designations.")
md.append("")
md.append("## Material designation flips vs 2026-12-24a WORKING-THU")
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
md.append("- WORKING-FRI: ESPN API working list for Sunday/MNF clubs (Thursday practice; Friday Game Status ~4pm ET); nfl.com Friday Christmas + Saturday official Game Status applied; no invented rumor designations.")
md.append("- Friday AM: TNF HOU@PHI FINAL, no protects; Week 16, no byes. Finished TNF clubs HOU/PHI: Thursday gameday leftovers dropped (" + "; ".join(tnf_dropped) + "). Keep multi-week OUT + IR/PUP/NFI. IR-designated players with official Game Status OUT stay IR (same 1.0 weight).")
md.append("- Official Friday Christmas / Saturday Game Status overrides (nfl.com): " + ("; ".join(official_applied) if official_applied else "none") + ".")
md.append("- Manuals preserved when still listed: " + (", ".join(dict.fromkeys(manual_preserved)) if manual_preserved else "none") + ".")
if tnf_restored:
  md.append("- Protects applied: " + "; ".join(f"{a} {n} ({detail})" for a,n,_,detail in tnf_restored) + ".")
md.append("- ESPN API timestamp " + str(espn.get("timestamp")) + ".")
md.append("")
md.append("Sources: ESPN injuries API; nfl.com Week 16 official injury report; Week 16 scoreboard.")
md = [l for l in md if not ("Harold Landry III" in l and "CLEARED" in l)]  # Friday W16: Landry III carried from seed (still OUT/PUP), not cleared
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
