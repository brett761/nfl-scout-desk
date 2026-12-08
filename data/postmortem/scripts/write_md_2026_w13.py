#!/usr/bin/env python3
"""Render data/postmortem/weeks/2026-W13.md from 2026-W13.json + ablation/summary scratch. Adapted from write_md_2026_w12.py."""
import json, os
PUB=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W='/workspace/nfl-postmortem-w13'
J=json.load(open(f'{PUB}/postmortem/weeks/2026-W13.json')); S=json.load(open(f'{W}/w13_summary.json')); A=json.load(open(f'{W}/w13_abl.json')); Q=json.load(open(f'{W}/w13_q.json'))
rows=J['rows']; sh=J['summary']['shadow']; w=sh['w13']; c=sh['cumulative_w5_w13']
kick={'KC@LAR':'TNF','DET@ATL':'SUN 1 PM','JAX@CHI':'SUN 1 PM','CIN@CLE':'SUN 1 PM','WSH@TEN':'SUN 1 PM','GB@NO':'SUN 1 PM','SF@NYG':'SUN 1 PM','LAC@TB':'SUN 1 PM','MIA@DEN':'SUN 4:05 PM','PHI@ARI':'SUN 4:05 PM','CAR@MIN':'SUN 4:25 PM','BUF@NE':'SUN 4:25 PM','HOU@PIT':'SNF','DAL@SEA':'MNF'}
tbl=[]
for r in rows:
    pl=r['postlock_line_history']
    tbl.append(f"| {r['game']} | {kick[r['game']]} | {r['away_score']}–{r['home_score']} | {r['actual_home_margin']:+d} | {r['model_home_spread']:+.2f} | {r['official_b_line']:+g} | {r['model_abs_error']:.2f} | {r['close_spread']:+g} | {r['market_abs_error']:.1f} | {r['model_vs_market_spread_gap']:+.2f} | {'Y' if r['model_beat_market'] else 'N'} | {r['model_ats_at_close']['result']} | {r['classification']} | {r['turnovers_note']} |")
