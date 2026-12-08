#!/usr/bin/env python3
"""Write 2026-W13 postmortem artifacts into the scratch clone (data/), adapted from write_2026_w12.py.
Inputs: /workspace/nfl-postmortem-w13/{w13_rows,w13_abl,w13_q}.json and the temp-worktree shadow grades
(/workspace/nfl-postmortem-w13/gradetmp: ESPN W13 finals patched into nfl-2026.json + pull_closes.mjs --week 13)."""
import json, os, statistics as st
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PUB=REPO
W='/workspace/nfl-postmortem-w13'
D=json.load(open(f'{W}/w13_rows.json')); rows=D['rows']; PULLED=D['pulled']; PULLED_ET=D['pulled_et']
A=json.load(open(f'{W}/w13_abl.json')); Q=json.load(open(f'{W}/w13_q.json'))
SG=json.load(open(f'{W}/gradetmp/data/model/shadow-dvoa-blend-grades-2026.json'))
SW=[w for w in SG['by_week'] if w['week']==13][0]; SC=SG['cumulative']
W58=dict(n=57,mae_shadow=10.70,mae_official=11.58,mae_close=9.51,ats_shadow='16-36-5',ats_official='21-34-2',gap8_shadow='1-1',gap8_official='3-7')
n=len(rows); mae=lambda k,R=rows: round(sum(r[k] for r in R)/len(R),3)
M=mae('model_abs_error'); K=mae('market_abs_error'); O=mae('official_abs_error')
beat=sum(r['model_beat_market'] for r in rows)
CUM_MODEL=round((10.087*165+M*n)/(165+n),3); CUM_MKT=round((9.319*179+K*n)/(179+n),3)
ats=[r['model_ats_at_close']['result'] for r in rows]; ats_rec=f"{ats.count('W')}-{ats.count('L')}-{ats.count('P')}"
def fav(R,k):
    return round(st.mean((1 if -r[k]>0 else -1)*(-r[k]-r['actual_home_margin']) for r in R),2)
FAV=fav(rows,'model_home_spread'); MFAV=fav(rows,'close_spread')
SIGN=round(st.mean(r['model_signed_error'] for r in rows),2); MSIGN=round(st.mean(r['market_signed_error'] for r in rows),2)
GB=A['gap_w13']
qbs={'KC@LAR':'TNF: Mahomes 28/43 (2 TO); Stafford 14/22. KC won 17–10.',
 'DET@ATL':'ATL Andy Dalton 23/40 (Penix Jr. Q, 0/1); DET Goff 19/29. DET won 20–12.',
 'JAX@CHI':'JAX Lawrence 18/38 (4 TO); CHI Caleb Williams 17/34. CHI won 27–9.',
 'CIN@CLE':'CIN Burrow 24/46 (Q at lock, played; 2 TO); CLE Shedeur Sanders 14/21. CLE won 27–10.',
 'WSH@TEN':'WSH Mariota 14/24 + Daniels 0/4; TEN Cam Ward 19/25. TEN won 27–20.',
 'GB@NO':'NO Spencer Rattler 12/24 (Shough OUT; 3 TO); GB Love 19/31. GB won 33–20.',
 'SF@NYG':'SF Purdy 25/34; NYG J.J. McCarthy 19/34 (Dart IR). SF won 33–23.',
 'LAC@TB':'LAC Herbert 17/28 (Q at lock, played); TB Mayfield 19/27. TB won 20–12.',
 'MIA@DEN':'MIA Kyle McCord 15/25 (Willis IR); DEN Nix 23/27. DEN won 41–10.',
 'PHI@ARI':'PHI Joe Milton III 15/28 (Hurts IR); ARI Kedon Slovis 17/23 (Beck OUT). ARI won 39–38.',
 'CAR@MIN':'CAR Young 23/38; MIN Cousins 28/42. MIN won 30–17.',
 'BUF@NE':'NE Tommy DeVito 19/25 (Maye OUT); BUF Allen 18/31. NE won 26–24.',
 'HOU@PIT':'HOU Stroud 25/39; PIT Mason Rudolph 20/29. PIT won 13–10.',
 'DAL@SEA':'DAL Prescott 16/24 (3 TO); SEA Darnold 10/14. SEA won 36–10.'}
def tos(r):
    t=r['turnovers']; a,h=t.get(r['away'],0),t.get(r['home'],0)
    return f"{a} each" if a==h else f"{r['away']} {a}, {r['home']} {h}"
for r in rows:
    r['turnovers_note']=tos(r); r['qb_note']=qbs.get(r['game'])
tickets=[
 dict(game='DET@ATL',pick='DET -5',price='-106 CZR',units='1.5u ($75)',close=-6.5,result='W',clv='+1.5 vs close (close DET -6.5)',source='football-bets cards/2026-12-03-thursday-prelim.md + ledger/advised.md (PENDING; advised, not in actual ledger)'),
 dict(game='WSH@TEN',pick='WSH -3.5',price='-114 b365',units='1.5u ($75)',close=-3.5,result='L',clv='0.0 vs close (close WSH -3.5)',source='football-bets cards/2026-12-03-thursday-prelim.md + ledger/advised.md (PENDING; advised, not in actual ledger)')]
