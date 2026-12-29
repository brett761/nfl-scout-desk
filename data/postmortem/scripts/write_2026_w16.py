#!/usr/bin/env python3
"""Write 2026-W16 postmortem artifacts into the publish repo (data/), adapted from write_2026_w15.py.
Inputs: /workspace/nfl-postmortem-w16/{w16_rows,w16_abl,w16_q}.json and the temp-worktree shadow grades
(/workspace/nfl-postmortem-w16/gradetmp: ESPN W16 finals patched into nfl-2026.json + pull_closes.mjs --week 16)."""
import json, os, shutil, statistics as st

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PUB = REPO
W = '/workspace/nfl-postmortem-w16'

if __name__ == '__main__' and '2026-W16' in json.load(open(f'{PUB}/postmortem/cumulative/features.json'))['weeks_graded']:
    raise SystemExit('2026-W16 already written; restore prior state before rerunning.')
shutil.copyfile(f'{W}/gradetmp/data/closes/2026-w16.json', f'{PUB}/closes/2026-w16.json')
shutil.copyfile(f'{W}/gradetmp/data/model/shadow-dvoa-blend-grades-2026.json', f'{PUB}/model/shadow-dvoa-blend-grades-2026.json')

D = json.load(open(f'{W}/w16_rows.json'))
rows = D['rows']
PULLED = D['pulled']
PULLED_ET = D['pulled_et']
A = json.load(open(f'{W}/w16_abl.json'))
Q = json.load(open(f'{W}/w16_q.json'))
SG = json.load(open(f'{PUB}/model/shadow-dvoa-blend-grades-2026.json'))
SW = [w for w in SG['by_week'] if w['week'] == 16][0]
SC = SG['cumulative']
SGG = {g['game_id']: g for g in SG['games'] if g['week'] == 16}
W58 = dict(n=57, mae_shadow=10.70, mae_official=11.58, mae_close=9.51, ats_shadow='16-36-5', ats_official='21-34-2', gap8_shadow='1-1', gap8_official='3-7')

n = len(rows)
mae = lambda k, R=rows: round(sum(r[k] for r in R) / len(R), 3)
M = mae('model_abs_error')
K = mae('market_abs_error')
O = mae('official_abs_error')
beat = sum(r['model_beat_market'] for r in rows)

F = json.load(open(f'{PUB}/postmortem/cumulative/features.json'))
prev_m_mae = F['aggregate']['model_mae_cumulative']
prev_k_mae = F['aggregate']['market_mae_cumulative_approx']
prev_m_n = F['aggregate']['model_n']
prev_k_n = F['aggregate']['market_n']
if '2026-W16' in F['weeks_graded']:
    raise SystemExit('2026-W16 already written to cumulative features; restore prior state before rerunning.')
CUM_MODEL = round((prev_m_mae * prev_m_n + M * n) / (prev_m_n + n), 3)
CUM_MKT = round((prev_k_mae * prev_k_n + K * n) / (prev_k_n + n), 3)

for r in rows:
    a = r['model_ats_at_close']
    if a['result'] is None:
        a['result'] = 'P'
        a['note'] = 'official equals close: no side (grader counts as push)'
    assert a['result'] == SGG[r['game']]['ats_official'], (r['game'], a, SGG[r['game']]['ats_official'])

ats = [r['model_ats_at_close']['result'] for r in rows]
ats_rec = f"{ats.count('W')}-{ats.count('L')}-{ats.count('P')}"

def fav(R, k):
    return round(st.mean((1 if -r[k] > 0 else -1) * (-r[k] - r['actual_home_margin']) for r in R), 2)

FAV = fav(rows, 'model_home_spread')
MFAV = fav(rows, 'close_spread')
SIGN = round(st.mean(r['model_signed_error'] for r in rows), 2)
MSIGN = round(st.mean(r['market_signed_error'] for r in rows), 2)
GB = A['gap_w16']
PG = A['gap_pool_w2_w16_locked']

import re

X = json.load(open(f'{W}/w16_injury_detail.json'))
qbs = {}
for r in rows:
    a, h = r['away'], r['home']
    qbs[r['game']] = (
        f"{a} {' + '.join(r['passing'].get(a, []))} ({r['turnovers'].get(a, 'n/a')} TO); "
        f"{h} {' + '.join(r['passing'].get(h, []))} ({r['turnovers'].get(h, 'n/a')} TO). "
        f"Final {a} {r['away_score']}, {h} {r['home_score']}."
    )

