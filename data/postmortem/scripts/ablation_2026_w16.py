#!/usr/bin/env python3
"""Light ablation W2-W16 from locked feature stacks (descriptive). Writes /workspace/nfl-postmortem-w16/w16_abl.json.
Prior weeks W2-W12 rows are read (read-only) from /workspace/nfl-scout/desk/data/postmortem/weeks;
W13-W15 from this repo's weeks/2026-W{13,14,15}.json. W12 DEN@PIT (no lock / feature stack) excluded."""
import json, statistics as st, os

DESK = '/workspace/nfl-scout/desk/data/postmortem/weeks'
OUT = '/workspace/nfl-postmortem-w16'
REPOW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'weeks')

rows = []
for w in ['02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12']:
    for r in json.load(open(f'{DESK}/2026-W{w}.json'))['rows']:
        if not r.get('feature_stack_available', True) or not (r.get('feature_stack') or {}).get('layers_home_minus_away'):
            continue
        r = dict(r); r['wk'] = int(w); rows.append(r)
for w in ['13', '14', '15']:
    for r in json.load(open(f'{REPOW}/2026-W{w}.json'))['rows']:
        if not r.get('feature_stack_available', True) or not (r.get('feature_stack') or {}).get('layers_home_minus_away'):
            continue
        r = dict(r); r['wk'] = int(w); rows.append(r)
for r in json.load(open(f'{OUT}/w16_rows.json'))['rows']:
    if not r.get('feature_stack_available', True):
        continue
    r = dict(r); r['wk'] = 16; rows.append(r)

LAY = ['prior', 'fa', 'draft', 'madden', 'pff', 'pff_ytd', 'sos', 'return', 'injury']
CTX = ['hfa', 'coach', 'prep', 'ats', 'travel', 'matchup', 'sched']

def comp(r, k):
    fs = r['feature_stack']
    if k in LAY:
        return fs['layers_home_minus_away'].get(k, 0) or 0
    return fs.get(k, 0) or 0

def pm(r, drop=None, scale=1.0):
    p = -r['model_home_spread']
    if drop:
        p -= (1 - scale) * comp(r, drop)
    return p

def mae(R, f):
    return round(sum(abs(f(r) - r['actual_home_margin']) for r in R) / len(R), 3)

def mkt(R):
    return round(sum(r['market_abs_error'] for r in R) / len(R), 3)

pool = rows
wk = [r for r in rows if r['wk'] == 16]
fit = [r for r in rows if r['wk'] < 16]

out = dict(
    n_pool=len(pool), n_w16=len(wk), n_fit=len(fit),
    base_pool=mae(pool, pm), mkt_pool=mkt(pool),
    base_w16=mae(wk, pm), mkt_w16=mkt(wk),
    base_fit=mae(fit, pm), mkt_fit=mkt(fit),
)
out['drop'] = {k: mae(pool, lambda r, k=k: pm(r, k, 0)) for k in LAY + CTX}
out['half'] = {k: mae(pool, lambda r, k=k: pm(r, k, 0.5)) for k in ['prior', 'pff_ytd', 'injury', 'madden', 'pff']}
out['w16drop'] = {k: mae(wk, lambda r, k=k: pm(r, k, 0)) for k in ['prior', 'pff_ytd', 'injury', 'madden', 'pff', 'hfa', 'travel', 'coach', 'ats']}

def shrink(r, s):
    h = comp(r, 'hfa')
    return h + s * (-r['model_home_spread'] - h)

sc = [0.25, 0.4, 0.5, 0.6, 0.8, 1.0]
out['whole_pool'] = {str(s): mae(pool, lambda r, s=s: shrink(r, s)) for s in sc}
out['whole_w16'] = {str(s): mae(wk, lambda r, s=s: shrink(r, s)) for s in sc}
out['whole_fit'] = {str(s): mae(fit, lambda r, s=s: shrink(r, s)) for s in sc}

def grid(r, a, b):
    return pm(r) - (1 - a) * comp(r, 'prior') - (1 - b) * comp(r, 'pff_ytd')

