#!/usr/bin/env python3
"""Write weeks/2026-W14.md (A–K) from weeks/2026-W14.json + /workspace/nfl-postmortem-w14 scratch files. Adapted from write_md_2026_w13.py."""
import json, os
PUB=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W='/workspace/nfl-postmortem-w14'
J=json.load(open(f'{PUB}/postmortem/weeks/2026-W14.json')); S=J['summary']; rows=J['rows']; A=json.load(open(f'{W}/w14_abl.json')); X=json.load(open(f'{W}/w14_summary.json'))
R={r['game']:r for r in rows}; sw=S['shadow']['w14']; sc=S['shadow']['cumulative_w5_w14']; GB=A['gap_w14']; PG=A['gap_pool_w2_w14_locked']
PS=A['postlock_sensitivity_w14']
def kick(r):
    if r['window']!='SUN_PM': return r['window']
    t=r['lock_frozen_at'] and None
    k={'LAC@LV':'SUN 4:05 PM','KC@CIN':'SUN 1 PM','LAR@SF':'SUN 4:25 PM','NYG@SEA':'SUN 4:25 PM'}.get(r['game'],'SUN 1 PM')
    return k
L=[]; P=L.append
P('# Week 14 2026 — Model Postmortem\n')
P(f"_Pulled Tue 2026-12-15 ~{J['pulled_et'].split(' ',1)[1]} (Tuesday postmortem). All 15 games are FINAL on the ESPN scoreboard and summary APIs, including MNF PIT@JAX (byes ARI, DAL; TNF MIN@NE Thu 12/10, twelve Sunday games, SNF BUF@GB, MNF PIT@JAX). Primary DV = |projected_margin − actual_margin|._\n")
P('**Sign convention:** spreads are home-centric (negative = home favored). `projected_home_margin = −home_spread`. `actual_home_margin = home_score − away_score`. Error = projected − actual.\n')
P('**Locks graded:** the frozen lock file per game (`data/postmortem/locks/2026-w14-*.json`, all 15 games + sunday-freeze-summary):')
P('- TNF MIN@NE: Wed 12/9 4:27 PM ET, injuries 12-09b (FINAL).')
P('- Sunday 1 PM / 4 PM (12 games): **Sun 12/13 7:49 AM ET**, injuries **12-11b** (Friday FINAL).')
P('- SNF BUF@GB: Sun 12/13 7:11 PM ET, 12-13b. MNF PIT@JAX: Mon 12/14 7:07 PM ET, 12-14a (B$ JAX −5.5 = street, no ticket).\n')
mv='; '.join(f"{g} {a:+g}→{b:+g} (official {c:+g}→{d:+g})" for g,a,b,c,d,e,f in PS['moved'])
P(f"**Lock vs later pre-kick snapshot (process flag, seventh straight week):** the Sun 10:05 AM ET injury pull (12-13a) landed after the 7:49 AM Sunday lock, and the last pre-kick line-history versions (~10:54 AM ET) show different raw B$ lines for seven Sunday games: {mv}. Official changed for **LAC@LV (−7.5→−7)** and **NYG@SEA (−11→−10.5)**. The lock files were not re-frozen. This postmortem grades the lock files. Sensitivity on the later versions: MAE **{PS['postlock_mae']}** vs lock **{PS['lock_mae']}**, no material change.\n")
P('Feature stacks were copied from the locks, **not reconstructed** (layers, HFA, chips, injury per side all present for 15/15).\n')
P('**Finals and closes:** finals from the ESPN summary API, cross-checked against the ESPN scoreboard (week=14): 15/15 agree. Closes are the post-final ESPN summary DraftKings pickcenter home close (book of record); `pull_closes.mjs --week 14` in a temp worktree gave identical opens/closes/totals for 15/15. Its score columns read repo `nfl-2026.json`, which has no W14 finals yet (the record routine owns that file), so the worktree copy had the verified ESPN finals patched in. `data/closes/2026-w14.json` is committed here with this postmortem; repo `nfl-2026.json` is not touched. No Week 14 openers file, so the ESPN open is the only open. Data caveat: repo `nfl-2026.json` lists KC@CIN at 21:25Z (4:25 PM ET); ESPN has 18:00Z (1 PM ET). No line-history version falls between the two, so nothing graded here changes.\n')
P('## A. Executive Summary\n')
P(f"- **Games final:** 15 / 15. **Model coverage:** 15 locked. **Not graded:** none.")
P(f"- **Model MAE:** **{S['model_mae']:.2f}** (official rounded {S['official_rounded_mae']:.2f}). **Market (DK close) MAE:** **{S['market_mae']:.2f}**. The model lost to the close by **{S['model_mae']-S['market_mae']:.2f}** and won **{S['model_beat_market_n']}/15** head-to-head (no ties). All 15 were locked, so locked-only = full slate.")
P(f"- **ATS vs close** (official rounded vs DK close): **{S['model_ats_at_close']}** — the 2 pushes are DEN@NYJ and NO@CAR, where the official line equaled the close (no side), counted as pushes the way `grade_shadow_blend.mjs` does.")
P(f"- **Bias:** signed error in the home frame **{S['model_signed_error_home_frame']:+.2f}** (market {S['market_signed_error_home_frame']:+.2f}); home teams went **{A['home_w14']['wins']}–{15-A['home_w14']['wins']}** (mean home margin +{A['home_w14']['mean']}). Favorite frame: the model over-projected its favorites by **{S['fav_frame_overprojection']:+.2f}**, the market by **{S['market_fav_frame_overprojection']:+.2f}** — a chalk-loses week for both. Mean |model| {A['mean_abs_model_w14']} vs |close| {A['mean_abs_close_w14']}. One model favorite of 7+ lost outright (LV −7.5 vs LAC, 18–41); market favorites PHI −3, LV −3, BAL −2.5, KC −1.5, HOU −3 also lost.")
P(f"- **Tenth blind shrink test:** the old standing pick (rating 0.25×, pff_ytd 0) **won** blind, **10.69 → 9.91** (second straight; ten-week net +1.0 against). Fit-best grid **1.0 / 0** beat live (**{A['grid_rating_x_pffytd']['1.0/0']['w14']}**, third straight), whole-model **0.6×** beat live (**{A['whole_w14']['0.6']}**, third straight blind win; 0.5× best at {A['whole_w14']['0.5']}).")
P(f"- **Injury layer:** helped **{A['inj_w14']['helped']}/15** ({A['base_w14']:.2f} with vs {A['w14drop']['injury']:.2f} without); blind 0.5× **{A['injury_scale']['x0.5']['w14']:.2f}** beat live by 0.15 (first week since W11 the confirm half fired; the drop half did not). Pool W2–W14 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']} with vs {A['drop']['injury']} without.")
P(f"- **Disagreement:** one game at |gap|≥8 — **TEN@DET** (+9.1) falsified (cumulative **{PG['8+']['beat']}/{PG['8+']['n']}**). Mid gaps (3–8) **{GB['3-8']['beat']}/{GB['3-8']['n']}** ({GB['3-8']['model_mae']} vs {GB['3-8']['mkt_mae']}), cumulative **{PG['3-8']['beat']}/{PG['3-8']['n']}**. <3 **{GB['<3']['beat']}/{GB['<3']['n']}**.")
P(f"- **Best:** BUF@GB **0.09** (SNF), MIN@NE 0.70 (TNF; gap +2.8 confirmed), DEN@NYJ 1.21, TB@BAL 2.80 (gap −6.3 confirmed, TB won outright), ATL@CLE 5.21 (gap +5.8 confirmed). **Worst:** IND@PHI **31.04** (PHI −4, lost 0–27), LAC@LV 30.45 (LV −7.5 lost by 23; gap 4.5 falsified), NYG@SEA 17.05 (beat the close), PIT@JAX 12.28 (MNF; on the market), TEN@DET 11.63 (8+ gap falsified).")
P(f"- **Tickets:** no rows in `tickets-2026.json` (W1–W4 only) and `ledger/actual.md` is empty, so placement is unconfirmed. Five straights on the Thu 12/10 card (lock `card_tickets`): **CLE −3.5** (+100, $75) **W**, CLV −0.5; **HOU −3** (−110, $150) **L**, CLV 0.0; **PHI −2.5** (−107, $75) **L**, CLV +0.5; **LV −2.5** (−118, $75) **L**, CLV +0.5; **CAR −5.5** (−108, $150) **W**, CLV +1.5. Card **2–3**, **{S['card_straights_pl_usd']:+.2f} USD** at listed stakes (optional $50 CAR+HOU parlay lost if placed); CLV +0.4 avg, 4/5 at or better than close. Watches: CIN +3 and TB +3 would have won (both dogs won outright); LAR +7 and PIT +7 would have lost. Passes: DET −9.5 correct; SEA −7.5 would have won.")
P(f"- **Lock-to-close:** {S['lock_to_close']}")
P(f"- **Shadow (DVOA blend, post-window):** W14 **{sw['mae_shadow']}** vs official {sw['mae_official']} vs close {sw['mae_close']}; ATS {sw['ats_shadow']} vs {sw['ats_official']}. W5–W14 (n={sc['n']}) {sc['mae_shadow']} vs {sc['mae_official']}. Call stays **KEEP TESTING**.")
P(f"- **Cumulative W1–W14:** model **{S['cumulative']['model_mae']:.2f}** (n={S['cumulative']['model_n']}) vs market ≈ **{S['cumulative']['market_mae_approx']:.2f}** (n={S['cumulative']['market_n']}).")
P('- **Learning posture:** **no live weight edits.** Official B$ lines, record, ATS and bet history untouched.\n')
P('## B. Prediction Accuracy Table\n')
P('| Game | Window | Score (A–H) | Margin (H−A) | Model spr | Official | Model AE | Close spr | Mkt AE | Gap (close−model) | Beat mkt | ATS (official) | Class | Turnovers |')
P('|---|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|---|')
for r in rows:
    P(f"| {r['game']} | {kick(r)} | {r['away_score']}–{r['home_score']} | {r['actual_home_margin']:+d} | {r['model_home_spread']:+.2f} | {r['official_b_line']:+g} | {r['model_abs_error']:.2f} | {r['close_spread']:+g} | {r['market_abs_error']:.1f} | {r['model_vs_market_spread_gap']:+.2f} | {'Y' if r['model_beat_market'] else 'N'} | {r['model_ats_at_close']['result']} | {r['classification']} | {r['turnovers_note']} |")