rmap = {r['game']: r for r in rows}
tickets, watches = [], []
for r in rows:
    for card in r.get('card_tickets') or []:
        m = re.search(r':\s*(?:Sun dog WATCH:\s*|SNF WATCH:\s*)?([A-Z]{2,3}) ([+-]\d+(?:\.\d+)?) ([+-]\d+)', card)
        if not m:
            continue
        team, line, odds = m.group(1), float(m.group(2)), int(m.group(3))
        assert team in (r['away'], r['home']), card
        is_home = team == r['home']
        cover = (r['actual_home_margin'] if is_home else -r['actual_home_margin']) + line
        res = 'W' if cover > 0 else ('L' if cover < 0 else 'P')
        close_team = r['close_spread'] if is_home else -r['close_spread']
        clv = round(line - close_team, 2)
        stake_m = re.search(r'\$(\d+)', card)
        if stake_m and 'WATCH' not in card:
            stake = float(stake_m.group(1))
            pl = -stake if res == 'L' else (0.0 if res == 'P' else round(stake * (100 / -odds if odds < 0 else odds / 100), 2))
            book = re.search(r'\$\d+', card)
            bm = re.search(r'([A-Z0-9/]+) \$', card)
            tickets.append(dict(game=r['game'], side=f'{team} {line:+g}', odds=odds, stake=stake,
                                book=bm.group(1) if bm else '', close_spread=r['close_spread'], clv_points=clv,
                                result=res, pl=pl, note=f"{r['away']} {r['away_score']}–{r['home']} {r['home_score']}; placement unconfirmed"))
        else:
            watches.append(dict(game=r['game'], call=card.split(': ', 1)[1], close=r['close_spread'], clv_points=clv,
                                result={'W': 'would have won', 'L': 'would have lost', 'P': 'would have pushed'}[res]))
CARD_PL = round(sum(t['pl'] for t in tickets), 2)
CARD_SPEND = sum(t['stake'] for t in tickets)
tr = [t['result'] for t in tickets]
CARD_REC = f"{tr.count('W')}-{tr.count('L')}-{tr.count('P')}"

moves = []
for r in rows:
    s, c, m = r['street_at_lock'], r['close_spread'], r['model_home_spread']
    if s is None or s == c:
        continue
    toward = abs(c - m) < abs(s - m)
    moves.append((r['game'], s, c, m, toward))
mv_txt = (
    f"{len(moves)} of {n} closes moved off the lock street: "
    + '; '.join(f"{g} {s:+g}→{c:+g} ({'toward' if t else 'away from/past'} model {m:+.2f})" for g, s, c, m, t in moves)
    + f". Toward the model: {sum(1 for x in moves if x[4])}/{len(moves)}."
)

big_pool_helped = sum(1 for x in A['inj_pool']['big_terms'] if x[3] > 0)
big_pool_n = len(A['inj_pool']['big_terms'])
PS = A['postlock_sensitivity_w16']

def dl(a, b):
    return f"{a:.3f} → {b:.3f} ({b-a:+.3f})"

oos_note = (
    f"Twelfth blind week. Standing shrink (rating 0.25x, pff_ytd 0): W16 {A['oos_w16']['standing_pick_rating025_pffytd0_w16']} vs live {M}. "
    f"Fit-best grid {A['oos_w16']['best_grid_on_fit']}: blind {A['oos_w16']['best_grid_w16']}. "
    f"Fit-best whole-model {A['oos_w16']['best_whole_on_fit']}x: blind {A['oos_w16']['best_whole_w16']}."
)
ablation = {
    'scope': f"W2–W16 n={A['n_pool']} (W1 excluded: n=2; W12 DEN@PIT excluded: no lock/feature stack; includes 2 reconstructed W16 Christmas games). W2–W12 rows read from the desk copy, W13–W15 from weeks/2026-W{{13,14,15}}.json, W16 from this run.",
    'base_model_mae': A['base_pool'], 'market_mae': A['mkt_pool'],
    'drop_layer_mae': A['drop'], 'half_layer_mae': A['half'],
    'w16_only_drop_mae': A['w16drop'], 'w16_base': A['base_w16'], 'w16_market': A['mkt_w16'],
    'whole_model_scale_ex_hfa_pool': A['whole_pool'], 'whole_model_scale_ex_hfa_w16': A['whole_w16'],
    'whole_model_scale_ex_hfa_fit_w2_w15': A['whole_fit'],
    'grid_rating_x_pffytd': A['grid_rating_x_pffytd'],
    'out_of_sample_w16': dict(A['oos_w16'], base=M, market=K, note=oos_note),
    'injury_scale_fit_vs_blind_w16': A['injury_scale'],
    'injury_helped_by_week': A['inj_helped_by_week'],
    'injury_live': dict(w16_helped=f"{A['inj_w16']['helped']}/{A['inj_w16']['n']}",
                        pool_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",
                        big_terms_ge_1_5_helped_pool=f"{big_pool_helped}/{big_pool_n}",
                        w16_big_terms=A['inj_w16']['big_terms']),
    'injury_under_shrunk_base': dict(A['shrunk'], w16_helped_shrunk=f"{A['w16_helped_shrunk']}/16"),
    'hfa_scan': A['hfa_scan'],
    'gap_buckets_w16': GB, 'gap_buckets_w2_w16_locked': PG,
    'home_margin_nonneutral_w2_w16': A['home_margin_nonneutral'], 'home_w16': A['home_w16'],
    'fav_overproj_w16': FAV, 'mkt_fav_overproj_w16': MFAV, 'fav_overproj_w2_w16': A['fav_overproj_pool'],
    'mean_abs_model_vs_close': dict(w16=(A['mean_abs_model_w16'], A['mean_abs_close_w16']), pool=(A['mean_abs_model_pool'], A['mean_abs_close_pool'])),
    'postlock_refreeze_sensitivity': PS,
    'cross_game_features': X['features'], 'layer_correlations_w2_w16': X['correlations'],
    'locked_only_w16': X['locked14'],
    'caveat': 'Descriptive. Layers correlated; single drops overstate each. Sandmoney proposes weights, Brett approves.',
}

