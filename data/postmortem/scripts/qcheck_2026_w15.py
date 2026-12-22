#!/usr/bin/env python3
"""Check W15 Q/D players (at each lock's injury commit) vs ESPN boxscore participation. Writes /workspace/nfl-postmortem-w15/w15_q.json."""
import json, re, subprocess

REPO = '/workspace/nfl-scout-desk-publish'
C = '/workspace/nfl-postmortem-w15/espn'
pulls = {
    'a50a1ee': ['SF', 'LAC'],                                                          # 2026-12-16b FINAL (TNF)
    '0d15921': ['SEA', 'PHI', 'CHI', 'BUF'],                                           # 2026-12-18b FINAL (SAT)
    'ccd8acd': ['ATL', 'WSH', 'BAL', 'PIT', 'CIN', 'CAR', 'CLE', 'NYG', 'DAL', 'LAR',
                'DEN', 'LV', 'IND', 'TEN', 'JAX', 'HOU', 'MIA', 'GB', 'NO', 'TB', 'NYJ', 'ARI'],  # 2026-12-19a (SUN AM lock)
    'c288f94': ['DET', 'MIN'],                                                         # 2026-12-20b (SNF lock)
    '83c76c6': ['NE', 'KC'],                                                           # 2026-12-21b (MNF lock)
}
rows = json.load(open('/workspace/nfl-postmortem-w15/w15_rows.json'))['rows']
eid = {}
for r in rows:
    eid[r['away']] = r['espn_id']
    eid[r['home']] = r['espn_id']

def norm(n):
    return re.sub(r'[^a-z]', '', re.sub(r'\b(jr|sr|ii|iii|iv)\b\.?', '', n.lower()))

box = {}
for e in set(eid.values()):
    d = json.load(open(f'{C}/{e}.json'))
    names = set()
    for t in d.get('boxscore', {}).get('players', []):
        for s in t['statistics']:
            for a in s.get('athletes', []):
                names.add(norm(a['athlete']['displayName']))
    box[e] = names

out = []
for c, teams in pulls.items():
    d = json.loads(subprocess.check_output(['git', '-C', REPO, 'show', f'{c}:data/injury-2026.json']))
    for tm in teams:
        for r in d['teams'].get(tm, []):
            st = r.get('status', '').upper()
            if st in ('QUESTIONABLE', 'DOUBTFUL') and r.get('on'):
                out.append(dict(
                    team=tm, name=r['name'], pos=r['pos'], status=st,
                    impact=r.get('impact'), stamp=d.get('stamp'),
                    box_stats=norm(r['name']) in box[eid[tm]],
                ))
json.dump(out, open('/workspace/nfl-postmortem-w15/w15_q.json', 'w'), indent=1)
OL = ('LT', 'RT', 'LG', 'RG', 'C', 'OT', 'OG', 'OL', 'G', 'T')
for s in ('QUESTIONABLE', 'DOUBTFUL'):
    R = [o for o in out if o['status'] == s]
    Ri = [o for o in R if (o['impact'] or 0) >= 0.2 and o['pos'] not in OL]
    print(s, 'all', len(R), sum(o['box_stats'] for o in R), 'nonOL impact>=0.2', len(Ri), sum(o['box_stats'] for o in Ri))
    for o in Ri:
        print('  ', o['team'], o['name'], o['pos'], o['impact'], o['stamp'], o['box_stats'])