P('\nClasses use the W12 rules (catastrophe = abs error ≥20 or a projected ≥7-pt favorite lost outright; miss ≥10; strong <4.5 or confirmed disagreement ≥3 that beat the close with error <7). ATS is computed here (official rounded line vs DK close; official = close → push).\n')
P('## C. Five Best Predictions\n')
P(f"1. **BUF@GB (SNF)**: error **0.09** (mkt 0.5; gap −0.6). B$ BUF −3.09, close BUF −2.5; BUF won 40–37 (Allen 28/34; BUF 2 TO). Rating (−4.83) carried it; pff (+0.82 toward GB) and injury (−0.90 toward BUF) roughly offset. **Coincidental**: on the market's number. The card passed SNF.")
P(f"2. **MIN@NE (TNF)**: error **0.70** (mkt 3.5; gap **+2.8** confirmed). B$ MIN −1.70; the market went from NE −4.5 (open) to MIN −4.5 on Maye OUT; MIN won 10–9 with DeVito 16/33 for NE. The model priced Maye at 1.5 (net injury −1.39 toward MIN; neutral, 0.70 vs 0.69 without) and let the rating (−3.50) do the rest. **Possible signal**: the market over-moved on a QB1-out with an experienced backup (DeVito, fourth start); NE also won outright with him in W13.")
P(f"3. **DEN@NYJ**: error **1.21** (mkt 1.0; gap −0.2). B$ DEN −3.21 = close −3; DEN won 24–22. Agreement game. **Coincidental.**")
P(f"4. **TB@BAL**: error **2.80** (mkt 3.5; gap **−6.3** confirmed). B$ TB −3.80 vs close BAL −2.5; TB won 33–32 (BAL 3 TO, Brissett 19/28). Rating (−4.03 toward TB) set the side; the injury term (−3.36 toward TB: Lamar IR 1.5 + Hendrickson OUT + Bateman D) overshot — error would have been 0.56 without it. **Possible signal** for the rating side; the injury term is the third BAL/Brissett game in a row where it went too far. Card watch TB +3 would have won.")
P(f"5. **ATL@CLE**: error **5.21** (mkt 11.0; gap **+5.8** confirmed). B$ CLE −8.79 vs close −3; CLE won 27–13 (Shedeur Sanders 30/33; Dalton 23/41 for ATL). Rating (+4.54) and injury (+2.35: ATL Penix IR 1.5 + front-seven IR) both toward CLE; the injury term helped 2.35. The CLE −3.5 card ticket won. **Possible signal** (QB-out term with a declining veteran backup worked here).\n")
P('## D. Five Worst Predictions\n')
P(f"1. **IND@PHI**: error **31.04** (mkt 30.0; gap +1.0). B$ PHI −4.04, close −3; IND won 27–0. Milton 10/18 then McKee 7/8 for PHI (Hurts IR); PHI 2 TO. Rating (+1.82), pff_ytd (+0.98), HFA 2 leaned PHI; the injury term (−1.98 toward IND: Hurts IR 1.0 + Baun IR + CB room OUT) pointed the right way and helped 1.98 but was far too small. Catastrophe by error size (≥20); both model and market missed by 30. **Mostly variance**, with a **possible signal** that a backup-QB team with a gutted CB room was under-priced by everyone. The PHI −2.5 card ticket lost.")
P(f"2. **LAC@LV**: error **30.45** (mkt 26.0; gap **+4.45** falsified). B$ LV −7.45 vs close LV −3; LAC won 41–18 (Herbert 18/26; LV Mendoza 17/33 then O'Connell 6/12). Catastrophe: a projected 7.5-pt favorite lost by 23. Rating (+4.43 toward LV) and injury (+2.49 toward LV: LAC Derwin James, Slater, Biadasz, Perryman IR; Vidal D) stacked on the same side; the injury term hurt 2.49. **Possible signal**: same-side rating + injury stacks (W13 LAC@TB had the same shape) and season-long IR clusters that the 2026 rating may already reflect. The LV −2.5 card ticket lost.")
P(f"3. **NYG@SEA**: error **17.05** (mkt 18.5; gap +1.5). B$ SEA −10.95, close −9.5; SEA won 38–10 (NYG McCarthy 17/30, 2 TO). Agreement game; blowout past both; beat the close. **Variance.** The card passed SEA −7.5 (would have won).")
P(f"4. **PIT@JAX (MNF)**: error **12.28** (mkt 12.0; gap −0.3). B$ JAX −5.72 (official −5.5 = street at lock), close −6; JAX won 27–9 (Rudolph 19/30). Agreement game. **Variance.** No ticket; the PIT +7 watch would have lost. (Lawrence is Q/concussion protocol on the 12-15a sheet — a Week 15 item.)")
P(f"5. **TEN@DET**: error **11.63** (mkt 2.5; gap **+9.13**, the week's only 8+ gap, falsified). B$ DET −18.63 vs close −9.5; DET won 31–24 (Cam Ward 29/40, no turnovers). Rating (+9.85), pff_ytd (+4.0), Madden (+1.59) and PFF (+1.61) all toward DET; injury −0.58 toward TEN (DET Sewell OUT, Campbell/Hutchinson IR) helped 0.58. **Likely predictive signal** for the existing rule: extreme gaps belong to the market ({PG['8+']['beat']}/{PG['8+']['n']}). The card passed DET −9.5.\n")
P(f"Also: **LAR@SF** 11.24 (mkt 10.5): B$ SF −3.76 vs close −4.5; SF won 27–12 (LAR 2 TO). **CHI@MIA** 10.23 (mkt 10.5): B$ CHI −16.23 vs −16.5; CHI won by 6 with MIA's McCord (Willis Q at lock, sat); injury −1.85 toward CHI hurt 1.85; beat the close by 0.27. **NO@CAR** 9.87 (mkt 10.0): B$ CAR −7.13 = close −7; CAR won 52–35; the CAR −5.5 card ticket won (CLV +1.5). **KC@CIN** 9.67 (mkt 11.5): B$ CIN −0.33 vs KC −1.5, CIN won 30–20 (KC 3 TO); beat the close.\n")
P('## E. Feature-Level Analysis\n')
P(f"### Light ablation (descriptive, W2–W14 locked games, n={A['n_pool']}; W12 DEN@PIT out)\n")
P(f"Base model MAE **{A['base_pool']}**; market **{A['mkt_pool']}**.\n")
P(f"| Layer dropped | Pool MAE | W14 MAE (base {A['base_w14']}) |")
P('|---|---:|---:|')
for k,lab in [('prior','prior (rating)'),('pff_ytd','pff_ytd'),('injury','injury'),('madden','madden'),('pff','pff (2025)'),('hfa','HFA'),('travel','travel'),('coach','coach'),('ats','ats')]:
    P(f"| {lab} | {A['drop'][k]} | {A['w14drop'][k]} |")