OL = ('LT', 'RT', 'LG', 'RG', 'C', 'OT', 'OG', 'OL', 'G', 'T')
q_nonol = [o for o in Q if o['status'] == 'QUESTIONABLE' and (o['impact'] or 0) >= 0.2 and o['pos'] not in OL]
q_played = sum(o['box_stats'] for o in q_nonol)
d_all = [o for o in Q if o['status'] == 'DOUBTFUL']
d_nonol = [o for o in d_all if (o['impact'] or 0) >= 0.2 and o['pos'] not in OL]
prev = json.load(open(f'{PUB}/postmortem/weeks/2026-W15.json'))
prev_iv = json.load(open(f'{PUB}/injury-valuation/weeks/2026-W15.json'))
def frac(s):
    return [int(x) for x in re.match(r'(\d+)/(\d+)', s).groups()]
pq, pn = frac(prev_iv['summary']['q_nonol_played_w6_w15'])
pdn, pdd = frac(prev_iv['summary']['doubtful_out_cum'])
cum_q_played = pq + q_played
cum_q_n = pn + len(q_nonol)
d_out = sum(not o['box_stats'] for o in d_nonol)
cum_d_out = pdn + d_out
cum_d_n = pdd + len(d_nonol)
d_all_out = sum(not o['box_stats'] for o in d_all)

def wlc(gs, lo, hi):
    Sx = [r for r in gs if lo <= abs(r['model_vs_market_spread_gap']) < hi]
    return Sx

big = A['inj_w16']['big_terms']
big_helped = sum(x[3] > 0 for x in big)
qb = X['qb_cases']
qb_help = sum(q['delta_err_removing'] > 0 for q in qb)
qb_cover = [q['cover_vs_close'] for q in qb]
bw, bn = frac(prev_iv['summary']['backup_qb_sides_vs_close_w3_w15'])
backup_cum = f"{bw + qb_cover.count('W')}/{bn + len(qb)}"
clusters = X['ir_clusters']
cl_help = sum(c['delta_err_removing'] > 0 for c in clusters)
cl_hurt = sum(c['delta_err_removing'] < 0 for c in clusters)
home_rec = f"{A['home_w16']['wins']}-{n - A['home_w16']['wins'] - A['home_w16']['ties']}-{A['home_w16']['ties']}"

mid_helped = [r['game'] for r in wlc(rows, 3, 8) if r['model_beat_market']]
mid_lost = [r['game'] for r in wlc(rows, 3, 8) if not r['model_beat_market']]

