#!/usr/bin/env python3
"""Build 2026-W16 postmortem rows. Pulled post-MNF Tue 2026-12-29 (adapted from build_2026_w15.py).
Locks: data/postmortem/locks/2026-w16-*.json (14 games; latest pre-kick lock file).
  TNF HOU@PHI: Wed 12/23 4:34 PM ET (injuries 12-23b).
  FRI-PM LAR@SEA, SAT CIN@IND, WSH@MIN: Fri 12/25 4:30 PM ET (injuries 12-25b).
  Sunday (8 games): Sun 12/27 7:48 AM ET (injuries 12-26a). Later pre-kick line-history versions
    recorded as 'postlock_*' (sensitivity only; the lock file is graded).
  SNF JAX@DAL: Sun 12/27 7:05 PM ET (12-27b). MNF NYG@DET: Mon 12/28 7:06 PM ET (12-28b).
  GB@CHI and BUF@DEN: no individual lock file. RECONSTRUCTED from the last pre-kick B$ line-history version
    (Fri 12/25 10:51 AM ET); feature stack recomputed from pre-kick commit a1f2b6d (injuries 12-25a),
    saved in /workspace/nfl-postmortem-w16/reconstructed_locks.json, and embedded in the weekly postmortem.
Finals + closes: ESPN summary DraftKings pickcenter (sportsbook of record), cross-checked with ESPN scoreboard week=16.
  Cache: /workspace/nfl-postmortem-w16/espn.
"""

import json, glob, os, datetime
from zoneinfo import ZoneInfo

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOCKS = f'{REPO}/postmortem/locks'
CACHE = '/workspace/nfl-postmortem-w16/espn'
OUT = '/workspace/nfl-postmortem-w16'
now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
PULLED = now.strftime('%Y-%m-%dT%H:%M:%SZ')
PULLED_ET = datetime.datetime.now(ZoneInfo('America/New_York')).strftime('%Y-%m-%d %-I:%M %p ET')

sb = json.load(open(f'{CACHE}/scoreboard.json'))
SB = {}
for ev in sb['events']:
    c = ev['competitions'][0]
    t = {x['homeAway']: x for x in c['competitors']}
    SB[ev['id']] = dict(
        away_score=int(t['away']['score']),
        home_score=int(t['home']['score']),
        status=c['status']['type']['name'],
        date=ev['date'],
    )

def fnum(s):
    if s in (None, ''):
        return None
    s = str(s).replace('o', '').replace('u', '').replace('+', '')
    return 0.0 if s == 'PK' else float(s)

def espn(eid):
    d = json.load(open(f'{CACHE}/{eid}.json'))
    comp = d['header']['competitions'][0]
    t = {c['homeAway']: c for c in comp['competitors']}
    pc = [p for p in d.get('pickcenter', []) if 'draft' in p.get('provider', {}).get('name', '').lower()][0]
    ps = pc['pointSpread']['home']
    tot = pc.get('total', {}).get('over', {})
    to = {}
    qbs = {}
    for tm in d.get('boxscore', {}).get('teams', []):
        ab = tm['team']['abbreviation']
        for s in tm.get('statistics', []):
            if s.get('name') == 'turnovers':
                to[ab] = int(s.get('displayValue') or 0)
    for tm in d.get('boxscore', {}).get('players', []):
        ab = tm['team']['abbreviation']
        for s in tm['statistics']:
            if s.get('name') == 'passing':
                qbs[ab] = [f"{a['athlete']['displayName']} {a['stats'][0]}" for a in s.get('athletes', [])]
    r = dict(
        away=t['away']['team']['abbreviation'],
        home=t['home']['team']['abbreviation'],
        away_score=int(t['away']['score']),
        home_score=int(t['home']['score']),
        status=comp['status']['type']['name'],
        open_spread=fnum(ps['open']['line']),
        close_spread=fnum(ps['close']['line']),
        open_total=fnum(tot.get('open', {}).get('line')),
        close_total=fnum(tot.get('close', {}).get('line')),
        turnovers=to,
        passing=qbs,
    )
    s = SB[eid]
    assert (s['away_score'], s['home_score'], s['status']) == (r['away_score'], r['home_score'], r['status']), eid
    return r

