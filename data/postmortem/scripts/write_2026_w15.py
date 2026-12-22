#!/usr/bin/env python3
"""Write 2026-W15 postmortem artifacts into the publish repo (data/), adapted from write_2026_w14.py.
Inputs: /workspace/nfl-postmortem-w15/{w15_rows,w15_abl,w15_q}.json and the temp-worktree shadow grades
(/workspace/nfl-postmortem-w15/gradetmp: ESPN W15 finals patched into nfl-2026.json + pull_closes.mjs --week 15)."""
import json, os, shutil, statistics as st

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PUB = REPO
W = '/workspace/nfl-postmortem-w15'

shutil.copyfile(f'{W}/gradetmp/data/closes/2026-w15.json', f'{PUB}/closes/2026-w15.json')
shutil.copyfile(f'{W}/gradetmp/data/model/shadow-dvoa-blend-grades-2026.json', f'{PUB}/model/shadow-dvoa-blend-grades-2026.json')

D = json.load(open(f'{W}/w15_rows.json'))
rows = D['rows']
PULLED = D['pulled']
PULLED_ET = D['pulled_et']
A = json.load(open(f'{W}/w15_abl.json'))
Q = json.load(open(f'{W}/w15_q.json'))
SG = json.load(open(f'{PUB}/model/shadow-dvoa-blend-grades-2026.json'))
SW = [w for w in SG['by_week'] if w['week'] == 15][0]
SC = SG['cumulative']
SGG = {g['game_id']: g for g in SG['games'] if g['week'] == 15}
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
if '2026-W15' in F['weeks_graded']:
    prev_m_n -= n; prev_k_n -= n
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
GB = A['gap_w15']
PG = A['gap_pool_w2_w15_locked']

qbs = {
    'SF@LAC': 'TNF: SF Purdy 24/33 (2 TO); LAC Herbert 29/45 (2 TO). SF won 31–21.',
    'SEA@PHI': 'SAT: PHI Joe Milton III 16/24 + Tanner McKee 2/6 (Hurts IR; 1 TO); SEA Darnold 21/28 (0 TO). SEA won 25–17.',
    'CHI@BUF': 'SAT: CHI Caleb Williams 26/36 (0 TO); BUF Allen 17/28 (1 TO). BUF won 34–28.',
    'ATL@WSH': 'ATL Andy Dalton 24/37 (Penix IR; 2 TO); WSH Daniels 15/22 + Mariota 1/2 (3 TO). ATL won 22–21.',
    'BAL@PIT': 'BAL Jacoby Brissett 23/37 (Lamar IR; 1 TO); PIT Mason Rudolph 26/43 (2 TO). Tied 13–13.',
    'CIN@CAR': 'CIN Burrow 22/37 + Flacco 1/3 (1 TO); CAR Young 23/31 (0 TO). CAR won 45–20.',
    'CLE@NYG': 'CLE Shedeur Sanders 15/25 (3 TO); NYG J.J. McCarthy 11/18 (Dart IR; 0 TO). NYG won 21–13.',
    'IND@TEN': 'IND Richardson 18/32 (1 TO); TEN Cam Ward 25/37 (0 TO). TEN won 20–14.',
    'JAX@HOU': 'JAX Quinn Ewers 11/23 (Lawrence OUT; 1 TO); HOU Stroud 27/45 (3 TO). JAX won 16–10.',
    'MIA@GB': 'MIA Malik Willis 9/15 (Q at lock, played; 0 TO); GB Love 21/31 (0 TO). GB won 28–7.',
    'NO@TB': 'NO Spencer Rattler 24/35 (Shough OUT; 1 TO); TB Mayfield 17/34 (5 TO). NO won 32–20.',
    'NYJ@ARI': 'NYJ Geno Smith 18/23 + Klubnik 2/2 (3 TO); ARI Carson Beck 13/22 + Kedon Slovis 7/17 (3 TO). NYJ won 35–14.',
    'DAL@LAR': 'DAL Prescott 15/25 (1 TO); LAR Stafford 24/28 (0 TO). LAR won 30–23.',
    'DEN@LV': 'DEN Nix 30/42 (2 TO); LV Fernando Mendoza 17/24 (1 TO). DEN won 31–30.',
    'DET@MIN': 'SNF: DET Goff 19/26 (0 TO); MIN Cousins 35/44 (2 TO). DET won 27–24.',
    'NE@KC': 'MNF: NE Tommy DeVito 23/36 (Maye OUT; 1 TO); KC Mahomes 13/27 (0 TO). NE won 23–20.',
}