T = {}
T['pff'] = f"Drop improves pool W2–W16 from {dl(A['base_pool'], A['drop']['pff_ytd'])} (n={A['n_pool']}); W16 drop {dl(M, A['w16drop']['pff_ytd'])}, fifth straight week dropping it improved MAE. Correlated with 2026 rating ({X['correlations']['prior/pff_ytd']:+.2f})."
T['shrink'] = f"Fit-best 0.6×: W16 {A['whole_w16']['0.6']:.3f} vs live {M:.3f} ({A['whole_w16']['0.6']-M:+.3f}), fifth straight blind win but a much smaller gain than W15; pool {A['whole_pool']['0.6']:.3f} vs {A['base_pool']:.3f}. W16 favorite-frame overprojection {FAV:+.2f} (market {MFAV:+.2f}); pool {A['fav_overproj_pool']:+.2f}."
T['gap8'] = f"No W16 game had an 8+ gap. Pool W2–W16 unchanged: {PG['8+']['beat']}/{PG['8+']['n']} beat close; model MAE {PG['8+']['model_mae']} vs market {PG['8+']['mkt_mae']}."
T['inj'] = f"W16 injury term helped {A['inj_w16']['helped']}/{A['inj_w16']['n']}; MAE {M:.3f} with vs {A['w16drop']['injury']:.3f} without and {A['injury_scale']['x0.5']['w16']:.3f} at 0.5×. This reverses W14–W15. W11 rules: drop-half (>=60% helped) fired; confirm-half did not. Pool W2–W16 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']:.3f} with vs {A['drop']['injury']:.3f} without (0.5× {A['injury_scale']['x0.5']['pool']:.3f})."
T['qb'] = 'Removing each listed QB absence left the model ' + f"worse in {qb_help} of {len(qb)} cases: " + '; '.join(
    f"{q['team']} ({', '.join(q['missing'])}) → {' + '.join(q['passing'] or [])}: {'helped' if q['delta_err_removing'] > 0 else 'hurt'} {abs(q['delta_err_removing']):.2f}" for q in qb
) + f". Replacement-QB sides vs close: {qb_cover.count('W')}-{qb_cover.count('L')}-{qb_cover.count('P')} (W3–W16 {backup_cum})."
T['cluster'] = f"Non-QB IR/PUP clusters of at least 1.5 team points: {cl_help} of {len(clusters)} reduced error, {cl_hurt} increased it (each removed individually; both teams in a game can qualify). DET's Sewell/Campbell/Hutchinson cluster reduced error this week after hurting in W15."
T['hfa'] = f"W16 home teams {home_rec} (mean margin {A['home_w16']['mean']:+.2f}); W2–W16 non-neutral home margin {A['home_margin_nonneutral']['mean']:+.2f} (n={A['home_margin_nonneutral']['n']}). Pool HFA scan: 2.0 → {A['hfa_scan']['h2']['pool']}, 1.5 → {A['hfa_scan']['h1.5']['pool']}, 0 → {A['hfa_scan']['h0']['pool']}; W16 2.0 → {A['hfa_scan']['h2']['w16']}, 0 → {A['hfa_scan']['h0']['w16']}."
T['mid'] = f"W16 {GB['3-8']['beat']}/{GB['3-8']['n']} beat close ({GB['3-8']['model_mae']} vs {GB['3-8']['mkt_mae']}; beat: {', '.join(mid_helped) or 'none'}; lost: {', '.join(mid_lost) or 'none'}). Pool {PG['3-8']['beat']}/{PG['3-8']['n']} ({PG['3-8']['model_mae']} vs {PG['3-8']['mkt_mae']})."
T['q'] = f"W16 non-OL Q rows impact >=0.2: {q_played}/{len(q_nonol)} ({round(100*q_played/len(q_nonol))}%) with box stats vs 65% implied. W6–W16 {cum_q_played}/{cum_q_n} ({round(100*cum_q_played/cum_q_n)}%)."
T['d'] = f"W16 {d_out}/{len(d_nonol)} non-OL Doubtful rows ({d_all_out}/{len(d_all)} all) had no box stats ({', '.join(o['team']+' '+o['name'] for o in d_all)}). Cumulative {cum_d_out}/{cum_d_n} (W4, W6–W16)."
T['lock'] = "14/16 games had individual pre-kick locks. GB@CHI and BUF@DEN (Christmas daytime) had none; both were graded on the last pre-kick published line from Fri 12/25 10:51 AM ET, with feature stacks reconstructed from pre-kick commit a1f2b6d."
T['dup'] = "BAL carried two default/full QB1 penalties: Lamar Jackson IR −1.50 and Tyler Huntley IR −1.50 (Huntley had no stored impact, so the QB1 default applied). NE carried Drake Maye OUT −1.50 plus Tommy DeVito QUESTIONABLE −0.52, again from the QB1 default."

