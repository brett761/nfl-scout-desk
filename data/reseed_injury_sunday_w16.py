"""Sunday WORKING-SUN reseed 2026-12-27a (Week 16). Patch on Saturday 2026-12-26a: ESPN changes since that pull for Sun/SNF/MNF clubs, plus activated reserve rows cleared. Gameday inactives not yet posted. Reuses auto_impact/POS_MAP from the Friday FINAL script."""
import json, datetime, runpy
from pathlib import Path
src = (Path(__file__).resolve().parent / "reseed_injury_friday_final_w16.py").read_text()
src = src.replace("/workspace/nfl-w16-fri/espn_injuries.json", "/workspace/inj-sun-w16/espn-injuries.json")
exec(src.split("\nnew_teams = {}")[0])
seed = json.loads((DATA / "injury-2026.json").read_text())  # drop in-memory Friday overrides applied by exec
teams = seed["teams"]
live = {(i["athlete"].get("team", {}).get("abbreviation"), norm(i["athlete"]["displayName"])): i for t in espn["injuries"] for i in t["injuries"]}
def find(ab, name):
  return next((r for r in teams[ab] if norm(r["name"]) == norm(name)), None)
log = []
for ab, name in [("BAL","Adam Randall"),("CLE","Quincy Williams"),("LV","Carter Runyon"),("MIA","Kyle Louis"),("NYJ","Tim Patrick"),("PIT","Chris Boswell")]:
  r = find(ab, name)
  assert r and live[(ab, norm(name))]["status"] == "Active" and r.get("impact_source") != "manual", name
  teams[ab].remove(r); log.append((ab, name, r.get("pos"), r["status"], "CLEARED", r.get("impact")))
for ab, name, st in [("ARI","Andrew Wingard","QUESTIONABLE"),("BAL","Nate Wiggins","OUT"),("BAL","Jaylinn Hawkins","OUT"),("CAR","Jaycee Horn","IR"),("DAL","Tyler Goodson","QUESTIONABLE"),("DET","Trevor Nowaske","QUESTIONABLE"),("DET","Blake Miller","OUT"),("MIA","Trey Moore","QUESTIONABLE"),("NE","Christian Gonzalez","QUESTIONABLE"),("NYG","Jon Runyan","OUT"),("NYG","Deonte Banks","OUT"),("NYG","Paulson Adebo","OUT"),("NYG","Darnell Mooney","OUT"),("NYJ","Dylan Parham","DOUBTFUL"),("PIT","Pat Freiermuth","OUT"),("SF","Isaac Guerendo","OUT")]:
  i = live[(ab, norm(name))]
  assert i["status"].upper().replace("INJURED RESERVE", "IR") == st, (name, i["status"])
  r = find(ab, name)
  old = r["status"] if r else None
  if r is None:
    p = i["athlete"].get("position", {}).get("abbreviation")
    pos = ROLE.get((ab, name)) or POS_MAP.get(p, p)
    r = {"name": name, "pos": pos, "status": st, "note": "", "source": "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries", "on": True}
    imp, s = auto_impact(ab, name, pos)
    if imp is not None:
      r["impact"], r["impact_source"] = imp, s
    teams[ab].append(r)
  r["status"] = st
  r["note"] = i.get("shortComment") or r["note"]
  r["on"] = True
  log.append((ab, name, r.get("pos"), old, st, r.get("impact"), r.get("impact_source")))
seed.update(pulled="2026-12-27a", stamp="2026-12-27a", phase="WORKING-SUN", pulled_et=datetime.now().strftime("%Y-%m-%d %-I:%M %p ET (America/New_York)"), espn_timestamp=espn.get("timestamp"))
seed["note"] = "Sunday 2026-12-27a: Saturday 2026-12-26a plus ESPN changes since that pull (Week 16 Sun/SNF/MNF), before gameday inactives. W16 FINAL manual overrides:" + seed["note"].split("W16 FINAL manual overrides:")[-1]
(DATA / "injury-2026.json").write_text(json.dumps(seed, indent=2) + "\n")
md = DATA / "injury-2026-summary.md"
md.write_text(md.read_text() + "\n## Sunday update 2026-12-27a\n\n" + "".join(f"- {x[0]} {x[1]} ({x[2]}): {x[3] or 'NEW'} -> {x[4]} impact={x[5]}\n" for x in log))
for x in log: print(x)
try:
  runpy.run_path(str(DATA / "injury-trench" / "after_reseed.py"), run_name="__main__")
except BaseException as err:
  print("trench hook skipped:", err)
