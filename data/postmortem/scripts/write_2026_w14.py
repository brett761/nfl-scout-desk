#!/usr/bin/env python3
"""Write 2026-W14 postmortem artifacts into the scratch clone (data/), adapted from write_2026_w13.py.
Inputs: /workspace/nfl-postmortem-w14/{w14_rows,w14_abl,w14_q}.json and the temp-worktree shadow grades
(/workspace/nfl-postmortem-w14/gradetmp: ESPN W14 finals patched into nfl-2026.json + pull_closes.mjs --week 14)."""
import json, os, statistics as st
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PUB=REPO
W='/workspace/nfl-postmortem-w14'
D=json.load(open(f'{W}/w14_rows.json')); rows=D['rows']; PULLED=D['pulled']; PULLED_ET=D['pulled_et']
A=json.load(open(f'{W}/w14_abl.json')); Q=json.load(open(f'{W}/w14_q.json'))
SG=json.load(open(f'{W}/gradetmp/data/model/shadow-dvoa-blend-grades-2026.json'))
SW=[w for w in SG['by_week'] if w['week']==14][0]; SC=SG['cumulative']
SGG={g['game_id']:g for g in SG['games'] if g['week']==14}
W58=dict(n=57,mae_shadow=10.70,mae_official=11.58,mae_close=9.51,ats_shadow='16-36-5',ats_official='21-34-2',gap8_shadow='1-1',gap8_official='3-7')
n=len(rows); mae=lambda k,R=rows: round(sum(r[k] for r in R)/len(R),3)
M=mae('model_abs_error'); K=mae('market_abs_error'); O=mae('official_abs_error')
beat=sum(r['model_beat_market'] for r in rows)
# cumulative carried from W13 (model 10.129 n=179; market 9.311 n=193)
CUM_MODEL=round((10.129*179+M*n)/(179+n),3); CUM_MKT=round((9.311*193+K*n)/(193+n),3)
# ATS: official rounded vs DK close; official == close -> 'P' (no side; same rule as grade_shadow_blend.mjs)
for r in rows:
    a=r['model_ats_at_close']
    if a['result'] is None:
        a['result']='P'; a['note']='official equals close: no side (grader counts as push)'
    assert a['result']==SGG[r['game']]['ats_official'],(r['game'],a,SGG[r['game']]['ats_official'])
ats=[r['model_ats_at_close']['result'] for r in rows]; ats_rec=f"{ats.count('W')}-{ats.count('L')}-{ats.count('P')}"
def fav(R,k):
    return round(st.mean((1 if -r[k]>0 else -1)*(-r[k]-r['actual_home_margin']) for r in R),2)
FAV=fav(rows,'model_home_spread'); MFAV=fav(rows,'close_spread')
SIGN=round(st.mean(r['model_signed_error'] for r in rows),2); MSIGN=round(st.mean(r['market_signed_error'] for r in rows),2)
GB=A['gap_w14']
qbs={'MIN@NE':'TNF: NE Tommy DeVito 16/33 (Maye OUT); MIN Cousins 24/38 (3 TO). MIN won 10–9.',
 'ATL@CLE':'ATL Andy Dalton 23/41 (Penix IR); CLE Shedeur Sanders 30/33. CLE won 27–13.',
 'CHI@MIA':'MIA Kyle McCord 24/44 (Willis Q at lock, did not play); CHI Caleb Williams 13/25. CHI won 29–23.',
 'DEN@NYJ':'DEN Nix 24/37; NYJ Geno Smith 20/39. DEN won 24–22.',
 'HOU@WSH':'HOU Stroud 32/50; WSH Daniels 12/17. WSH won 22–19.',
 'IND@PHI':'PHI Joe Milton III 10/18 then Tanner McKee 7/8 (Hurts IR; 2 TO); IND Richardson 19/31. IND won 27–0.',
 'KC@CIN':'KC Mahomes 19/34 (3 TO); CIN Burrow 20/31 (Q Thu, cleared). CIN won 30–20.',
 'LAC@LV':'LAC Herbert 18/26; LV Fernando Mendoza 17/33 + Aidan O\'Connell 6/12. LAC won 41–18.',
 'LAR@SF':'LAR Stafford 20/34 (2 TO); SF Purdy 20/28. SF won 27–12.',
 'NO@CAR':'NO Spencer Rattler 24/35 (Shough OUT; 2 TO); CAR Young 23/30. CAR won 52–35.',
 'NYG@SEA':'NYG J.J. McCarthy 17/30 (Dart IR; 2 TO); SEA Darnold 14/18. SEA won 38–10.',
 'TB@BAL':'BAL Jacoby Brissett 19/28 (Lamar IR; BAL 3 TO); TB Mayfield 35/47. TB won 33–32.',
 'TEN@DET':'TEN Cam Ward 29/40; DET Goff 24/33; no turnovers. DET won 31–24.',
 'BUF@GB':'SNF: BUF Allen 28/34 (2 TO); GB Love 25/35. BUF won 40–37.',
 'PIT@JAX':'MNF: PIT Mason Rudolph 19/30; JAX Lawrence 17/28. JAX won 27–9.'}
def tos(r):
    t=r['turnovers']; a,h=t.get(r['away'],0),t.get(r['home'],0)
    return f"{a} each" if a==h else f"{r['away']} {a}, {r['home']} {h}"
for r in rows:
    r['turnovers_note']=tos(r); r['qb_note']=qbs.get(r['game'])
SRC='lock card_tickets "2026-12-10 Thu card" (advised; not in tickets-2026.json, ledger/actual.md empty, no W14 card file in football-bets) — placement unconfirmed'
tickets=[
 dict(game='ATL@CLE',pick='CLE -3.5',price='+100 b365',stake='$75',close=-3,result='W',clv='-0.5 vs close (close CLE -3)',pl=75.0,source=SRC),
 dict(game='HOU@WSH',pick='HOU -3',price='-110',stake='$150',close=3,result='L',clv='0.0 vs close (close HOU -3)',pl=-150.0,source=SRC),
 dict(game='IND@PHI',pick='PHI -2.5',price='-107',stake='$75',close=-3,result='L',clv='+0.5 vs close (close PHI -3)',pl=-75.0,source=SRC),
 dict(game='LAC@LV',pick='LV -2.5',price='-118',stake='$75',close=-3,result='L',clv='+0.5 vs close (close LV -3)',pl=-75.0,source=SRC),
 dict(game='NO@CAR',pick='CAR -5.5',price='-108',stake='$150',close=-7,result='W',clv='+1.5 vs close (close CAR -7)',pl=round(150*100/108,2),source=SRC)]
