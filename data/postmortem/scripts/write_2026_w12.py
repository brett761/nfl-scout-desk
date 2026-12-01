#!/usr/bin/env python3
"""Write 2026-W12 postmortem artifacts (publish repo data/), then mirrored to the desk copy.
Inputs: /workspace/nfl-postmortem-w12/{w12_rows,w12_abl,w12_q}.json and the scratch-clone shadow grades
(/workspace/nfl-postmortem-w12/scratch: W12 finals patched into nfl-2026.json + pull_closes.mjs --week 12)."""
import json, statistics as st
PUB='/workspace/nfl-scout-desk-publish/data'
W='/workspace/nfl-postmortem-w12'
D=json.load(open(f'{W}/w12_rows.json')); rows=D['rows']; PULLED=D['pulled']; PULLED_ET=D['pulled_et']
A=json.load(open(f'{W}/w12_abl.json')); Q=json.load(open(f'{W}/w12_q.json'))
SG=json.load(open(f'{W}/scratch/data/model/shadow-dvoa-blend-grades-2026.json'))
SW=[w for w in SG['by_week'] if w['week']==12][0]; SC=SG['cumulative']
n=len(rows); mae=lambda k,R=rows: round(sum(r[k] for r in R)/len(R),3)
M=mae('model_abs_error'); K=mae('market_abs_error'); O=mae('official_abs_error')
L15=[r for r in rows if r['feature_stack_available']]; M15=mae('model_abs_error',L15); K15=mae('market_abs_error',L15)
beat=sum(r['model_beat_market'] for r in rows)
CUM_MODEL=round((10.273*149+M*n)/(149+n),3); CUM_MKT=round((9.424*163+K*n)/(163+n),3)
ats=[r['model_ats_at_close']['result'] for r in rows]; ats_rec=f"{ats.count('W')}-{ats.count('L')}-{ats.count('P')}"
def fav(R,k):
    return round(st.mean((1 if -r[k]>0 else -1)*(-r[k]-r['actual_home_margin']) for r in R),2)
FAV16=fav(rows,'model_home_spread'); MFAV16=fav(rows,'close_spread')
SIGN16=round(st.mean(r['model_signed_error'] for r in rows),2); MSIGN16=round(st.mean(r['market_signed_error'] for r in rows),2)
def buckets(R):
    B={}
    for name,lo,hi in [('<3',0,3),('3-8',3,8),('8+',8,99)]:
        S=[r for r in R if lo<=abs(r['model_vs_market_spread_gap'])<hi]
        B[name]=dict(n=len(S),beat=sum(r['model_beat_market'] for r in S),model_mae=round(st.mean(r['model_abs_error'] for r in S),2) if S else None,mkt_mae=round(st.mean(r['market_abs_error'] for r in S),2) if S else None)
    return B
GB=buckets(rows)
qbs={'PHI@DAL':'PHI Joe Milton 21/31 (Hurts IR, term 0.76); PHI won outright as a 9.5-pt dog',
 'BAL@HOU':'BAL Jacoby Brissett 13/27 (Lamar IR 1.5 cap); BAL covered +6.5',
 'NYG@IND':'NYG J.J. McCarthy 13/22 (Dart IR 0.51); NYG won by 4 as a 3.5-pt fav',
 'NE@LAC':'Both backups: NE Tommy DeVito 17/22 (Maye OUT 1.5), LAC DJ Uiagalelei 15/34 (Herbert OUT 1.5)',
 'SEA@SF':'SF Mac Jones 18/35 (Purdy OUT 1.5); SF won by 3 as a 1.5-pt dog',
 'WSH@ARI':'ARI Kedon Slovis 8/11 + Josh Johnson 7/16 (Beck OUT manual 0.45); ARI 6 TO',
 'NYJ@MIA':'MIA Kyle McCord 27/40 (Willis IR, no live term)',
 'ATL@MIN':'MIN Kirk Cousins 19/29 (no Murray row in 11-28a, no live QB term)',
 'DEN@PIT':'PIT Mason Rudolph 9/15; no lock, so the QB pricing at kick is not on file',
 'LV@CLE':'LV Fernando Mendoza 11/15'}
win_label={'WED':'WED','THANKSGIVING':'THU (Thanksgiving)','FRI':'FRI (Black Friday)','SUN_PM':'SUN','SNF':'SNF','MNF':'MNF'}
kick_label={'ATL@MIN':'SUN 1 PM','BAL@HOU':'SUN 1 PM','NO@CIN':'SUN 1 PM','NYG@IND':'SUN 1 PM','NYJ@MIA':'SUN 1 PM','TEN@JAX':'SUN 1 PM','NE@LAC':'SUN 4:05 PM','WSH@ARI':'SUN 4:25 PM','SEA@SF':'SUN 4:25 PM'}
def tos(r): 
    t=r['turnovers']; a,h=t.get(r['away'],0),t.get(r['home'],0)
    return f"{a} each" if a==h else f"{r['away']} {a}, {r['home']} {h}"
for r in rows:
    r['turnovers_note']=tos(r); r['qb_note']=qbs.get(r['game'])
