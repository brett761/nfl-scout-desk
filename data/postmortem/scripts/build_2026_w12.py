#!/usr/bin/env python3
"""Build 2026-W12 postmortem rows. Pulled post-MNF Tue 2026-12-01.
Locks: publish repo data/postmortem/locks/2026-w12-*.json
  Wed GB@LAR + Thanksgiving CHI@DET, PHI@DAL, KC@BUF: Wed 11/25 4:26 PM ET (injuries 11-25b).
  Black Friday DEN@PIT: NO frozen lock (Sunday freeze ran while it was in progress). Graded on the last
    pre-kick bs-line-history version (v6, 11/27 10:57 AM ET, b_line -2.06, official -2); no feature stack -> excluded from ablation.
  Sunday 1 PM / 4 PM: Sun 11/29 7:55 AM ET re-stamp (injuries 11-28a). SNF LV@CLE Sun 7:11 PM (11-29a). MNF CAR@TB Mon 11/30 7:11 PM (11-30a).
Finals + closes: ESPN summary DraftKings pickcenter (sportsbook of record), cross-checked with ESPN scoreboard week=12.
Cache: /workspace/nfl-postmortem-w12/espn.
"""
import json, glob, os, datetime, shutil
DESK='/workspace/nfl-scout/desk/data'
PUB='/workspace/nfl-scout-desk-publish/data'
LOCKS=f'{PUB}/postmortem/locks'
CACHE='/workspace/nfl-postmortem-w12/espn'
OUT='/workspace/nfl-postmortem-w12'
now=datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
PULLED=now.strftime('%Y-%m-%dT%H:%M:%SZ'); PULLED_ET=datetime.datetime.now().strftime('%Y-%m-%d %-I:%M %p ET')
sb=json.load(open(f'{CACHE}/scoreboard.json')); SB={}
for ev in sb['events']:
    c=ev['competitions'][0]; t={x['homeAway']:x for x in c['competitors']}
    SB[ev['id']]=dict(away_score=int(t['away']['score']),home_score=int(t['home']['score']),status=c['status']['type']['name'],date=ev['date'])
def fnum(s):
    if s in (None,''): return None
    s=str(s).replace('o','').replace('u','').replace('+','')
    return 0.0 if s=='PK' else float(s)
def espn(eid):
    d=json.load(open(f'{CACHE}/{eid}.json')); comp=d['header']['competitions'][0]
    t={c['homeAway']:c for c in comp['competitors']}
    pc=[p for p in d.get('pickcenter',[]) if 'draft' in p.get('provider',{}).get('name','').lower()][0]
    ps=pc['pointSpread']['home']; tot=pc.get('total',{}).get('over',{})
    to={}; qbs={}
    for tm in d.get('boxscore',{}).get('teams',[]):
        ab=tm['team']['abbreviation']
        for s in tm.get('statistics',[]):
            if s.get('name')=='turnovers': to[ab]=int(s.get('displayValue') or 0)
    for tm in d.get('boxscore',{}).get('players',[]):
        ab=tm['team']['abbreviation']
        for s in tm['statistics']:
            if s.get('name')=='passing':
                L=[]
                for a in s.get('athletes',[]):
                    L.append(f"{a['athlete']['displayName']} {a['stats'][0]}")
                qbs[ab]=L
    r=dict(away=t['away']['team']['abbreviation'],home=t['home']['team']['abbreviation'],away_score=int(t['away']['score']),home_score=int(t['home']['score']),
        status=comp['status']['type']['name'],open_spread=fnum(ps['open']['line']),close_spread=fnum(ps['close']['line']),
        open_total=fnum(tot.get('open',{}).get('line')),close_total=fnum(tot.get('close',{}).get('line')),turnovers=to,passing=qbs)
    s=SB[eid]; assert (s['away_score'],s['home_score'],s['status'])==(r['away_score'],r['home_score'],r['status']),eid
    return r
def rnd(x):  # nearest 0.5, .25/.75 away from zero
    import math
    a=abs(x); v=math.floor(a*2+0.5+1e-9)/2
    return v if x>=0 else -v
rows=[]; copied=[]
os.makedirs(f'{DESK}/postmortem/locks',exist_ok=True)
locks=[]
for f in sorted(glob.glob(f'{LOCKS}/2026-w12-*.json')):
    b=os.path.basename(f); dst=f'{DESK}/postmortem/locks/{b}'
    if not os.path.exists(dst): shutil.copy(f,dst); copied.append(b)
    if 'summary' in b: continue
    L=json.load(open(f)); L['_lock_source']='publish-repo postmortem/locks (latest pre-kick)'; locks.append(L)
# DEN@PIT: no lock; last pre-kick line-history version
H=json.load(open(f'{PUB}/model/bs-line-history-2026.json'))
g=[g for g in H['games'] if g['game_id']=='DEN@PIT' and g['week']==12][0]
kick=datetime.datetime.fromisoformat(SB['401873083']['date'].replace('Z','+00:00'))
pre=[v for v in g['versions'] if datetime.datetime.fromisoformat(v['published_at'].replace('Z','+00:00'))<kick]
v=pre[-1]
locks.append(dict(espn_id='401873083',away='DEN',home='PIT',window='FRI',neutral=False,venue='Acrisure Stadium',model_home_spread=v['b_line'],official_b_line=v['official_b_line'],
    street_home_spread=v['market_spread'],frozen_at=v['published_at'],frozen_at_et='Nov 27, 2026, 10:57 AM ET (America/New_York)',feature_stack={'injury_pulled':None,'layers_home_minus_away':{}},
    shadow_dvoa_blend=v.get('shadow_dvoa_blend'),tickets=[],_lock_source=f"NO LOCK FILE: bs-line-history-2026.json DEN@PIT v{v['version']} (last pre-kick, commit {v['commit'][:7]}); feature stack not available",_no_stack=True))