watches=[
 dict(game='KC@LAR',call='WATCH LAR +2.5 → CUT (kill 8) Thu',close=1.5,result='would have lost (KC won 17–10 outright)'),
 dict(game='HOU@PIT',call='WATCH PIT +2.5 Sun AM',close=2.5,result='PIT won 13–10 outright → would have covered if fired'),
 dict(game='JAX@CHI',call='WATCH JAX +3',close=3,result='CHI won 27–9 → would have lost'),
 dict(game='CAR@MIN',call='WATCH CAR +7',close=6.5,result='MIN won 30–17 → would have lost'),
 dict(game='GB@NO',call='WATCH NO +7',close=6.5,result='GB won 33–20 → would have lost'),
 dict(game='LAC@TB',call='WATCH TB -6.5 (decide after Herbert)',close=-6,result='TB won 20–12 → would have won at -6.5')]
grid={k:dict(fit_w2_w12=v['fit_w2_w12'],w13=v['w13'],pool_w2_w13=v['pool_w2_w13']) for k,v in A['grid_rating_x_pffytd'].items()}
PS=A['postlock_sensitivity_w13']
ablation={'scope':'W2–W13 locked games n=176 (W1 excluded: n=2; W12 DEN@PIT excluded: no lock/feature stack)','base_model_mae':A['base_pool'],'market_mae':A['mkt_pool'],
 'drop_layer_mae':A['drop'],'half_layer_mae':A['half'],'w13_only_drop_mae':A['w13drop'],'w13_base':A['base_w13'],'w13_market':A['mkt_w13'],
 'whole_model_scale_ex_hfa_pool':A['whole_pool'],'whole_model_scale_ex_hfa_w13':A['whole_w13'],'whole_model_scale_ex_hfa_fit_w2_w12':A['whole_fit'],
 'grid_rating_x_pffytd':grid,
 'out_of_sample_w13':dict(A['oos_w13'],base=A['base_w13'],market=A['mkt_w13'],
   note='Ninth blind week. Old standing pick (rating 0.25x, pff_ytd 0): W13 9.917 vs live 10.62 (-0.70), first blind win after four straight losses; blind run -0.7, -2.3, -2.1, -0.8, +3.6, +2.6, +1.7, +0.5, -0.7 (net +1.8 against). Fit-best grid on W2–W12 was 1.0/0; it still beat live blind (10.211, -0.41). Fit-best whole-model 0.6x won blind (10.087, -0.53), second straight.'),
 'injury_scale_fit_vs_blind_w13':A['injury_scale'],'injury_helped_by_week':A['inj_helped_by_week'],
 'injury_live':dict(w13_helped=f"{A['inj_w13']['helped']}/{A['inj_w13']['n']}",pool_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",big_terms_ge_1_5_helped_pool=A['inj_pool_big_helped'],w13_big_terms=A['inj_w13']['big_terms']),
 'injury_under_shrunk_base':dict(A['shrunk'],w13_helped_shrunk=f"{A['w13_helped_shrunk']}/14"),
 'hfa_scan':A['hfa_scan'],'gap_buckets_w13':GB,'gap_buckets_w2_w13_locked':A['gap_pool_w2_w13_locked'],
 'home_margin_nonneutral_w2_w13':A['home_margin_nonneutral'],'home_w13':A['home_w13'],
 'fav_overproj_w13':FAV,'mkt_fav_overproj_w13':MFAV,'fav_overproj_w2_w13':A['fav_overproj_pool'],
 'mean_abs_model_vs_close':dict(w13=(A['mean_abs_model_w13'],A['mean_abs_close_w13']),pool=(A['mean_abs_model_pool'],A['mean_abs_close_pool'])),
 'postlock_refreeze_sensitivity':PS,
 'caveat':'Descriptive. Layers correlated; single drops overstate each. Sandmoney decides weights, Brett approves.'}
cands=[
 dict(feature='Process: Sunday lock stamp vs later pre-kick model refresh (6 Sunday games)',bucket='Process (clarify which snapshot is official)',confidence='Strong (process)',n=6,
   evidence='Sunday locks were frozen Sun 12/6 7:49 AM ET on injuries 12-05a (WORKING-SAT). The Sun 10:59 AM ET line-history snapshot (after the 10:10 AM 12-06a injury pull) has different raw B$ lines for CIN@CLE 8.73→8.51, GB@NO 1.37→1.46, MIA@DEN −17.6→−17.27, PHI@ARI 4.02→4.43, SF@NYG 6.73→7.3, WSH@TEN 8.3→8.48; official changed for PHI@ARI 4→4.5 and SF@NYG 6.5→7.5. The lock file was not re-frozen. Graded on the lock files (the record routine uses the same locks); sensitivity: MAE 10.62 lock vs 10.623 on the 10:59 AM versions. Sixth straight week with a late injury pull after the Sunday lock.',confirm_if='',falsify_if=''),
 dict(feature='Shadow DVOA blend source vs lock file (PHI@ARI, SF@NYG)',bucket='Process (align sources)',confidence='Strong (process)',n=2,
   evidence='grade_shadow_blend.mjs takes the shadow from the last pre-kick line-history version and the official from the lock. In PHI@ARI the shadow is 2.5 (10:59 AM version) vs 2 on the lock; in SF@NYG 7 vs 6.5. Small, but shadow and official are not from the same snapshot for those two games.',confirm_if='',falsify_if=''),
 dict(feature='Extreme |model−close| ≥8',bucket='PASS / minimum units (keep)',confidence='Strong signal',n=18,evidence='No W13 game had |gap| ≥8 (largest 7.94, JAX@CHI, falsified: B$ JAX −5 vs CHI −3, CHI won by 18). Cumulative 3/18 on error; bucket MAE 14.59 vs 7.61.',confirm_if='',falsify_if='4+ straight wins vs close'),
 dict(feature='Spread compression (model too far from zero vs the close)',bucket='Monitor; Sandmoney whole-model scale 0.6–0.8×',confidence='Emerging signal (up from Insufficient: second straight blind win for 0.6×)',n=176,
   evidence=f"W13 mean |model| {A['mean_abs_model_w13']} vs |close| {A['mean_abs_close_w13']}; favorite-frame over-projection {FAV:+.2f} (market {MFAV:+.2f}). Pool W2–W13 +{A['fav_overproj_pool']}. Whole-model 0.6× blind W13 {A['whole_w13']['0.6']} vs live {A['base_w13']} (−{A['base_w13']-A['whole_w13']['0.6']:.2f}); won W12 blind too. Fit-best grid 1.0/0 blind W13 10.211 vs 10.62. Old standing shrink (0.25/0) won blind for the first time in five weeks (9.917). Much of the week's error is favorite-side upsets (CIN, JAX, WSH lost outright), not compression per se.",confirm_if='2021–25 backtest shows a stable gain at 0.6–0.8×',falsify_if='two more blind losses for the fit-best scale'),
 dict(feature='pff_ytd layer',bucket='Monitor; Sandmoney half-weight test (overlaps the DVOA shadow)',confidence='Emerging signal (decrease)',n=176,
   evidence=f"W13 drop helped (10.62→{A['w13drop']['pff_ytd']:.2f}); second straight week. Weekly drop record W5–W13: helped 6, hurt 3. Pool drop {A['drop']['pff_ytd']} vs {A['base_pool']} is in-sample. The DVOA shadow (replaces half of the 2026-performance part) beat official by 1.18 this week.",confirm_if='third straight blind win for pff_ytd 0 or 0.5',falsify_if='W14 prefers 1.0'),
 dict(feature='Injury layer (points)',bucket='Decrease candidate → Sandmoney test at 0.5× (no live change)',confidence='Emerging signal',n=176,
   evidence=f"W13 helped 8/14 live (57%): {A['base_w13']:.2f} with vs {A['w13drop']['injury']:.2f} without; blind 0.5× {A['injury_scale']['x0.5']['w13']:.2f}. Not ≥60%, so the 0.5× idea is not dropped; 0.5× did not beat live by 0.1. Pool W2–W13 {A['inj_pool']['helped']}/{A['inj_pool']['n']}; {A['base_pool']} with vs {A['drop']['injury']} without. Big terms ≥1.5: 2/4 this week (MIA@DEN, HOU@PIT helped; BUF@NE −3.28 and LAC@TB +2.85 hurt); pool {A['inj_pool_big_helped']}.",confirm_if='Sandmoney 2021–25 replay shows 0.5× ≤ live by ≥0.1/game',falsify_if='W14 helps ≥60% live'),
 dict(feature='IR/OUT-QB term when the backup already has starts (BUF@NE Maye OUT → DeVito; LAC@TB Herbert Q → Herbert played)',bucket='Sandmoney test (decay the QB term by backup track record / Q play probability)',confidence='Emerging signal',n=6,
   evidence='BUF@NE: NE term −4.44 (Maye OUT 1.5 + A.J. Brown IR + CBs), net −3.28 toward BUF; NE (DeVito, third start in W10/W12/W13) won 26–24; hurt 3.28. LAC@TB: LAC term −4.64 incl. Herbert Q manual 0.85 (×0.35); Herbert played; TB won by 8 but the term made TB −13.77 vs close −6; hurt 2.85. Earlier: BAL Brissett and PHI Milton IR terms hurt 4/4 in W11–W12. Six team-games in the same direction for "priced QB absence with a replacement who has shown he can play".',confirm_if='replay of QB-out games with ≥2 backup starts shows a decayed term beats live by ≥0.3/game',falsify_if='next 3 such games go the term’s way'),
 dict(feature='HFA 2.0',bucket='Monitor; Sandmoney test at 1.0–1.5 (priority down)',confidence='Insufficient evidence (down from Emerging)',n=168,
   evidence=f"W13 home 10–4 (mean +6.29). W2–W13 non-neutral home margin +{A['home_margin_nonneutral']['mean']} at n={A['home_margin_nonneutral']['n']}. HFA scan: fit W2–W12 prefers 1.0 ({A['hfa_scan']['h1']['fit']} vs {A['hfa_scan']['h2']['fit']}), blind W13 prefers 2.0 ({A['hfa_scan']['h2']['w13']} vs {A['hfa_scan']['h1']['w13']} at 1.0). The first half of the W11 rule (home margin below +1.0 at n≥150) still holds (+0.78 at n=168), but the W13 home 10–4 week and the blind W13 preference for 2.0 cut the priority back to Insufficient; the backtest is still the other half.",confirm_if='Sandmoney 2021–25 prefers ≤1.5',falsify_if='home margin above +1.5 at n≥170'),
 dict(feature='Mid gaps (3–8)',bucket='Monitor (no lean)',confidence='Insufficient evidence',n=81,evidence=f"W13 {GB['3-8']['beat']}/{GB['3-8']['n']} ({GB['3-8']['model_mae']} vs {GB['3-8']['mkt_mae']}); <3 {GB['<3']['beat']}/{GB['<3']['n']}. Cumulative 3–8 {A['gap_pool_w2_w13_locked']['3-8']['beat']}/{A['gap_pool_w2_w13_locked']['3-8']['n']}.",confirm_if='>55% over the next 20',falsify_if='≤45% at n≥80'),
 dict(feature='Q designations (0.35)',bucket='Review (play rate above implied; one week)',confidence='Emerging signal (lean over-priced)',n=262,
   evidence='W13 non-OL Q rows impact ≥0.2: 40/53 with box stats (75%). Many Sunday Qs cleared in the 12-06a pull after the lock (SF Green/Greenlaw/Brown/Stout, MIA Dulcich/Trader/C. Johnson/J. Rodriguez, PHI DeJean/Shipley/Ebiketie, CLE Fannin). W6–W13 175/262 (67%) vs 65% implied. Snap counts still needed.',confirm_if='stays 60–70%',falsify_if='>75% at n≥230 (met on count but not reached yet: 262 ≥ 230? see note)'),
 dict(feature='Doubtful = 1.0',bucket='Unchanged (supported)',confidence='Emerging signal',n=35,evidence='W13 3/3 Doubtful rows no stats (Deablo ATL, Tracy NYG, Bigsby PHI). 35/35 (W4, W6–W13).',confirm_if='',falsify_if='a Doubtful starter plays'),
 dict(feature='All numeric weights / positional baselines',bucket='Unchanged',confidence='Strong (process)',n=179,evidence="No live edits. Changes route through Sandmoney with Brett's approval.",confirm_if='',falsify_if=''),
]
# fix q falsify note
cands[9]['falsify_if']='>75% pooled at n≥230: cumulative is 175/262 (67%), not met; W13 alone was 75%'
shadow_k=dict(w13=dict(n=SW['n'],mae_shadow=SW['mae_shadow'],mae_official=SW['mae_official'],mae_close=SW['mae_close'],shadow_minus_official=SW['shadow_minus_official'],ats_shadow=SW['ats_shadow']['record'],ats_official=SW['ats_official']['record'],by_gap_shadow=SW['by_gap_shadow'],by_gap_official=SW['by_gap_official'],sides_differ=SW['sides_differ'],shadow_closer=SW.get('shadow_closer_to_result')),
  cumulative_w5_w13=dict(n=SC['n'],mae_shadow=SC['mae_shadow'],mae_official=SC['mae_official'],mae_close=SC['mae_close'],shadow_minus_official=SC['shadow_minus_official'],ats_shadow=SC['ats_shadow']['record'],ats_official=SC['ats_official']['record'],by_gap_shadow=SC['by_gap_shadow'],by_gap_official=SC['by_gap_official'],sides_differ=dict(n=SC['sides_differ']['n'],shadow_record=SC['sides_differ']['shadow_record'],games=SC['sides_differ']['games']),shadow_closer=SC.get('shadow_closer_to_result')),
  window_w5_w8=W58,tracking_window=SG['tracking_window'],not_graded=SG['not_graded'],
  flagged_sources=['Shadow uses the last pre-kick bs-line-history version; for PHI@ARI and SF@NYG that is the Sun 10:59 AM ET snapshot, while official comes from the 7:49 AM lock file.'],
  source='grade_shadow_blend.mjs run in a temp git worktree (/workspace/nfl-postmortem-w13/gradetmp) of the scratch clone with ESPN W13 finals patched into nfl-2026.json and closes from pull_closes.mjs --week 13 (identical to the ESPN summary DK pickcenter and to the record routine\'s uncommitted closes/2026-w13.json for 14/14).',
  call='KEEP TESTING (window W5–W8: error −0.88 vs official passes; ATS 16-36-5 vs 21-34-2 fails "no worse"; 8+ bucket 1-1 vs 3-7 not a loss). Post-window W13 shadow 9.5 vs official 10.68 (−1.18), ATS 8-4-2 vs 6-8-0; W5–W13 −0.49 at n=129, ATS 56-60-13 vs 63-62-4. Owner approval needed for any promotion.')
mnf=[r for r in rows if r['game']=='DAL@SEA'][0]; snf=[r for r in rows if r['game']=='HOU@PIT'][0]
def box(r): return dict(game=r['game'],score=f"{r['away']} {r['away_score']} – {r['home']} {r['home_score']}",actual_home_margin=r['actual_home_margin'],model_home_spread=r['model_home_spread'],official=r['official_b_line'],model_abs_error=r['model_abs_error'],close_spread=r['close_spread'],market_abs_error=r['market_abs_error'])
# ---------------- cumulative features.json ----------------
F=json.load(open(f'{PUB}/postmortem/cumulative/features.json'))
F['updated']=PULLED
if '2026-W13' not in F['weeks_graded']: F['weeks_graded'].append('2026-W13')
F['notes']=f'W13 complete (14/14, all locked). Model MAE {M} vs market {K}; beat market {beat}/14; ATS at close {ats_rec}. Ninth blind test: old standing shrink won blind (9.917 vs 10.62); fit-best grid 1.0/0 and 0.6x whole-model also beat live. Injury layer 8/14 (neither rule fired). pff_ytd drop helped second straight week. HFA back to Insufficient (home +0.78 at n=168). Shadow W13 9.5 vs 10.68; W5–W13 9.61 vs 10.1, KEEP TESTING. No weight edits.'
f=F['features']
def upd(k,**kw):
    f.setdefault(k,{}).update(kw); f[k]['games_with_model']=165+n
upd('prior',label='Insufficient evidence (shrink mixed out of sample)',trend='Keep live rating; shrink stays a Sandmoney-only idea',notes=f"Blind standing-pick run W5–W13: −0.7, −2.3, −2.1, −0.8, +3.6, +2.6, +1.7, +0.5, −0.7 (net +1.8 against). W13 drop-rating 10.62→{A['w13drop']['prior']:.2f}. Fit-best whole-model 0.6× won W13 blind ({A['whole_w13']['0.6']}).",ablation_w2_w13={'drop':A['drop']['prior'],'half':A['half']['prior'],'base':A['base_pool']},w13_drop=A['w13drop']['prior'])
upd('large_model_market_gap',label='Strong signal',trend='PASS / minimum units (keep)',notes='No W13 game at |gap|≥8 (largest 7.94 JAX@CHI, falsified). 3/18.')
upd('mid_gap_value',label='Insufficient evidence',trend='Monitor',notes=f"W13 {GB['3-8']['beat']}/{GB['3-8']['n']}; cumulative {A['gap_pool_w2_w13_locked']['3-8']['beat']}/{A['gap_pool_w2_w13_locked']['3-8']['n']}.")
upd('pff_ytd',label='Emerging signal (decrease)',trend='Monitor; Sandmoney half-weight test',notes=f"W13 drop helped (10.62→{A['w13drop']['pff_ytd']:.2f}), second straight. Weekly drop record W5–W13: helped 6, hurt 3. Fit-best grid 1.0/0 beat live blind again.",ablation_w2_w13={'drop':A['drop']['pff_ytd'],'half':A['half']['pff_ytd'],'base':A['base_pool']},w13_drop=A['w13drop']['pff_ytd'])
upd('injury',label='Emerging signal (decrease candidate)',trend='Sandmoney test at 0.5× (no live change)',notes=f"W13 helped 8/14 ({A['base_w13']:.2f} with vs {A['w13drop']['injury']:.2f} without); blind 0.5× {A['injury_scale']['x0.5']['w13']:.2f}; neither rule fired. Pool W2–W13 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']} with vs {A['drop']['injury']} without.",ablation_w2_w13={'drop':A['drop']['injury'],'half':A['half']['injury'],'base':A['base_pool']},w13_drop=A['w13drop']['injury'])
upd('non_qb_injury_clusters',label='Emerging signal (over-weight when stacked on a QB term)',trend='Monitor; part of the 0.5× test',notes=f"W13 big terms 2/4 helped (MIA@DEN +2.84, HOU@PIT +2.3); BUF@NE (−3.28, NE Maye OUT + A.J. Brown IR) and LAC@TB (+2.85, LAC Herbert Q 0.85 + cluster) hurt. Pool big terms {A['inj_pool_big_helped']} (46%).")
upd('qb1_out_cap',label='Emerging signal',trend='Sandmoney replay; backup track record',notes='W13 backup sides vs close 3/4 (NE DeVito, ARI Slovis, PIT Rudolph covered; NO Rattler lost outright 33–20). NE Maye OUT 1.5 term helped drive BUF −6 vs −8.5 and NE won.')
upd('qb_q_at_inactives',label='Strong (process)',notes='W13: Sunday locks on 12-05a (7:49 AM); 12-06a landed 10:10 AM. Six Sunday games had a different raw B$ line at the 10:59 AM line-history snapshot; official changed for PHI@ARI (4→4.5) and SF@NYG (6.5→7.5). Sixth straight week.')
upd('doubtful_full_out',label='Emerging signal',trend='Unchanged (supported)',notes='35/35 through W13 (W13 3/3).')
upd('q_designation_035',label='Emerging signal (lean over-priced)',trend='Review; snaps needed',notes='W13 40/53 non-OL (75%); W6–W13 175/262 (67%). Many Sunday Qs cleared after the lock.')
upd('hfa',label='Insufficient evidence (down from Emerging)',trend='Sandmoney test at 1.0–1.5 (priority down)',ablation_w2_w13_drop=A['drop']['hfa'],notes=f"W13 home 10–4 (mean +6.29); drop-HFA 10.62→{A['w13drop']['hfa']:.2f}. W2–W13 home +{A['home_margin_nonneutral']['mean']} (n={A['home_margin_nonneutral']['n']}).")
for k in ['madden','pff','sos','fa','draft','return']: upd(k,ablation_w2_w13_drop=A['drop'][k])
upd('ats_coach',ablation_w2_w13_drop=A['drop']['coach']); upd('travel_sched',ablation_w2_w13_drop=A['drop']['travel'])
upd('shadow_dvoa_blend',label='Insufficient evidence',trend='KEEP TESTING (post-window)',notes=f"W13 shadow {SW['mae_shadow']} vs official {SW['mae_official']} (close {SW['mae_close']}); ATS {SW['ats_shadow']['record']} vs {SW['ats_official']['record']}. W5–W13 n={SC['n']} {SC['mae_shadow']} vs {SC['mae_official']} (close {SC['mae_close']}); ATS {SC['ats_shadow']['record']} vs {SC['ats_official']['record']}.")
upd('lock_coverage',label='Strong (process)',trend='Freeze every window; one written rule for the official snapshot',notes='All 14 W13 games locked. But six Sunday locks (7:49 AM) differ from the 10:59 AM pre-kick line-history versions (official changed PHI@ARI, SF@NYG).')
upd('spread_compression',label='Emerging signal (up from Insufficient)',trend='Sandmoney whole-model scale 0.6–0.8×',notes=f"W13 mean |model| {A['mean_abs_model_w13']} vs |close| {A['mean_abs_close_w13']}; fav-frame {FAV:+.2f} (mkt {MFAV:+.2f}). Pool +{A['fav_overproj_pool']}. 0.6× won W12 and W13 blind.")
upd('ir_qb_experienced_backup',label='Emerging signal',trend='Sandmoney test',notes='BAL Lamar IR term hurt W11 2.81, W12 2.16; PHI Hurts IR term hurt W11 2.65, W12 1.40. W13: NE Maye OUT (DeVito, third start) term hurt in BUF@NE (3.28); LAC Herbert Q priced 0.85 but Herbert played, term hurt in LAC@TB (2.85). PHI Milton IR term (PHI@ARI, net +0.08) neutral; PHI lost by 1.')
ag=F['aggregate']
ag.update(model_mae_w13=M,official_rounded_mae_w13=O,market_mae_w13=K,model_games_w13=[r['game'] for r in rows],model_abs_errors_w13={r['game']:r['model_abs_error'] for r in rows},
 model_beat_market_w13=beat,extreme_gap_beat_w13='n/a (0 games)',extreme_gap_beat_cum_w2_w13='3/18',mid_gap_beat_cum_w2_w13=f"{A['gap_pool_w2_w13_locked']['3-8']['beat']}/{A['gap_pool_w2_w13_locked']['3-8']['n']}",fav_frame_overprojection_w13=FAV,fav_frame_overprojection_w2_w13=A['fav_overproj_pool'],
 model_signed_error_home_w13=SIGN,model_ats_at_close_w13=ats_rec,light_ablation_w2_w13=ablation,model_mae_cumulative=CUM_MODEL,market_mae_cumulative_approx=CUM_MKT,model_n=165+n,market_n=179+n)
json.dump(F,open(f'{PUB}/postmortem/cumulative/features.json','w'),indent=1)
summary=dict(games_final=14,games_pending=0,bye_teams_note='14-game slate; byes BAL, IND, LV, NYJ. TNF KC@LAR (Thu 12/3), Sunday 11 games, SNF HOU@PIT, MNF DAL@SEA (Mon 12/7).',
 model_games_n=n,model_mae=M,official_rounded_mae=O,market_mae=K,locked_all_14=True,shadow_mae_grader=SW['mae_shadow'],model_beat_market_n=beat,
 model_signed_error_home_frame=SIGN,market_signed_error_home_frame=MSIGN,fav_frame_overprojection=FAV,market_fav_frame_overprojection=MFAV,
 model_vs_market=f"Model n=14 (all locked) MAE {M} (official rounded {O}); market {K}. Beat market {beat}/14. |gap|≥8: none; 3–8: {GB['3-8']['beat']}/{GB['3-8']['n']}; <3: {GB['<3']['beat']}/{GB['<3']['n']}.",
 model_ats_at_close=ats_rec,
 tickets=tickets,watches=watches,
 tickets_note='tickets-2026.json has W1–W4 only; ledger/actual.md is empty. The two W13 card tickets (DET −5, WSH −3.5) are in ledger/advised.md marked PENDING and on the lock card_tickets; placement unconfirmed.',
 lock_to_close='5 of 14 closes moved off the lock street: 4 toward the model (KC@LAR +2.5→+1.5, CAR@MIN −7→−6.5, LAC@TB −5.5→−6, DAL@SEA −6→−6.5), 1 away (GB@NO +6→+6.5).',
 cumulative=dict(model_n=165+n,model_mae=CUM_MODEL,market_n=179+n,market_mae_approx=CUM_MKT),shadow=shadow_k,
 mnf=box(mnf),snf=box(snf),
 lock_note='Graded on repo lock files (all 14 games locked). TNF 12-02b (Wed 12/2 4:21 PM ET); Sunday 11 games 12-05a (Sun 12/6 7:49 AM ET); SNF 12-06b (7:11 PM ET); MNF 12-07a (Mon 12/7 7:10 PM ET). Six Sunday games had a later pre-kick line-history version (Sun 10:59 AM ET) with a different raw B$ line (official changed: PHI@ARI, SF@NYG). Feature stacks copied from locks, not reconstructed. Closes: ESPN summary DraftKings pickcenter post-final; identical to pull_closes.mjs --week 13 and the record routine\'s uncommitted closes/2026-w13.json.')
week=dict(season=2026,week=13,pulled=PULLED,pulled_et=PULLED_ET,summary=summary,rows=rows,ablation=ablation,candidate_changes=cands,
 best=['HOU@PIT','SF@NYG','DET@ATL','PHI@ARI','LAC@TB'],worst=['CIN@CLE','JAX@CHI','DAL@SEA','WSH@TEN','MIA@DEN'],
 sign_convention='Spreads home-centric (neg = home fav). actual_margin = home - away. projected_home_margin = -home_spread.')
json.dump(week,open(f'{PUB}/postmortem/weeks/2026-W13.json','w'),indent=1)
keys=['espn_id','game','away','home','away_score','home_score','status','actual_home_margin','espn_open_spread','monday_open_street','close_spread','open_total','close_total','model_home_spread','official_b_line','lock_frozen_at','lock_source','model_projected_home_margin','model_abs_error','model_signed_error','market_projected_home_margin','market_abs_error','market_signed_error']
json.dump(dict(season=2026,week=13,pulled=PULLED,pulled_et=PULLED_ET,note='Finals = ESPN summary (all STATUS_FINAL), cross-checked against the ESPN scoreboard week=13 (14/14 agree) and the record routine\'s uncommitted closes/2026-w13.json. Closes = ESPN DraftKings pickcenter home close pulled post-MNF Tue 2026-12-08 (identical to pull_closes.mjs --week 13). No Week 13 openers file: monday_open_street null. Model lines from repo lock files (all 14 locked).',
 sign_convention='Spreads home-centric (neg = home favored). actual_margin = home - away. projected_home_margin = -home_spread.',games=14,summary=dict(model_mae=M,official_mae=O,market_mae=K,model_beat_market_n=beat,n=14),
 rows=[{k:r.get(k) for k in keys} for r in rows]),open(f'{PUB}/postmortem/weeks/2026-W13-results.json','w'),indent=1)
json.dump(dict(M=M,O=O,K=K,beat=beat,CUM_MODEL=CUM_MODEL,CUM_MKT=CUM_MKT,ats=ats_rec,FAV=FAV,MFAV=MFAV,SIGN=SIGN,MSIGN=MSIGN,GB=GB),open(f'{W}/w13_summary.json','w'),indent=1)
print(M,O,K,beat,CUM_MODEL,CUM_MKT,ats_rec,SW['mae_shadow'],SW['mae_official'],SC['mae_shadow'],SC['mae_official'],FAV,MFAV,SIGN,MSIGN)
# ---------------- injury valuation week file ----------------
games=[]
for r in rows:
    fs=r['feature_stack']; Ly=fs.get('layers_home_minus_away',{}); a=r['actual_home_margin']; p=-r['model_home_spread']
    i=Ly.get('injury',0) or 0; sb=p-0.75*Ly.get('prior',0)-Ly.get('pff_ytd',0)
    games.append(dict(game=r['game'],injury_home_minus_away=i,injury_pulled=fs.get('injury_pulled'),injury_away=fs.get(f"away_{r['away']}",{}).get('injury'),injury_home=fs.get(f"home_{r['home']}",{}).get('injury'),
      model_abs_error=r['model_abs_error'],abs_error_without_injury=round(abs(p-i-a),2),injury_reduced_error=round(abs(p-i-a)-abs(p-a),2),shrunk_base_abs_error=round(abs(sb-a),2),shrunk_base_without_injury=round(abs(sb-i-a),2)))
iv=dict(season=2026,week=13,reviewed='2026-12-08',
 source_locks='repo postmortem/locks 2026-w13-* (all 14 locked); projections injury-valuation/weeks/2026-W13-kc-lar.json (TNF 12-02b) + 2026-W13-sunday.json (Friday FINAL 12-04b); lock pulls 12-02b (TNF), 12-05a (Sunday, 7:49 AM), 12-06b (SNF), 12-07a (MNF). Sunday 12-06a (10:10 AM) landed after the Sunday lock.',
 summary=dict(games=14,games_with_injury_stack=14,games_with_nonzero_term=sum(1 for g in games if abs(g['injury_home_minus_away'])>0.01),
   helped_live=A['inj_w13']['helped'],helped_shrunk=A['w13_helped_shrunk'],
   w13_mae_with=A['base_w13'],w13_mae_without=A['w13drop']['injury'],w13_mae_half=A['injury_scale']['x0.5']['w13'],
   pool_w2_w13_mae_with=A['base_pool'],pool_w2_w13_mae_without=A['drop']['injury'],pool_w2_w13_mae_half=A['half']['injury'],
   pool_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",helped_by_week=A['inj_helped_by_week'],big_terms_pool=A['inj_pool_big_helped']),
 qb1_out=[
  dict(team='NE',qb='Drake Maye OUT (1.5) → Tommy DeVito (19/25)',market='close BUF −8.5 (B$ BUF −6)',result='NE won 26–24',read='backup side won outright; NE term −4.44 (Maye OUT + A.J. Brown IR + CBs), net −3.28 toward BUF; hurt 3.28. DeVito had started W10 and W12.'),
  dict(team='NO',qb='Tyler Shough OUT (1.0) → Spencer Rattler (12/24)',market='close GB −6.5 (B$ GB −1.5)',result='GB won 33–20',read='backup side lost outright; net injury +0.70 toward NO; hurt 0.70.'),
  dict(team='NYG',qb='Jaxson Dart IR (0.5) → J.J. McCarthy (19/34)',market='close SF −7 (B$ SF −6.5)',result='SF won 33–23',read='backup side lost; net injury +0.79 toward NYG; hurt 0.79.'),
  dict(team='PHI',qb='Jalen Hurts IR (0.75) → Joe Milton III (15/28)',market='close PHI −3.5 (B$ PHI −4)',result='ARI won 39–38',read='backup side lost by 1; net injury +0.08 (ARI Beck OUT 0.45 offsetting); neutral. Third straight PHI IR-QB game with the term not helping (W11, W12 hurt).'),
  dict(team='ARI',qb='Carson Beck OUT (manual 0.45) → Kedon Slovis (17/23)',market='close PHI −3.5 (B$ PHI −4)',result='ARI won 39–38',read='backup side won outright; small net term; neutral.'),
  dict(team='LAC',qb='Justin Herbert Q (manual 0.85 × 0.35) → Herbert played (17/28)',market='close TB −6 (B$ TB −14)',result='TB won 20–12',read='Q QB played; LAC term −4.64 netted +2.85 toward TB; hurt 2.85.'),
  dict(team='ATL',qb='Michael Penix Jr. Q (manual 1.5 × 0.35) → Andy Dalton (23/40)',market='close DET −6.5 (B$ DET −11.5)',result='DET won 20–12',read='Q QB sat; net injury −0.22; neutral (hurt 0.22).'),
  dict(team='MIA',qb='Malik Willis IR (no live term) → Kyle McCord (15/25)',market='close DEN −16.5 (B$ DEN −17.5)',result='DEN won 41–10',read='excluded from the backup-side count (no live QB term); MIA team term large (−4.79, IDL/CB cluster).'),
  dict(team='PIT',qb='Mason Rudolph (Rodgers out) — no QB row on lock',market='close HOU −2.5 (B$ PIT −3)',result='PIT won 13–10',read='backup side covered; injury net +2.30 toward PIT (HOU Hunter OUT etc.) helped 2.30.')],
 qb1_out_cumulative='Backup sides vs close W13 3/4 (NE, ARI, PIT covered; NO lost outright); W3–W13 20/36. QB-absence terms on backups with prior starts hurt in BUF@NE (3.28) and LAC@TB (2.85), following BAL/PHI 4/4 in W11–W12.',
 q_designations=dict(priced=0.35,box_score_check='Non-OL Q rows on, impact ≥0.2: 40/53 with box stats (75%) vs 65% implied. Many Sunday Qs cleared in the 12-06a pull after the 7:49 AM lock (SF Greenlaw/Green/Brown/Stout, MIA Dulcich/Trader/C. Johnson/Rodriguez, PHI DeJean/Shipley/Ebiketie, CLE Fannin). No-stat Qs (13): KC Woods (IDL), DET Pacheco, D. Moore, Wonnum, CHI Gordon, CIN Higgins, Knight, TEN A. Taylor, Franklin-Myers, NO Emerson, SF Mac Jones, NYG A. Carter, MIA Brents. W6–W13 175/262 (67%).',rows=Q),
 doubtful=dict(rows='3/3 Doubtful rows no box stats (Deablo ATL, Tracy NYG, Bigsby PHI)',read='supports Doubtful = 1.0 (35/35 W4, W6–W13)'),
 clusters=[
  dict(game='BUF@NE',term=-3.28,note='NE Maye OUT 1.5 + A.J. Brown IR 0.55 + C. Davis/Barmore OUT; BUF Benford Q. NE (DeVito) won 26–24; hurt 3.28'),
  dict(game='LAC@TB',term=2.85,note='LAC Herbert Q 0.85 + Derwin James IR + Vidal/Henley OUT; TB Winfield OUT 0.5. Herbert played; TB won by 8; hurt 2.85 (model TB −13.77 vs close −6)'),
  dict(game='MIA@DEN',term=2.84,note='MIA IDL cluster (Sieler, Biggers, Grant, Phillips IR) + Achane IR + Brewer C Q; DEN won by 31; helped 2.84'),
  dict(game='HOU@PIT',term=2.3,note='HOU Hunter OUT 0.5 + Al-Shaair IR + Braden Smith OUT (added SNF); PIT won by 3; helped 2.30'),
  dict(game='CAR@MIN',term=1.16,note='CAR CB/RT IR cluster (Horn, Evans, Moton) vs MIN Rodgers/Cashman OUT; MIN won by 13; helped 1.16'),
  dict(game='KC@LAR',term=-0.83,note='KC Trey Smith OUT 0.5 + J. Moore RT OUT 0.35 vs LAR Nacua IR 0.5 + Shelton C OUT; KC won by 7; helped 0.83')],
 position_read='QB terms: the NE Maye OUT term (backup DeVito with two prior starts) and the LAC Herbert Q term (Herbert played) both pointed the wrong way, extending the W12 pattern of over-pricing QB absences when the replacement has shown he can play or the starter is only Q. NO Shough OUT (1.0) and NYG Dart IR (0.5) terms were small and slightly wrong. Non-QB clusters: MIA IDL cluster helped (DEN blowout), HOU pass-rush/RT helped. Q 0.35 looked low this week (75% played) but cumulative 67%. Doubtful 1.0 holds (35/35). Home 10–4 this week. No positional baseline moves.',
 games=games)
json.dump(iv,open(f'{PUB}/injury-valuation/weeks/2026-W13.json','w'),indent=1)
P=json.load(open(f'{PUB}/injury-valuation/positional-values.json'))
P['last_postmortem_review']=dict(week='2026-W13',reviewed=PULLED,historical_adjustments_written=False,note=f"No baseline edits. Injury layer helped 8/14 (57%); pool W2–W13 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']} with vs {A['drop']['injury']} without: still a team-term scale question (0.5× Sandmoney test). QB-absence terms on backups with prior starts (NE DeVito) and a Q QB who played (LAC Herbert) hurt ~3 each, following BAL/PHI 4/4 in W11–W12: replacement quality, not the QB1 baseline. Backup sides W3–W13 20/36. Q 0.35 W6–W13 67% (W13 75%); Doubtful 1.0 35/35.")
json.dump(P,open(f'{PUB}/injury-valuation/positional-values.json','w'),indent=2)