tickets=[dict(game='GB@LAR',pick='LAR -2.5',price='-110 MGM',close=-2.5,result='W',clv='0.0 vs close (open LAR -3.5)',source='football-bets card 2026-11-26 Thu PRELIM (Wed call)'),
 dict(game='CHI@DET',pick='DET +1.5',price='-105 CZR (Wed call)',close=1.5,result='L',clv='0.0 vs close (open DET -2.5)',source='card 2026-11-26'),
 dict(game='KC@BUF',pick='KC +3',price='-108 FD',close=-3,result='P',clv='0.0 vs close (+0.5 vs open BUF -2.5)',source='card 2026-11-26')]
# ---------------- ablation block ----------------
grid={k:dict(fit_w2_w11=v['fit_w2_w11'],w12=v['w12']) for k,v in A['grid_rating_x_pffytd'].items()}
ablation={'scope':'W2–W12 locked games n=162 (W1 excluded: n=2; W12 DEN@PIT excluded: no lock/feature stack)','base_model_mae':A['base_pool'],'market_mae':A['mkt_pool'],
 'drop_layer_mae':A['drop'],'half_layer_mae':A['half'],'w12_only_drop_mae':A['w12drop'],'w12_base_locked15':A['base_w12'],'w12_market_locked15':A['mkt_w12'],
 'whole_model_scale_ex_hfa_pool':A['whole_pool'],'whole_model_scale_ex_hfa_w12':A['whole_w12'],'whole_model_scale_ex_hfa_fit_w2_w11':A['whole_fit'],
 'grid_rating_x_pffytd':grid,
 'out_of_sample_w12':dict(A['oos_w12'],base=A['base_w12'],market=A['mkt_w12'],
   note='Eighth blind week. Old standing pick (rating 0.25x, pff_ytd 0): W12 8.07 vs live 7.59 (+0.49), fourth straight loss; blind run -0.7, -2.3, -2.1, -0.8, +3.6, +2.6, +1.7, +0.5 (net +2.5 against). The fit-best grid on W2–W11 moved to 1.0/0 (rating full, pff_ytd off) and won W12 blind (7.00, -0.59); fit-best whole-model 0.6x also won (7.10, -0.49). First blind week where both fit-best variants beat live; W11 they both lost.'),
 'injury_scale_fit_vs_blind_w12':A['injury_scale'],'injury_helped_by_week':A['inj_helped_by_week'],
 'injury_live':dict(w12_helped=f"{A['inj_w12']['helped']}/{A['inj_w12']['n']}",pool_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",big_terms_ge_1_5_helped_pool=A['inj_pool_big_helped'],w12_big_terms=A['inj_w12']['big_terms']),
 'injury_under_shrunk_base':dict(A['shrunk'],w12_helped_shrunk=f"{A['w12_helped_shrunk']}/15"),
 'hfa_scan':A['hfa_scan'],'gap_buckets_w12_locked15':A['gap_w12_locked'],'gap_buckets_w12_all16':GB,'gap_buckets_w2_w12_locked':A['gap_pool_w2_w12_locked'],
 'home_margin_nonneutral_w2_w12':A['home_margin_nonneutral'],'home_w12':A['home_w12'],
 'fav_overproj_w12_locked15':A['fav_overproj_w12'],'mkt_fav_overproj_w12_locked15':A['mkt_fav_overproj_w12'],'fav_overproj_w12_all16':FAV16,'mkt_fav_overproj_w12_all16':MFAV16,'fav_overproj_w2_w12':A['fav_overproj_pool'],
 'mean_abs_model_vs_close':dict(w12_locked=(A['mean_abs_model_w12'],A['mean_abs_close_w12']),pool=(A['mean_abs_model_pool'],A['mean_abs_close_pool'])),
 'caveat':'Descriptive. Layers correlated; single drops overstate each. Sandmoney decides weights, Brett approves.'}
cands=[
 dict(feature='Process: freeze every window (DEN@PIT Black Friday had no lock)',bucket='Process fix',confidence='Strong (process)',n=1,evidence='The Wed freeze covered GB@LAR + the three Thanksgiving games and the Sunday freeze ran while DEN@PIT was in progress, so the Black Friday game never got a lock file. Graded here on the last pre-kick bs-line-history version (v6, 11/27 10:57 AM ET, PIT -2.06 / official -2), same fallback the shadow grader uses; no feature stack, so it sits out the ablation.',confirm_if='',falsify_if=''),
 dict(feature='Extreme |model−close| ≥8',bucket='PASS / minimum units (keep)',confidence='Strong signal',n=18,evidence='W12 one game: TEN@JAX (B$ JAX −24.5 vs −13.5, gap 10.8). JAX won by 17: ATS win for the model, but the close was closer (3.5 vs 7.25). Cumulative 3/18 on error; bucket MAE 14.59 vs 7.61.',confirm_if='',falsify_if='4+ straight wins vs close'),
 dict(feature='Process: Sunday locks on 11-28a (7:55 AM); 11-29a landed 10:10 AM',bucket='Process fix (fifth straight week)',confidence='Strong (process)',n=5,evidence='11-29a moved CAR/LV/TB/NE/MIN/NYG rows after the 7:55 AM re-stamp. The 10:51 AM line-history snapshot shows no official Sunday line changed, so no grade moved this week, but the lock injury stamp is a day old again.',confirm_if='',falsify_if=''),
 dict(feature='Process: Thanksgiving lock vs later official snapshot (KC@BUF)',bucket='Process (clarify)',confidence='Strong (process)',n=1,evidence='KC@BUF lock (Wed 4:26 PM) is KC −0.75 / official KC −1; the Thu 11:00 AM ET line-history version (pre-kick) is KC −0.55 / official KC −0.5. The grader and this postmortem use the lock. ATS is a push either way vs BUF −3, so nothing changes, but the official-line source for Thanksgiving games should be one written rule.',confirm_if='',falsify_if=''),
 dict(feature='Backup-QB games where the model disagrees with the close by ≥3',bucket='Monitor; Sandmoney replay (priority down)',confidence='Emerging signal (weakened)',n=10,evidence='W12 model 3–1 ATS in these games after 0/6: SEA@SF W (SF Mac Jones, model SF −2.5 vs SEA −1.5), NYG@IND W (McCarthy), NE@LAC W (both backups) and BAL@HOU L (Brissett). In kick order the three after BAL all went the model’s way, which meets the W11 falsify wording. Cumulative 3/10. Backup sides vs close W12 4/5 (PHI, BAL, NYG, SF yes; ARI no), W3–W12 17/32.',confirm_if='Replay shows deferring to the close when |gap|≥3 with a QB1 OUT/IR beats live by ≥0.5/game',falsify_if='model ≥55% over the next 10 such games'),
 dict(feature='IR-QB term when the backup already has several starts (BAL Brissett, PHI Milton)',bucket='New Sandmoney test (decay the IR term toward the backup’s in-season results)',confidence='Emerging signal',n=4,evidence='BAL (Lamar IR 1.5 cap) term hurt W11 (2.81) and W12 (2.16); BAL covered both (+2.5, +6.5). PHI (Hurts IR 0.76) term hurt W11 (2.65 with a LB/WR cluster) and W12 (1.40); PHI won both outright as a dog. Four team-games, two teams, same direction. W10 BAL went the other way (model too bullish on the backup), so this is about the rating plus term once the backup has a track record, not the QB baseline.',confirm_if='replay of IR-QB games with ≥2 backup starts shows a decayed term beats live by ≥0.3/game',falsify_if='next 3 such games go the term’s way'),
 dict(feature='Injury layer (points)',bucket='Decrease candidate → Sandmoney test at 0.5× (no live change)',confidence='Emerging signal',n=162,evidence='W12 helped 8/15 live (53%): 7.59 with vs 7.68 without. Not the ≥60% that would drop the idea, and blind 0.5× (7.61) did not beat live, so neither rule fired. Pool W2–W12 78/160 (49%); 9.987 with vs 9.948 without; 0.5× 9.948. Big terms ≥1.5 helped 3/4 this week (SEA@SF, NE@LAC, NYJ@MIA; BAL@HOU hurt); pool 21/46.',confirm_if='Sandmoney 2021–25 replay or W13 blind shows 0.5× ≤ live by ≥0.1/game',falsify_if='W13 helps ≥60% live'),
 dict(feature='Spread compression (model too far from zero vs the close)',bucket='Monitor; Sandmoney whole-model scale 0.6–0.8×',confidence='Insufficient evidence',n=162,evidence='W12 locked games: mean |model| 8.66 vs |close| 5.50; favorite-frame over-projection +3.26 (market −0.43). Pool W2–W12 +2.97, mean |model| 7.43 vs 5.11. Whole-model 0.6× won W12 blind (7.10 vs 7.59) after losing W11 (8.57 vs 7.69). The old standing shrink lost again (fourth straight).',confirm_if='2021–25 backtest shows a stable gain at 0.6–0.8×',falsify_if='two more blind losses for the fit-best scale'),
 dict(feature='HFA 2.0',bucket='Monitor; Sandmoney test at 1.0–1.5 (priority back up)',confidence='Emerging signal (up from Insufficient)',n=154,evidence='W12 home 7–8 non-neutral (mean −0.87, locked 15). W2–W12 home margin +0.28 at n=154, which meets the first half of the W11 rule (<1.0 at n≥150). HFA scan: fit W2–W11 prefers 1.0 (10.17 vs 10.23) and blind W12 1.0 gave 7.25 vs 7.59. W11 went the other way (8.16 vs 7.69). Needs the backtest before any change.',confirm_if='Sandmoney 2021–25 prefers ≤1.5',falsify_if='home margin above +1.5 at n≥170'),
 dict(feature='pff_ytd layer',bucket='Monitor; Sandmoney half-weight test (overlaps the DVOA shadow)',confidence='Insufficient evidence',n=162,evidence='W12 drop 7.59→7.00 (helped). Weekly drop record W5–W12: helped W5–W8 and W12, hurt W9–W11. Pool drop 9.48 vs 9.99 is in-sample; the fit-best grid moved to rating 1.0 / pff_ytd 0 and won W12 blind.',confirm_if='second straight blind win for pff_ytd 0 or 0.5',falsify_if='W13 prefers 1.0'),
 dict(feature='Mid gaps (3–8)',bucket='Monitor (no lean)',confidence='Insufficient evidence',n=76,evidence=f"W12 {GB['3-8']['beat']}/{GB['3-8']['n']} (incl. DEN@PIT; {GB['3-8']['model_mae']} vs {GB['3-8']['mkt_mae']}). Cumulative 37/76 (49%).",confirm_if='>55% over the next 20',falsify_if='≤45% at n≥80'),
 dict(feature='Q designations (0.35)',bucket='Unchanged (supported)',confidence='Emerging signal',n=209,evidence='W12 non-OL Q rows impact ≥0.2: 15/28 with box stats (54%); none of the no-stat Sunday Qs flipped after the lock. Box stats undercount IDL/FB/backup snaps. W6–W12 135/209 (65%) vs 65% implied.',confirm_if='holds 60–70%',falsify_if='>75% at n≥230'),
 dict(feature='Doubtful = 1.0',bucket='Unchanged (supported)',confidence='Emerging signal',n=32,evidence='W12 3/3 Doubtful rows no stats (incl. Mesidor LAC, Jalen Davis CIN). W4, W6–W12 32/32.',confirm_if='',falsify_if='a Doubtful starter plays'),
 dict(feature='Team-rating shrink (rating 0.25× / pff_ytd 0)',bucket='Sandmoney only',confidence='Insufficient evidence',n=162,evidence='Fourth straight blind loss (8.07 vs 7.59). Eight-week net +2.5 against.',confirm_if='',falsify_if=''),
 dict(feature='All numeric weights / positional baselines',bucket='Unchanged',confidence='Strong (process)',n=165,evidence="No live edits. Changes route through Sandmoney with Brett's approval.",confirm_if='',falsify_if=''),
]
W58=dict(n=57,mae_shadow=10.70,mae_official=11.58,mae_close=9.51,ats_shadow='16-36-5',ats_official='21-34-2',gap8_shadow='1-1',gap8_official='3-7')
shadow_k=dict(w12=dict(n=SW['n'],mae_shadow=SW['mae_shadow'],mae_official=SW['mae_official'],mae_close=SW['mae_close'],shadow_minus_official=SW['shadow_minus_official'],ats_shadow=SW['ats_shadow']['record'],ats_official=SW['ats_official']['record'],by_gap_shadow=SW['by_gap_shadow'],by_gap_official=SW['by_gap_official'],sides_differ=SW['sides_differ'],shadow_closer=SW.get('shadow_closer_to_result')),
  cumulative_w5_w12=dict(n=SC['n'],mae_shadow=SC['mae_shadow'],mae_official=SC['mae_official'],mae_close=SC['mae_close'],shadow_minus_official=SC['shadow_minus_official'],ats_shadow=SC['ats_shadow']['record'],ats_official=SC['ats_official']['record'],by_gap_shadow=SC['by_gap_shadow'],by_gap_official=SC['by_gap_official'],sides_differ=dict(n=SC['sides_differ']['n'],shadow_record=SC['sides_differ']['shadow_record']),shadow_closer=SC.get('shadow_closer_to_result')),
  window_w5_w8=W58,tracking_window=SG['tracking_window'],not_graded=SG['not_graded'],flagged_sources=['W12 DEN@PIT official = bs-line-history v6 (no lock file; flagged by the grader)'],
  source='grade_shadow_blend.mjs run on a scratch clone (/workspace/nfl-postmortem-w12/scratch) with ESPN W12 finals patched into nfl-2026.json and pull_closes.mjs --week 12 (identical closes to this postmortem for 16/16). Repo grades file committed through W11 (W12 finals not yet in repo nfl-2026.json).',
  call='KEEP TESTING (window W5–W8: error −0.88 vs official passes; ATS 16-36-5 vs 21-34-2 fails "no worse"; 8+ bucket 1-1 vs 3-7 not a loss). Post-window edge steady (W5–W12 −0.41 at n=115) but ATS vs close still worse. Owner approval needed for any promotion.')
summary=dict(games_final=16,games_pending=0,bye_teams_note='16-game slate, no byes: Wed GB@LAR, Thanksgiving CHI@DET / PHI@DAL / KC@BUF, Black Friday DEN@PIT, Sunday 9, SNF LV@CLE, MNF CAR@TB',
 model_games_n=n,model_mae=M,official_rounded_mae=O,market_mae=K,locked15_model_mae=M15,locked15_market_mae=K15,shadow_mae_grader=SW['mae_shadow'],model_beat_market_n=beat,
 model_signed_error_home_frame=SIGN16,market_signed_error_home_frame=MSIGN16,fav_frame_overprojection=FAV16,fav_frame_overprojection_locked15=A['fav_overproj_w12'],
 model_vs_market=f"Model n=16 MAE {M} (official rounded {O}); market {K}. Beat market {beat}/16. Locked 15 (ex DEN@PIT): {M15} vs {K15}. |gap|≥8: 0/1; 3–8: {GB['3-8']['beat']}/{GB['3-8']['n']}; <3: {GB['<3']['beat']}/{GB['<3']['n']}.",
 model_ats_at_close=ats_rec,tickets=tickets,tickets_note='No W12 rows in tickets-2026.json and none in ledger/actual.md; the three Wed/Thanksgiving card calls are graded from the cards (placement unconfirmed). All locks carry tickets [] and card_tickets []. After the losing Thursday, every later window was PASS.',
 lock_to_close='4 of 16 closes moved off the lock street: 2 toward the model (PHI@DAL −8.5→−9.5, NYJ@MIA +6→+6.5), 2 away (NO@CIN −9.5→−8.5, NYG@IND +4.5→+3.5).',
 cumulative=dict(model_n=149+n,model_mae=CUM_MODEL,market_n=163+n,market_mae_approx=CUM_MKT),shadow=shadow_k,
 mnf=dict(game='CAR@TB',score='CAR 38 – TB 20',actual_home_margin=-18,model_home_spread=-4.98,official=-5,model_abs_error=22.98,close_spread=-3.5,market_abs_error=21.5),
 snf=dict(game='LV@CLE',score='LV 16 – CLE 13',actual_home_margin=-3,model_home_spread=-6.17,model_abs_error=9.17,close_spread=-6.5,market_abs_error=9.5),
 lock_note='Graded on repo locks (latest pre-kick); DEN@PIT on bs-line-history v6 (no lock). Feature stacks copied from locks, not reconstructed. Sunday games frozen Sun 11/29 7:55 AM on injuries 11-28a; 11-29a landed 10:10 AM (no official line changed). Closes: ESPN summary DraftKings pickcenter post-final; identical to pull_closes.mjs --week 12 on a scratch clone. Repo has no closes/2026-w12.json yet (the Tuesday record fold writes it); desk closes/2026-w12.json written.')
week=dict(season=2026,week=12,pulled=PULLED,pulled_et=PULLED_ET,summary=summary,rows=rows,ablation=ablation,candidate_changes=cands,
 best=['SEA@SF','WSH@ARI','NO@CIN','ATL@MIN','GB@LAR'],worst=['CAR@TB','DEN@PIT','NE@LAC','PHI@DAL','BAL@HOU'],
 sign_convention='Spreads home-centric (neg = home fav). actual_margin = home - away. projected_home_margin = -home_spread.')
json.dump(week,open(f'{PUB}/postmortem/weeks/2026-W12.json','w'),indent=1)
keys=['espn_id','game','away','home','away_score','home_score','status','actual_home_margin','espn_open_spread','monday_open_street','close_spread','open_total','close_total','model_home_spread','official_b_line','lock_frozen_at','lock_source','model_projected_home_margin','model_abs_error','model_signed_error','market_projected_home_margin','market_abs_error','market_signed_error']
json.dump(dict(season=2026,week=12,pulled=PULLED,pulled_et=PULLED_ET,note='Finals = ESPN summary (all STATUS_FINAL), cross-checked against the ESPN scoreboard week=12 (16/16 agree). Closes = ESPN DraftKings pickcenter home close pulled post-MNF 2026-12-01 (identical to pull_closes.mjs --week 12; repo closes/2026-w12.json not written yet, the Tuesday record fold owns it). No Week 12 openers file: monday_open_street null. Model lines from latest pre-kick locks; DEN@PIT from bs-line-history v6 (no lock).',
 sign_convention='Spreads home-centric (neg = home favored). actual_margin = home - away. projected_home_margin = -home_spread.',games=16,summary=dict(model_mae=M,official_mae=O,market_mae=K,model_beat_market_n=beat,n=16),
 rows=[{k:r.get(k) for k in keys} for r in rows]),open(f'{PUB}/postmortem/weeks/2026-W12-results.json','w'),indent=1)
# ---------------- cumulative features.json ----------------
F=json.load(open(f'{PUB}/postmortem/cumulative/features.json'))
F['updated']=PULLED
if '2026-W12' not in F['weeks_graded']: F['weeks_graded'].append('2026-W12')
F['notes']=f'W12 complete (16/16). Model MAE {M} vs market {K} (locked 15: {M15} vs {K15}); beat market {beat}/16; ATS at close {ats_rec}. DEN@PIT had no lock (graded on bs-line-history v6). Eighth blind shrink test lost for the standing pick (fourth straight), but fit-best grid (1.0/0) and 0.6x whole-model won W12 blind. Injury layer 8/15 (neither rule fired). Backup-QB disagreement games 3-1 this week (3/10 cumulative). HFA up to Emerging (+0.28 at n=154). Shadow W5–W12 9.62 vs 10.03, KEEP TESTING. No weight edits.'
f=F['features']
def upd(k,**kw):
    f.setdefault(k,{}).update(kw); f[k]['games_with_model']=149+n
upd('prior',label='Insufficient evidence (shrink falsified out of sample)',trend='Keep live rating; shrink stays a Sandmoney-only idea',notes='Blind standing-pick run W5–W12: −0.7, −2.3, −2.1, −0.8, +3.6, +2.6, +1.7, +0.5 (net +2.5 against). W12 drop-rating 7.59→8.15. Fit-best whole-model 0.6× won W12 blind (7.10).',ablation_w2_w12={'drop':A['drop']['prior'],'half':A['half']['prior'],'base':A['base_pool']},w12_drop=A['w12drop']['prior'])
upd('large_model_market_gap',label='Strong signal',trend='PASS / minimum units (keep)',notes='W12 TEN@JAX gap 10.8: ATS win, lost to close on error (7.25 vs 3.5). 3/18.')
upd('mid_gap_value',label='Insufficient evidence',trend='Monitor',notes=f"W12 {GB['3-8']['beat']}/{GB['3-8']['n']} incl. DEN@PIT; cumulative 37/76 (49%).")
upd('pff_ytd',label='Insufficient evidence',trend='Monitor; Sandmoney half-weight test',notes='W12 drop helped (7.59→7.00). Weekly drop record W5–W12: helped 5, hurt 3. Fit-best grid moved to 1.0/0 and won W12 blind.',ablation_w2_w12={'drop':A['drop']['pff_ytd'],'half':A['half']['pff_ytd'],'base':A['base_pool']},w12_drop=A['w12drop']['pff_ytd'])
upd('injury',label='Emerging signal (decrease candidate)',trend='Sandmoney test at 0.5× (no live change)',notes='W12 helped 8/15 (7.59 with vs 7.68 without); blind 0.5× 7.61; neither the drop (≥60%) nor the confirm (0.5× better by 0.1) rule fired. Pool W2–W12 78/160, 9.987 with vs 9.948 without.',ablation_w2_w12={'drop':A['drop']['injury'],'half':A['half']['injury'],'base':A['base_pool']},w12_drop=A['w12drop']['injury'])
upd('non_qb_injury_clusters',label='Emerging signal (over-weight when stacked on an IR QB term)',trend='Monitor; part of the 0.5× test',notes='W12 big terms 3/4 helped (SEA@SF, NE@LAC, NYJ@MIA); BAL@HOU (+2.16: Lamar IR 1.5 + Madubuike/Hawkins) hurt 2.16, the third straight stacked BAL term to miss. Pool big terms 21/46 (46%).')
upd('qb1_out_cap',label='Emerging signal (weakened)',trend='Sandmoney replay; PASS flag priority down',notes='W12 model 3–1 ATS in backup-QB games with |gap|≥3 (SEA@SF, NYG@IND, NE@LAC W; BAL@HOU L); cumulative 3/10. Backup sides W12 4/5, W3–W12 17/32. New: IR-QB term with an experienced backup (BAL Brissett, PHI Milton) hurt in 4/4 team-games W11–W12.')
upd('qb_q_at_inactives',label='Strong (process)',notes='W12: Sunday locks on 11-28a (7:55 AM); 11-29a landed 10:10 AM. No official line changed. Fifth straight week. Black Friday DEN@PIT never frozen.')
upd('doubtful_full_out',label='Emerging signal',trend='Unchanged (supported)',notes='32/32 through W12 (W12 3/3).')
upd('q_designation_035',label='Emerging signal',trend='Unchanged (supported)',notes='W12 15/28 non-OL (54%), no post-lock flips; W6–W12 135/209 (65%).')
upd('hfa',label='Emerging signal',trend='Sandmoney test at 1.0–1.5 (priority up)',ablation_w2_w12_drop=A['drop']['hfa'],notes='W12 home 7–8 (locked 15, mean −0.87); drop-HFA 7.59→6.92. W2–W12 home +0.28 (n=154), meets the <1.0 at n≥150 half of the rule; backtest still needed.')
for k in ['madden','pff','sos','fa','draft','return']: upd(k,ablation_w2_w12_drop=A['drop'][k])
upd('ats_coach',ablation_w2_w12_drop=A['drop']['coach']); upd('travel_sched',ablation_w2_w12_drop=A['drop']['travel'])
upd('shadow_dvoa_blend',label='Insufficient evidence',trend='KEEP TESTING (post-window)',notes=f"W12 shadow {SW['mae_shadow']} vs official {SW['mae_official']} (close {SW['mae_close']}); ATS {SW['ats_shadow']['record']} vs {SW['ats_official']['record']}. W5–W12 n={SC['n']} {SC['mae_shadow']} vs {SC['mae_official']} (close {SC['mae_close']}); ATS {SC['ats_shadow']['record']} vs {SC['ats_official']['record']}.")
upd('lock_coverage',label='Strong (process)',trend='Freeze every window incl. Black Friday',notes='W12 DEN@PIT no lock file; graded on bs-line-history v6. KC@BUF lock (official +1) vs Thu pre-kick snapshot (+0.5).')
upd('spread_compression',label='Insufficient evidence',trend='Sandmoney whole-model 0.6–0.8×',notes=f"W12 locked mean |model| {A['mean_abs_model_w12']} vs |close| {A['mean_abs_close_w12']}; fav-frame +{A['fav_overproj_w12']} (mkt {A['mkt_fav_overproj_w12']}). Pool +{A['fav_overproj_pool']}. 0.6× won W12 blind, lost W11.")
upd('ir_qb_experienced_backup',label='Emerging signal',trend='New Sandmoney test',notes='BAL Lamar IR term hurt W11 2.81, W12 2.16; PHI Hurts IR term hurt W11 2.65, W12 1.40. Backups had multiple starts; teams covered all four.')
ag=F['aggregate']
ag.update(model_mae_w12=M,official_rounded_mae_w12=O,market_mae_w12=K,model_mae_w12_locked15=M15,market_mae_w12_locked15=K15,model_games_w12=[r['game'] for r in rows],model_abs_errors_w12={r['game']:r['model_abs_error'] for r in rows},
 model_beat_market_w12=beat,extreme_gap_beat_w12='0/1',extreme_gap_beat_cum_w2_w12='3/18',mid_gap_beat_cum_w2_w12='37/76',fav_frame_overprojection_w12=FAV16,fav_frame_overprojection_w12_locked15=A['fav_overproj_w12'],fav_frame_overprojection_w2_w12=A['fav_overproj_pool'],
 model_signed_error_home_w12=SIGN16,model_ats_at_close_w12=ats_rec,light_ablation_w2_w12=ablation,model_mae_cumulative=CUM_MODEL,market_mae_cumulative_approx=CUM_MKT,model_n=149+n,market_n=163+n)
json.dump(F,open(f'{PUB}/postmortem/cumulative/features.json','w'),indent=1)
# ---------------- injury valuation week file ----------------
games=[]
for r in rows:
    fs=r['feature_stack']; Ly=fs.get('layers_home_minus_away',{}); a=r['actual_home_margin']; p=-r['model_home_spread']
    if not r['feature_stack_available']:
        games.append(dict(game=r['game'],note='no lock; injury term not on file; not graded for injury'),); continue
    i=Ly.get('injury',0) or 0; sb=p-0.75*Ly.get('prior',0)-Ly.get('pff_ytd',0)
    games.append(dict(game=r['game'],injury_home_minus_away=i,injury_pulled=fs.get('injury_pulled'),injury_away=fs.get(f"away_{r['away']}",{}).get('injury'),injury_home=fs.get(f"home_{r['home']}",{}).get('injury'),
      model_abs_error=r['model_abs_error'],abs_error_without_injury=round(abs(p-i-a),2),injury_reduced_error=round(abs(p-i-a)-abs(p-a),2),shrunk_base_abs_error=round(abs(sb-a),2),shrunk_base_without_injury=round(abs(sb-i-a),2)))
iv=dict(season=2026,week=12,reviewed='2026-12-01',
 source_locks='repo postmortem/locks 2026-w12-*; projections injury-valuation/weeks/2026-W12-sunday.json (FINAL 11-27b) + 2026-W12-{gb-lar,chi-det,phi-dal,kc-buf}.json (11-25b); lock pulls 11-25b (Wed/Thanksgiving), 11-28a (Sunday, re-stamped Sun 7:55 AM), 11-29a (SNF), 11-30a (MNF). DEN@PIT: no lock, excluded.',
 summary=dict(games=16,games_with_injury_stack=15,games_with_nonzero_term=A['inj_w12']['n'],helped_live=A['inj_w12']['helped'],helped_shrunk=A['w12_helped_shrunk'],w12_mae_with=A['base_w12'],w12_mae_without=A['w12drop']['injury'],w12_mae_half=A['injury_scale']['x0.5']['w12'],
   pool_w2_w12_mae_with=A['base_pool'],pool_w2_w12_mae_without=A['drop']['injury'],pool_w2_w12_mae_half=A['half']['injury'],pool_helped=f"{A['inj_pool']['helped']}/{A['inj_pool']['n']}",helped_by_week=A['inj_helped_by_week'],big_terms_pool=A['inj_pool_big_helped']),
 qb1_out=[dict(team='PHI',qb='Jalen Hurts IR (0.76) → Joe Milton (21/31)',market='close DAL −9.5 (B$ DAL −10)',result='PHI won 39–38',read='backup side won outright again; PHI term (net +1.40 toward DAL) hurt 1.40. Second straight PHI IR term to miss.'),
   dict(team='BAL',qb='Lamar Jackson IR (1.5 cap) → Jacoby Brissett (13/27)',market='close HOU −6.5 (B$ HOU −13)',result='HOU won 26–23',read='backup side covered +6.5; BAL term (net +2.16, Lamar + Madubuike + Hawkins) hurt 2.16. Second straight BAL stacked term to miss.'),
   dict(team='NYG',qb='Jaxson Dart IR (0.51) → J.J. McCarthy (13/22)',market='close NYG −3.5 (B$ NYG −8.5)',result='NYG won 34–30',read='backup side covered by 0.5; the IND term was larger (net −1.08 toward NYG) and hurt 1.08.'),
   dict(team='SF',qb='Brock Purdy OUT (1.5) → Mac Jones (18/35)',market='close SEA −1.5 (B$ SF −2.5)',result='SF won 20–17',read='backup side won outright; the term (net −2.93 toward SEA) still helped 2.25 because the rating had SF bigger.'),
   dict(team='NE + LAC',qb='Drake Maye OUT (1.5) → Tommy DeVito (17/22); Justin Herbert OUT (1.5) → DJ Uiagalelei (15/34)',market='close NE −3 (B$ NE −7)',result='NE won 35–10',read='both QB terms 1.5; LAC carried more (net −1.73 toward NE) and it helped 1.73. Excluded from the backup-side count.'),
   dict(team='ARI',qb='Carson Beck OUT (manual 0.45) → Kedon Slovis / Josh Johnson',market='close WSH −6.5 (B$ WSH −8)',result='WSH won 27–17 (ARI 6 TO)',read='backup side lost; term (net −0.78 toward WSH) helped 0.78.'),
   dict(team='MIA / MIN',qb='McCord (Willis IR) and Cousins (no Murray row): no live QB term',market='—',result='MIA lost by 11; MIN won by 14',read='excluded from the count (no live term).')],
 qb1_out_cumulative='Backup sides vs close W12 4/5 (PHI, BAL, NYG, SF yes; ARI no); W3–W12 17/32. Model ATS in backup-QB games with |gap|≥3: W12 3–1 (SEA@SF, NYG@IND, NE@LAC W; BAL@HOU L), cumulative 3/10.',
 q_designations=dict(priced=0.35,box_score_check='Non-OL Q rows on, impact ≥0.2: 15/28 with box stats (54%) vs 65% implied. No post-lock OUT flips among the no-stat Sunday Qs (checked 11-29a). No-stat Qs: Jacobs, Franklin (GB), Wonnum, Clark (DET), Benford (BUF), Gilliam (NE), Tuipulotu, Still (LAC), Higgins (CIN), Onyemata, Phillips (NYJ), Bowers (LV), Boston (CLE). Box stats undercount IDL/FB rotation snaps. W6–W12 135/209 (65%).',rows=Q),
 doubtful=dict(rows='3/3 Doubtful rows no box stats (incl. Akheem Mesidor LAC, Jalen Davis CIN)',read='supports Doubtful = 1.0 (32/32 W4, W6–W12)'),
 clusters=[dict(game='BAL@HOU',term=2.16,note='BAL Lamar IR 1.5 + Madubuike OUT (0.45) + Hawkins OUT; HOU Hunter OUT. HOU won by 3; hurt 2.16'),
   dict(game='SEA@SF',term=-2.93,note='SF Purdy OUT 1.5 + Pearsall/Tonges/McKivitz IR, Evans Q; SEA Nelson/Lucas OUT. SF won by 3; helped 2.25'),
   dict(game='NE@LAC',term=-1.73,note='LAC Herbert OUT 1.5 + Derwin James IR vs NE Maye OUT 1.5 + A.J. Brown OUT; NE won by 25; helped 1.73'),
   dict(game='NYJ@MIA',term=-1.71,note='MIA IDL cluster (Sieler, Biggers, Grant, Phillips IR) + Achane IR; NYJ won by 11; helped 1.71'),
   dict(game='PHI@DAL',term=1.40,note='PHI Hurts IR 0.76 + Baun IR; PHI won by 1; hurt 1.40'),
   dict(game='CAR@TB',term=1.28,note='CAR CB cluster (Evans, Horn IR) + Okereke OUT vs TB Winfield OUT; CAR won by 18; hurt 1.28 (MNF 11-30a)')],
 position_read='QB terms helped where the backup was new in our W10–W12 notes (SF Mac Jones, LAC Uiagalelei) and in ARI (Josh Johnson, second straight start), and hurt where the IR term sat on a backup with a run of starts (BAL Brissett, third straight; PHI Milton, second straight). BAL and PHI covered both W11 and W12. That reads as a replacement-quality question, not a QB baseline, and it is two teams. CB clusters: CAR (term toward TB) hurt in a CAR blowout win. IDL cluster MIA helped. Q 0.35 on target cumulatively (65%); Doubtful 1.0 holds (32/32). Home 7–8 this week, so no home-sweep confound like W11. No positional baseline moves.',
 games=games)
json.dump(iv,open(f'{PUB}/injury-valuation/weeks/2026-W12.json','w'),indent=1)
P=json.load(open(f'{PUB}/injury-valuation/positional-values.json'))
P['last_postmortem_review']=dict(week='2026-W12',reviewed=PULLED,historical_adjustments_written=False,note='No baseline edits. Injury layer helped 8/15 (53%); pool W2–W12 78/160, 9.987 with vs 9.948 without: still a team-term scale question (0.5× Sandmoney test). IR-QB terms with experienced backups (BAL Brissett, PHI Milton) hurt 4/4 team-games W11–W12: replacement quality, not the QB1 baseline. Backup sides W3–W12 17/32. Q 0.35 W6–W12 65%; Doubtful 1.0 32/32.')
json.dump(P,open(f'{PUB}/injury-valuation/positional-values.json','w'),indent=2)
json.dump(dict(M=M,O=O,K=K,M15=M15,K15=K15,beat=beat,CUM_MODEL=CUM_MODEL,CUM_MKT=CUM_MKT,ats=ats_rec,FAV16=FAV16,MFAV16=MFAV16,SIGN16=SIGN16,MSIGN16=MSIGN16,GB=GB),open(f'{W}/w12_summary.json','w'),indent=1)
print(M,O,K,M15,K15,beat,CUM_MODEL,CUM_MKT,ats_rec,SW['mae_shadow'],SC['mae_shadow'],SC['mae_official'])