for k in ['sos','fa']: P(f"| {k} | {A['drop'][k]} | — |")
P(f"\nThis week dropping the rating (→{A['w14drop']['prior']}), Madden (→{A['w14drop']['madden']}) or pff_ytd (→{A['w14drop']['pff_ytd']}) helped; dropping HFA hurt a lot (→{A['w14drop']['hfa']}) and travel hurt (→{A['w14drop']['travel']}). pff_ytd removal helped the week for the third straight time and the pool by {A['base_pool']-A['drop']['pff_ytd']:.2f} (in-sample).\n")
P('**Grid (rating × pff_ytd), fit on W2–W13 vs blind W14:**\n')
P('| rating / pff_ytd | Fit W2–W13 | W14 |'); P('|---|---:|---:|')
G=A['grid_rating_x_pffytd']
for k,lab in [('0.25/0','0.25 / 0 (old standing pick)'),('0.5/0','0.5 / 0'),('1.0/0','1.0 / 0 (fit-best)'),('1.0/0.5','1.0 / 0.5'),('1.0/1.0','1.0 / 1.0 (live)')]:
    P(f"| {lab} | {G[k]['fit_w2_w13']} | {G[k]['w14']} |")
wh=A['whole_w14']
P(f"\nWhole-model scale (ex-HFA) on W14: 0.25× {wh['0.25']}, 0.4× {wh['0.4']}, 0.5× {wh['0.5']}, 0.6× {wh['0.6']}, 0.8× {wh['0.8']}, 1.0× {wh['1.0']}. Fit W2–W13 best is 0.6× ({A['whole_fit']['0.6']} vs {A['whole_fit']['1.0']}).\n")
I=A['injury_scale']
P(f"**Injury scale, fit W2–W13 vs blind W14:** 1.0× {I['x1']['fit']} / {I['x1']['w14']}; 0.75× {I['x0.75']['fit']} / {I['x0.75']['w14']}; 0.5× {I['x0.5']['fit']} / {I['x0.5']['w14']}; 0× {I['x0']['fit']} / {I['x0']['w14']}; big-only 0.5× {I['big_only_x0.5']['fit']} / {I['big_only_x0.5']['w14']}.\n")
H=A['hfa_scan']
P(f"**HFA scan (non-neutral HFA reset), fit / W14 / pool:** 2.0 {H['h2']['fit']} / {H['h2']['w14']} / {H['h2']['pool']}; 1.5 {H['h1.5']['fit']} / {H['h1.5']['w14']} / {H['h1.5']['pool']}; 1.0 {H['h1']['fit']} / {H['h1']['w14']} / {H['h1']['pool']}; 0.5 {H['h0.5']['fit']} / {H['h0.5']['w14']} / {H['h0.5']['pool']}.\n")
P(f"**Gap buckets W14:** <3 n={GB['<3']['n']}, {GB['<3']['beat']} beat ({GB['<3']['model_mae']} vs {GB['<3']['mkt_mae']}); 3–8 n={GB['3-8']['n']}, {GB['3-8']['beat']} ({GB['3-8']['model_mae']} vs {GB['3-8']['mkt_mae']}); 8+ n={GB['8+']['n']}, {GB['8+']['beat']} ({GB['8+']['model_mae']} vs {GB['8+']['mkt_mae']}). **W2–W14 locked:** <3 {PG['<3']['beat']}/{PG['<3']['n']}; 3–8 {PG['3-8']['beat']}/{PG['3-8']['n']}; 8+ **{PG['8+']['beat']}/{PG['8+']['n']}** ({PG['8+']['model_mae']} vs {PG['8+']['mkt_mae']}).\n")
P(f"**Home field:** W2–W14 non-neutral home margin **+{A['home_margin_nonneutral']['mean']}** (n={A['home_margin_nonneutral']['n']}). W14 home {A['home_w14']['wins']}–{15-A['home_w14']['wins']} (mean +{A['home_w14']['mean']}).\n")
P('### Injury term')
hb=', '.join(f"W{k} {v}" for k,v in A['inj_helped_by_week'].items())
P(f"- Live: helped {A['inj_w14']['helped']}/15; W14 {A['base_w14']} with vs {A['w14drop']['injury']} without. Pool W2–W14 {A['inj_pool']['helped']}/{A['inj_pool']['n']}. By week: {hb}.")
P(f"- Shrunk base: helped {A['w14_helped_shrunk']}/15; W14 {A['shrunk']['w14']['injury_x1']} with vs {A['shrunk']['w14']['injury_x0']} without (the term does real work once the rating is shrunk).")
P(f"- Big terms (≥1.5): ATL@CLE (+2.35 toward CLE, ATL Penix IR + front seven) **helped 2.35**; IND@PHI (−1.98 toward IND, PHI Hurts IR + Baun + CB room) **helped 1.98**; LAC@LV (+2.49 toward LV, LAC season-long DB/OL IR cluster) **hurt 2.49**; TB@BAL (−3.36 toward TB, BAL Lamar IR + Hendrickson) **hurt 2.24**; CHI@MIA (−1.85 toward CHI, MIA Willis Q + Sieler/Achane IR) **hurt 1.85**. Pool big terms **{A['inj_pool_big_helped']}**.")
P('- Smaller: MIN@NE (−1.39) neutral; NO@CAR (−1.09 toward NO, CAR CB/RT IR cluster) hurt 1.09; BUF@GB (−0.90) helped 0.72; KC@CIN (+0.60) helped 0.60; TEN@DET (−0.58) helped 0.58; PIT@JAX (−0.57) hurt 0.57; LAR@SF (+0.43) helped 0.43.')
P('- By position: **QB** terms split — ATL (Dalton) and PHI (Milton/McKee) helped, BAL (Brissett) hurt for the third time, NE (DeVito) neutral, MIA Willis Q (sat) hurt. **Season-long IR clusters** (LAC DB/OL, CAR CB/RT) hurt both times. **Q 0.35** landed on the prior (66% played). **Doubtful 1.0** held (5/5 sat). Details in `data/injury-valuation/weeks/2026-W14.json`.\n')
P('## F. Emerging Patterns\n')
P(f"- **Chalk lost for both model and market** (fav-frame model {S['fav_frame_overprojection']:+.2f}, market {S['market_fav_frame_overprojection']:+.2f}). Compression variants beat live blind for the third straight week (0.6× {wh['0.6']}, 0.5× {wh['0.5']} vs {wh['1.0']}).")
P('- **pff_ytd**: removal helped W12, W13, W14 (weekly 7–3); fit-best grid 1.0/0 beat live blind three straight weeks. The W13 confirm condition is met.')
P('- **QB-absence terms** no longer one-directional: W14 split (ATL, PHI helped; BAL hurt; NE neutral). The repeat miss is team-specific (BAL/Brissett 3/3).')
P('- **Same-side rating + injury stacks against the market** missed again (LAC@LV; W13 LAC@TB). Three games — watch, not a rule.')
P('- **Process:** all windows locked, but the Sunday lock (7:49 AM) is older than the ~10:54 AM pre-kick versions, which moved official lines in 2 games (seventh week).\n')
P('## G. Misleading / Redundant Variables\n')
P(f"- **Rating × pff_ytd × Madden** remain correlated; single drops overstate each. The DVOA shadow replaces half of the same \"2026 performance\" part and beat official again (W14 {sw['mae_shadow']} vs {sw['mae_official']}; W5–W14 {sc['mae_shadow']} vs {sc['mae_official']}).")
P(f"- **Injury layer** is still near zero on the {A['n_pool']}-game pool ({A['inj_pool']['helped']}/{A['inj_pool']['n']} helped). Season-long IR clusters may double count with ratings built without those players (LAC, CAR this week).")
P('- **HFA 2.0**: pool slightly prefers lower HFA in the fit window, but blind W13 and W14 both preferred the full 2.0.\n')
P('## H. Missing Information\n')
P('- **One written rule for the official Sunday snapshot** (lock file vs later pre-kick line-history version); align the shadow grader with it.')
P('- **Backup track record / Q play probability** for QB-absence terms (BAL/Brissett 3/3 overshoot; MIA Willis Q sat).')
P('- **IR-in-rating flag**: whether a season-long IR player is already reflected in the 2026 rating (possible double count).')
P('- **Snap counts** to grade Q rows properly (box stats undercount, e.g. LAR Garrett cleared as played-through but no stat line).')
P('- **Turnover-luck adjustment**: KC 3, BAL 3, MIN 3 this week.')
P('- **Week 14 openers file** is missing; W14 finals are not yet in repo `nfl-2026.json` (record routine). KC@CIN kick time in `nfl-2026.json` (4:25 PM ET) disagrees with ESPN (1 PM ET).\n')
P('## I. Recommended Changes (ranked by confidence)\n')
P('1. **Process (Strong): one written rule for which Sunday snapshot is the official lock, and re-freeze after the late-morning pull** when a priced row flips (seventh week; official changed in LAC@LV and NYG@SEA). Align the shadow grader\'s source with it (LAC@LV, LAR@SF differ).')
P(f"2. **Extreme |gap| ≥8 = PASS / minimum units (Strong signal, keep).** {PG['8+']['beat']}/{PG['8+']['n']}; TEN@DET falsified again, and the card passed it.")
P(f"3. **pff_ytd decrease / off (Emerging signal, top Sandmoney priority).** Third straight blind win for pff_ytd 0 (W14 {G['1.0/0']['w14']} vs {G['1.0/1.0']['w14']}); weekly 7–3; W13 confirm condition met. Still needs the replay before any live change.")
P(f"4. **Spread compression 0.5–0.6× (Emerging signal): Sandmoney test.** Third straight blind win (W14 0.6× {wh['0.6']} vs {wh['1.0']}).")
P(f"5. **Injury layer at 0.5× (Emerging signal): keep Sandmoney test.** W14 7/15 live but 0.5× beat live by 0.15 blind; pool {A['inj_pool']['helped']}/{A['inj_pool']['n']}.")
P('6. **QB-absence term decay by backup track record / Q probability (Emerging signal, mixed this week): Sandmoney test.** Since W11: 7 hurt, 2 helped, 1 neutral; BAL 3/3.')
P('7. **Same-side rating + injury stack / IR double count (Insufficient evidence): monitor.** LAC@LV, LAC@TB, TEN@DET.')
P(f"8. **HFA (Insufficient): keep 1.0/1.5 Sandmoney test at low priority.** +{A['home_margin_nonneutral']['mean']} at n={A['home_margin_nonneutral']['n']}; blind weeks prefer 2.0.")
P('9. **Q 0.35 (Emerging, lean slightly over-priced): review with snaps.** W14 66%; W6–W14 67%.')
P('10. **Doubtful 1.0: unchanged (40/40).**')
P('11. **All numeric weights and positional baselines: unchanged.** No `historical_adjustments` written (no position-level multi-game evidence; the repeat misses are team/replacement-specific).\n')
P('## J. Cumulative Model-Learning Log (delta)\n')
P('| Feature | Prior (W13) | Now | Label |'); P('|---|---|---|---|')
for a in [('Team-rating shrink (standing pick)','Won W13 blind; net +1.8 against','Won W14 blind; net +1.0 against','Insufficient evidence'),
          ('Spread compression (0.6×)','Second straight blind win','Third straight blind win','Emerging signal'),
          ('pff_ytd','Weekly 6–3','Weekly 7–3; third straight blind win (confirm condition met)','Emerging signal (decrease; top Sandmoney priority)'),
          ('Extreme \\|gap\\|≥8','3/18',f"{PG['8+']['beat']}/{PG['8+']['n']}",'**Strong signal**'),
          ('Mid-gap (3–8)','37/81',f"{PG['3-8']['beat']}/{PG['3-8']['n']}",'Insufficient evidence'),
          ('QB-absence term on experienced backup','6 team-games same direction','Split in W14 (ATL, PHI helped; BAL hurt; NE neutral)','Emerging signal (not strengthened)'),
          ('Injury layer','8/14; pool 86/174',f"7/15; pool {A['inj_pool']['helped']}/{A['inj_pool']['n']}; blind 0.5× −0.15",'Emerging signal (Sandmoney 0.5×)'),
          ('Rating + injury same-side stack','—','LAC@LV, LAC@TB, TEN@DET','Insufficient evidence (new)'),
          ('HFA 2.0','+0.78, n=168',f"+{A['home_margin_nonneutral']['mean']}, n={A['home_margin_nonneutral']['n']}",'Insufficient evidence'),
          ('Q = 0.35','67% (W6–W13)','66% W14; 67% W6–W14','Emerging signal (lean slightly over-priced)'),
          ('Doubtful = 1.0','35/35','40/40','Emerging signal'),
          ('DVOA blend shadow','W5–W13 9.61 vs 10.1',f"W5–W14 {sc['mae_shadow']} vs {sc['mae_official']}",'KEEP TESTING'),
          ('Lock snapshot','6 Sunday locks older than 10:59 AM snapshot','7 Sunday locks older than ~10:54 AM versions','Strong (process)'),
          ('Numeric weights / baselines','No edits','**No edits**','Strong (process)')]:
    P('| '+' | '.join(a)+' |')