tickets = [
    dict(game='SEA@PHI', side='SEA -10.5', odds=-112, stake=75, book='BetRivers', close_spread=11.5, result='L', pl=-75.0, note='SEA won by 8 (25–17); placement unconfirmed'),
    dict(game='NO@TB', side='TB -6.5', odds=-108, stake=150, book='MGM', close_spread=-6.5, result='L', pl=-150.0, note='NO won 32–20 (TB 5 TO); placement unconfirmed'),
    dict(game='ATL@WSH', side='WSH -5.5', odds=-107, stake=150, book='BetRivers', close_spread=-5.5, result='L', pl=-150.0, note='ATL won 22–21 (WSH 3 TO); placement unconfirmed'),
    dict(game='CIN@CAR', side='CIN -3.5', odds=-109, stake=75, book='CZR', close_spread=3.5, result='L', pl=-75.0, note='CAR won 45–20; placement unconfirmed'),
    dict(game='DAL@LAR', side='LAR -3.5', odds=-102, stake=75, book='DK', close_spread=-3.5, result='W', pl=round(75 * 100 / 102, 2), note='LAR won 30–23 (+7); placement unconfirmed'),
    dict(game='DEN@LV', side='DEN -7', odds=-108, stake=75, book='MGM', close_spread=6.5, result='L', pl=-75.0, note='DEN won by 1 (31–30); placement unconfirmed'),
]
CARD_PL = round(sum(t['pl'] for t in tickets), 2)
watches = [
    dict(game='CLE@NYG', call='dog WATCH CLE +3 (-115)', close=-2.5, result='NYG won 21–13 → would have lost'),
    dict(game='JAX@HOU', call='dog WATCH JAX +3 only if Lawrence cleared (killed Fri when Lawrence OUT)', close=-3.5, result='JAX won 16–10 outright with Ewers'),
    dict(game='DET@MIN', call='SNF dog WATCH DET +4.5 (-108)', close=-3.5, result='DET won 27–24 outright → would have won'),
    dict(game='BAL@PIT', call='PASS (gap +9.77 too wide; Fri unbet fav edge PIT -2.5)', close=-2.5, result='Tied 13–13 → pass correct'),
    dict(game='MIA@GB', call='PASS (big-fav bias)', close=-13.5, result='GB won 28–7 (+21) → GB would have covered'),
    dict(game='NYJ@ARI', call='PASS (B$ -8.5 vs shadow -4.3)', close=4.5, result='NYJ won 35–14 (+21) → NYJ would have covered'),
    dict(game='SF@LAC', call='TNF PASS', close=9.5, result='SF won 31–21 (+10) → SF -9.5 would have covered'),
    dict(game='NE@KC', call='MNF PASS', close=-11.5, result='NE won 23–20 outright → pass correct'),
]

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
PS = A['postlock_sensitivity_w15']

ablation = {
    'scope': 'W2–W15 locked games n=207 (W1 excluded: n=2; W12 DEN@PIT excluded: no lock/feature stack). W2–W12 rows read from the desk copy, W13–W14 from weeks/2026-W{13,14}.json, W15 from this run.',
    'base_model_mae': A['base_pool'],
    'market_mae': A['mkt_pool'],
    'drop_layer_mae': A['drop'],
    'half_layer_mae': A['half'],
    'w15_only_drop_mae': A['w15drop'],
    'w15_base': A['base_w15'],
    'w15_market': A['mkt_w15'],
    'whole_model_scale_ex_hfa_pool': A['whole_pool'],
    'whole_model_scale_ex_hfa_w15': A['whole_w15'],
    'whole_model_scale_ex_hfa_fit_w2_w14': A['whole_fit'],
    'grid_rating_x_pffytd': A['grid_rating_x_pffytd'],
    'out_of_sample_w15': dict(
        A['oos_w15'],
        base=A['base_w15'],
        market=A['mkt_w15'],
        note='Eleventh blind week. Standing shrink (rating 0.25x, pff_ytd 0): W15 8.839 vs live 9.576 (-0.74), third straight blind win; blind run -0.7, -2.3, -2.1, -0.8, +3.6, +2.6, +1.7, +0.5, -0.7, -0.8, -0.7 (net +0.3 against). Fit-best grid 1.0/0 (pff_ytd 0): blind 8.925 (-0.65), fourth straight blind win. Fit-best whole-model 0.6x won blind (8.225, -1.35 — even beating the 8.438 close!), fourth straight.',
    ),
    'injury_scale_fit_vs_blind_w15': A['injury_scale'],
    'injury_helped_by_week': A['inj_helped_by_week'],
    'injury_live': dict(
        w15_helped=f"{A['inj_w15']['helped']}/{A['inj_w15']['n']}",
        pool_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",
        big_terms_ge_1_5_helped_pool=f"{big_pool_helped}/{big_pool_n}",
        w15_big_terms=A['inj_w15']['big_terms'],
    ),
    'injury_under_shrunk_base': dict(A['shrunk'], w15_helped_shrunk=f"{A['w15_helped_shrunk']}/16"),
    'hfa_scan': A['hfa_scan'],
    'gap_buckets_w15': GB,
    'gap_buckets_w2_w15_locked': PG,
    'home_margin_nonneutral_w2_w15': A['home_margin_nonneutral'],
    'home_w15': A['home_w15'],
    'fav_overproj_w15': FAV,
    'mkt_fav_overproj_w15': MFAV,
    'fav_overproj_w2_w15': A['fav_overproj_pool'],
    'mean_abs_model_vs_close': dict(w15=(A['mean_abs_model_w15'], A['mean_abs_close_w15']), pool=(A['mean_abs_model_pool'], A['mean_abs_close_pool'])),
    'postlock_refreeze_sensitivity': PS,
    'caveat': 'Descriptive. Layers correlated; single drops overstate each. Sandmoney decides weights, Brett approves.',
}