optional_parlay=dict(game='NO@CAR + HOU@WSH',pick='CAR + HOU parlay (optional)',stake='$50',result='L (HOU lost)',pl=-50.0,source=SRC)
CARD_PL=round(sum(t['pl'] for t in tickets),2)
watches=[
 dict(game='KC@CIN',call='dog WATCH CIN +3 at -110 or better',close=1.5,result='CIN won 30–20 outright → would have won'),
 dict(game='LAR@SF',call='dog WATCH LAR +7/+6.5',close=-4.5,result='SF won 27–12 → would have lost (close never reached +6.5)'),
 dict(game='PIT@JAX',call='MNF dog WATCH PIT +7',close=-6,result='JAX won 27–9 → would have lost'),
 dict(game='TB@BAL',call='dog WATCH TB +3',close=-2.5,result='TB won 33–32 outright → would have won (close +2.5)'),
 dict(game='NYG@SEA',call='PASS: SEA -7.5',close=-9.5,result='SEA won by 28 → would have won'),
 dict(game='TEN@DET',call='PASS: DET -9.5',close=-9.5,result='DET won by 7 → pass correct'),
 dict(game='BUF@GB',call='SNF PASS',close=2.5,result='BUF won by 3 (BUF -2.5 would have covered)'),
 dict(game='CHI@MIA',call='PASS',close=16.5,result='CHI won by 6 (MIA +16.5 would have covered)'),
 dict(game='DEN@NYJ',call='PASS',close=3,result='DEN won by 2 (NYJ +3 would have covered)')]
# lock-to-close moves
moves=[]
for r in rows:
    s,c,m=r['street_at_lock'],r['close_spread'],r['model_home_spread']
    if s is None or s==c: continue
    toward=abs(c-m)<abs(s-m)
    moves.append((r['game'],s,c,m,toward))