risk = 'Single-season games are noisy (NFL margin errors often 8–10 pts); '
cands = [
 dict(feature='Lock coverage for midweek/holiday games', bucket='Process fix', confidence='Strong (process)', n=16, evidence=T['lock']+' Require a lock for every game before kick, including Friday daytime slots.', confirm_if='', falsify_if=''),
 dict(feature='pff_ytd', bucket='Decrease candidate (retest in shadow)', confidence='Emerging signal', n=A['n_pool'], evidence=T['pff']+' '+risk+'HFA and other layers interact; test a partial reduction in shadow before any live change.', confirm_if='W17 and multi-season replay show reduced pff_ytd with lower MAE', falsify_if='live weighting beats the reduced version over the next weeks'),
 dict(feature='Whole-model spread compression (0.6–0.8× ex-HFA)', bucket='Monitor / shadow test', confidence='Emerging signal', n=A['n_pool'], evidence=T['shrink']+' '+risk+'compression overlaps with the pff_ytd change; do not apply both blindly.', confirm_if='compressed shadow line beats live in W17 and multi-season replay', falsify_if='unshrunk line wins over the remaining weeks'),
 dict(feature='Large gaps (8+ pts vs close)', bucket='Monitor / cap or pass filter', confidence='Emerging signal', n=PG['8+']['n'], evidence=T['gap8'], confirm_if='continues below a 30% beat rate', falsify_if='wins >=4 of next 6'),
 dict(feature='Injury team term', bucket='Unchanged', confidence='Insufficient evidence', n=A['inj_pool']['n'], evidence=T['inj']+' Cumulative difference is small; keep the live weight.', confirm_if='one scale beats live by >=0.1 over several more weeks and multi-season replay', falsify_if='pooled differences stay within ~0.1'),
 dict(feature='Multiple QB1 tags on one team', bucket='Monitor / audit', confidence='Insufficient evidence', n=2, evidence=T['dup']+' Add a pre-lock check when one team has more than one priced QB1 row; two teams is not enough to change QB values.', confirm_if='audit finds repeated cases where a backup is priced as a second starting QB', falsify_if='audit shows those rows are intentional'),
 dict(feature='QB-absence decay by backup track record', bucket='Monitor', confidence='Insufficient evidence', n=len(qb), evidence=T['qb'], confirm_if='replacement-adjusted replay lowers MAE on QB-out games', falsify_if='QB terms help consistently with experienced backups'),
 dict(feature='Season-long IR clusters', bucket='Monitor', confidence='Insufficient evidence', n=len(clusters), evidence=T['cluster'], confirm_if='a weeks-missed discount improves MAE across several weeks', falsify_if='IR terms continue to help as often as not'),
 dict(feature='Mid gaps (3–8)', bucket='Monitor', confidence='Insufficient evidence', n=PG['3-8']['n'], evidence=T['mid'], confirm_if='>55% beat rate over next 20', falsify_if='<=45% at n>=100'),
 dict(feature='HFA (2.0 pts)', bucket='Unchanged / Monitor', confidence='Insufficient evidence', n=A['home_margin_nonneutral']['n'], evidence=T['hfa'], confirm_if='multi-season replay separates 1.5 vs 2.0', falsify_if='remains within 0.02 MAE'),
 dict(feature='Q designations (0.35)', bucket='Unchanged', confidence='Emerging signal', n=cum_q_n, evidence=T['q'], confirm_if='stays 60–70%', falsify_if='pooled share outside 60–70% over several weeks'),
 dict(feature='Doubtful = 1.0', bucket='Unchanged', confidence='Emerging signal', n=cum_d_n, evidence=T['d'], confirm_if='', falsify_if='Doubtful players regularly play'),
 dict(feature='All numeric weights / positional baselines', bucket='Unchanged', confidence='Strong (process)', n=prev_m_n+n, evidence="No live edits. Changes route through Sandmoney with Brett's approval.", confirm_if='', falsify_if=''),
]

def pack(s):
 return dict(n=s['n'], mae_shadow=s['mae_shadow'], mae_official=s['mae_official'], mae_close=s['mae_close'],
   shadow_minus_official=s['shadow_minus_official'], ats_shadow=s['ats_shadow']['record'], ats_official=s['ats_official']['record'],
   by_gap_shadow=s['by_gap_shadow'], by_gap_official=s['by_gap_official'], sides_differ=s['sides_differ'], shadow_closer=s.get('shadow_closer_to_result'))

flags = [
 'GB@CHI: no lock file; official line from bs-line-history v6 (last pre-kick).',
 'BUF@DEN: no lock file; official line from bs-line-history v5 (last pre-kick).',
 'data/nfl-2026.json lists CIN@IND, WSH@MIN, TB@ATL and CAR@PIT at 2026-12-27T05:00Z, which differs from ESPN. The temp grader run used ESPN kick times. TB@ATL and CAR@PIT use the later Sunday pre-kick versions (v9, v10); the shadow values equal the earlier versions, so grades are unchanged.',
]
offdiff = [f"{r['game']} (lock {r['official_b_line']:+g}, last pre-kick {r['postlock_line_history']['official_b_line']:+g})" for r in rows
           if r['official_b_line'] != r['postlock_line_history']['official_b_line']]
if offdiff:
 flags.append('Official rounded line changed between lock and last pre-kick snapshot: ' + '; '.join(offdiff) + '. Locks are graded.')

win_ok = (W58['mae_official'] - W58['mae_shadow']) >= .25
pct = lambda s: int(s.split('-')[0]) / max(1, int(s.split('-')[0]) + int(s.split('-')[1]))
if W58['mae_shadow'] > W58['mae_official']:
 CALL = 'DROP'
elif win_ok and pct(W58['ats_shadow']) >= pct(W58['ats_official']) and pct(W58['gap8_shadow']) >= .5:
 CALL = 'PROMOTE'
else:
 CALL = 'KEEP TESTING'