OL = ('LT', 'RT', 'LG', 'RG', 'C', 'OT', 'OG', 'OL', 'G', 'T')
q_nonol = [o for o in Q if o['status'] == 'QUESTIONABLE' and (o['impact'] or 0) >= 0.2 and o['pos'] not in OL]
q_played = sum(o['box_stats'] for o in q_nonol)
d_all = [o for o in Q if o['status'] == 'DOUBTFUL']
d_nonol = [o for o in d_all if (o['impact'] or 0) >= 0.2 and o['pos'] not in OL]
cum_q_played = 200 + q_played
cum_q_n = 300 + len(q_nonol)
cum_d_n = 40 + len(d_nonol)

cands = [
    dict(feature='pff_ytd', bucket='Decrease / Remove candidate (Sandmoney priority #1)', confidence='Strong signal', n=A['n_pool'],
         evidence=f"Drop improves pool W2–W15 from {A['base_pool']} to {A['drop']['pff_ytd']} (−{round(A['base_pool']-A['drop']['pff_ytd'],3)}); W15 drop {A['base_w15']}→{A['w15drop']['pff_ytd']} (−{round(A['base_w15']-A['w15drop']['pff_ytd'],3)}), fourth straight blind win. Collinear with 2026 rating (prior).",
         confirm_if='Sandmoney 2021–25 backtest confirms incremental value <= 0', falsify_if='backtest shows positive out-of-sample MAE gain'),
    dict(feature='Whole-model spread compression (0.6× ex-HFA)', bucket='Decrease spread amplitude (Sandmoney priority #2)', confidence='Strong signal', n=A['n_pool'],
         evidence=f"Fav-frame overprojection W15 +{FAV} (market +{MFAV}); pool +{A['fav_overproj_pool']}. Blind 0.6× won fourth straight week: W15 {A['whole_w15']['0.6']} vs live {A['base_w15']} (−1.35, beating DK close {A['mkt_w15']}!); pool {A['whole_pool']['0.6']} vs {A['base_pool']}.",
         confirm_if='Sandmoney replay confirms optimal scale ~0.55–0.65', falsify_if='unshrunk beats 0.6× over multi-season replay'),
    dict(feature='Large gaps (8+ pts vs close)', bucket='Monitor / cap or pass filter', confidence='Strong signal', n=PG['8+']['n'],
         evidence=f"W15 0/1 (BAL@PIT +9.77, tied 13–13, ae 12.27 vs close 2.50). Pool W2–W15 {PG['8+']['beat']}/{PG['8+']['n']} beat close; model MAE {PG['8+']['model_mae']} vs market {PG['8+']['mkt_mae']}.",
         confirm_if='continues <30% beat rate', falsify_if='wins >=4 of next 6'),
    dict(feature='Injury team term (0.5× scale)', bucket='Decrease candidate (Sandmoney priority #3)', confidence='Emerging signal', n=A['inj_pool']['n'],
         evidence=f"W15 helped 8/16 (50%), MAE {A['base_w15']} with vs {A['w15drop']['injury']} without (−0.38); blind 0.5× {A['injury_scale']['x0.5']['w15']} beat live by 0.19 — SECOND consecutive week the W11 confirm half (>=0.10) fired! Pool W2–W15 {A['inj_pool']['helped']}/{A['inj_pool']['n']} (49%), {A['base_pool']} with vs {A['drop']['injury']} without (0.5× {A['injury_scale']['x0.5']['pool']}). Big terms >=1.5: 2/6 W15, {big_pool_helped}/{big_pool_n} pool.",
         confirm_if='Sandmoney 2021–25 replay beats live by >=0.1/game', falsify_if='a week helps >=60% live'),
    dict(feature='QB-absence decay by backup track record', bucket='Modify candidate (Sandmoney)', confidence='Emerging signal', n=16,
         evidence='W15 0/6 non-neutral QB-out terms helped (BAL Brissett −3.81 [4th straight BAL overshoot!], SEA@PHI −2.01, NE DeVito −1.35, NO Rattler −0.56, CLE@NYG −0.53, JAX Ewers −0.41; ATL Dalton neutral +0.04). Backup QB sides went 7/8 ATS vs close (29/52 W3–W15). Since W11: 13 hurt, 2 helped, 2 neutral.',
         confirm_if='Sandmoney replay beats live by >=0.3/game on QB-out games with >=2 backup starts', falsify_if='next 3 such games go the term way'),
    dict(feature='Season-long IR clusters (double count with 2026 rating)', bucket='Monitor / investigate IR-in-rating flag', confidence='Emerging signal', n=4,
         evidence='W15 both big non-QB IR clusters hurt: DET (Sewell/Campbell/Hutchinson IR, term +3.60 toward MIN, DET won 27–24) and CAR (Evans/Moton IR + Lloyd OUT, term −2.58 toward CIN, CAR won 45–20). Now 4/4 hurt across W14–W15 (LAC, CAR W14, CAR W15, DET W15).',
         confirm_if='>=4 of 6 post-W14 season-long IR clusters >=1.5 pts hurt (currently 2/2)', falsify_if='next 3 clusters help'),
    dict(feature='HFA (2.0 pts)', bucket='Unchanged / Monitor', confidence='Insufficient evidence', n=A['home_margin_nonneutral']['n'],
         evidence=f"W15 home teams 7–8–1 (mean margin {A['home_w15']['mean']:+.2f}); W2–W15 non-neutral home margin {A['home_margin_nonneutral']['mean']:+.2f} (n={A['home_margin_nonneutral']['n']}). Pool HFA scan flat: 1.5 ({A['hfa_scan']['h1.5']['pool']}) vs 2.0 ({A['hfa_scan']['h2']['pool']}) vs 0 ({A['hfa_scan']['h0']['pool']}).",
         confirm_if='multi-season replay separates 1.5 vs 2.0', falsify_if='remains within 0.02 MAE'),
    dict(feature='Mid gaps (3–8)', bucket='Monitor (no lean)', confidence='Insufficient evidence', n=PG['3-8']['n'],
         evidence=f"W15 {GB['3-8']['beat']}/{GB['3-8']['n']} ({GB['3-8']['model_mae']} vs {GB['3-8']['mkt_mae']}: DAL@LAR, JAX@HOU, NYJ@ARI validated; SF@LAC, ATL@WSH, CLE@NYG, IND@TEN falsified). Pool {PG['3-8']['beat']}/{PG['3-8']['n']} ({PG['3-8']['model_mae']} vs {PG['3-8']['mkt_mae']}).",
         confirm_if='>55% over next 20', falsify_if='<=45% at n>=100'),
    dict(feature='Q designations (0.35)', bucket='Unchanged (on prior)', confidence='Emerging signal (well-calibrated)', n=cum_q_n,
         evidence=f"W15 non-OL Q rows impact >=0.2: {q_played}/{len(q_nonol)} ({round(100*q_played/len(q_nonol))}%) with box stats vs 65% implied. MIA QB Willis Q (1.5×0.35) played (9/15). W6–W15 {cum_q_played}/{cum_q_n} ({round(100*cum_q_played/cum_q_n)}%).",
         confirm_if='stays 60–70%', falsify_if='>75% pooled'),
    dict(feature='Doubtful = 1.0', bucket='Unchanged (supported)', confidence='Emerging signal', n=cum_d_n,
         evidence=f"W15 {len(d_nonol)}/{len(d_nonol)} non-OL Doubtful rows (all {len(d_all)}/{len(d_all)}) had no box stats (CAR Waller, MIA Trader). Cumulative {cum_d_n}/{cum_d_n} (W4, W6–W15).",
         confirm_if='', falsify_if='a Doubtful starter plays'),
    dict(feature='All numeric weights / positional baselines', bucket='Unchanged', confidence='Strong (process)', n=prev_m_n + n,
         evidence="No live edits. Changes route through Sandmoney with Brett's approval.", confirm_if='', falsify_if=''),
]