G = {
    f'{a}/{b}': (
        mae(fit, lambda r, a=a, b=b: grid(r, a, b)),
        mae(wk, lambda r, a=a, b=b: grid(r, a, b)),
        mae(pool, lambda r, a=a, b=b: grid(r, a, b)),
    )
    for a in [0, 0.25, 0.5, 1.0] for b in [0, 0.5, 1.0]
}
out['grid_rating_x_pffytd'] = {k: dict(fit_w2_w15=v[0], w16=v[1], pool_w2_w16=v[2]) for k, v in G.items()}
bg = min(G, key=lambda k: G[k][0])
bw = min(out['whole_fit'], key=lambda k: out['whole_fit'][k])
out['oos_w16'] = dict(
    best_grid_on_fit=bg, best_grid_w16=G[bg][1],
    best_whole_on_fit=bw, best_whole_w16=out['whole_w16'][bw],
    standing_pick_rating025_pffytd0_w16=G['0.25/0'][1],
    hindsight_best_grid_w16=min(G, key=lambda k: G[k][1]),
    live_w16=out['base_w16'],
)

def favframe(R, key='model_home_spread'):
    v = []
    for r in R:
        p = -r[key]
        s = 1 if p > 0 else -1
        v.append(s * (p - r['actual_home_margin']))
    return round(st.mean(v), 2)

out['fav_overproj_w16'] = favframe(wk)
out['fav_overproj_pool'] = favframe(pool)
out['mkt_fav_overproj_w16'] = favframe(wk, 'close_spread')
out['mean_abs_model_w16'] = round(st.mean(abs(r['model_home_spread']) for r in wk), 2)
out['mean_abs_close_w16'] = round(st.mean(abs(r['close_spread']) for r in wk), 2)
out['mean_abs_model_pool'] = round(st.mean(abs(r['model_home_spread']) for r in pool), 2)
out['mean_abs_close_pool'] = round(st.mean(abs(r['close_spread']) for r in pool), 2)

def bucket(R, gap='model_vs_market_spread_gap'):
    B = {}
    for name, lo, hi in [('<3', 0, 3), ('3-8', 3, 8), ('8+', 8, 99)]:
        S = [r for r in R if lo <= abs(r[gap]) < hi]
        B[name] = dict(
            n=len(S),
            beat=sum(r['model_abs_error'] < r['market_abs_error'] for r in S),
            model_mae=round(st.mean(r['model_abs_error'] for r in S), 2) if S else None,
            mkt_mae=round(st.mean(r['market_abs_error'] for r in S), 2) if S else None,
            ats=None,
        )
    return B

out['gap_w16'] = bucket(wk)
out['gap_pool_w2_w16_locked'] = bucket(pool)
nn = [r for r in pool if not r.get('neutral') and comp(r, 'hfa') > 0]
out['home_margin_nonneutral'] = dict(n=len(nn), mean=round(st.mean(r['actual_home_margin'] for r in nn), 2))
nnw = [r for r in wk if not r.get('neutral')]
out['home_w16'] = dict(n=len(nnw), wins=sum(r['actual_home_margin'] > 0 for r in nnw), ties=sum(r['actual_home_margin'] == 0 for r in nnw), mean=round(st.mean(r['actual_home_margin'] for r in nnw), 2))

def inj_help(R):
    h = 0; n = 0; big = []
    for r in R:
        i = comp(r, 'injury')
        if abs(i) < 0.01:
            continue
        n += 1
        e1 = abs(pm(r) - r['actual_home_margin'])
        e0 = abs(pm(r, 'injury', 0) - r['actual_home_margin'])
        if e1 < e0:
            h += 1
        if abs(i) >= 1.5:
            big.append((r['wk'], r['game'], i, round(e0 - e1, 2)))
    return dict(n=n, helped=h, big_terms=big)

out['inj_w16'] = inj_help(wk)
out['inj_pool'] = inj_help(pool)
out['injury_scale'] = {
    f'x{x}': dict(
        fit=mae(fit, lambda r, x=x: pm(r, 'injury', x)),
        w16=mae(wk, lambda r, x=x: pm(r, 'injury', x)),
        pool=mae(pool, lambda r, x=x: pm(r, 'injury', x)),
    )
    for x in (0, 0.25, 0.5, 0.75, 1.0)
}
def bigonly(r):
    i = comp(r, 'injury')
    return pm(r, 'injury', 0.5) if abs(i) >= 1.5 else pm(r)
