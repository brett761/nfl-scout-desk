#!/usr/bin/env python3
"""Wednesday FINAL for Week 17 TNF BAL@CIN (2026-12-30b).
Official final game statuses from baltimoreravens.com and bengals.com (agree).
NFL.com Week 17 central page still showed practice participation only at pull time.
"""
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

DATA = Path(__file__).resolve().parent
P = DATA / "injury-2026.json"
seed = json.loads(P.read_text())
assert seed["pulled"] == "2026-12-30a", seed["pulled"]
SRC = {
    "BAL": "https://www.baltimoreravens.com/team/injury-report/week/reg-17",
    "CIN": "https://www.bengals.com/team/injury-report/week/reg-17",
}

# name, pos, injury, practice, auto impact, auto source, final impact, range,
# baseline, quality, role, replacement, replacement quality, drop-off, scheme, opponent, confidence
OUT = {
"BAL": [
 ("Kyle Hamilton","S","Groin","DNP/DNP/DNP",0.50,"madden",0.60,[0.45,0.75],0.50,
  "Elite: Madden 91; PFF player table 71.7","Near every-down safety/nickel, 925 snaps (94.6%)",
  "K'Von Wallace (PFF 52.4, 204 snaps) / Rayshawn Jenkins (Madden 75, PFF 63.1, 28 snaps); Keyon Martin at nickel","below average","large",
  "Versatile safety who disguises coverage and plays nickel; replacements are narrower fits",
  "CIN has the league's top passing attack: Joe Burrow, Ja'Marr Chase, Tee Higgins","Moderate"),
 ("Marlon Humphrey","CB1","Stinger","DNP/DNP/DNP",0.48,"madden",0.40,[0.30,0.50],1.20,
  "Above average: Madden 83; PFF player table 68.3","Starting outside CB, 691 snaps (70.7%)",
  "T.J. Tampa (PFF 62.6, 315 snaps); Nate Wiggins returns on the other side","average","moderate",
  "Tampa is a reasonable outside replacement; Wiggins' return restores BAL's top corner",
  "Ja'Marr Chase and Tee Higgins (PFF 90.2 and 90.7) raise the cost of any outside CB loss","Moderate"),
 ("Ronnie Stanley","LT","Ankle","DNP/DNP/DNP",0.25,"madden",0.35,[0.25,0.45],2.00,
  "Good: Madden 86; PFF player table 68.1","Starting LT, 825 snaps (86.3%)",
  "Carson Vinson (Madden 67, PFF 67.4, 179 snaps), making his second career start","below average","moderate",
  "Blind-side protection for pocket passer Jacoby Brissett; BAL leans on Derrick Henry and can use quick throws",
  "CIN edge Boye Mafe (PFF 90.6) and Myles Murphy","Moderate"),
 ("Chidobe Awuzie","CB1","Neck","LP/LP/LP",0.25,"pff",0.12,[0.07,0.18],0.20,
  "Below-average rotational: Madden 76; PFF player table 57.3","Rotational CB, 261 snaps (26.7%)",
  "Chandler Rivers (Madden 71, PFF 57.4, 157 snaps) or Bilhal Kone (Madden 69, no recorded PFF snaps)","below average","small",
  "Rotational corner; absence removes the next option behind Tampa",
  "CIN three-receiver sets force BAL into deeper CB rotation","Low"),
],
"CIN": [
 ("Dalton Risner","OG","Illness / Knee","DNP/DNP/DNP",0.20,"madden",0.30,[0.20,0.40],0.50,
  "Very good 2026 play: Madden 77; PFF player table 78.4 (11th of 73 guards)","Starting RG, 793 snaps (82.6%)",
  "Jalen Rivers (Madden 67, PFF 31.0, 169 snaps); alternative Jacob Bayer (PFF 62.0, 17 snaps)","poor","large",
  "Interior gap protection for Burrow in a pass-heavy offense; Rivers' sample is small but very poor",
  "BAL interior Travis Jones (PFF 73.1) and Nnamdi Madubuike (PFF 65.0); BAL edge rush is itself depleted","Moderate"),
 ("Dax Hill","CB1","Concussion / Shoulder","DNP/DNP/DNP",0.20,"madden",0.20,[0.15,0.30],1.20,
  "Below-average 2026 grades: Madden 78; PFF player table 53.6","Starting outside CB, 894 snaps (91.7%)",
  "Tacario Davis (Madden 71, PFF 35.6, 117 snaps); alternative DJ Ivey (PFF 54.1, 274 snaps)","below average","moderate",
  "Every-down outside corner; CIN could move healthier depth players into the role",
  "Zay Flowers (Madden 90, PFF 81.3); BAL has Jacoby Brissett at QB and is missing Rashod Bateman","Low"),
 ("Shemar Stewart","EDGE1","Knee","DNP/DNP/DNP",0.25,"pos_base",0.08,[0.03,0.13],0.20,
  "Average: Madden 74; PFF player table 57.4","Backup edge, 127 snaps (13.0%)",
  "Boye Mafe (Madden 86, PFF 90.6) and Myles Murphy (Madden 74, PFF 57.0) absorb snaps","good","small",
  "Rotational snaps only; both starting edges remain","BAL left tackle is already a backup, so CIN starters still have a favorable rush target","Moderate"),
 ("Cedric Johnson","EDGE1","Shoulder","DNP/DNP/DNP",0.25,"pos_base",0.08,[0.03,0.13],0.20,
  "Below average: Madden 70; PFF player table 59.5","Rotational edge, 208 snaps (21.3%)",
  "Boye Mafe / Myles Murphy, with Cashius Howell also on IR","good","small",
  "Second rotational edge out; both starters remain healthy","BAL backup LT Carson Vinson remains exposed to CIN's starters","Moderate"),
 ("Swayze Bozeman","LB","Neck","DNP/DNP/DNP",0.25,"pos_base",0.05,[0.00,0.10],0.20,
  "Below average: Madden 65; PFF player table 58.0","Backup LB, 86 snaps (8.8%)",
  "Barrett Carter (PFF 60.7, 975 snaps) and Demetrius Knight Jr. (PFF 54.5, 753 snaps); backup depth Oren Burks / Joe Giles-Harris","average","minimal",
  "Mostly a depth/special-teams loss; listed third on PFF depth","BAL runs Derrick Henry, but both main CIN linebackers remain","Moderate"),
]}