shadow_k = dict(
    w15=dict(
        n=SW['n'], mae_shadow=SW['mae_shadow'], mae_official=SW['mae_official'], mae_close=SW['mae_close'],
        shadow_minus_official=SW['shadow_minus_official'], ats_shadow=SW['ats_shadow']['record'], ats_official=SW['ats_official']['record'],
        by_gap_shadow=SW['by_gap_shadow'], by_gap_official=SW['by_gap_official'], sides_differ=SW['sides_differ'],
        shadow_closer=SW.get('shadow_closer_to_result'),
    ),
    cumulative_w5_w15=dict(
        n=SC['n'], mae_shadow=SC['mae_shadow'], mae_official=SC['mae_official'], mae_close=SC['mae_close'],
        shadow_minus_official=SC['shadow_minus_official'], ats_shadow=SC['ats_shadow']['record'], ats_official=SC['ats_official']['record'],
        by_gap_shadow=SC['by_gap_shadow'], by_gap_official=SC['by_gap_official'],
        sides_differ=dict(n=SC['sides_differ']['n'], shadow_record=SC['sides_differ']['shadow_record'], games=SC['sides_differ']['games']),
        shadow_closer=SC.get('shadow_closer_to_result'),
    ),
    window_w5_w8=W58,
    tracking_window=SG['tracking_window'],
    not_graded=SG['not_graded'],
    sandmoney_pr5_backtest=SG.get('sandmoney_pr5_backtest'),
    flagged_sources=[
        'Shadow uses the last pre-kick bs-line-history version; for IND@TEN (official 1 vs lock 0.5) the Sun 10:50 AM ET snapshot moved after the 7:47 AM lock file.',
    ],
    source='grade_shadow_blend.mjs run in a temp git worktree (/workspace/nfl-postmortem-w15/gradetmp) with ESPN W15 finals patched into nfl-2026.json and closes from pull_closes.mjs --week 15 (16/16 match ESPN DK pickcenter).',
    call=f"KEEP TESTING (window W5–W8: error −0.88 vs official passes; ATS 16-36-5 vs 21-34-2 fails \"no worse\"; 8+ bucket 1-1 vs 3-7 not a loss). Post-window W15 shadow {SW['mae_shadow']} vs official {SW['mae_official']} ({SW['shadow_minus_official']:+.2f}), ATS {SW['ats_shadow']['record']} vs {SW['ats_official']['record']}; W5–W15 {SC['shadow_minus_official']:+.2f} at n={SC['n']}, ATS {SC['ats_shadow']['record']} vs {SC['ats_official']['record']}. Owner approval needed for any promotion.",
)