for L in locks:
    e=espn(L['espn_id'])
    assert e['status']=='STATUS_FINAL',(L['espn_id'],e['status'])
    assert e['home']==L['home'] and e['away']==L['away'],(L['espn_id'],e['home'],L['home'])
    actual=e['home_score']-e['away_score']; ms=L['model_home_spread']; cs=e['close_spread']; mpm=-ms; kpm=-cs
    fs=L['feature_stack']; off=L.get('official_b_line')
    sh=L.get('shadow_dvoa_blend')
    r=dict(game=f"{L['away']}@{L['home']}",espn_id=L['espn_id'],window=L['window'],neutral=L.get('neutral'),venue=L.get('venue'),away=L['away'],home=L['home'],
        away_score=e['away_score'],home_score=e['home_score'],status=e['status'],actual_home_margin=actual,
        espn_open_spread=e['open_spread'],monday_open_street=None,close_spread=cs,open_total=e['open_total'],close_total=e['close_total'],
        street_at_lock=L.get('street_home_spread'),lock_frozen_at=L.get('frozen_at'),lock_frozen_at_et=L.get('frozen_at_et'),lock_source=L['_lock_source'],
        injury_pulled=fs.get('injury_pulled'),model_home_spread=ms,official_b_line=off,
        model_projected_home_margin=round(mpm,2),model_signed_error=round(mpm-actual,2),model_abs_error=round(abs(mpm-actual),2),
        official_abs_error=round(abs(-off-actual),2) if off is not None else None,
        market_projected_home_margin=kpm,market_signed_error=round(kpm-actual,2),market_abs_error=round(abs(kpm-actual),2),
        model_vs_market_spread_gap=round(cs-ms,2),shadow_dvoa_blend=sh,
        shadow_abs_error=round(abs(-sh['rounded']-actual),2) if sh else None,
        feature_stack=fs,feature_stack_source='none (no lock; excluded from ablation)' if L.get('_no_stack') else 'postmortem_locks (not reconstructed)',
        feature_stack_available=not L.get('_no_stack'),tickets=L.get('tickets') or [],turnovers=e['turnovers'],passing=e['passing'])
    side='home' if off<cs else ('away' if off>cs else None)
    cov=actual+cs
    res=None if side is None else ('P' if cov==0 else ('W' if (cov>0)==(side=='home') else 'L'))
    r['model_ats_at_close']=dict(result=res,side=side,line='official_b_line vs DK close (computed in postmortem; W12 not yet in record)')
    r['model_beat_market']=r['model_abs_error']<r['market_abs_error']; r['model_tied_market']=r['model_abs_error']==r['market_abs_error']
    a=r['model_abs_error']; gap=r['model_vs_market_spread_gap']
    lost_outright=(mpm>=7 and actual<0) or (mpm<=-7 and actual>0)
    if a>=20 or lost_outright: cls='catastrophe'
    elif a>=10: cls='miss'
    elif a<4.5 or (abs(gap)>=3 and r['model_beat_market'] and a<7): cls='strong'
    else: cls='partial'
    r['classification']=cls; rows.append(r)
order=['WED','TNF','FRI','SUN_AM','SUN_PM','SNF','MNF']
for r in rows:
    if r['game']=='GB@LAR': r['window']='WED'
    if r['game'] in ('CHI@DET','PHI@DAL','KC@BUF'): r['window']='THANKSGIVING'
order=['WED','THANKSGIVING','FRI','SUN_PM','SNF','MNF']
rows.sort(key=lambda r:(order.index(r['window']),r['game']))
json.dump(dict(rows=rows,copied=copied,pulled=PULLED,pulled_et=PULLED_ET),open(f'{OUT}/w12_rows.json','w'),indent=1)
n=len(rows); mae=lambda k,R=rows: round(sum(r[k] for r in R)/len(R),3)
print('n',n,'model',mae('model_abs_error'),'official',mae('official_abs_error'),'mkt',mae('market_abs_error'),'shadow',mae('shadow_abs_error'),'beat',sum(r['model_beat_market'] for r in rows),'copied',len(copied))
S=[r for r in rows if r['feature_stack_available']]
print('n_locked',len(S),'model',mae('model_abs_error',S),'mkt',mae('market_abs_error',S))
for r in rows:
    Ly=r['feature_stack'].get('layers_home_minus_away',{})
    print(f"{r['game']:8} {r['window']:12} {r['away_score']}-{r['home_score']} act {r['actual_home_margin']:+} model {r['model_home_spread']:+.2f} off {r['official_b_line']} close {r['close_spread']:+} lock {r['street_at_lock']} | ae {r['model_abs_error']:.2f} mkt {r['market_abs_error']:.1f} gap {r['model_vs_market_spread_gap']:+.2f} {r['classification']} beat={r['model_beat_market']} ats={r['model_ats_at_close']['result']} sh {r['shadow_abs_error']} | prior {Ly.get('prior')} pffytd {Ly.get('pff_ytd')} inj {Ly.get('injury')} madden {Ly.get('madden')} pff {Ly.get('pff')} hfa {r['feature_stack'].get('hfa')} TO {r['turnovers']}")
