#!/usr/bin/env python3
"""W14 Q/Doubtful box-score check from the injury stamp each lock used. Writes /workspace/nfl-postmortem-w14/w14_q.json.
Adapted from qcheck_2026_w13.py."""
import os, json, subprocess, re
os.chdir('/workspace/nfl-postmortem-w14/scratch')
C='/workspace/nfl-postmortem-w14/espn'
pulls={"e4841a6":["MIN","NE"],                 # 2026-12-09b FINAL (TNF)
 "3008c8c":["ATL","CLE","CHI","MIA","DEN","NYJ","HOU","WSH","IND","PHI","KC","CIN","LAC","LV","LAR","SF","NO","CAR","NYG","SEA","TB","BAL","TEN","DET"],  # 2026-12-11b FINAL (Sunday 7:49 AM lock)
 "93f03ac":["BUF","GB"],                        # SNF lock commit (lock stamp 12-13b; file stamp 12-13a + SNF inactives seed)
 "8f87b2d":["PIT","JAX"]}                       # 2026-12-14a MNF lock
rows=json.load(open('/workspace/nfl-postmortem-w14/w14_rows.json'))['rows']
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
json.dump(out,open('/workspace/nfl-postmortem-w14/w14_q.json','w'),indent=1)
OL=('LT','RT','LG','RG','C','OT','OG','OL','G','T')
for s in ('QUESTIONABLE','DOUBTFUL'):
    R=[o for o in out if o['status']==s]; Ri=[o for o in R if (o['impact'] or 0)>=0.2 and o['pos'] not in OL]
    print(s,'all',len(R),sum(o['box_stats'] for o in R),'nonOL impact>=0.2',len(Ri),sum(o['box_stats'] for o in Ri))
    for o in Ri: print('  ',o['team'],o['name'],o['pos'],o['impact'],o['stamp'],o['box_stats'])