shadow_k = dict(
 w16=pack(SW), cumulative_w5_w16=pack(SC), window_w5_w8=W58, tracking_window=SG['tracking_window'],
 not_graded=SG['not_graded'], sandmoney_pr5_backtest=SG.get('sandmoney_pr5_backtest'), flagged_sources=flags,
 source='grade_shadow_blend.mjs run in a temp git worktree (/workspace/nfl-postmortem-w16/gradetmp) with ESPN W16 finals and kick times patched into nfl-2026.json and closes from pull_closes.mjs --week 16 (16/16 match ESPN DK pickcenter).',
 call=f"{CALL} (window W5–W8: error {W58['mae_shadow']-W58['mae_official']:+.2f} vs official passes; ATS {W58['ats_shadow']} vs {W58['ats_official']} fails \"no worse\"; 8+ bucket {W58['gap8_shadow']} vs {W58['gap8_official']}). Post-window W16 shadow {SW['mae_shadow']} vs official {SW['mae_official']} ({SW['shadow_minus_official']:+.2f}), ATS {SW['ats_shadow']['record']} vs {SW['ats_official']['record']}; W5–W16 {SC['shadow_minus_official']:+.2f} at n={SC['n']}, ATS {SC['ats_shadow']['record']} vs {SC['ats_official']['record']}. Owner approval needed for any promotion.",
)

res_out = dict(
 week='2026-W16', pulled=PULLED, pulled_et=PULLED_ET,
 source='ESPN NFL scoreboard week=16 + ESPN summary DraftKings pickcenter (sportsbook of record)', n_games=n,
 games=[dict(game=r['game'], espn_id=r['espn_id'], window=r['window'], away=r['away'], home=r['home'],
   away_score=r['away_score'], home_score=r['home_score'], actual_home_margin=r['actual_home_margin'], status=r['status'],
   open_spread=r['espn_open_spread'], close_spread=r['close_spread'], open_total=r['open_total'], close_total=r['close_total'],
   turnovers=r['turnovers'], passing=r['passing']) for r in rows],
)
json.dump(res_out, open(f'{PUB}/postmortem/weeks/2026-W16-results.json','w'), indent=1)

byerr = sorted(rows, key=lambda r: r['model_abs_error'])
reconstructed = [r['game'] for r in rows if r.get('reconstructed')]
summary0 = dict(
 n_games=n, locks_available=n-len(reconstructed), reconstructed_games=reconstructed, not_graded=[],
 model_mae=M, official_rounded_mae=O, market_mae=K, shadow_mae=SW['mae_shadow'],
 model_minus_market=round(M-K,3), model_beat_market=beat, model_tied_market=sum(r['model_tied_market'] for r in rows),
 model_ats_at_close=ats_rec, model_signed_home=SIGN, market_signed_home=MSIGN,
 fav_frame_overprojection=FAV, market_fav_frame_overprojection=MFAV, home_record=home_rec,
 cumulative_model_mae_w1_w16=CUM_MODEL, cumulative_market_mae_w1_w16=CUM_MKT,
 cumulative_n_model=prev_m_n+n, cumulative_n_market=prev_k_n+n, lock_to_close_moves=mv_txt,
 thu_card_unconfirmed=dict(record=CARD_REC, pl=CARD_PL, spend=CARD_SPEND, note='Thursday card placement unconfirmed; card entries as recorded in lock files'),
)
doc = dict(
 week='2026-W16', season=2026, week_num=16, pulled=PULLED, pulled_et=PULLED_ET,
 sign_convention='spread: negative = home favored; projected_home_margin = -spread; actual_home_margin = home_score - away_score; signed_error = projected_home_margin - actual_home_margin',
 summary=summary0, best_five=[r['game'] for r in byerr[:5]], worst_five=[r['game'] for r in byerr[::-1][:5]],
 qb_notes=qbs, tickets_unconfirmed=tickets, watches=watches, ablation=ablation, candidate_changes=cands,
 findings=T, shadow_vs_official=shadow_k, rows=rows,
)
json.dump(doc, open(f'{PUB}/postmortem/weeks/2026-W16.json','w'), indent=1)

F['weeks_graded'].append('2026-W16')
F['updated'] = PULLED
def upd(k, **kw):
 if k in F['features']:
   F['features'][k].update(kw)
 else:
   raise KeyError(k)

