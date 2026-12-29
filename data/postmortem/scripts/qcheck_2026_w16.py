#!/usr/bin/env python3
"""Check W16 Q/D players (at each lock's injury commit) vs ESPN boxscore participation. Writes /workspace/nfl-postmortem-w16/w16_q.json."""
import json, re, subprocess

REPO = '/workspace/nfl-scout-desk-publish'
C = '/workspace/nfl-postmortem-w16/espn'
pulls = {
    "cd97e14": [
        "HOU",
        "PHI"
    ],
    "a1f2b6d": [
        "GB",
        "CHI",
        "BUF",
        "DEN"
    ],
    "2e5dfc1": [
        "LAR",
        "SEA",
        "CIN",
        "IND",
        "WSH",
        "MIN"
    ],
    "113a5c1": [
        "TB",
        "ATL",
        "CAR",
        "PIT",
        "LAC",
        "MIA",
        "ARI",
        "NO",
        "NE",
        "NYJ",
        "CLE",
        "BAL",
        "TEN",
        "LV",
        "SF",
        "KC"
    ],
    "0326063": [
        "JAX",
        "DAL"
    ],
    "fa9af8d": [
        "NYG",
        "DET"
    ]
}
rows = json.load(open('/workspace/nfl-postmortem-w16/w16_rows.json'))['rows']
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
json.dump(out, open('/workspace/nfl-postmortem-w16/w16_q.json', 'w'), indent=1)
OL = ('LT', 'RT', 'LG', 'RG', 'C', 'OT', 'OG', 'OL', 'G', 'T')
for s in ('QUESTIONABLE', 'DOUBTFUL'):
    R = [o for o in out if o['status'] == s]
    Ri = [o for o in R if (o['impact'] or 0) >= 0.2 and o['pos'] not in OL]
    print(s, 'all', len(R), sum(o['box_stats'] for o in R), 'nonOL impact>=0.2', len(Ri), sum(o['box_stats'] for o in Ri))
    for o in Ri:
        print('  ', o['team'], o['name'], o['pos'], o['impact'], o['stamp'], o['box_stats'])
