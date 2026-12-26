"""Saturday WORKING-SAT reseed 2026-12-26a (Week 16). Targeted patch on Friday FINAL 2026-12-25b: applies ESPN changes dated after that pull, plus removes reserve rows ESPN now lists Active with evidence. Reuses auto_impact/POS_MAP from the Friday FINAL script."""
import json, datetime
from pathlib import Path
src = (Path(__file__).resolve().parent / "reseed_injury_friday_final_w16.py").read_text()
src = src.replace("/workspace/nfl-w16-fri/espn_injuries.json", "/workspace/inj-sat-w16/espn-injuries.json")
exec(src.split("\nnew_teams = {}")[0])
teams = seed["teams"]
live = {}
for t in espn["injuries"]:
  for i in t["injuries"]:
    a = i["athlete"]
    live[(a.get("team", {}).get("abbreviation"), norm(a["displayName"]))] = i
def find(ab, name):
  return next((r for r in teams[ab] if norm(r["name"]) == norm(name)), None)
log = []
for ab, name in [("ARI","Jeremiyah Love"),("ATL","Kendal Daniels"),("DAL","Shavon Revel Jr."),("IND","Akeem Davis-Gaither"),("JAX","Jalen McLeod"),("JAX","Quinn Ewers"),("JAX","Bhayshul Tuten"),
                 ("CAR","Jonathon Brooks"),("CLE","Raheim Sanders"),("MIN","Jordan Mason"),("NO","Audric Estime"),("NYG","Korie Black"),("SF","Demarcus Robinson")]:
  r = find(ab, name)
  if r:
    assert live[(ab, norm(name))]["status"] == "Active", name
    assert r.get("impact_source") != "manual", name
    teams[ab].remove(r); log.append((ab, name, r.get("pos"), r["status"], "CLEARED", r.get("impact")))
for ab, name, st in [("ATL","Billy Bowman Jr.","OUT"),("DAL","Camden Brown","OUT"),("JAX","LeQuint Allen Jr.","OUT"),("KC","Omarr Norman-Lott","OUT"),("KC","Felix Anudike-Uzomah","OUT"),("LV","Jeremy Chinn","OUT"),("LV","Michael Mayer","OUT"),("PIT","Sean Murphy-Bunting","OUT"),("PIT","Chris Boswell","QUESTIONABLE"),("SF","Dominick Puni","OUT"),("SF","Deommodore Lenoir","OUT"),("SF","Dre Greenlaw","QUESTIONABLE")]:
  i = live[(ab, norm(name))]
  assert i["status"].upper() == st, (name, i["status"])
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
  log.append((ab, name, r.get("pos"), old, st, r.get("impact")))
import datetime as _dt
now = _dt.datetime.now()
seed.update(pulled="2026-12-26a", stamp="2026-12-26a", phase="WORKING-SAT", pulled_et=now.strftime("%Y-%m-%d %-I:%M %p ET (America/New_York)"), espn_timestamp=espn.get("timestamp"))
seed["note"] = "Saturday 2026-12-26a: Friday FINAL 2026-12-25b plus ESPN changes since that pull (Week 16 Sat/Sun/SNF/MNF). NYG/DET final report posts later Saturday. " + seed["note"].split("W16 FINAL manual overrides:")[-1].join(["W16 FINAL manual overrides:", ""])
(DATA / "injury-2026.json").write_text(json.dumps(seed, indent=2) + "\n")
md = DATA / "injury-2026-summary.md"
md.write_text(md.read_text() + "\n## Saturday update 2026-12-26a\n\n" + "".join(f"- {a} {n} ({p}): {o or 'NEW'} -> {s} impact={v}\n" for a, n, p, o, s, v in log))
for x in log: print(x)
import runpy
try:
  runpy.run_path(str(DATA / "injury-trench" / "after_reseed.py"), run_name="__main__")
except BaseException as err:
  print("trench hook skipped:", err)