locks = []
for f in sorted(glob.glob(f'{LOCKS}/2026-w16-*.json')):
    if 'summary' in f:
        continue
    L = json.load(open(f))
    L['_lock_source'] = 'repo postmortem/locks/' + os.path.basename(f)
    locks.append(L)
assert len(locks) == 14, len(locks)
rec_path = f'{OUT}/reconstructed_locks.json'
if os.path.exists(rec_path):
    recovered = json.load(open(rec_path))
else:
    # Recover the same reconstruction inputs from the committed weekly postmortem.
    saved = f'{REPO}/postmortem/weeks/2026-W16.json'
    if not os.path.exists(saved):
        raise SystemExit('Missing reconstructed Christmas-game inputs: ' + rec_path)
    recovered = []
    for r in json.load(open(saved))['rows']:
        if r.get('reconstructed'):
            recovered.append(dict(
                week=16, season=2026, game_id=r['game'], kick=r['kick'], away=r['away'], home=r['home'],
                espn_id=r['espn_id'], venue=r['venue'], neutral=r['neutral'], window=r['window'],
                model_home_spread=r['model_home_spread'], official_b_line=r['official_b_line'],
                street_home_spread=r['street_at_lock'], shadow_dvoa_blend=r['shadow_dvoa_blend'],
                feature_stack=r['feature_stack'], frozen_at=r['lock_frozen_at'], frozen_at_et=r['lock_frozen_at_et'],
                tickets=r['tickets'], card_tickets=r['card_tickets'], _lock_source=r['lock_source'],
                _reconstruction=r['reconstruction']))
locks += recovered
assert len(locks) == 16, len(locks)

H = json.load(open(f'{REPO}/model/bs-line-history-2026.json'))
HG = {g['game_id']: g for g in H['games'] if g['week'] == 16}
rows = []
for L in locks:
    e = espn(L['espn_id'])
    kick_check = datetime.datetime.fromisoformat(L['kick'].replace('Z', '+00:00'))
    assert datetime.datetime.fromisoformat(L['frozen_at'].replace('Z', '+00:00')) < kick_check, L['game_id']
    assert e['status'] == 'STATUS_FINAL', (L['espn_id'], e['status'])
    assert e['home'] == L['home'] and e['away'] == L['away'], (L['espn_id'], e['home'], L['home'])
    actual = e['home_score'] - e['away_score']
    ms = L['model_home_spread']
    cs = e['close_spread']
    mpm = -ms
    kpm = -cs
    fs = L['feature_stack']
    off = L.get('official_b_line')
    sh = L.get('shadow_dvoa_blend')
    gid = f"{L['away']}@{L['home']}"
    kick = datetime.datetime.fromisoformat(L['kick'].replace('Z', '+00:00'))
    hv = HG.get(gid) or HG.get(L.get('game_id'))
    pre = [v for v in hv['versions'] if datetime.datetime.fromisoformat(v['published_at'].replace('Z', '+00:00')) < kick]
    lp = pre[-1]
    r = dict(
        game=gid,
        espn_id=L['espn_id'],
        window=L['window'],
        kick=L['kick'],
        neutral=L.get('neutral'),
        venue=L.get('venue'),
        away=L['away'],
        home=L['home'],
        away_score=e['away_score'],
        home_score=e['home_score'],
        status=e['status'],
        actual_home_margin=actual,
        espn_open_spread=e['open_spread'],
        monday_open_street=None,
        close_spread=cs,
        open_total=e['open_total'],
        close_total=e['close_total'],
        street_at_lock=L.get('street_home_spread'),
        lock_frozen_at=L.get('frozen_at'),
        lock_frozen_at_et=L.get('frozen_at_et'),
        lock_source=L['_lock_source'],
        injury_pulled=fs.get('injury_pulled'),
        model_home_spread=ms,
        official_b_line=off,
        model_projected_home_margin=round(mpm, 2),
        model_signed_error=round(mpm - actual, 2),
        model_abs_error=round(abs(mpm - actual), 2),
        official_abs_error=round(abs(-off - actual), 2) if off is not None else None,
        market_projected_home_margin=kpm,
        market_signed_error=round(kpm - actual, 2),
        market_abs_error=round(abs(kpm - actual), 2),
        model_vs_market_spread_gap=round(cs - ms, 2),
        shadow_dvoa_blend=sh,
        shadow_abs_error=round(abs(-sh['rounded'] - actual), 2) if sh else None,
        feature_stack=fs,
        feature_stack_source='postmortem_locks (not reconstructed)',
        feature_stack_available=True,
        tickets=L.get('tickets') or [],
        card_tickets=L.get('card_tickets') or [],
        turnovers=e['turnovers'],
        passing=e['passing'],
    )
    r['reconstructed'] = '_reconstruction' in L
    if r['reconstructed']:
        r['reconstruction'] = L['_reconstruction']
        r['feature_stack_source'] = 'reconstructed from pre-kick git commit a1f2b6d (no individual lock file)'
    if r['reconstructed']:
        r['window'] = 'FRI'
    post_same = (lp.get('b_line') == ms and lp.get('official_b_line') == off)
    r['postlock_line_history'] = dict(
        version=lp['version'],
        published_at=lp['published_at'],
        b_line=lp.get('b_line'),
        official_b_line=lp.get('official_b_line'),
        market_spread=lp.get('market_spread'),
        same_as_lock=post_same,
        abs_error_raw=round(abs(-lp['b_line'] - actual), 2),
        abs_error_official=round(abs(-lp['official_b_line'] - actual), 2) if lp.get('official_b_line') is not None else None,
    )
    side = 'home' if off < cs else ('away' if off > cs else None)
    cov = actual + cs
    res = None if side is None else ('P' if cov == 0 else ('W' if (cov > 0) == (side == 'home') else 'L'))
    r['model_ats_at_close'] = dict(result=res, side=side, line='official_b_line vs DK close (computed in postmortem)')
    r['model_beat_market'] = r['model_abs_error'] < r['market_abs_error']
    r['model_tied_market'] = r['model_abs_error'] == r['market_abs_error']
    a = r['model_abs_error']
    gap = r['model_vs_market_spread_gap']
    lost_outright = (mpm >= 7 and actual < 0) or (mpm <= -7 and actual > 0)
    if a >= 20 or lost_outright:
        cls = 'catastrophe'
    elif a >= 10:
        cls = 'miss'
    elif a < 4.5 or (abs(gap) >= 3 and r['model_beat_market'] and a < 7):
        cls = 'strong'
    else:
        cls = 'partial'
    r['classification'] = cls
    rows.append(r)