res_out = dict(
    week='2026-W15', pulled=PULLED, pulled_et=PULLED_ET,
    source='ESPN NFL scoreboard week=15 + ESPN summary DraftKings pickcenter (sportsbook of record)',
    n_games=n,
    games=[dict(
        game=r['game'], espn_id=r['espn_id'], window=r['window'],
        away=r['away'], home=r['home'], away_score=r['away_score'], home_score=r['home_score'],
        actual_home_margin=r['actual_home_margin'], status=r['status'],
        open_spread=r['espn_open_spread'], close_spread=r['close_spread'],
        open_total=r['open_total'], close_total=r['close_total'],
        turnovers=r['turnovers'], passing=r['passing'],
    ) for r in rows],
)
json.dump(res_out, open(f'{PUB}/postmortem/weeks/2026-W15-results.json', 'w'), indent=1)

w15_doc = dict(
    week='2026-W15', season=2026, week_num=15, pulled=PULLED, pulled_et=PULLED_ET,
    sign_convention='spread: negative = home favored; projected_home_margin = -spread; actual_home_margin = home_score - away_score; signed_error = projected_home_margin - actual_home_margin',
    summary=dict(
        n_games=n, locks_available=n,
        model_mae=M, official_rounded_mae=O, market_mae=K, shadow_mae=SW['mae_shadow'],
        model_minus_market=round(M - K, 3),
        model_beat_market=beat, model_tied_market=0,
        model_ats_at_close=ats_rec,
        model_signed_home=SIGN, market_signed_home=MSIGN,
        fav_frame_overprojection=FAV, market_fav_frame_overprojection=MFAV,
        home_record=f"{A['home_w15']['wins']}-{n - A['home_w15']['wins'] - A['home_w15']['ties']}-{A['home_w15']['ties']}",
        cumulative_model_mae_w1_w15=CUM_MODEL, cumulative_market_mae_w1_w15=CUM_MKT,
        cumulative_n_model=prev_m_n + n, cumulative_n_market=prev_k_n + n,
        lock_to_close_moves=mv_txt,
        thu_card_unconfirmed=dict(record='1-5-0', pl=CARD_PL, spend=600, note='Thursday card placement unconfirmed'),
    ),
    best_five=['DAL@LAR', 'CHI@BUF', 'JAX@HOU', 'DET@MIN', 'MIA@GB'],
    worst_five=['CIN@CAR', 'NO@TB', 'BAL@PIT', 'NE@KC', 'ATL@WSH'],
    qb_notes=qbs,
    tickets_unconfirmed=tickets,
    watches=watches,
    ablation=ablation,
    candidate_changes=cands,
    shadow_vs_official=shadow_k,
    rows=rows,
)
json.dump(w15_doc, open(f'{PUB}/postmortem/weeks/2026-W15.json', 'w'), indent=1)

if '2026-W15' not in F['weeks_graded']:
    F['weeks_graded'].append('2026-W15')