mv_txt=f"{len(moves)} of {n} closes moved off the lock street: "+'; '.join(f"{g} {s:+g}→{c:+g} ({'toward' if t else 'away from/past'} model {m:+.2f})" for g,s,c,m,t in moves)+f". Toward the model: {sum(1 for x in moves if x[4])}/{len(moves)}."
grid={k:dict(fit_w2_w13=v['fit_w2_w13'],w14=v['w14'],pool_w2_w14=v['pool_w2_w14']) for k,v in A['grid_rating_x_pffytd'].items()}
PS=A['postlock_sensitivity_w14']
ablation={'scope':'W2–W14 locked games n=191 (W1 excluded: n=2; W12 DEN@PIT excluded: no lock/feature stack). W2–W12 rows read from the desk copy (W3–W9 not in this repo), W13 from weeks/2026-W13.json, W14 from this run.','base_model_mae':A['base_pool'],'market_mae':A['mkt_pool'],
 'drop_layer_mae':A['drop'],'half_layer_mae':A['half'],'w14_only_drop_mae':A['w14drop'],'w14_base':A['base_w14'],'w14_market':A['mkt_w14'],
 'whole_model_scale_ex_hfa_pool':A['whole_pool'],'whole_model_scale_ex_hfa_w14':A['whole_w14'],'whole_model_scale_ex_hfa_fit_w2_w13':A['whole_fit'],
 'grid_rating_x_pffytd':grid,
 'out_of_sample_w14':dict(A['oos_w14'],base=A['base_w14'],market=A['mkt_w14'],
   note='Tenth blind week. Old standing pick (rating 0.25x, pff_ytd 0): W14 9.910 vs live 10.694 (-0.78), second straight blind win; blind run -0.7, -2.3, -2.1, -0.8, +3.6, +2.6, +1.7, +0.5, -0.7, -0.8 (net +1.0 against). Fit-best grid on W2–W13 was 1.0/0: blind 10.501 vs live (-0.19), third straight blind win for pff_ytd 0. Fit-best whole-model 0.6x won blind (10.016, -0.68), third straight; 0.5x was best blind (9.927).'),
 'injury_scale_fit_vs_blind_w14':A['injury_scale'],'injury_helped_by_week':A['inj_helped_by_week'],
 'injury_live':dict(w14_helped=f"{A['inj_w14']['helped']}/{A['inj_w14']['n']}",pool_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",big_terms_ge_1_5_helped_pool=A['inj_pool_big_helped'],w14_big_terms=A['inj_w14']['big_terms']),
 'injury_under_shrunk_base':dict(A['shrunk'],w14_helped_shrunk=f"{A['w14_helped_shrunk']}/15"),
 'hfa_scan':A['hfa_scan'],'gap_buckets_w14':GB,'gap_buckets_w2_w14_locked':A['gap_pool_w2_w14_locked'],
 'home_margin_nonneutral_w2_w14':A['home_margin_nonneutral'],'home_w14':A['home_w14'],
 'fav_overproj_w14':FAV,'mkt_fav_overproj_w14':MFAV,'fav_overproj_w2_w14':A['fav_overproj_pool'],
 'mean_abs_model_vs_close':dict(w14=(A['mean_abs_model_w14'],A['mean_abs_close_w14']),pool=(A['mean_abs_model_pool'],A['mean_abs_close_pool'])),
 'postlock_refreeze_sensitivity':PS,
 'caveat':'Descriptive. Layers correlated; single drops overstate each. Sandmoney decides weights, Brett approves.'}
PG=A['gap_pool_w2_w14_locked']
cands=[
 dict(feature='Process: Sunday lock stamp vs later pre-kick model refresh (7 Sunday games)',bucket='Process (clarify which snapshot is official)',confidence='Strong (process)',n=7,
   evidence='Sunday locks were frozen Sun 12/13 7:49 AM ET on injuries 12-11b (Friday FINAL). After the Sun 10:05 AM ET 12-13a pull, the last pre-kick line-history versions moved raw B$ for CHI@MIA 16.23→16.14, DEN@NYJ 3.21→3.12, IND@PHI −4.04→−4.17, LAC@LV −7.45→−7.08, LAR@SF −3.76→−4.10, NYG@SEA −10.95→−10.68, TEN@DET −18.63→−18.54; official changed for LAC@LV (−7.5→−7) and NYG@SEA (−11→−10.5). Lock files not re-frozen; graded on the locks. Sensitivity: MAE 10.694 lock vs 10.655 on the later versions. Seventh straight week.',confirm_if='',falsify_if=''),
 dict(feature='Shadow DVOA blend source vs lock file (LAC@LV, LAR@SF)',bucket='Process (align sources)',confidence='Strong (process)',n=2,
   evidence='grade_shadow_blend.mjs takes the shadow from the last pre-kick line-history version and the official from the lock. LAC@LV shadow −3 (v9) vs −3.5 on the lock; LAR@SF −2.5 (v10) vs −2 on the lock. Same issue as W13 (PHI@ARI, SF@NYG).',confirm_if='',falsify_if=''),
 dict(feature='Extreme |model−close| ≥8',bucket='PASS / minimum units (keep)',confidence='Strong signal',n=PG['8+']['n'],evidence=f"W14 one game: TEN@DET gap +9.13 (B$ DET −18.63 vs close −9.5), DET won by 7, error 11.63 vs market 2.5 — falsified. Cumulative {PG['8+']['beat']}/{PG['8+']['n']} on error; bucket MAE {PG['8+']['model_mae']} vs {PG['8+']['mkt_mae']}. The Thursday card already passed DET −9.5.",confirm_if='',falsify_if='4+ straight wins vs close'),
 dict(feature='Spread compression (model too far from zero vs the close)',bucket='Monitor; Sandmoney whole-model scale 0.5–0.8×',confidence='Emerging signal (third straight blind win for 0.6×)',n=A['n_pool'],
   evidence=f"W14 mean |model| {A['mean_abs_model_w14']} vs |close| {A['mean_abs_close_w14']}; favorite-frame over-projection {FAV:+.2f} (market {MFAV:+.2f}, so chalk lost broadly this week). Pool W2–W14 +{A['fav_overproj_pool']}. Whole-model 0.6× blind W14 {A['whole_w14']['0.6']} vs live {A['base_w14']} (−{A['base_w14']-A['whole_w14']['0.6']:.2f}); won W12 and W13 blind too. 0.5× best blind ({A['whole_w14']['0.5']}). Pool scale 0.6× {A['whole_pool']['0.6']} vs 1.0× {A['whole_pool']['1.0']} (in-sample).",confirm_if='2021–25 backtest shows a stable gain at 0.6–0.8×',falsify_if='two straight blind losses for the fit-best scale'),
 dict(feature='pff_ytd layer',bucket='Monitor; Sandmoney half/zero-weight test (overlaps the DVOA shadow) — top priority',confidence='Emerging signal (decrease; the W13 confirm condition "third straight blind win for pff_ytd 0 or 0.5" is met)',n=A['n_pool'],
   evidence=f"W14 drop helped (10.694→{A['w14drop']['pff_ytd']:.3f}); third straight week. Weekly drop record W5–W14: helped 7, hurt 3. Fit-best grid 1.0/0 blind W14 {A['grid_rating_x_pffytd']['1.0/0']['w14']} vs live. Pool drop {A['drop']['pff_ytd']} vs {A['base_pool']} (in-sample, correlated with rating). The DVOA shadow (replaces half of the 2026-performance part) beat official by 0.16 this week and 0.45 over 144 games. Not upgraded to Strong because it is correlated with the rating and the shadow test covers similar ground.",confirm_if='Sandmoney replay shows pff_ytd 0.5× or 0 beats live by ≥0.1/game',falsify_if='two straight weeks preferring 1.0'),
 dict(feature='Injury layer (points)',bucket='Decrease candidate → Sandmoney test at 0.5× (no live change)',confidence='Emerging signal',n=A['n_pool'],
   evidence=f"W14 helped {A['inj_w14']['helped']}/15 live ({A['base_w14']:.3f} with vs {A['w14drop']['injury']:.3f} without); blind 0.5× {A['injury_scale']['x0.5']['w14']:.3f} beat live by {A['base_w14']-A['injury_scale']['x0.5']['w14']:.2f} — the first week since W11 that the confirm half (0.5× beats live by ≥0.1) fired; the drop half (week ≥60% helped) did not. Under the shrunk base the term helped {A['w14_helped_shrunk']}/15 ({A['shrunk']['w14']['injury_x1']} with vs {A['shrunk']['w14']['injury_x0']} without). Pool W2–W14 {A['inj_pool']['helped']}/{A['inj_pool']['n']}; {A['base_pool']} with vs {A['drop']['injury']} without; 0.5× {A['half']['injury']}. Big terms ≥1.5: 2/5 this week (ATL@CLE, IND@PHI helped; CHI@MIA, LAC@LV, TB@BAL hurt); pool {A['inj_pool_big_helped']}.",confirm_if='Sandmoney 2021–25 replay shows 0.5× ≤ live by ≥0.1/game',falsify_if='a week helps ≥60% live'),
 dict(feature='QB-absence term with an experienced replacement',bucket='Sandmoney replay (decay by backup track record / Q probability)',confidence='Emerging signal (mixed this week; not strengthened)',n=10,
   evidence='W14: BAL Lamar IR (1.5) term hurt again in TB@BAL (net −3.36 toward TB; TB won by 1; hurt 2.24) — third BAL Brissett game in the same direction (W11 2.81, W12 2.16). But ATL Penix IR → Dalton (term helped 2.35 in ATL@CLE), PHI Hurts IR → Milton/McKee (helped 1.98; PHI lost 27–0) and NE Maye OUT → DeVito (neutral, 0.01) went the other way or flat. MIN@NE: market moved ~9 pts on Maye (open NE −4.5 → MIN −4.5); B$ priced 1.5 and was closer (MIN won by 1). Ten team-games since W11: 7 hurt, 2 helped, 1 neutral.',confirm_if='replay of QB-out games with ≥2 backup starts shows a decayed term beats live by ≥0.3/game',falsify_if='next 3 such games go the term’s way'),
 dict(feature='Rating + injury stacked on the same side vs the market',bucket='Monitor (part of the compression/0.5× tests)',confidence='Insufficient evidence',n=3,
   evidence='LAC@LV: rating +4.43 and injury +2.49 both toward LV (gap 4.45); LAC won by 23 (catastrophe). W13 LAC@TB the same shape (rating +7.58, injury +2.85; right side, far too big). TEN@DET: rating +9.85 and pff_ytd +4.0 toward DET (gap 9.1) falsified. Three games, not a rule.',confirm_if='more same-side stacks ≥2 pts each miss the close by ≥5',falsify_if='stacks beat the close in the next 5'),
 dict(feature='HFA 2.0',bucket='Monitor; Sandmoney test at 1.0–1.5 (low priority)',confidence='Insufficient evidence',n=A['home_margin_nonneutral']['n'],
   evidence=f"W14 home {A['home_w14']['wins']}–{A['home_w14']['n']-A['home_w14']['wins']} (mean +{A['home_w14']['mean']}). W2–W14 non-neutral home margin +{A['home_margin_nonneutral']['mean']} at n={A['home_margin_nonneutral']['n']} (just under the +1.0 line of the W11 rule). HFA scan: fit W2–W13 prefers 1.0 ({A['hfa_scan']['h1']['fit']} vs {A['hfa_scan']['h2']['fit']}); blind W14 prefers 2.0 ({A['hfa_scan']['h2']['w14']} vs {A['hfa_scan']['h1']['w14']} at 1.0), second straight. Drop-HFA W14 {A['w14drop']['hfa']}.",confirm_if='Sandmoney 2021–25 prefers ≤1.5',falsify_if='home margin above +1.5 at n≥170'),
 dict(feature='Mid gaps (3–8)',bucket='Monitor (no lean)',confidence='Insufficient evidence',n=PG['3-8']['n'],evidence=f"W14 {GB['3-8']['beat']}/{GB['3-8']['n']} ({GB['3-8']['model_mae']} vs {GB['3-8']['mkt_mae']}: ATL@CLE, TB@BAL validated; LAC@LV falsified); <3 {GB['<3']['beat']}/{GB['<3']['n']}. Cumulative 3–8 {PG['3-8']['beat']}/{PG['3-8']['n']}.",confirm_if='>55% over the next 20',falsify_if='≤45% at n≥80'),
 dict(feature='Q designations (0.35)',bucket='Review (pooled play rate near implied)',confidence='Emerging signal (lean slightly over-priced; W14 on the prior)',n=300,
   evidence='W14 non-OL Q rows impact ≥0.2: 25/38 with box stats (66%) vs 65% implied. Several Sunday Qs went OUT in the 12-13a pull after the lock (LAC Henley, IND McGowan); LAR Garrett was cleared as "played through" by the 12-14a sheet but has no box stats (box-stat undercount). MIA QB Willis Q (1.5 × 0.35) sat. W6–W14 200/300 (67%). Snap counts still needed.',confirm_if='stays 60–70%',falsify_if='>75% pooled at n≥230: cumulative 67%, not met'),
 dict(feature='Doubtful = 1.0',bucket='Unchanged (supported)',confidence='Emerging signal',n=40,evidence='W14 5/5 Doubtful rows no box stats (MIA Gordon, T. Moore, A. Jackson; LAC Vidal; BAL Bateman). 40/40 (W4, W6–W14).',confirm_if='',falsify_if='a Doubtful starter plays'),
 dict(feature='All numeric weights / positional baselines',bucket='Unchanged',confidence='Strong (process)',n=179+n,evidence="No live edits. Changes route through Sandmoney with Brett's approval.",confirm_if='',falsify_if=''),
]
shadow_k=dict(w14=dict(n=SW['n'],mae_shadow=SW['mae_shadow'],mae_official=SW['mae_official'],mae_close=SW['mae_close'],shadow_minus_official=SW['shadow_minus_official'],ats_shadow=SW['ats_shadow']['record'],ats_official=SW['ats_official']['record'],by_gap_shadow=SW['by_gap_shadow'],by_gap_official=SW['by_gap_official'],sides_differ=SW['sides_differ'],shadow_closer=SW.get('shadow_closer_to_result')),
  cumulative_w5_w14=dict(n=SC['n'],mae_shadow=SC['mae_shadow'],mae_official=SC['mae_official'],mae_close=SC['mae_close'],shadow_minus_official=SC['shadow_minus_official'],ats_shadow=SC['ats_shadow']['record'],ats_official=SC['ats_official']['record'],by_gap_shadow=SC['by_gap_shadow'],by_gap_official=SC['by_gap_official'],sides_differ=dict(n=SC['sides_differ']['n'],shadow_record=SC['sides_differ']['shadow_record'],games=SC['sides_differ']['games']),shadow_closer=SC.get('shadow_closer_to_result')),
  window_w5_w8=W58,tracking_window=SG['tracking_window'],not_graded=SG['not_graded'],sandmoney_pr5_backtest=SG.get('sandmoney_pr5_backtest'),
  flagged_sources=['Shadow uses the last pre-kick bs-line-history version; for LAC@LV (−3 vs lock −3.5) and LAR@SF (−2.5 vs lock −2) that is the Sun 10:54 AM ET snapshot, while official comes from the 7:49 AM lock file.',
                   'KC@CIN: repo nfl-2026.json kick 21:25Z vs ESPN 18:00Z (1 PM ET). No line-history version falls between them, so the shadow/official pick is unaffected.'],
  source='grade_shadow_blend.mjs run in a temp git worktree (/workspace/nfl-postmortem-w14/gradetmp) of the scratch clone with ESPN W14 finals patched into nfl-2026.json and closes from pull_closes.mjs --week 14 (identical to the ESPN summary DK pickcenter for 15/15).',
  call=f"KEEP TESTING (window W5–W8: error −0.88 vs official passes; ATS 16-36-5 vs 21-34-2 fails \"no worse\"; 8+ bucket 1-1 vs 3-7 not a loss). Post-window W14 shadow {SW['mae_shadow']} vs official {SW['mae_official']} ({SW['shadow_minus_official']:+.2f}), ATS {SW['ats_shadow']['record']} vs {SW['ats_official']['record']}; W5–W14 {SC['shadow_minus_official']:+.2f} at n={SC['n']}, ATS {SC['ats_shadow']['record']} vs {SC['ats_official']['record']}. Owner approval needed for any promotion.")
mnf=[r for r in rows if r['game']=='PIT@JAX'][0]; snf=[r for r in rows if r['game']=='BUF@GB'][0]; tnf=[r for r in rows if r['game']=='MIN@NE'][0]
def box(r): return dict(game=r['game'],score=f"{r['away']} {r['away_score']} – {r['home']} {r['home_score']}",actual_home_margin=r['actual_home_margin'],model_home_spread=r['model_home_spread'],official=r['official_b_line'],model_abs_error=r['model_abs_error'],close_spread=r['close_spread'],market_abs_error=r['market_abs_error'])
# ---------------- cumulative features.json ----------------
F=json.load(open(f'{PUB}/postmortem/cumulative/features.json'))
F['updated']=PULLED
if '2026-W14' not in F['weeks_graded']: F['weeks_graded'].append('2026-W14')
F['notes']=f"W14 complete (15/15, all locked). Model MAE {M} vs market {K}; beat market {beat}/15; ATS at close {ats_rec} (2 pushes = official equals close). Tenth blind test: standing shrink won blind (9.910 vs 10.694); fit-best grid 1.0/0 and 0.6x whole-model beat live for the third straight week. pff_ytd drop helped third straight week (W13 confirm condition met; Sandmoney priority). Injury layer 7/15; blind 0.5x beat live by 0.15 (confirm half fired once). 8+ gap TEN@DET falsified (3/19). Shadow W14 {SW['mae_shadow']} vs {SW['mae_official']}; W5–W14 {SC['mae_shadow']} vs {SC['mae_official']}, KEEP TESTING. No weight edits."
f=F['features']
def upd(k,**kw):
    f.setdefault(k,{}).update(kw); f[k]['games_with_model']=179+n
upd('prior',label='Insufficient evidence (shrink mixed out of sample)',trend='Keep live rating; shrink stays a Sandmoney-only idea',notes=f"Blind standing-pick run W5–W14: −0.7, −2.3, −2.1, −0.8, +3.6, +2.6, +1.7, +0.5, −0.7, −0.8 (net +1.0 against). W14 drop-rating 10.694→{A['w14drop']['prior']:.3f}. Fit-best whole-model 0.6× won W14 blind ({A['whole_w14']['0.6']}), third straight.",ablation_w2_w14={'drop':A['drop']['prior'],'half':A['half']['prior'],'base':A['base_pool']},w14_drop=A['w14drop']['prior'])
upd('large_model_market_gap',label='Strong signal',trend='PASS / minimum units (keep)',notes=f"W14 TEN@DET gap +9.13 falsified (DET won by 7; 11.63 vs 2.5). {PG['8+']['beat']}/{PG['8+']['n']}.")
upd('mid_gap_value',label='Insufficient evidence',trend='Monitor',notes=f"W14 {GB['3-8']['beat']}/{GB['3-8']['n']}; cumulative {PG['3-8']['beat']}/{PG['3-8']['n']}.")
upd('pff_ytd',label='Emerging signal (decrease; W13 confirm condition met)',trend='Sandmoney half/zero-weight test — top priority',notes=f"W14 drop helped (10.694→{A['w14drop']['pff_ytd']:.3f}), third straight. Weekly drop record W5–W14: helped 7, hurt 3. Fit-best grid 1.0/0 beat live blind for the third straight week.",ablation_w2_w14={'drop':A['drop']['pff_ytd'],'half':A['half']['pff_ytd'],'base':A['base_pool']},w14_drop=A['w14drop']['pff_ytd'])
upd('injury',label='Emerging signal (decrease candidate)',trend='Sandmoney test at 0.5× (no live change)',notes=f"W14 helped {A['inj_w14']['helped']}/15 ({A['base_w14']:.3f} with vs {A['w14drop']['injury']:.3f} without); blind 0.5× {A['injury_scale']['x0.5']['w14']:.3f} (confirm half fired once, −0.15); drop half did not. Shrunk base helped {A['w14_helped_shrunk']}/15. Pool W2–W14 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']} with vs {A['drop']['injury']} without.",ablation_w2_w14={'drop':A['drop']['injury'],'half':A['half']['injury'],'base':A['base_pool']},w14_drop=A['w14drop']['injury'])
upd('non_qb_injury_clusters',label='Emerging signal (over-weight when stacked; possible IR double count with the rating)',trend='Monitor; part of the 0.5× test',notes=f"W14 LAC DB/OL IR cluster (D. James, Slater, Biadasz, Perryman IR; Vidal D) −3.73 → net +2.49 toward LV, LAC won by 23, hurt 2.49. CAR CB/RT cluster (Evans, Horn, Moton IR) −3.33 → net −1.09 toward NO, CAR won by 17, hurt 1.09. DET (Sewell OUT, Campbell/Hutchinson IR) net −0.58 helped 0.58. Pool big terms {A['inj_pool_big_helped']}.")
upd('qb1_out_cap',label='Emerging signal',trend='Sandmoney replay; backup track record',notes='W14 backup sides vs close 2/8 (NE DeVito +4.5 and MIA McCord +16.5 covered; ATL Dalton, PHI Milton/McKee, NO Rattler, NYG McCarthy, BAL Brissett, PIT Rudolph did not). W3–W14 22/44. MIN@NE: market moved ~9 pts on Maye OUT; B$ priced 1.5 and was closer.')
upd('ir_qb_experienced_backup',label='Emerging signal (mixed in W14)',trend='Sandmoney test',notes='BAL Lamar IR term hurt W11 2.81, W12 2.16, W14 2.24 (TB@BAL). PHI Hurts IR hurt W11 2.65, W12 1.40, neutral W13, helped W14 1.98 (PHI lost 27–0). ATL Penix IR → Dalton helped 2.35 (ATL@CLE). NE Maye OUT → DeVito hurt W13 3.28, neutral W14. Since W11: 7 hurt, 2 helped, 1 neutral.')
upd('qb_q_at_inactives',label='Strong (process)',notes='W14: Sunday locks on 12-11b (7:49 AM); 12-13a landed 10:05 AM. Seven Sunday games had a different raw B$ line in the last pre-kick line-history version; official changed for LAC@LV (−7.5→−7) and NYG@SEA (−11→−10.5). MIA QB Willis Q (priced 0.35 of 1.5) sat. Seventh straight week.')
upd('doubtful_full_out',label='Emerging signal',trend='Unchanged (supported)',notes='40/40 through W14 (W14 5/5).')
upd('q_designation_035',label='Emerging signal (lean slightly over-priced)',trend='Review; snaps needed',notes='W14 25/38 non-OL (66%); W6–W14 200/300 (67%).')
upd('hfa',label='Insufficient evidence',trend='Sandmoney test at 1.0–1.5 (low priority)',ablation_w2_w14_drop=A['drop']['hfa'],notes=f"W14 home {A['home_w14']['wins']}–{A['home_w14']['n']-A['home_w14']['wins']} (mean +{A['home_w14']['mean']}); drop-HFA 10.694→{A['w14drop']['hfa']:.3f}. W2–W14 home +{A['home_margin_nonneutral']['mean']} (n={A['home_margin_nonneutral']['n']}). Blind week prefers 2.0 for the second straight week.")
for k in ['madden','pff','sos','fa','draft','return']: upd(k,ablation_w2_w14_drop=A['drop'][k])
upd('ats_coach',ablation_w2_w14_drop=A['drop']['coach']); upd('travel_sched',ablation_w2_w14_drop=A['drop']['travel'])
upd('shadow_dvoa_blend',label='Insufficient evidence',trend='KEEP TESTING (post-window)',notes=f"W14 shadow {SW['mae_shadow']} vs official {SW['mae_official']} (close {SW['mae_close']}); ATS {SW['ats_shadow']['record']} vs {SW['ats_official']['record']}. W5–W14 n={SC['n']} {SC['mae_shadow']} vs {SC['mae_official']} (close {SC['mae_close']}); ATS {SC['ats_shadow']['record']} vs {SC['ats_official']['record']}.")
upd('lock_coverage',label='Strong (process)',trend='Freeze every window; one written rule for the official snapshot',notes='All 15 W14 games locked. Seven Sunday locks (7:49 AM) differ from the last pre-kick line-history versions (official changed LAC@LV, NYG@SEA).')
upd('spread_compression',label='Emerging signal',trend='Sandmoney whole-model scale 0.5–0.8×',notes=f"W14 mean |model| {A['mean_abs_model_w14']} vs |close| {A['mean_abs_close_w14']}; fav-frame {FAV:+.2f} (mkt {MFAV:+.2f}). Pool +{A['fav_overproj_pool']}. 0.6× won W12, W13, W14 blind.")
upd('rating_injury_same_side_stack',label='Insufficient evidence',trend='Monitor',notes='LAC@LV W14 (rating +4.43, injury +2.49 toward LV; LAC won by 23), LAC@TB W13 (right side, far too big), TEN@DET W14 (rating + pff_ytd, 8+ gap falsified).')
ag=F['aggregate']
ag.update(model_mae_w14=M,official_rounded_mae_w14=O,market_mae_w14=K,model_games_w14=[r['game'] for r in rows],model_abs_errors_w14={r['game']:r['model_abs_error'] for r in rows},
 model_beat_market_w14=beat,extreme_gap_beat_w14='0/1 (TEN@DET)',extreme_gap_beat_cum_w2_w14=f"{PG['8+']['beat']}/{PG['8+']['n']}",mid_gap_beat_cum_w2_w14=f"{PG['3-8']['beat']}/{PG['3-8']['n']}",fav_frame_overprojection_w14=FAV,fav_frame_overprojection_w2_w14=A['fav_overproj_pool'],
 model_signed_error_home_w14=SIGN,model_ats_at_close_w14=ats_rec,light_ablation_w2_w14=ablation,model_mae_cumulative=CUM_MODEL,market_mae_cumulative_approx=CUM_MKT,model_n=179+n,market_n=193+n)
json.dump(F,open(f'{PUB}/postmortem/cumulative/features.json','w'),indent=1)
summary=dict(games_final=15,games_pending=0,bye_teams_note='15-game slate; byes ARI, DAL. TNF MIN@NE (Thu 12/10), Sunday 12 games, SNF BUF@GB, MNF PIT@JAX (Mon 12/14).',
 model_games_n=n,model_mae=M,official_rounded_mae=O,market_mae=K,locked_all_15=True,shadow_mae_grader=SW['mae_shadow'],model_beat_market_n=beat,
 model_signed_error_home_frame=SIGN,market_signed_error_home_frame=MSIGN,fav_frame_overprojection=FAV,market_fav_frame_overprojection=MFAV,
 model_vs_market=f"Model n=15 (all locked) MAE {M} (official rounded {O}); market {K}. Beat market {beat}/15. |gap|≥8: {GB['8+']['beat']}/{GB['8+']['n']}; 3–8: {GB['3-8']['beat']}/{GB['3-8']['n']}; <3: {GB['<3']['beat']}/{GB['<3']['n']}.",
 model_ats_at_close=ats_rec,model_ats_note='Official rounded vs DK close. DEN@NYJ (3 vs 3) and NO@CAR (−7 vs −7) had no side and are counted as pushes, as grade_shadow_blend.mjs does.',
 tickets=tickets,optional_parlay=optional_parlay,card_straights_record='2-3',card_straights_pl_usd=CARD_PL,watches=watches,
 tickets_note='tickets-2026.json has W1–W4 only; ledger/actual.md is empty; no W14 card file in football-bets/cards. The five W14 straights come from the lock card_tickets ("2026-12-10 Thu card"); placement unconfirmed. P/L assumes the listed stakes and prices; the optional $50 CAR+HOU parlay lost if placed.',
 lock_to_close=mv_txt,
 cumulative=dict(model_n=179+n,model_mae=CUM_MODEL,market_n=193+n,market_mae_approx=CUM_MKT),shadow=shadow_k,
 tnf=box(tnf),mnf=box(mnf),snf=box(snf),
 lock_note='Graded on repo lock files (all 15 games locked). TNF 12-09b (Wed 12/9 4:27 PM ET); Sunday 12 games 12-11b (Sun 12/13 7:49 AM ET); SNF 12-13b (7:11 PM ET); MNF 12-14a (Mon 12/14 7:07 PM ET). Seven Sunday games had a later pre-kick line-history version with a different raw B$ line (official changed: LAC@LV, NYG@SEA). Feature stacks copied from locks, not reconstructed. Closes: ESPN summary DraftKings pickcenter post-final; identical to pull_closes.mjs --week 14 (15/15).')
best=['BUF@GB','MIN@NE','DEN@NYJ','TB@BAL','ATL@CLE']; worst=['IND@PHI','LAC@LV','NYG@SEA','PIT@JAX','TEN@DET']
week=dict(season=2026,week=14,pulled=PULLED,pulled_et=PULLED_ET,summary=summary,rows=rows,ablation=ablation,candidate_changes=cands,best=best,worst=worst,
 sign_convention='Spreads home-centric (neg = home fav). actual_margin = home - away. projected_home_margin = -home_spread.')
json.dump(week,open(f'{PUB}/postmortem/weeks/2026-W14.json','w'),indent=1)
keys=['espn_id','game','away','home','away_score','home_score','status','actual_home_margin','espn_open_spread','monday_open_street','close_spread','open_total','close_total','model_home_spread','official_b_line','lock_frozen_at','lock_source','model_projected_home_margin','model_abs_error','model_signed_error','market_projected_home_margin','market_abs_error','market_signed_error']
json.dump(dict(season=2026,week=14,pulled=PULLED,pulled_et=PULLED_ET,note='Finals = ESPN summary (all STATUS_FINAL), cross-checked against the ESPN scoreboard week=14 (15/15 agree). Closes = ESPN DraftKings pickcenter home close pulled post-MNF Tue 2026-12-15 (identical to pull_closes.mjs --week 14 for 15/15). No Week 14 openers file: monday_open_street null. Model lines from repo lock files (all 15 locked).',
 sign_convention='Spreads home-centric (neg = home favored). actual_margin = home - away. projected_home_margin = -home_spread.',games=15,summary=dict(model_mae=M,official_mae=O,market_mae=K,model_beat_market_n=beat,n=15),
 rows=[{k:r.get(k) for k in keys} for r in rows]),open(f'{PUB}/postmortem/weeks/2026-W14-results.json','w'),indent=1)
json.dump(dict(M=M,O=O,K=K,beat=beat,CUM_MODEL=CUM_MODEL,CUM_MKT=CUM_MKT,ats=ats_rec,FAV=FAV,MFAV=MFAV,SIGN=SIGN,MSIGN=MSIGN,GB=GB,CARD_PL=CARD_PL,moves=moves,mv_txt=mv_txt),open(f'{W}/w14_summary.json','w'),indent=1)
print(M,O,K,beat,CUM_MODEL,CUM_MKT,ats_rec,SW['mae_shadow'],SW['mae_official'],SC['mae_shadow'],SC['mae_official'],FAV,MFAV,SIGN,MSIGN,CARD_PL); print(mv_txt)
# ---------------- injury valuation week file ----------------
games=[]
for r in rows:
    fs=r['feature_stack']; Ly=fs.get('layers_home_minus_away',{}); a=r['actual_home_margin']; p=-r['model_home_spread']
    i=Ly.get('injury',0) or 0; sb=p-0.75*Ly.get('prior',0)-Ly.get('pff_ytd',0)
    games.append(dict(game=r['game'],injury_home_minus_away=i,injury_pulled=fs.get('injury_pulled'),injury_away=fs.get(f"away_{r['away']}",{}).get('injury'),injury_home=fs.get(f"home_{r['home']}",{}).get('injury'),
      model_abs_error=r['model_abs_error'],abs_error_without_injury=round(abs(p-i-a),2),injury_reduced_error=round(abs(p-i-a)-abs(p-a),2),shrunk_base_abs_error=round(abs(sb-a),2),shrunk_base_without_injury=round(abs(sb-i-a),2)))
iv=dict(season=2026,week=14,reviewed='2026-12-15',
 source_locks='repo postmortem/locks 2026-w14-* (all 15 locked); projections injury-valuation/weeks/2026-W14-min-ne.json (TNF 12-09b) + 2026-W14-sunday.json (Friday FINAL 12-11b); lock pulls 12-09b (TNF), 12-11b (Sunday, 7:49 AM), 12-13b (SNF), 12-14a (MNF). Sunday 12-13a (10:05 AM) landed after the Sunday lock.',
 summary=dict(games=15,games_with_injury_stack=15,games_with_nonzero_term=sum(1 for g in games if abs(g['injury_home_minus_away'])>0.01),
   helped_live=A['inj_w14']['helped'],helped_shrunk=A['w14_helped_shrunk'],
   w14_mae_with=A['base_w14'],w14_mae_without=A['w14drop']['injury'],w14_mae_half=A['injury_scale']['x0.5']['w14'],
   pool_w2_w14_mae_with=A['base_pool'],pool_w2_w14_mae_without=A['drop']['injury'],pool_w2_w14_mae_half=A['half']['injury'],
   pool_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",helped_by_week=A['inj_helped_by_week'],big_terms_pool=A['inj_pool_big_helped']),
 qb1_out=[
  dict(team='NE',qb='Drake Maye OUT (1.5) → Tommy DeVito (16/33)',market='close MIN −4.5 (open NE −4.5; B$ MIN −1.5)',result='MIN won 10–9',read='backup side covered; net injury −1.39 toward MIN; neutral (0.70 vs 0.69 without). The market moved ~9 pts on the QB; B$ was closer.'),
  dict(team='ATL',qb='Michael Penix Jr. IR (1.5) → Andy Dalton (23/41)',market='close CLE −3 (B$ CLE −9)',result='CLE won 27–13',read='backup side lost by 14; net injury +2.35 toward CLE helped 2.35.'),
  dict(team='MIA',qb='Malik Willis Q (manual 1.5 × 0.35) → sat; Kyle McCord (24/44)',market='close CHI −16.5 (B$ CHI −16)',result='CHI won 29–23',read='Q QB sat; backup side covered by 10.5. Net injury −1.85 toward CHI hurt 1.85; pricing Willis fully OUT would have hurt more.'),
  dict(team='PHI',qb='Jalen Hurts IR (1.0) → Joe Milton III (10/18) then Tanner McKee (7/8)',market='close PHI −3 (B$ PHI −4)',result='IND won 27–0',read='backup side lost by 27; PHI term −4.29 (Hurts IR + Baun IR + CB room OUT) netted −1.98 toward IND; helped 1.98 (right way, far too small). First PHI IR-QB game where the term helped (W11, W12 hurt; W13 neutral).'),
  dict(team='NO',qb='Tyler Shough OUT (0.75) → Spencer Rattler (24/35)',market='close CAR −7 (B$ CAR −7)',result='CAR won 52–35',read='backup side lost by 17; net injury −1.09 toward NO (CAR CB/RT IR cluster larger); hurt 1.09.'),
  dict(team='NYG',qb='Jaxson Dart IR (0.5) → J.J. McCarthy (17/30)',market='close SEA −9.5 (B$ SEA −11)',result='SEA won 38–10',read='backup side lost by 28; net −0.17; neutral.'),
  dict(team='BAL',qb='Lamar Jackson IR (1.5) → Jacoby Brissett (19/28)',market='close BAL −2.5 (B$ TB −4)',result='TB won 33–32',read='backup side (market favorite) lost by 1; BAL term −5.15 (Lamar IR + Hendrickson OUT + Bateman D) netted −3.36 toward TB; hurt 2.24 (error 0.56 without). Third BAL Brissett game where the term overshot (W11, W12).'),
  dict(team='PIT',qb='Mason Rudolph (Rodgers out) — no QB row on lock',market='close JAX −6 (B$ JAX −5.5)',result='JAX won 27–9',read='backup side lost by 18; net −0.57 toward PIT; hurt 0.57.')],
 qb1_out_cumulative='Backup sides vs close W14 2/8 (NE, MIA covered; ATL, PHI, NO, NYG, BAL, PIT did not); W3–W14 22/44. QB-absence terms with experienced replacements since W11: 7 hurt, 2 helped (ATL, PHI in W14), 1 neutral (NE W14).',
 q_designations=dict(priced=0.35,box_score_check='Non-OL Q rows on, impact ≥0.2: 25/38 with box stats (66%) vs 65% implied. Some Sunday Qs went OUT in the 12-13a pull after the 7:49 AM lock (LAC Henley, IND McGowan). No-stat Qs (13): CHI Swift, MIA Willis (QB), IND McGowan, Clemons, PHI K. Moore, LAC Tre\' Harris, Henley, LAR Garrett (12-14a sheet says played through: box-stat undercount), SF Mac Jones, CAR Waller, SEA Reed, TB Godwin, DET Gibbs. W6–W14 200/300 (67%).',rows=Q),
 doubtful=dict(rows='5/5 Doubtful rows no box stats (MIA Gordon, T. Moore, A. Jackson; LAC Vidal; BAL Bateman)',read='supports Doubtful = 1.0 (40/40 W4, W6–W14)'),
 clusters=[
  dict(game='LAC@LV',term=2.49,note='LAC DB/OL IR cluster (Derwin James IR 0.5, Slater IR, Biadasz IR, Perryman IR; Vidal D) −3.73 vs LV −1.24 (Bowers Q played). LAC won by 23; hurt 2.49. Most of the LAC cluster is season-long IR that the 2026 rating may already reflect (possible double count).'),
  dict(game='TB@BAL',term=-3.36,note='BAL Lamar IR 1.5 + Hendrickson OUT 0.5 + Bateman D vs TB Winfield OUT 0.5. TB won by 1; hurt 2.24.'),
  dict(game='ATL@CLE',term=2.35,note='ATL Penix IR 1.5 + EDGE/LB IR cluster vs CLE Jenkins/Schwesinger IR. CLE won by 14; helped 2.35.'),
  dict(game='IND@PHI',term=-1.98,note='PHI Hurts IR 1.0 + Baun IR 0.5 + CB room OUT (Woolen etc.) + Goedert OUT. IND won 27–0; helped 1.98.'),
  dict(game='CHI@MIA',term=-1.85,note='MIA Willis Q (0.35 of 1.5) + Sieler/Achane IR + three Doubtfuls. CHI won by 6 vs B$ 16.2; hurt 1.85.'),
  dict(game='NO@CAR',term=-1.09,note='CAR CB/RT IR cluster (Evans, Horn, Moton) larger than NO Shough OUT 0.75. CAR won by 17; hurt 1.09.'),
  dict(game='MIN@NE',term=-1.39,note='NE Maye OUT 1.5 + A.J. Brown IR vs MIN Van Ginkel/Rodgers OUT. MIN won by 1; neutral (−0.01).')],
 position_read='QB terms split this week: ATL Penix IR (helped 2.35) and PHI Hurts IR (helped 1.98) went the term\'s way; BAL Lamar IR overshot for the third time (hurt 2.24), NE Maye OUT was neutral, MIA Willis Q (sat) hurt. The repeat offender is team-specific (BAL/Brissett), which argues for replacement quality, not the QB1 baseline. Non-QB: season-long IR clusters (LAC DBs/OL, CAR CBs/RT) hurt; these may double count with a 2026 rating built without those players. Q 0.35 landed on the prior (66%); Doubtful 1.0 holds (40/40). No positional baseline moves.',
 games=games)
json.dump(iv,open(f'{PUB}/injury-valuation/weeks/2026-W14.json','w'),indent=1)
P=json.load(open(f'{PUB}/injury-valuation/positional-values.json'))
P['last_postmortem_review']=dict(week='2026-W14',reviewed=PULLED,historical_adjustments_written=False,note=f"No baseline edits. Injury layer helped {A['inj_w14']['helped']}/15 (47%); blind 0.5× beat live by 0.15 (first week since the W11 rule was set that the confirm half fired); pool W2–W14 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']} with vs {A['drop']['injury']} without: a team-term scale question (0.5× Sandmoney test), not a position baseline. QB-absence terms split (ATL, PHI helped; BAL Brissett hurt a third time; NE neutral): replacement quality, not the QB1 baseline. Season-long IR clusters (LAC, CAR) hurt: possible double count with the rating (Insufficient). Backup sides W3–W14 22/44. Q 0.35 W6–W14 67% (W14 66%); Doubtful 1.0 40/40.")
json.dump(P,open(f'{PUB}/injury-valuation/positional-values.json','w'),indent=2)