G=S['GB']; Pg=A['gap_pool_w2_w13_locked']; dr=A['drop']; wd=A['w13drop']; IS=A['injury_scale']; H=A['hfa_scan']; WG=A['grid_rating_x_pffytd']; PS=A['postlock_sensitivity_w13']
def g(k): return WG[k]
def rec(x): return x['record'] if isinstance(x,dict) else x
moved='; '.join(f"{m[0]} {m[1]:+g}→{m[2]:+g} (official {m[3]:+g}→{m[4]:+g})" for m in PS['moved'])
md=f"""# Week 13 2026 — Model Postmortem

_Pulled Tue 2026-12-08 ~10:15 AM ET (Tuesday postmortem). All 14 games are FINAL on the ESPN scoreboard and summary APIs, including MNF DAL@SEA (byes BAL, IND, LV, NYJ; TNF KC@LAR Thu 12/3, eleven Sunday games, SNF HOU@PIT, MNF DAL@SEA). Primary DV = |projected_margin − actual_margin|._

**Sign convention:** spreads are home-centric (negative = home favored). `projected_home_margin = −home_spread`. `actual_home_margin = home_score − away_score`. Error = projected − actual.

**Locks graded:** the frozen lock file per game (`data/postmortem/locks/2026-w13-*.json`, all 14 games + sunday-freeze-summary):
- TNF KC@LAR: Wed 12/2 4:21 PM ET, injuries 12-02b (FINAL).
- Sunday 1 PM / 4 PM (11 games): **Sun 12/6 7:49 AM ET**, injuries **12-05a** (WORKING-SAT). The lock notes call it a "working" freeze.
- SNF HOU@PIT: Sun 12/6 7:11 PM ET, 12-06b. MNF DAL@SEA: Mon 12/7 7:10 PM ET, 12-07a.

**Lock vs later pre-kick snapshot (process flag, sixth straight week):** the Sun 10:10 AM ET injury pull (12-06a) landed after the 7:49 AM Sunday lock, and the **Sun 10:59 AM ET** line-history snapshot shows different raw B$ lines for six Sunday games: {moved}. Official changed for **PHI@ARI (4→4.5)** and **SF@NYG (6.5→7.5)**. The lock files were not re-frozen. This postmortem grades the lock files (the record routine's uncommitted W13 rows use the same locks). Sensitivity on the 10:59 AM versions: MAE **{PS['postlock_mae']}** vs lock **{PS['lock_mae']}**, no material change.

Feature stacks were copied from the locks, **not reconstructed** (layers, HFA, chips, injury per side all present; layers sum to the locked line in 14/14).

**Finals and closes:** finals from the ESPN summary API, cross-checked against the ESPN scoreboard (week=13): 14/14 agree, and they match the record routine's uncommitted `data/closes/2026-w13.json` (read only). Closes are the post-final ESPN summary DraftKings pickcenter home close (book of record); `pull_closes.mjs --week 13` in the scratch clone gave identical opens/closes for 14/14 Its score columns came out null because repo `nfl-2026.json` has no W13 finals yet (the record routine owns that file), so `away_score`/`home_score` in the scratch copy were filled from the verified ESPN summary finals. `data/closes/2026-w13.json` is committed here with this postmortem; the record routine has not pushed its copy yet. No Week 13 openers file, so the ESPN open is the only open.

## A. Executive Summary

- **Games final:** 14 / 14. **Model coverage:** 14 locked. **Not graded:** none.
- **Model MAE:** **{S['M']:.2f}** (official rounded {S['O']:.2f}). **Market (DK close) MAE:** **{S['K']:.2f}**. The model lost to the close by **{S['M']-S['K']:.2f}** and won **{S['beat']}/14** head-to-head. All 14 were locked, so locked-only = full slate.
- **ATS vs close** (official rounded vs DK close, computed here): **{S['ats']}**. The record routine's uncommitted W13 canonical rows show the same 6-8-0.
- **Bias:** signed error in the home frame **{S['SIGN']:+.2f}** (market {S['MSIGN']:+.2f}): both were on the road side; home teams went **10–4** (mean home margin +6.29). Favorite frame: the model over-projected its favorites by **{S['FAV']:+.2f}** (market {S['MFAV']:+.2f}). Mean |model| {A['mean_abs_model_w13']} vs |close| {A['mean_abs_close_w13']}. Three model favorites lost outright (CIN −8.5, JAX −5, WSH −8.5); the market had two of those on the same side (CIN −7, WSH −3.5) but had CHI −3.
- **Ninth blind shrink test:** the old standing pick (rating 0.25×, pff_ytd 0) **won** blind, **{A['base_w13']:.2f} → {g('0.25/0')['w13']:.2f}** (first win in five; nine-week net +1.8 against). Fit-best grid **1.0 / 0** beat live (**{g('1.0/0')['w13']:.2f}**), whole-model **0.6×** beat live (**{A['whole_w13']['0.6']:.2f}**, second straight blind win).
- **Injury layer:** helped **{A['inj_w13']['helped']}/{A['inj_w13']['n']}** ({A['base_w13']:.2f} with vs {wd['injury']:.2f} without). Neither W11 rule fired. Pool W2–W13 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']:.2f} with vs {dr['injury']:.2f} without.
- **Disagreement:** no game at |gap|≥8 (cumulative **3/18**). Mid gaps (3–8) **{G['3-8']['beat']}/{G['3-8']['n']}** ({G['3-8']['model_mae']} vs {G['3-8']['mkt_mae']}), cumulative **{Pg['3-8']['beat']}/{Pg['3-8']['n']}**. <3 **{G['<3']['beat']}/{G['<3']['n']}**.
- **Best:** HOU@PIT **0.04** (SNF, gap +5.5 confirmed), SF@NYG 3.27, DET@ATL 3.32, PHI@ARI 5.02, LAC@TB 5.77 (right side but too big). **Worst:** CIN@CLE **25.73** (CIN −8.5 lost outright), JAX@CHI 22.94 (gap 7.9 falsified), DAL@SEA 18.55 (MNF; beat the close), WSH@TEN 15.30 (WSH −8.5 lost outright), MIA@DEN 13.40 (beat the close).
- **Tickets:** two W13 card tickets, both Thu 12/3 PRELIM, in the advised ledger marked PENDING; not in `tickets-2026.json` (W1–W4 only) and `ledger/actual.md` is empty, so placement is unconfirmed. **DET −5** (−106 CZR, 1.5u): **W** (DET 20–12), CLV **+1.5** (close DET −6.5). **WSH −3.5** (−114 b365, 1.5u): **L** (TEN 27–20), CLV **0.0**. Card 1–1; CLV +0.75 avg. Watches: TNF LAR +2.5 cut; PIT +2.5 (would have covered), JAX +3 / CAR +7 / NO +7 (would have lost), TB −6.5 (would have won).
- **Lock-to-close:** 5 of 14 moved, 4 toward the model (KC@LAR, CAR@MIN, LAC@TB, DAL@SEA), 1 away (GB@NO).
- **Shadow (DVOA blend, post-window):** W13 **{w['mae_shadow']}** vs official {w['mae_official']} vs close {w['mae_close']}; ATS {rec(w['ats_shadow'])} vs {rec(w['ats_official'])}. W5–W13 (n={c['n']}) {c['mae_shadow']} vs {c['mae_official']}. Call stays **KEEP TESTING**.
- **Cumulative W1–W13:** model **{S['CUM_MODEL']:.2f}** (n=179) vs market ≈ **{S['CUM_MKT']:.2f}** (n=193).
- **Learning posture:** **no live weight edits.**

## B. Prediction Accuracy Table

| Game | Window | Score (A–H) | Margin (H−A) | Model spr | Official | Model AE | Close spr | Mkt AE | Gap (close−model) | Beat mkt | ATS (official) | Class | Turnovers |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|---|
""" + "\n".join(tbl) + f"""

Classes use the W12 rules (catastrophe = abs error ≥20 or a projected ≥7-pt favorite lost outright; miss ≥10; strong <4.5 or confirmed disagreement). ATS is computed here (official rounded line vs DK close).

## C. Five Best Predictions

1. **HOU@PIT (SNF)**: error **0.04** (mkt 5.5; gap **+5.5**, the week's biggest validated disagreement). B$ PIT −2.96, close HOU −2.5; PIT won 13–10 with Mason Rudolph. Injury term **+2.30** toward PIT (HOU Hunter OUT 0.5, Al-Shaair IR, Braden Smith OUT) flipped a near-even rating (+0.32); pff_ytd (−1.23) leaned HOU. Lock 12-06b. **Possible signal** (injury layer on the right side here), one game.
2. **SF@NYG**: error **3.27** (mkt 3.0; gap +0.3). B$ SF −6.73, close −7; SF won 33–23 with Purdy (25/34). Agreement game; rating (−5.74) and pff_ytd (−2.30) carried it, injury +0.79 toward NYG (Dart IR). **Coincidental**: on the market's number.
3. **DET@ATL**: error **3.32** (mkt 1.5; gap −4.8). B$ DET −11.32, close −6.5; DET won 20–12 (ATL Dalton 23/40; ATL 2 TO). Right side ATS (the DET −5 card ticket won), but the close was closer. Rating (−8.57) and pff_ytd (−2.06) pushed it past the market. **Insufficient evidence.**
4. **PHI@ARI**: error **5.02** (mkt 4.5; gap −0.5). B$ PHI −4.02, close −3.5; ARI won 39–38 with Slovis (Beck OUT); both teams 3 TO. Agreement game. **Coincidental / variance.**
5. **LAC@TB**: error **5.77** (mkt 2.0; gap **+7.8**, near the 8+ bucket). B$ TB −13.77, close −6; TB won 20–12 (Herbert played, 17/28). Right side ATS, far too big: rating (+7.58) plus injury (+2.85: LAC Herbert Q 0.85, Derwin James IR) stacked on the same side. **Emerging signal**: favorite over-projection from rating + injury stacking.

## D. Five Worst Predictions

1. **CIN@CLE**: error **25.73** (mkt 24.0; gap −1.7). B$ CIN −8.73, close −7; CLE won 27–10 with Shedeur Sanders. Catastrophe: a projected 8.5-pt favorite lost outright. Burrow played (Q at lock, 24/46); CIN 2 TO. Rating (−7.11) and pff_ytd (−2.33) leaned CIN; the market agreed on direction. **Mostly variance**: both model and market missed by 24+.
2. **JAX@CHI**: error **22.94** (mkt 15.0; gap **−7.9**, the week's biggest falsified disagreement). B$ JAX −4.94, close CHI −3; CHI won 27–9; JAX **4 TO**. Rating (−5.07) and pff_ytd (−2.80) both had JAX. **Possible signal** against pff_ytd, with turnover variance.
3. **DAL@SEA (MNF)**: error **18.55** (mkt 19.5; gap +1.0). B$ SEA −7.45, close −6.5; SEA won 36–10; DAL 3 TO. Agreement game, blowout past both. SEA injury net ~0. **Variance** (turnovers); beat the close by 0.95.
4. **WSH@TEN**: error **15.30** (mkt 10.5; gap −4.8 falsified). B$ WSH −8.30, close −3.5; TEN won 27–20 (Mariota 14/24 + Daniels 0/4). Catastrophe: projected 8.5-pt favorite lost outright. Rating (−6.77), pff_ytd (−1.80). The WSH −3.5 card ticket lost. **Possible signal** (model too far from the market), but WSH's in-game QB change is variance.
5. **MIA@DEN**: error **13.40** (mkt 14.5; gap +1.1). B$ DEN −17.6, close −16.5; DEN won 41–10; no turnovers. Injury term +2.84 toward DEN (MIA IDL/CB cluster + Achane IR) helped 2.84. **Variance** on the margin of a blowout; beat the close.

Also: **GB@NO** 11.63 (mkt 6.5; gap **+5.1** falsified): B$ GB −1.5 vs close −6.5; GB won 33–20 (NO Rattler, Shough OUT; NO 3 TO). **BUF@NE** 7.94 (mkt 10.5): B$ BUF −6 vs −8.5, NE won 26–24 with DeVito; the NE injury term (−3.28 net toward BUF) hurt 3.28; beat the close. **KC@LAR (TNF)** 8.48 (mkt 5.5): B$ LAR −1.5 vs KC −1.5, KC won 17–10.

## E. Feature-Level Analysis

### Light ablation (descriptive, W2–W13 locked games, n={A['n_pool']}; W12 DEN@PIT out)

Base model MAE **{A['base_pool']}**; market **{A['mkt_pool']}**.

| Layer dropped | Pool MAE | W13 MAE (base {A['base_w13']}) |
|---|---:|---:|
| prior (rating) | {dr['prior']} | {wd['prior']} |
| pff_ytd | **{dr['pff_ytd']}** | {wd['pff_ytd']} |
| injury | {dr['injury']} | {wd['injury']} |
| madden | {dr['madden']} | {wd['madden']} |
| pff (2025) | {dr['pff']} | {wd['pff']} |
| HFA | {dr['hfa']} | **{wd['hfa']}** |
| travel | {dr['travel']} | {wd['travel']} |
| coach | {dr['coach']} | {wd['coach']} |
| sos | {dr['sos']} | — |
| fa | {dr['fa']} | — |

Dropping the rating this week helped (10.62→{wd['prior']}); dropping HFA hurt a lot (→{wd['hfa']}) because home teams went 10–4. pff_ytd removal helped both the week and the pool, second straight week.

**Grid (rating × pff_ytd), fit on W2–W12 vs blind W13:**

| rating / pff_ytd | Fit W2–W12 | W13 |
|---|---:|---:|
| 0.25 / 0 (old standing pick) | {g('0.25/0')['fit_w2_w12']} | {g('0.25/0')['w13']} |
| 0.5 / 0 | {g('0.5/0')['fit_w2_w12']} | **{g('0.5/0')['w13']}** |
| 1.0 / 0 (fit-best) | **{g('1.0/0')['fit_w2_w12']}** | {g('1.0/0')['w13']} |
| 1.0 / 0.5 | {g('1.0/0.5')['fit_w2_w12']} | {g('1.0/0.5')['w13']} |
| 1.0 / 1.0 (live) | {g('1.0/1.0')['fit_w2_w12']} | {g('1.0/1.0')['w13']} |

Whole-model scale (ex-HFA) on W13: 0.25× {A['whole_w13']['0.25']}, 0.5× {A['whole_w13']['0.5']}, 0.6× {A['whole_w13']['0.6']}, 0.8× {A['whole_w13']['0.8']}, 1.0× {A['whole_w13']['1.0']}. Fit W2–W12 best is 0.6× ({A['whole_fit']['0.6']} vs {A['whole_fit']['1.0']}).

**Injury scale, fit W2–W12 vs blind W13:** 1.0× {IS['x1']['fit']} / {IS['x1']['w13']}; 0.75× {IS['x0.75']['fit']} / {IS['x0.75']['w13']}; 0.5× {IS['x0.5']['fit']} / {IS['x0.5']['w13']}; 0× {IS['x0']['fit']} / {IS['x0']['w13']}. Neutral on scale.

**HFA scan (non-neutral HFA reset), fit / W13 / pool:** 2.0 {H['h2']['fit']} / {H['h2']['w13']} / {H['h2']['pool']}; 1.5 {H['h1.5']['fit']} / {H['h1.5']['w13']} / {H['h1.5']['pool']}; 1.0 {H['h1']['fit']} / {H['h1']['w13']} / {H['h1']['pool']}; 0.5 {H['h0.5']['fit']} / {H['h0.5']['w13']} / {H['h0.5']['pool']}.

**Gap buckets W13:** <3 n={G['<3']['n']}, {G['<3']['beat']} beat; 3–8 n={G['3-8']['n']}, {G['3-8']['beat']} ({G['3-8']['model_mae']} vs {G['3-8']['mkt_mae']}); 8+ n=0. **W2–W13 locked:** <3 {Pg['<3']['beat']}/{Pg['<3']['n']}; 3–8 {Pg['3-8']['beat']}/{Pg['3-8']['n']}; 8+ **{Pg['8+']['beat']}/{Pg['8+']['n']}**.

**Home field:** W2–W13 non-neutral home margin **+{A['home_margin_nonneutral']['mean']}** (n={A['home_margin_nonneutral']['n']}). W13 home 10–4.

### Injury term
- Live: helped {A['inj_w13']['helped']}/14; W13 {A['base_w13']:.2f} with vs {wd['injury']:.2f} without. Pool W2–W13 {A['inj_pool']['helped']}/{A['inj_pool']['n']}. By week: {', '.join(f"W{k} {v}" for k,v in A['inj_helped_by_week'].items())}.
- Shrunk base: helped {A['w13_helped_shrunk']}/14; W13 {A['shrunk']['w13']['injury_x1']} with vs {A['shrunk']['w13']['injury_x0']} without.
- Big terms (≥1.5): BUF@NE (−3.28, NE Maye OUT + A.J. Brown IR) **hurt 3.28**; LAC@TB (+2.85 toward TB, LAC Herbert Q 0.85 + cluster) **hurt 2.85**; MIA@DEN (+2.84, MIA IDL cluster + Achane IR) helped 2.84; HOU@PIT (+2.30) helped 2.30. Pool big terms **{A['inj_pool_big_helped']}**.
- Smaller: KC@LAR (−0.83) helped 0.83; CAR@MIN (+1.16) helped 1.16; GB@NO (+0.70 toward NO) hurt 0.70; SF@NYG (+0.79 toward NYG) hurt 0.79.

## F. Emerging Patterns

- **Favorites over-projected again** (+{S['FAV']:.2f}; market {S['MFAV']:+.2f}). Three model favorites lost outright (CIN, JAX, WSH). Compression variants beat live blind for the second straight week.
- **QB-absence terms on replacements with prior starts** keep missing: NE (DeVito) and LAC (Herbert Q, played) this week after BAL/PHI 4/4 in W11–W12.
- **pff_ytd**: removal helped W12 and W13; 6–3 weekly.
- **HFA**: a 10–4 home week moved the season home margin to +{A['home_margin_nonneutral']['mean']}; the W12 Emerging label drops back.
- **Process:** all windows locked, but the Sunday lock (7:49 AM) is older than the 10:59 AM snapshot, which moved official lines in 2 games.

## G. Misleading / Redundant Variables

- **Rating × pff_ytd** remain correlated; pff_ytd's pool drop is in-sample. The DVOA shadow replaces half of the same "2026 performance" part and beat official on error again (9.5 vs 10.68).
- **Injury layer** is still near zero on the 176-game pool (49% helped). This week's big misses were QB-absence terms (NE, LAC).
- **HFA 2.0**: pool slightly prefers lower HFA, but this week the full 2.0 was best.

## H. Missing Information

- **One written rule for the official Sunday snapshot** (lock file vs later pre-kick line-history version).
- **Backup track record / Q play probability** in the injury layer for QB-absence terms.
- **Snap counts** to grade Q rows properly (box stats undercount rotation players).
- **Turnover-luck adjustment**: JAX 4, DAL 3, PHI 3, ARI 3, NO 3 this week.
- **Week 13 openers file** is missing. W13 finals/record in repo `nfl-2026.json` / canonical record are still uncommitted in the record routine's copy.

## I. Recommended Changes (ranked by confidence)

1. **Process (Strong): one written rule for which Sunday snapshot is the official lock, and re-freeze after the late-morning pull** when a priced row flips (sixth week; this time official changed in PHI@ARI and SF@NYG). Align the shadow grader's source with it.
2. **Extreme |gap| ≥8 = PASS / minimum units (Strong signal, keep).** 3/18; no W13 game reached 8 (7.94 JAX@CHI falsified).
3. **Spread compression 0.6× (Emerging signal, up): Sandmoney test.** Second straight blind win (10.087 vs 10.62; W12 7.10 vs 7.59).
4. **pff_ytd decrease / off (Emerging signal): Sandmoney test.** Removal helped W12 and W13; weekly 6–3.
5. **QB-absence term decay by backup track record / Q probability (Emerging signal): Sandmoney test.** Six team-games same direction (BAL, PHI ×2 each; NE, LAC).
6. **Injury layer at 0.5× (Emerging signal): keep Sandmoney test.** W13 8/14; pool {A['inj_pool']['helped']}/{A['inj_pool']['n']}.
7. **HFA (Insufficient, down): keep 1.0/1.5 Sandmoney test at lower priority.** +{A['home_margin_nonneutral']['mean']} at n={A['home_margin_nonneutral']['n']}.
8. **Q 0.35 (Emerging, lean over-priced): review with snaps.** W13 75%; W6–W13 67%.
9. **Doubtful 1.0: unchanged (35/35).**
10. **All numeric weights and positional baselines: unchanged.**

## J. Cumulative Model-Learning Log (delta)

| Feature | Prior (W12) | Now | Label |
|---|---|---|---|
| Team-rating shrink (standing pick) | Fourth blind loss; net +2.5 against | Won W13 blind; net +1.8 against | Insufficient evidence |
| Spread compression (0.6×) | Won W12 blind | Second straight blind win | Emerging signal (up) |
| pff_ytd | Weekly 5–3 for dropping | Weekly 6–3 | Emerging signal (decrease) |
| Extreme \\|gap\\|≥8 | 3/18 | 3/18 | **Strong signal** |
| Mid-gap (3–8) | 37/76 | {Pg['3-8']['beat']}/{Pg['3-8']['n']} | Insufficient evidence |
| QB-absence term on experienced backup | BAL, PHI 4/4 | + NE, LAC (6 team-games) | Emerging signal |
| Injury layer | 8/15; pool 78/160 | 8/14; pool {A['inj_pool']['helped']}/{A['inj_pool']['n']} | Emerging signal (Sandmoney 0.5×) |
| HFA 2.0 | Emerging (+0.28, n=154) | +{A['home_margin_nonneutral']['mean']}, n={A['home_margin_nonneutral']['n']} | Insufficient evidence (down) |
| Q = 0.35 | 65% | 67% (W6–W13) | Emerging signal (lean over-priced) |
| Doubtful = 1.0 | 32/32 | 35/35 | Emerging signal |
| DVOA blend shadow | KEEP TESTING | W5–W13 {c['mae_shadow']} vs {c['mae_official']} | KEEP TESTING |
| Lock snapshot | DEN@PIT unfrozen | All locked; 6 Sunday locks older than 10:59 AM snapshot | Strong (process) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

## K. Shadow vs official (DVOA 50/50 blend, post-window)

`node data/model/grade_shadow_blend.mjs` and `node data/model/check_model_history.mjs` were run on a temp worktree of the scratch clone with ESPN W13 finals patched into `nfl-2026.json` and `pull_closes.mjs --week 13` (the repo `nfl-2026.json` has no W13 finals yet). It graded **129 games through W13**, `not_graded` none; `check_model_history.mjs` passed. The graded file is committed with this postmortem. The shadow uses the last pre-kick line-history version: for PHI@ARI and SF@NYG that is the 10:59 AM snapshot (shadow 2.5 and 7) while the official line is graded from the 7:49 AM lock (the lock files' own shadow values were 2 and 6.5).

| Scope | Games | Shadow MAE | Official MAE | Close MAE | Shadow − official | ATS shadow | ATS official |
|---|---:|---:|---:|---:|---:|---|---|
| W13 (`by_week`) | {w['n']} | {w['mae_shadow']} | {w['mae_official']} | {w['mae_close']} | {w['shadow_minus_official']:+.2f} | {rec(w['ats_shadow'])} | {rec(w['ats_official'])} |
| W5–W13 (`cumulative`) | {c['n']} | {c['mae_shadow']} | {c['mae_official']} | {c['mae_close']} | {c['shadow_minus_official']:+.2f} | {rec(c['ats_shadow'])} | {rec(c['ats_official'])} |
| Window W5–W8 | 57 | 10.70 | 11.58 | 9.51 | −0.88 | 16–36–5 | 21–34–2 |

Gap to close, W13: shadow <3 {rec(w['by_gap_shadow']['<3'])}, 3–8 {rec(w['by_gap_shadow']['3-8'])}, 8+ {rec(w['by_gap_shadow']['8+'])}; official <3 {rec(w['by_gap_official']['<3'])}, 3–8 {rec(w['by_gap_official']['3-8'])}, 8+ {rec(w['by_gap_official']['8+'])}. W5–W13: shadow <3 {rec(c['by_gap_shadow']['<3'])}, 3–8 {rec(c['by_gap_shadow']['3-8'])}, 8+ {rec(c['by_gap_shadow']['8+'])}; official <3 {rec(c['by_gap_official']['<3'])}, 3–8 {rec(c['by_gap_official']['3-8'])}, 8+ {rec(c['by_gap_official']['8+'])}. Shadow and official took different sides in {w['sides_differ']['n']} W13 games ({', '.join(x.replace('W13 ','') for x in w['sides_differ']['games'])}; shadow {rec(w['sides_differ']['shadow_record'])}); cumulative different-side games {c['sides_differ']['n']}, shadow {rec(c['sides_differ']['shadow_record'])}. The shadow was closer to the result in {w['shadow_closer']['closer']} of {w['n']} W13 games ({c['shadow_closer']['closer']} of {c['n']} cumulative). `not_graded`: none. Flagged sources: none for W13 official (all locked); shadow/official snapshot mismatch noted above.

**Call (window W5–W8, decision_ready true): KEEP TESTING.** On the default rule the window error passes (−0.88, at least 0.25 below official) and the shadow doesn't lose the 8+ bucket (1–1 vs 3–7). But its ATS vs close (16–36–5) is worse than the official line's (21–34–2), so PROMOTE fails, and DROP doesn't apply. Post-window the shadow's error edge grew (W13 {w['shadow_minus_official']:+.2f}; W5–W13 {c['shadow_minus_official']:+.2f} over {c['n']} games), and W13 ATS favored the shadow ({rec(w['ats_shadow'])} vs {rec(w['ats_official'])}), but cumulative ATS is still worse ({rec(c['ats_shadow'])} vs {rec(c['ats_official'])}). The sample is small: 57 window games and {c['n']} total. A promotion would still need Brett's approval. The official line, record, ATS and bet history are untouched.
"""
open(f'{PUB}/postmortem/weeks/2026-W13.md','w').write(md); print(len(md))