F['updated'] = PULLED

def upd(k, **kw):
    if k in F['features']:
        F['features'][k].update(kw)

upd('pff_ytd', label='Strong signal (decrease/remove candidate)', trend='Confirming',
    notes=f"W15 drop 9.576→8.925 (−0.65), fourth straight blind win; W2–W15 pool 10.049→9.563 (−0.49, n={A['n_pool']}). Sandmoney priority #1.")
upd('spread_compression', label='Strong signal', trend='Confirming',
    notes=f"W15 blind 0.6× 8.225 vs live 9.576 (−1.35, beat 8.438 close!), fourth straight blind win; W2–W15 pool 9.579 vs 10.049. Fav overproj W15 +{FAV} / pool +{A['fav_overproj_pool']}.")
upd('large_model_market_gap', label='Strong signal', trend='Confirming',
    notes=f"W15 0/1 (BAL@PIT +9.77, tied 13–13). W2–W15 {PG['8+']['beat']}/{PG['8+']['n']} beat close; model MAE {PG['8+']['model_mae']} vs close {PG['8+']['mkt_mae']}.")
upd('injury', label='Emerging signal (over-weighted team term)', trend='Confirming 0.5×',
    notes=f"W15 8/16 helped (9.576 with vs 9.201 without); blind 0.5× 9.388 beat live by 0.19 — second straight confirm-half fire. Pool W2–W15 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']} vs {A['drop']['injury']}.")
upd('ir_qb_experienced_backup', label='Emerging signal', trend='Strengthening',
    notes='W15 0/6 non-neutral QB-out terms helped (BAL Brissett −3.81 4th straight, PHI −2.01, NE DeVito −1.35, NO Rattler −0.56, NYG McCarthy −0.53, JAX Ewers −0.41; ATL Dalton neutral). Backup sides 7/8 ATS vs close (29/52 W3–W15).')
upd('non_qb_injury_clusters', label='Emerging signal (possible IR double count)', trend='Strengthening',
    notes='W15 DET IR cluster (+3.60) and CAR IR cluster (−2.58) both hurt; 4/4 hurt across W14–W15 (LAC, CAR×2, DET).')
upd('q_designation_035', label='Emerging signal (on prior)', trend='Stable',
    notes=f"W15 non-OL impact>=0.2: {q_played}/{len(q_nonol)} ({round(100*q_played/len(q_nonol))}%) played; W6–W15 {cum_q_played}/{cum_q_n} ({round(100*cum_q_played/cum_q_n)}%).")
upd('doubtful_full_out', label='Emerging signal', trend='Stable',
    notes=f"W15 0/{len(d_nonol)} non-OL Doubtful played (0/{len(d_all)} all); cumulative {cum_d_n}/{cum_d_n} out.")
upd('hfa', label='Insufficient evidence', trend='Flat',
    notes=f"W15 home 7–8–1 ({A['home_w15']['mean']:+.2f}); W2–W15 non-neutral {A['home_margin_nonneutral']['mean']:+.2f} (n={A['home_margin_nonneutral']['n']}). Scan flat 1.5 ({A['hfa_scan']['h1.5']['pool']}) vs 2.0 ({A['hfa_scan']['h2']['pool']}).")
upd('mid_gap_value', label='Insufficient evidence', trend='Flat',
    notes=f"W15 3–8 gap {GB['3-8']['beat']}/{GB['3-8']['n']}; pool {PG['3-8']['beat']}/{PG['3-8']['n']} ({PG['3-8']['model_mae']} vs {PG['3-8']['mkt_mae']}).")
upd('shadow_dvoa_blend', label='Emerging signal (MAE edge, ATS lags)', trend='KEEP TESTING',
    notes=f"W15 shadow {SW['mae_shadow']} vs official {SW['mae_official']} ({SW['shadow_minus_official']:+.2f}), ATS {SW['ats_shadow']['record']} vs {SW['ats_official']['record']}; W5–W15 {SC['mae_shadow']} vs {SC['mae_official']} ({SC['shadow_minus_official']:+.2f}, n={SC['n']}), ATS {SC['ats_shadow']['record']} vs {SC['ats_official']['record']}. KEEP TESTING.")
upd('lock_coverage', label='Strong (process)', trend='Stable',
    notes='W15 16/16 locked before kick; only IND@TEN moved between 7:47 AM Sun lock and pre-kick snapshot (sensitivity 9.576 vs 9.584).')