upd('pff_ytd', label='Emerging signal (decrease candidate)', trend='Confirming; smaller W16 gain', notes=T['pff'])
upd('spread_compression', label='Emerging signal', trend='Confirming; smaller W16 gain', notes=T['shrink'])
upd('large_model_market_gap', label='Emerging signal', trend='Unchanged (no W16 cases)', notes=T['gap8'])
upd('injury', label='Insufficient evidence (for reducing weight)', trend='Reversed in W16; live full weight best this week', notes=T['inj'])
upd('ir_qb_experienced_backup', label='Insufficient evidence', trend='Weakened in W16', notes=T['qb'])
upd('non_qb_injury_clusters', label='Insufficient evidence', trend='Weakened in W16', notes=T['cluster'])
upd('qb1_roster_map', label='Insufficient evidence', trend='Monitor', notes=T['dup'])
upd('q_designation_035', label='Emerging signal (on prior)', trend='Stable', notes=T['q'])
upd('doubtful_full_out', label='Emerging signal', trend='Stable', notes=T['d'])
upd('hfa', label='Insufficient evidence', trend='Flat', notes=T['hfa'])
upd('mid_gap_value', label='Insufficient evidence', trend='W16 unfavorable', notes=T['mid'])
upd('shadow_dvoa_blend', label='Emerging signal (cumulative MAE edge, ATS lags)', trend=CALL,
 notes=f"W16 shadow {SW['mae_shadow']} vs official {SW['mae_official']} ({SW['shadow_minus_official']:+.2f}), ATS {SW['ats_shadow']['record']} vs {SW['ats_official']['record']}; W5–W16 {SC['mae_shadow']} vs {SC['mae_official']} ({SC['shadow_minus_official']:+.2f}, n={SC['n']}), ATS {SC['ats_shadow']['record']} vs {SC['ats_official']['record']}. {CALL}.")
upd('lock_coverage', label='Strong (process)', trend='Regressed: 2 games without locks', notes=T['lock']+f" Post-lock sensitivity MAE {PS['lock_mae']} vs {PS['postlock_mae']}.")
laymap={'fa':'fa','injury':'injury','pff_ytd':'pff_ytd','hfa':'hfa','prior':'prior','madden':'madden','pff':'pff','sos':'sos','prep':'prep','matchup_chips':'matchup','draft':'draft','return':'return','travel_sched':'travel'}
for fk,k in laymap.items():
 entry=dict(n=A['n_pool'],base_mae=A['base_pool'],drop_mae=A['drop'][k],drop_minus_base=round(A['drop'][k]-A['base_pool'],3))
 if k in X['features']['pool']:
   entry['pool']=X['features']['pool'][k]
   entry['w16']=X['features']['w16'][k]
 F['features'][fk]['ablation_w2_w16']=entry

ag=F['aggregate']
ag.update(
 model_mae_cumulative=CUM_MODEL, market_mae_cumulative_approx=CUM_MKT, model_n=prev_m_n+n, market_n=prev_k_n+n,
 model_mae_w16=M, official_rounded_mae_w16=O, market_mae_w16=K,
 model_games_w16=[r['game'] for r in rows], model_abs_errors_w16={r['game']:r['model_abs_error'] for r in rows},
 model_beat_market_w16=beat, extreme_gap_beat_w16='0/0',
 extreme_gap_beat_cum_w2_w16=f"{PG['8+']['beat']}/{PG['8+']['n']}", mid_gap_beat_cum_w2_w16=f"{PG['3-8']['beat']}/{PG['3-8']['n']}",
 fav_frame_overprojection_w16=FAV, fav_frame_overprojection_w2_w16=A['fav_overproj_pool'],
 model_signed_error_home_w16=SIGN, model_ats_at_close_w16=ats_rec,
 light_ablation_w2_w16=dict(n=A['n_pool'],base=A['base_pool'],mkt=A['mkt_pool'],drop_pff_ytd=A['drop']['pff_ytd'],
   drop_prior=A['drop']['prior'],drop_injury=A['drop']['injury'],whole_0_6=A['whole_pool']['0.6'],injury_0_5=A['injury_scale']['x0.5']['pool']),
)
json.dump(F,open(f'{PUB}/postmortem/cumulative/features.json','w'),indent=2)

iv_games=[]
for r in rows:
 inj=r['feature_stack']['layers_home_minus_away'].get('injury',0) or 0
 e1=r['model_abs_error']
 e0=round(abs(-r['model_home_spread']-inj-r['actual_home_margin']),2)
 e05=round(abs(-r['model_home_spread']-.5*inj-r['actual_home_margin']),2)
 iv_games.append(dict(game=r['game'],window=r['window'],reconstructed=r.get('reconstructed',False),actual_home_margin=r['actual_home_margin'],
  model_home_spread=r['model_home_spread'],close_spread=r['close_spread'],injury_home_minus_away=inj,
  abs_err_with=e1,abs_err_without=e0,abs_err_half=e05,helped=e1<e0,delta_err_removing=round(e0-e1,2),qb_note=qbs[r['game']]))

def group_text(d):
 return '; '.join(f"{k}: {v['points']:.2f} pts across {v['players']} players, helped {v['helped']}/{v['nonzero']} games (MAE {v['mae_with']:.3f} with vs {v['mae_without']:.3f} without)" for k,v in d.items())