out['injury_scale']['big_only_x0.5'] = dict(fit=mae(fit, bigonly), w16=mae(wk, bigonly), pool=mae(pool, bigonly))

pw = {}
for w in range(2, 17):
    R = [r for r in pool if r['wk'] == w]
    ih = inj_help(R)
    pw[w] = f"{ih['helped']}/{ih['n']}"
out['inj_helped_by_week'] = pw

def hfa(r, h):
    if r.get('neutral') or comp(r, 'hfa') == 0:
        return pm(r)
    return pm(r) - comp(r, 'hfa') + h
out['hfa_scan'] = {f'h{h}': dict(fit=mae(fit, lambda r, h=h: hfa(r, h)), w16=mae(wk, lambda r, h=h: hfa(r, h)), pool=mae(pool, lambda r, h=h: hfa(r, h))) for h in (2, 1.5, 1, 0.5, 0)}

def sb(r, inj=1.0):
    return pm(r) - 0.75 * comp(r, 'prior') - comp(r, 'pff_ytd') - (1 - inj) * comp(r, 'injury')
out['shrunk'] = {
    'pool': {f'injury_x{x}': mae(pool, lambda r, x=x: sb(r, x)) for x in (1, 0.5, 0)},
    'w16': {f'injury_x{x}': mae(wk, lambda r, x=x: sb(r, x)) for x in (1, 0.5, 0)},
}
out['w16_helped_shrunk'] = sum(abs(sb(r) - r['actual_home_margin']) < abs(sb(r, 0) - r['actual_home_margin']) for r in wk if abs(comp(r, 'injury')) > 0.01)
out['w16_rows'] = {
    r['game']: dict(
        inj=comp(r, 'injury'),
        live_err=round(abs(pm(r) - r['actual_home_margin']), 2),
        no_inj_err=round(abs(pm(r, 'injury', 0) - r['actual_home_margin']), 2),
        half_inj_err=round(abs(pm(r, 'injury', 0.5) - r['actual_home_margin']), 2),
    )
    for r in wk
}
out['w16_signed_home'] = round(st.mean(pm(r) - r['actual_home_margin'] for r in wk), 2)
out['w16_mkt_signed_home'] = round(st.mean(r['market_signed_error'] for r in wk), 2)
def pm_post(r):
    return -r['postlock_line_history']['b_line']
out['postlock_sensitivity_w16'] = dict(
    lock_mae=mae(wk, pm),
    postlock_mae=mae(wk, pm_post),
    moved=[
        (r['game'], r['model_home_spread'], r['postlock_line_history']['b_line'], r['official_b_line'], r['postlock_line_history']['official_b_line'], r['model_abs_error'], r['postlock_line_history']['abs_error_raw'])
        for r in wk if not r['postlock_line_history']['same_as_lock']
    ],
)
json.dump(out, open(f'{OUT}/w16_abl.json', 'w'), indent=1)
print('ABLATION DONE: n_pool', out['n_pool'], 'base_w16', out['base_w16'], 'mkt_w16', out['mkt_w16'], 'base_pool', out['base_pool'], 'mkt_pool', out['mkt_pool'])
print('OOS W16:', json.dumps(out['oos_w16']))
print('INJ W16:', json.dumps(out['inj_w16']))
print('INJ SCALE:', json.dumps(out['injury_scale']))
print('GAP W16:', json.dumps(out['gap_w16']))
print('GAP POOL:', json.dumps(out['gap_pool_w2_w16_locked']))
print('WHOLE POOL:', json.dumps(out['whole_pool']))
print('WHOLE W16:', json.dumps(out['whole_w16']))
print('DROP POOL:', json.dumps(out['drop']))
print('W16 DROP:', json.dumps(out['w16drop']))
print('HFA SCAN:', json.dumps(out['hfa_scan']))
print('SHRUNK:', json.dumps(out['shrunk']), 'helped_shrunk:', out['w16_helped_shrunk'])
print('FAV OVERPROJ w16/pool/mkt:', out['fav_overproj_w16'], out['fav_overproj_pool'], out['mkt_fav_overproj_w16'])
print('POSTLOCK:', json.dumps(out['postlock_sensitivity_w16']))