# Cleared starter-ish players: name, pos, injury, practice, quality, role, replacement, note
CLEAR = {
"BAL": [
 ("Nate Wiggins","CB1","Concussion","FP/FP/FP","Good: Madden 84; PFF player table 57.8","Starting CB, 727 snaps (74.3%)","T.J. Tampa","Cleared to return after missing the past two games."),
 ("John Simpson","OG","Groin","FP/FP/FP","Average: Madden 76; PFF 53.0","Starting LG, 956 snaps (100%)","Ryan Neuzil / Chuma Edoga","No game designation."),
 ("Vega Ioane","OG","Hand","FP/FP/FP","Average: Madden 78; PFF 62.9","Starting RG, 703 snaps (73.5%)","Emery Jones Jr.","Listed as Olaivavega Ioane."),
 ("Calais Campbell","IDL","NIR-Rest/Ribs","DNP/FP/DNP","Average: Madden 81; PFF player table 63.2","Rotational DL, 458 snaps (46.8%)","Broderick Washington","No game designation despite Wednesday DNP."),
 ("Keyon Martin","CB1","Concussion","FP/FP/FP","Backup: Madden 65; PFF 65.6","Nickel CB, 210 snaps (21.5%)","Chandler Rivers","Cleared; available to help replace Kyle Hamilton."),
],
"CIN": [
 ("Joe Burrow","QB1","Ribs","FP/FP/FP","Elite: Madden 97; PFF 90.4","Starting QB, 935 snaps (97.4%)","Joe Flacco (Madden 71, PFF 68.0)","No game designation; full practice all week."),
 ("Chase Brown","RB1","Ankle","FP/FP/FP","Good: Madden 82; PFF 69.3","Lead RB, 623 snaps (64.9%)","Samaje Perine (Madden 77, PFF 70.1)","Returns after missing Week 16."),
 ("Jonathan Allen","IDL","NIR - Rest","DNP/DNP/LP","Mixed: Madden 87; PFF player table 48.2","Starting DT, 588 snaps (60.3%)","B.J. Hill / T.J. Slaton","No game designation; listed as non-injury rest."),
 ("Samaje Perine","RB1","Knee","LP/LP/FP","Average: Madden 77; PFF 70.1","RB2, 370 snaps (38.5%)","Chase Brown","Full participation Wednesday."),
]}

prev = {tuple(k.split("|", 1)): v for k, v in json.loads('{"BAL|Ronnie Stanley":{"on":true,"pts":-0.09},"BAL|Nate Wiggins":{"on":true,"pts":-0.09},"BAL|Keyon Martin":{"on":true,"pts":-0.09},"BAL|Marlon Humphrey":{"on":true,"pts":-0.17},"BAL|Kyle Hamilton":{"on":true,"pts":-0.18},"CIN|Samaje Perine":{"on":true,"pts":-0.07},"CIN|Swayze Bozeman":{"on":true,"pts":-0.09},"CIN|Dax Hill":{"on":true,"pts":-0.07},"CIN|Cedric Johnson":{"on":true,"pts":-0.09},"CIN|Shemar Stewart":{"on":true,"pts":-0.25}}').items()}
cards = {"BAL": [], "CIN": []}