P('\n## K. Shadow vs official (DVOA 50/50 blend, post-window)\n')
P(f"`node data/model/grade_shadow_blend.mjs` and `node data/model/check_model_history.mjs` were run on a temp worktree of the scratch clone with ESPN W14 finals patched into `nfl-2026.json` and `pull_closes.mjs --week 14` (the repo `nfl-2026.json` has no W14 finals yet). It graded **{sc['n']} games through W14**, `not_graded` none; `check_model_history.mjs` passed (\"published versions match the previous commit; all timestamps present\"). The graded file is committed with this postmortem. The shadow uses the last pre-kick line-history version: for LAC@LV and LAR@SF that is the ~10:54 AM snapshot (shadow −3 and −2.5) while the official line is graded from the 7:49 AM lock (the lock files' own shadow values were −3.5 and −2).\n")
P('| Scope | Games | Shadow MAE | Official MAE | Close MAE | Shadow − official | ATS shadow | ATS official |')
P('|---|---:|---:|---:|---:|---:|---|---|')
P(f"| W14 (`by_week`) | {sw['n']} | {sw['mae_shadow']} | {sw['mae_official']} | {sw['mae_close']} | {sw['shadow_minus_official']:+.2f} | {sw['ats_shadow']} | {sw['ats_official']} |")
P(f"| W5–W14 (`cumulative`) | {sc['n']} | {sc['mae_shadow']} | {sc['mae_official']} | {sc['mae_close']} | {sc['shadow_minus_official']:+.2f} | {sc['ats_shadow']} | {sc['ats_official']} |")
P('| Window W5–W8 | 57 | 10.70 | 11.58 | 9.51 | −0.88 | 16–36–5 | 21–34–2 |\n')
def gb(d): return ', '.join(f"{k} {v['record']}" for k,v in d.items())
P(f"Gap to close, W14: shadow {gb(sw['by_gap_shadow'])}; official {gb(sw['by_gap_official'])}. W5–W14: shadow {gb(sc['by_gap_shadow'])}; official {gb(sc['by_gap_official'])}. Shadow and official took different sides in {sw['sides_differ']['n']} W14 games ({', '.join(g.replace('W14 ','') for g in sw['sides_differ']['games'])}; shadow {sw['sides_differ']['shadow_record']}); cumulative different-side games {sc['sides_differ']['n']}, shadow {sc['sides_differ']['shadow_record']}. The shadow was closer to the result in {sw['shadow_closer']['closer']} of 15 W14 games ({sw['shadow_closer']['same']} tied; {sc['shadow_closer']['closer']} of {sc['n']} cumulative). `not_graded`: none. Flagged sources: none for W14 official (all locked); shadow/official snapshot mismatch noted above. Sandmoney PR #5 backtest (2021–25 replica, carried in the grades file): blend − B$ −0.16 W5–18 (CI −0.27 to −0.06), but only −0.06 out of sample in 2024–25 (CI −0.23 to +0.12).\n")
P(f"**Call (window W5–W8, decision_ready true): KEEP TESTING.** On the default rule the window error passes (−0.88, at least 0.25 below official) and the shadow doesn't lose the 8+ bucket (1–1 vs 3–7). But its ATS vs close (16–36–5) is worse than the official line's (21–34–2), so PROMOTE fails, and DROP doesn't apply. Post-window, W14 was a small shadow edge ({sw['shadow_minus_official']:+.2f}; ATS {sw['ats_shadow']} vs {sw['ats_official']}); W5–W14 the error edge is {sc['shadow_minus_official']:+.2f} over {sc['n']} games and the shadow is 2–2 in the 8+ bucket vs official 5–9, but cumulative ATS is still slightly worse ({sc['ats_shadow']} vs {sc['ats_official']}). The sample is small: 57 window games and {sc['n']} total. A promotion would still need Brett's approval. The official line, record, ATS and bet history are untouched.")
open(f'{PUB}/postmortem/weeks/2026-W14.md','w').write('\n'.join(L)+'\n'); print('wrote md', len(L))