ag = F['aggregate']
ag.update(
    model_mae_cumulative=CUM_MODEL,
    market_mae_cumulative_approx=CUM_MKT,
    model_n=prev_m_n + n,
    market_n=prev_k_n + n,
    model_mae_w15=M,
    official_rounded_mae_w15=O,
    market_mae_w15=K,
    model_games_w15=[r['game'] for r in rows],
    model_abs_errors_w15={r['game']: r['model_abs_error'] for r in rows},
    model_beat_market_w15=beat,
    extreme_gap_beat_w15='0/1 (BAL@PIT)',
    extreme_gap_beat_cum_w2_w15=f"{PG['8+']['beat']}/{PG['8+']['n']}",
    mid_gap_beat_cum_w2_w15=f"{PG['3-8']['beat']}/{PG['3-8']['n']}",
    fav_frame_overprojection_w15=FAV,
    fav_frame_overprojection_w2_w15=A['fav_overproj_pool'],
    model_signed_error_home_w15=SIGN,
    model_ats_at_close_w15=ats_rec,
    light_ablation_w2_w15=dict(
        n=A['n_pool'], base=A['base_pool'], mkt=A['mkt_pool'],
        drop_pff_ytd=A['drop']['pff_ytd'], drop_prior=A['drop']['prior'], drop_injury=A['drop']['injury'],
        whole_0_6=A['whole_pool']['0.6'], injury_0_5=A['injury_scale']['x0.5']['pool'],
    ),
)
json.dump(F, open(f'{PUB}/postmortem/cumulative/features.json', 'w'), indent=2)

iv_games = []
for r in rows:
    inj = r['feature_stack']['layers_home_minus_away'].get('injury', 0) or 0
    e1 = r['model_abs_error']
    e0 = round(abs(-r['model_home_spread'] - inj - r['actual_home_margin']), 2)
    e05 = round(abs(-r['model_home_spread'] - 0.5 * inj - r['actual_home_margin']), 2)
    iv_games.append(dict(
        game=r['game'], window=r['window'], actual_home_margin=r['actual_home_margin'],
        model_home_spread=r['model_home_spread'], close_spread=r['close_spread'],
        injury_home_minus_away=inj, abs_err_with=e1, abs_err_without=e0, abs_err_half=e05,
        helped=e1 < e0, delta_err_removing=round(e0 - e1, 2), qb_note=qbs[r['game']],
    ))

iv = dict(
    week='2026-W15', pulled=PULLED, pulled_et=PULLED_ET,
    n_games=n,
    summary=dict(
        helped_live=f"{A['inj_w15']['helped']}/{n}",
        helped_shrunk=f"{A['w15_helped_shrunk']}/{n}",
        mae_with=A['base_w15'], mae_without=A['w15drop']['injury'], mae_half=A['injury_scale']['x0.5']['w15'],
        pool_w2_w15_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",
        pool_mae_with=A['base_pool'], pool_mae_without=A['drop']['injury'], pool_mae_half=A['injury_scale']['x0.5']['pool'],
        big_terms_w15='2/6 (CHI@BUF +1.79, DAL@LAR −2.90 helped; BAL@PIT +3.81, DET@MIN +3.60, CIN@CAR −2.58, SEA@PHI −2.01 hurt)',
        big_terms_pool=f"{big_pool_helped}/{big_pool_n}",
        backup_qb_sides_vs_close_w15='7/8 (PHI, ATL, BAL, NYG, JAX, NO, NE covered; PIT Rudolph did not)',
        backup_qb_sides_vs_close_w3_w15='29/52',
        q_nonol_played_w15=f"{q_played}/{len(q_nonol)} ({round(100*q_played/len(q_nonol))}%)",
        q_nonol_played_w6_w15=f"{cum_q_played}/{cum_q_n} ({round(100*cum_q_played/cum_q_n)}%)",
        doubtful_out_w15=f"{len(d_nonol)}/{len(d_nonol)} non-OL ({len(d_all)}/{len(d_all)} all)",
        doubtful_out_cum=f"{cum_d_n}/{cum_d_n}",
    ),
    qb_cases=[
        dict(team='BAL', game='BAL@PIT', qb='Lamar Jackson IR (1.5) → Jacoby Brissett (23/37)', term=+3.81, result='Tied 13–13; hurt 3.81 (4th straight BAL/Brissett overshoot: W11, W12, W14, W15).'),
        dict(team='PHI', game='SEA@PHI', qb='Jalen Hurts IR (1.0) → Joe Milton III (16/24) + Tanner McKee (2/6)', term=-2.01, result='SEA won 25–17 (+8); PHI covered +11.5; hurt 2.01.'),
        dict(team='NE', game='NE@KC', qb='Drake Maye OUT (1.5) → Tommy DeVito (23/36)', term=+1.35, result='NE won 23–20 outright; hurt 1.35 (though B$ beat close by 2.32).'),
        dict(team='NO', game='NO@TB', qb='Tyler Shough OUT (0.75) → Spencer Rattler (24/35)', term=+0.56, result='NO won 32–20 (TB 5 TO); hurt 0.56.'),
        dict(team='NYG', game='CLE@NYG', qb='Jaxson Dart IR (0.5) → J.J. McCarthy (11/18)', term=-0.53, result='NYG won 21–13; hurt 0.53.'),
        dict(team='JAX', game='JAX@HOU', qb='Trevor Lawrence OUT (1.5) → Quinn Ewers (11/23)', term=+0.41, result='JAX won 16–10 (HOU 3 TO); hurt 0.41 (though B$ beat close by 5.58).'),
        dict(team='ATL', game='ATL@WSH', qb='Michael Penix Jr. IR (1.5) → Andy Dalton (24/37)', term=-0.04, result='ATL won 22–21; nearly net zero vs WSH IRs (neutral +0.04).'),
        dict(team='MIA', game='MIA@GB', qb='Malik Willis Q (1.5×0.35=0.52) → played (9/15)', term=+1.32, result='GB won 28–7; helped 1.32.'),
    ],
    ir_cluster_cases=[
        dict(game='DET@MIN', term=+3.60, note='DET season-long IR cluster (Sewell, Campbell, Hutchinson) vs MIN Van Ginkel. DET won 27–24; hurt 3.60.'),
        dict(game='CIN@CAR', term=-2.58, note='CAR IR/OUT cluster (Evans, Moton IR; Lloyd OUT) vs clean CIN. CAR won 45–20; hurt 2.58 (2nd straight CAR IR miss).'),
        dict(game='DAL@LAR', term=-2.90, note='LAR IR cluster (Nacua, McClendon, Ford) vs clean DAL. LAR won 30–23 (+7); helped 2.90 (brought model from −11.79 to −8.89).'),
    ],
    position_read='QB-absence terms went 0/6 on non-neutral games (BAL Brissett 4th straight overshoot, PHI, NE DeVito, NO Rattler, NYG McCarthy, JAX Ewers; ATL Dalton neutral). Backup QB sides went 7/8 ATS vs close (29/52 W3–W15). Non-QB season-long IR clusters hurt twice more (DET +3.60, CAR −2.58; 4/4 hurt W14–W15), while LAR IR (−2.90) helped by trimming an over-projected LAR favorite. Blind 0.5× beat live by 0.19 — second straight week the confirm half fired. Q 0.35 landed right on prior (63% W15; 66% W6–W15); Doubtful 1.0 stays 100% (42/42). No positional baseline edits.',
    games=iv_games,
)
json.dump(iv, open(f'{PUB}/injury-valuation/weeks/2026-W15.json', 'w'), indent=1)