rows.sort(key=lambda r: (datetime.datetime.fromisoformat(r['kick'].replace('Z', '+00:00')), r['game']))
json.dump(dict(rows=rows, pulled=PULLED, pulled_et=PULLED_ET), open(f'{OUT}/w16_rows.json', 'w'), indent=1)
n = len(rows)
mae = lambda k, R=rows: round(sum(r[k] for r in R) / len(R), 3)
print('n', n, 'model', mae('model_abs_error'), 'official', mae('official_abs_error'), 'mkt', mae('market_abs_error'), 'shadow(lock)', mae('shadow_abs_error'), 'beat', sum(r['model_beat_market'] for r in rows), 'tied', sum(r['model_tied_market'] for r in rows))
for r in rows:
    Ly = r['feature_stack'].get('layers_home_minus_away', {})
    p = r['postlock_line_history']
    print(f"{r['game']:8} {r['window']:6} {r['away_score']:>2}-{r['home_score']:<2} act {r['actual_home_margin']:+3} model {r['model_home_spread']:+6.2f} off {r['official_b_line']:+5.1f} close {r['close_spread']:+5.1f} lock {r['street_at_lock']:+5.1f} | ae {r['model_abs_error']:5.2f} mkt {r['market_abs_error']:4.1f} gap {r['model_vs_market_spread_gap']:+6.2f} {r['classification']:11} beat={str(r['model_beat_market']):5} ats={str(r['model_ats_at_close']['result']):4} sh {r['shadow_abs_error']:5.2f} | prior {Ly.get('prior')} pffytd {Ly.get('pff_ytd')} inj {Ly.get('injury')} hfa {r['feature_stack'].get('hfa')} TO {r['turnovers']} | pl v{p['version']} same={p['same_as_lock']}")