position_read=('Position groups (player points recomputed from each lock-time git commit; each group removed separately): '+group_text(X['positions'])+'. '
 'These are one-week, correlated comparisons. No positional baseline edits.')
iv=dict(
 week='2026-W16',pulled=PULLED,pulled_et=PULLED_ET,n_games=n,
 summary=dict(
  helped_live=f"{A['inj_w16']['helped']}/{n}",helped_shrunk=f"{A['w16_helped_shrunk']}/{n}",
  mae_with=M,mae_without=A['w16drop']['injury'],mae_half=A['injury_scale']['x0.5']['w16'],
  pool_w2_w16_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",pool_mae_with=A['base_pool'],pool_mae_without=A['drop']['injury'],pool_mae_half=A['injury_scale']['x0.5']['pool'],
  big_terms_w16=f"{big_helped}/{len(big)} ("+'; '.join(f"{g} {i:+.2f} {'helped' if d>0 else 'hurt'}" for _,g,i,d in big)+")",
  big_terms_pool=f"{big_pool_helped}/{big_pool_n}",
  backup_qb_sides_vs_close_w16=f"{qb_cover.count('W')}/{len(qb)} ("+', '.join(f"{q['team']} {q['cover_vs_close']}" for q in qb)+")",
  backup_qb_sides_vs_close_w3_w16=backup_cum,
  q_nonol_played_w16=f"{q_played}/{len(q_nonol)} ({round(100*q_played/len(q_nonol))}%)",
  q_nonol_played_w6_w16=f"{cum_q_played}/{cum_q_n} ({round(100*cum_q_played/cum_q_n)}%)",
  q_all_w16=X['q_all'],
  doubtful_out_w16=f"{d_out}/{len(d_nonol)} non-OL ({d_all_out}/{len(d_all)} all)",
  doubtful_out_cum=f"{cum_d_out}/{cum_d_n}",
  w11_rules=dict(drop_half_fired=A['inj_w16']['helped']/A['inj_w16']['n']>=.6,confirm_half_fired=(M-A['injury_scale']['x0.5']['w16'])>=.1),
 ),
 qb_cases=[dict(team=q['team'],game=q['game'],qb=', '.join(q['missing'])+' → '+', '.join(q['passing'] or []),term=q['term'],
                result=f"Actual home margin {q['actual_home_margin']:+d}; QB term {'helped' if q['delta_err_removing']>0 else 'hurt'} by {abs(q['delta_err_removing']):.2f}; team vs close {q['cover_vs_close']}.") for q in qb],
 ir_cluster_cases=clusters,
 position_groups=X['positions'],status_groups=X['statuses'],multiple_qb1=X['multiple_qb1'],
 player_detail_note='Player points recomputed from the git commit at each lock (GB@CHI and BUF@DEN: a1f2b6d); team totals match the locked injury terms. Group removals ignore the BAL −6.00 team cap (uncapped sum −6.13), a 0.13-point difference.',
 position_read=position_read,games=iv_games,
)
json.dump(iv,open(f'{PUB}/injury-valuation/weeks/2026-W16.json','w'),indent=1)

P=json.load(open(f'{PUB}/injury-valuation/positional-values.json'))
P['last_postmortem_review']=dict(week='2026-W16',reviewed=PULLED,historical_adjustments_written=False,
 note=f"No baseline edits. {T['inj']} QB absences helped {qb_help}/{len(qb)}; BAL and NE each had two priced QB1 rows, which is a tagging issue rather than a baseline issue. "
 f"Non-QB IR clusters reduced error in {cl_help}/{len(clusters)} team cases. {T['q']} {T['d']}")
json.dump(P,open(f'{PUB}/injury-valuation/positional-values.json','w'),indent=2)

summary=dict(pulled=PULLED,pulled_et=PULLED_ET,n=n,M=M,O=O,K=K,beat=beat,ats_rec=ats_rec,
 CUM_MODEL=CUM_MODEL,CUM_MKT=CUM_MKT,cum_m_n=prev_m_n+n,cum_k_n=prev_k_n+n,
 FAV=FAV,MFAV=MFAV,SIGN=SIGN,MSIGN=MSIGN,CARD_PL=CARD_PL,mv_txt=mv_txt,
 q_played=q_played,q_n=len(q_nonol),cum_q_played=cum_q_played,cum_q_n=cum_q_n,
 d_n=len(d_nonol),d_all=len(d_all),cum_d_n=cum_d_n,big_pool_helped=big_pool_helped,big_pool_n=big_pool_n)
json.dump(summary,open(f'{W}/w16_summary.json','w'),indent=1)
print('WRITE_2026_W16 DONE:',json.dumps(summary))
