#!/usr/bin/env python3
"""W12 Q/Doubtful box-score check from the injury stamp each lock used. Writes /workspace/nfl-postmortem-w12/w12_q.json."""
import os, json, subprocess, re
os.chdir('/workspace/nfl-scout-desk-publish')
C='/workspace/nfl-postmortem-w12/espn'
pulls={"a1b899a":["GB","LAR","CHI","DET","PHI","DAL","KC","BUF"],
 "bd0a7d9":["ATL","MIN","BAL","HOU","NE","LAC","NO","CIN","NYG","IND","NYJ","MIA","SEA","SF","TEN","JAX","WSH","ARI"],
 "a13dc74":["LV","CLE"],"5d4317b":["CAR","TB"]}
rows=json.load(open('/workspace/nfl-postmortem-w12/w12_rows.json'))['rows']
eid={}
for r in rows: eid[r['away']]=r['espn_id']; eid[r['home']]=r['espn_id']
def norm(n): return re.sub(r'[^a-z]','',re.sub(r'\b(jr|sr|ii|iii|iv)\b\.?','',n.lower()))
box={}
for e in set(eid.values()):
    d=json.load(open(f'{C}/{e}.json')); names=set()
    for t in d.get('boxscore',{}).get('players',[]):
        for s in t['statistics']:
            for a in s.get('athletes',[]): names.add(norm(a['athlete']['displayName']))
    box[e]=names
out=[]
for c,teams in pulls.items():
    d=json.loads(subprocess.check_output(['git','show',f'{c}:data/injury-2026.json']))
    for tm in teams:
        for r in d['teams'].get(tm,[]):
            st=r.get('status','').upper()
            if st in ('QUESTIONABLE','DOUBTFUL') and r.get('on'):
                out.append(dict(team=tm,name=r['name'],pos=r['pos'],status=st,impact=r.get('impact'),stamp=d.get('stamp'),box_stats=norm(r['name']) in box[eid[tm]]))
json.dump(out,open('/workspace/nfl-postmortem-w12/w12_q.json','w'),indent=1)
OL=('LT','RT','LG','RG','C','OT','OG','OL','G','T')
for s in ('QUESTIONABLE','DOUBTFUL'):
    R=[o for o in out if o['status']==s]; Ri=[o for o in R if (o['impact'] or 0)>=0.2 and o['pos'] not in OL]
    print(s,'all',len(R),sum(o['box_stats'] for o in R),'nonOL impact>=0.2',len(Ri),sum(o['box_stats'] for o in Ri))
    for o in Ri: print('  ',o['team'],o['name'],o['pos'],o['impact'],o['stamp'],o['box_stats'])