for t, rows in OUT.items():
    for (name,pos,injury,practice,auto,autosrc,impact,rng,base,quality,role,repl,replq,drop,scheme,opp,conf) in rows:
        r = next((x for x in seed["teams"][t] if x["name"] == name), None)
        if r is None:
            r = {"name": name, "pos": pos}
            seed["teams"][t].append(r)
        source = "manual" if abs(impact-auto) > 1e-9 else autosrc
        old = prev.get((t,name))
        oldpts = -(old["pts"] or 0) if old and old["on"] else 0
        valuation = (f"Official Wed FINAL OUT ({practice}). {quality}. {role}. Replacement: {repl}. "
                     f"{scheme}. {opp}. Desk impact {impact:.2f} x 1.0 = {impact:.2f} "
                     f"(auto prior {auto:.2f} {autosrc}; previous live {oldpts:.2f}).")
        r.update(status="OUT", injury=injury, source=SRC[t], on=True, note=valuation)
        if source == "manual":
            r.update(impact=impact, impact_source="manual")
        elif autosrc != "pos_base":
            r.update(impact=impact, impact_source=autosrc)
        cards[t].append(dict(name=name,pos=pos,injury=injury,practice=practice,status="OUT",p_play=0,on=True,
            baseline_position_importance=base,player_quality=quality,role_usage=role,replacement=repl,
            replacement_quality=replq,drop_off=drop,scheme=scheme,opponent=opp,range=rng,
            auto_prior={"impact":auto,"source":autosrc},desk_impact=impact,impact_source=source,
            previous_live_points=round(oldpts,2),confidence=conf,valuation=valuation))

for t, name in (("BAL","Nate Wiggins"),("BAL","Keyon Martin"),("CIN","Samaje Perine")):
    n=len(seed["teams"][t])
    seed["teams"][t]=[r for r in seed["teams"][t] if r["name"]!=name]
    assert len(seed["teams"][t])==n-1, name

for t, rows in CLEAR.items():
    for name,pos,injury,practice,quality,role,repl,note in rows:
        old=prev.get((t,name))
        oldpts=-(old["pts"] or 0) if old and old["on"] else 0
        cards[t].append(dict(name=name,pos=pos,injury=injury,practice=practice,status="No game designation",
            p_play=1.0,on=False,player_quality=quality,role_usage=role,replacement=repl,
            drop_off="none",scheme="No adjustment; no official game designation.",opponent="No adjustment.",
            range=[0,0],desk_impact=0,impact_source=None,previous_live_points=round(oldpts,2),
            confidence="Moderate",valuation=note+" Off the number."))

now=datetime.now(ZoneInfo("America/New_York"))
seed["pulled"]="2026-12-30b"
seed["stamp"]="2026-12-30b"
seed["pulled_et"]=now.strftime("%Y-%m-%d %-I:%M %p ET (America/New_York)")
seed["phase"]="FINAL"
for u in list(SRC.values())+["https://www.nfl.com/injuries/league/2026/REG17"]:
    if u not in seed["sources"]:
        seed["sources"].append(u)
seed["note"]=("FINAL 2026-12-30b (Week 17 TNF BAL@CIN Thu 12/31: official Wed Game Status FINAL from baltimoreravens.com and bengals.com; "
 "BAL OUT Kyle Hamilton, Marlon Humphrey, Ronnie Stanley, Chidobe Awuzie; CIN OUT Dalton Risner, Dax Hill, Shemar Stewart, Cedric Johnson, Swayze Bozeman; "
 "no Doubtful or Questionable designations; cleared BAL Nate Wiggins/Keyon Martin and CIN Samaje Perine dropped; "
 "NFL.com central page still showed practice participation only; existing IR and BAL Rashod Bateman exempt held; non-TNF Week 17 clubs untouched on 2026-12-30a WORKING-WED) | "
 "prior: 2026-12-30a WORKING-WED. Doubtful = 1.0 out. Preserve manuals. Cap team 6.0. No rumor moves.")
P.write_text(json.dumps(seed,indent=2)+"\n")
if len(__import__("sys").argv) > 1:
    Path(__import__("sys").argv[1]).write_text(json.dumps(cards,indent=2)+"\n")
print("Wrote",P,seed["pulled"],seed["phase"])