P = json.load(open(f'{PUB}/injury-valuation/positional-values.json'))
P['last_postmortem_review'] = dict(
    week='2026-W15', reviewed=PULLED, historical_adjustments_written=False,
    note=f"No baseline edits. Injury layer helped 8/16 (50%), MAE 9.576 with vs 9.201 without; blind 0.5× (9.388) beat live by 0.19 — second consecutive week the W11 confirm half fired; pool W2–W15 {A['inj_pool']['helped']}/{A['inj_pool']['n']} (49%), {A['base_pool']} with vs {A['drop']['injury']} without (0.5× {A['injury_scale']['x0.5']['pool']}). QB-absence terms 0/6 non-neutral (BAL Brissett 4th straight overshoot, PHI, NE, NO, NYG, JAX); backup sides 7/8 vs close (29/52 W3–W15): replacement quality / decay, not QB1 baseline. Season-long IR clusters (DET, CAR) hurt again (4/4 W14–W15; LAR IR helped). Q 0.35 W6–W15 {round(100*cum_q_played/cum_q_n)}% (W15 {round(100*q_played/len(q_nonol))}%); Doubtful 1.0 {cum_d_n}/{cum_d_n}.",
)
json.dump(P, open(f'{PUB}/injury-valuation/positional-values.json', 'w'), indent=2)

summary = dict(
    pulled=PULLED, pulled_et=PULLED_ET, n=n, M=M, O=O, K=K, beat=beat, ats_rec=ats_rec,
    CUM_MODEL=CUM_MODEL, CUM_MKT=CUM_MKT, cum_m_n=prev_m_n + n, cum_k_n=prev_k_n + n,
    FAV=FAV, MFAV=MFAV, SIGN=SIGN, MSIGN=MSIGN, CARD_PL=CARD_PL, mv_txt=mv_txt,
    q_played=q_played, q_n=len(q_nonol), cum_q_played=cum_q_played, cum_q_n=cum_q_n,
    d_n=len(d_nonol), d_all=len(d_all), cum_d_n=cum_d_n,
    big_pool_helped=big_pool_helped, big_pool_n=big_pool_n,
)
json.dump(summary, open(f'{W}/w15_summary.json', 'w'), indent=1)
print('WRITE_2026_W15 DONE:', json.dumps(summary))
