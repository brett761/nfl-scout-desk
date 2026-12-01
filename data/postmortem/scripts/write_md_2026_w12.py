#!/usr/bin/env python3
"""Render data/postmortem/weeks/2026-W12.md from 2026-W12.json + ablation/summary scratch."""
import json
PUB='/workspace/nfl-scout-desk-publish/data'; W='/workspace/nfl-postmortem-w12'
J=json.load(open(f'{PUB}/postmortem/weeks/2026-W12.json')); S=json.load(open(f'{W}/w12_summary.json')); A=json.load(open(f'{W}/w12_abl.json'))
rows=J['rows']; sh=J['summary']['shadow']; w=sh['w12']; c=sh['cumulative_w5_w12']
kick={'ATL@MIN':'SUN 1 PM','BAL@HOU':'SUN 1 PM','NO@CIN':'SUN 1 PM','NYG@IND':'SUN 1 PM','NYJ@MIA':'SUN 1 PM','TEN@JAX':'SUN 1 PM','NE@LAC':'SUN 4:05 PM','WSH@ARI':'SUN 4:25 PM','SEA@SF':'SUN 4:25 PM','GB@LAR':'WED','CHI@DET':'THU 1 PM','PHI@DAL':'THU 4:30 PM','KC@BUF':'THU 8:20 PM','DEN@PIT':'FRI 3 PM','LV@CLE':'SNF','CAR@TB':'MNF'}
def f(x): return f"{x:+.2f}" if isinstance(x,float) and x!=int(x) else (f"{x:+g}")
tbl=[]
for r in rows:
    tbl.append(f"| {r['game']} | {kick[r['game']]} | {r['away_score']}–{r['home_score']} | {r['actual_home_margin']:+d} | {r['model_home_spread']:+.2f} | {r['official_b_line']:+g} | {r['model_abs_error']:.2f} | {r['close_spread']:+g} | {r['market_abs_error']:.1f} | {r['model_vs_market_spread_gap']:+.2f} | {'Y' if r['model_beat_market'] else 'N'} | {r['model_ats_at_close']['result']} | {r['classification']} | {r['turnovers_note']} |")
G=S['GB']; Pg=A['gap_pool_w2_w12_locked']; dr=A['drop']; wd=A['w12drop']; IS=A['injury_scale']; H=A['hfa_scan']; WG=A['grid_rating_x_pffytd']
def g(k): return WG[k]
md=f"""# Week 12 2026 — Model Postmortem

_Pulled Tue 2026-12-01 ~10:30 AM ET (Tuesday postmortem). All 16 games are FINAL on the ESPN scoreboard and summary APIs, including MNF CAR@TB (no byes; Wed GB@LAR, Thanksgiving CHI@DET / PHI@DAL / KC@BUF, Black Friday DEN@PIT, nine Sunday games, SNF LV@CLE). Primary DV = |projected_margin − actual_margin|._

**Sign convention:** spreads are home-centric (negative = home favored). `projected_home_margin = −home_spread`. `actual_home_margin = home_score − away_score`. Error = projected − actual.

**Locks graded:** the latest pre-kick freeze per game from the live repo (`/workspace/nfl-scout-desk-publish/data/postmortem/locks/2026-w12-*.json`; all 16 files copied into the desk copy's `locks/`):
- Wed GB@LAR and Thanksgiving CHI@DET, PHI@DAL, KC@BUF: Wed 11/25 4:26 PM, injuries 11-25b (FINAL).
- **Black Friday DEN@PIT: no lock file.** The Wed freeze stopped at Thanksgiving and the Sunday freeze ran while the game was in progress. Graded on the last pre-kick `bs-line-history-2026.json` version (v6, Fri 11/27 10:57 AM ET: B$ PIT −2.06, official PIT −2, street DEN −4.5), the same fallback `grade_shadow_blend.mjs` uses (flagged). No feature stack, so it is left out of the ablation and the injury grading.
- Sunday 1 PM / 4 PM games: re-stamped **Sun 11/29 7:55 AM** on injuries **11-28a**. 11-29a landed at 10:10 AM (CAR/LV/TB/NE/MIN/NYG moves); the 10:51 AM line-history snapshot shows no official Sunday line changed.
- SNF LV@CLE: Sun 7:11 PM, 11-29a (B$ CLE −6, raw −6.17; DK CLE −6.5 / 37.5).
- MNF CAR@TB: Mon 11/30 7:11 PM, 11-30a (B$ TB −5, raw −4.98; DK at lock TB −3.5 / 43.5).

Feature stacks were copied from the locks, **not reconstructed** (layers, HFA, chips, injury per side all present). One lock-vs-history mismatch: KC@BUF's lock is KC −0.75 / official KC −1, while the Thu 11:00 AM ET pre-kick line-history version is KC −0.55 / official KC −0.5. This postmortem and the shadow grader use the lock. ATS is a push either way.

**Finals and closes:** finals from the ESPN summary API, cross-checked against the ESPN scoreboard (week=12): 16/16 agree. Closes are the post-final ESPN summary DraftKings pickcenter home close (book of record). `pull_closes.mjs --week 12` on a scratch clone gave identical closes and totals for all 16. **The repo has no `data/closes/2026-w12.json` yet** (the Tuesday record fold writes it; W12 finals are not yet in repo `nfl-2026.json`); the desk copy got `closes/2026-w12.json`. No Week 12 openers file, so the ESPN open is the only open.

## A. Executive Summary

- **Games final:** 16 / 16. **Model coverage:** 15 locked + DEN@PIT from line history. **Not graded:** none.
- **Model MAE:** **{S['M']:.2f}** (official rounded {S['O']:.2f}). **Market (DK close) MAE:** **{S['K']:.2f}**. The model lost to the close by **{S['M']-S['K']:.2f}** and won **{S['beat']}/16** head-to-head. On the 15 locked games it was **{S['M15']:.2f} vs {S['K15']:.2f}**; DEN@PIT (B$ PIT −2 vs close DEN −4.5, PIT won by 22) is what closed most of that gap. Snaps a three-week run at or under the market.
- **Bias:** signed error in the home frame **{S['SIGN16']:+.2f}** (market {S['MSIGN16']:+.2f}). Home teams went **8–8**. Favorite frame: the model over-projected favorites by **{S['FAV16']:+.2f}** (market {S['MFAV16']:+.2f}); on the 15 locked games **{A['fav_overproj_w12']:+.2f}** vs market {A['mkt_fav_overproj_w12']:+.2f}. Mean |model| {A['mean_abs_model_w12']} vs |close| {A['mean_abs_close_w12']} (locked). The line was too far from zero this week.
- **Eighth blind shrink test:** the old standing pick (rating 0.25×, pff_ytd 0) lost again, **{A['base_w12']:.2f} → {g('0.25/0')['w12']:.2f}** (fourth straight; net +2.5 against over eight weeks). But both fit-best variants won blind for the first time: grid **1.0 / 0** (rating full, pff_ytd off) **{g('1.0/0')['w12']:.2f}** and whole-model **0.6×** **{A['whole_w12']['0.6']:.2f}**. One week; W11 went the other way.
- **Injury layer:** helped **{A['inj_w12']['helped']}/{A['inj_w12']['n']}** (7.59 with vs {wd['injury']:.2f} without). Neither W11 rule fired (not ≥60%, and blind 0.5× {IS['x0.5']['w12']:.2f} did not beat live). Pool W2–W12 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']:.2f} with vs {dr['injury']:.2f} without. Stays a Sandmoney 0.5× candidate; no live change.
- **Disagreement:** |gap|≥8 one game (TEN@JAX, ATS win but the close was closer on error), cumulative **3/18**. Mid gaps (3–8) **{G['3-8']['beat']}/{G['3-8']['n']}** ({G['3-8']['model_mae']} vs {G['3-8']['mkt_mae']}), cumulative **37/76**. <3 **{G['<3']['beat']}/{G['<3']['n']}**.
- **Best:** SEA@SF **0.34** (gap +4.2 confirmed), WSH@ARI 2.24, NO@CIN 3.22, ATL@MIN 3.62 (gap +3.9 confirmed), GB@LAR 4.10 (gap +6.4 confirmed, beat the close by 6.4). **Worst:** CAR@TB **22.98** (MNF), DEN@PIT 19.94 (beat the close by 6.6), NE@LAC 18.11 (beat the close), PHI@DAL 11.10 (DAL −10 lost outright), BAL@HOU 9.94 (gap +6.4 falsified).
- **Secondary:** model ATS at close (official rounded vs DK close) **{S['ats']}**. Card calls (not in `tickets-2026.json`, no W12 rows in `ledger/actual.md`, so placement unconfirmed): Wed LAR −2.5 **W**, Thanksgiving DET +1.5 **L**, KC +3 **push**; zero CLV vs close on all three. Every later window was PASS after the losing Thursday. Lock-to-close: 4 of 16 moved, 2 toward the model, 2 away.
- **Backup QBs:** model **3–1 ATS** in backup-QB games with |gap|≥3 (cumulative 3/10), after 0/6. Backup sides 4/5 vs close (W3–W12 17/32). New pattern: the IR-QB term for **BAL (Brissett)** and **PHI (Milton)** has now hurt in four straight team-games.
- **Shadow (DVOA blend, post-window):** W12 **{w['mae_shadow']}** vs official {w['mae_official']} vs close {w['mae_close']}; ATS {w['ats_shadow']} vs {w['ats_official']}. W5–W12 (n={c['n']}) {c['mae_shadow']} vs {c['mae_official']}. Call stays **KEEP TESTING**.
- **Cumulative W1–W12:** model **{S['CUM_MODEL']:.2f}** (n=165) vs market ≈ **{S['CUM_MKT']:.2f}** (n=179).
- **Learning posture:** **no live weight edits.**

## B. Prediction Accuracy Table

| Game | Window | Score (A–H) | Margin (H−A) | Model spr | Official | Model AE | Close spr | Mkt AE | Gap (close−model) | Beat mkt | ATS (official) | Class | Turnovers |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|---|
""" + "\n".join(tbl) + f"""

DEN@PIT's model line is the line-history v6 snapshot (no lock). Its class reads `miss` on the error rule, but the disagreement was validated (right side, beat the close by 6.6). The ATS column is computed here (official rounded line vs DK close). **Week 12 is not yet in the official record**; the Tuesday fold owns that.

## C. Five Best Predictions

1. **SEA@SF**: error **0.34** (mkt 4.5; gap **+4.2**). Model SF −2.66, close SEA −1.5 (lock SEA −1.5); SF won 20–17 with Mac Jones for Purdy (OUT, 1.5). The rating (+3.05) and pff_ytd (+0.78) had SF; the injury term (−2.93: Purdy plus WR/TE/RT IR) pulled it back toward SEA and landed almost on the number. SEA 2 TO, SF 1. **Possible signal** (rating reads a backup-QB team better than the market here), one game.
2. **WSH@ARI**: error **2.24** (mkt 3.5; gap −1.3). Model WSH −7.76, close −6.5; WSH won 27–17 while ARI turned it over **6** times with Slovis and Josh Johnson (Beck OUT, 0.45). Rating (−6.64) carried it. **Coincidental**: the turnovers did the work.
3. **NO@CIN**: error **3.22** (mkt 1.5; gap +4.7). Model CIN −13.2, close −8.5 (lock −9.5); CIN won 19–9. Rating (+8.74) and pff_ytd (+2.58). Right side ATS, but the close was closer. **Insufficient evidence.**
4. **ATL@MIN**: error **3.62** (mkt 7.5; gap **+3.9**). Model MIN −10.4, close −6.5; MIN won 28–14 with Cousins (no live QB term). ATL 4 TO, MIN 1. Rating (+6.52) did it. **Possible signal**, with turnover help.
5. **GB@LAR (Wed)**: error **4.10** (mkt 10.5; gap **+6.4**, the week's biggest validated disagreement among locked games). Model LAR −8.9, close −2.5; LAR won 26–13 (GB 3 TO). Rating (+3.34), pff_ytd (+2.59), Madden (+0.97) and PFF (+1.01) all leaned LAR. LAR −2.5 card call won. **Possible signal**, one game.

Also: **KC@BUF** 3.75 (close exact; push), **NE@LAC** beat the close by 3.9 and **DEN@PIT** by 6.6 despite big raw errors.

## D. Five Worst Predictions

1. **CAR@TB (MNF)**: error **22.98** (mkt 21.5; gap +1.5). Model TB −4.98, close −3.5; CAR won 38–20 (Bryce Young 22/29; TB 2 TO, CAR 1). Agreement game. The rating (+2.55) and an injury term toward TB (+1.28, CAR's CB cluster: Evans and Horn IR, Okereke OUT) both pointed the wrong way; the term cost 1.28. Mostly **variance**.
2. **DEN@PIT (Black Friday)**: error **19.94** (mkt 26.5; gap **+6.6**). B$ PIT −2 (v6) vs close DEN −4.5 (open DEN −1.5); PIT won 27–5 with Mason Rudolph (9/15), DEN 3 TO. Right side and beat the market by 6.6, but there is **no lock**, so nothing to say about which inputs did it. **Process miss** (no freeze), not a model read.
3. **NE@LAC**: error **18.11** (mkt 22.0; gap −3.9). Model NE −6.9, close NE −3; NE won 35–10 with Tommy DeVito (17/22) against DJ Uiagalelei (15/34), LAC 3 TO. Rating (−4.57), pff_ytd (−1.73) and injury (−1.73: Herbert OUT outweighing Maye OUT) all leaned NE. Right side, not big enough. Beat the market.
4. **PHI@DAL (Thanksgiving)**: error **11.10** (mkt 10.5; gap +0.6). Model DAL −10.1, close −9.5 (open −1.5, lock −8.5); PHI won 39–38 with Joe Milton (21/31). Rating (+4.58), pff_ytd (+1.61) and injury (+1.40: Hurts IR 0.76, Baun IR) all pointed DAL. Catastrophe class (a ≥7-pt favorite lost outright); the market agreed. **Emerging signal**: second straight week PHI's IR term on Milton missed.
5. **BAL@HOU**: error **9.94** (mkt 3.5; gap **+6.4**, the week's biggest falsified disagreement). Model HOU −12.9, close −6.5; HOU won 26–23, no turnovers either side. Rating (+6.57), pff_ytd (+2.29) and injury (+2.16: Lamar IR 1.5 + Madubuike + Hawkins) all HOU. **Emerging signal**: the same stacked-BAL shape that missed in W11 (BAL@CAR, 2.81).

Also: **CHI@DET** 9.30 (mkt 2.5; gap **+6.8** falsified): B$ DET −5.5 vs close DET +1.5; CHI won 39–35. pff_ytd (+2.36) did most of it; the DET +1.5 card call lost. **LV@CLE (SNF)** 9.17: CLE −6 vs −6.5, LV won 16–13 (agreement game).

## E. Feature-Level Analysis

### Light ablation (descriptive, W2–W12 locked games, n={A['n_pool']}; DEN@PIT out)

Base model MAE **{A['base_pool']:.2f}**; market **{A['mkt_pool']:.2f}**.

| Layer dropped | Pool MAE | W12 MAE (locked 15, base {A['base_w12']:.2f}) |
|---|---:|---:|
| prior (rating) | {dr['prior']:.2f} | **{wd['prior']:.2f}** |
| pff_ytd | **{dr['pff_ytd']:.2f}** | **{wd['pff_ytd']:.2f}** |
| injury | {dr['injury']:.2f} | {wd['injury']:.2f} |
| madden | {dr['madden']:.2f} | {wd['madden']:.2f} |
| pff (2025) | {dr['pff']:.2f} | {wd['pff']:.2f} |
| HFA | {dr['hfa']:.2f} | **{wd['hfa']:.2f}** |
| travel | {dr['travel']:.2f} | {wd['travel']:.2f} |
| coach | {dr['coach']:.2f} | {wd['coach']:.2f} |
| sos | {dr['sos']:.2f} | — |
| fa | {dr['fa']:.2f} | — |

The rating carried the week again (dropping it costs 0.56). Injury, Madden and PFF each helped a little (~0.1). pff_ytd and HFA are the two layers whose removal helped both the week (−0.59, −0.67) and the pool.

**Grid (rating × pff_ytd), fit on W2–W11 vs blind W12:**

| rating / pff_ytd | Fit W2–W11 | W12 |
|---|---:|---:|
| 0.25 / 0 (old standing pick) | {g('0.25/0')['fit_w2_w11']:.2f} | {g('0.25/0')['w12']:.2f} |
| 0.5 / 0 | {g('0.5/0')['fit_w2_w11']:.2f} | {g('0.5/0')['w12']:.2f} |
| 0.5 / 0.5 | {g('0.5/0.5')['fit_w2_w11']:.2f} | {g('0.5/0.5')['w12']:.2f} |
| 1.0 / 0 (fit-best) | **{g('1.0/0')['fit_w2_w11']:.2f}** | **{g('1.0/0')['w12']:.2f}** |
| 1.0 / 0.5 | {g('1.0/0.5')['fit_w2_w11']:.2f} | {g('1.0/0.5')['w12']:.2f} |
| 1.0 / 1.0 (live) | {g('1.0/1.0')['fit_w2_w11']:.2f} | {g('1.0/1.0')['w12']:.2f} |

Whole-model scale (ex-HFA) on W12: 0.25× {A['whole_w12']['0.25']:.2f}, 0.5× {A['whole_w12']['0.5']:.2f}, 0.6× {A['whole_w12']['0.6']:.2f}, 0.8× {A['whole_w12']['0.8']:.2f}, 1.0× {A['whole_w12']['1.0']:.2f}. Fit W2–W11 best is 0.6× ({A['whole_fit']['0.6']:.2f} vs {A['whole_fit']['1.0']:.2f}); pool 0.6× {A['whole_pool']['0.6']:.2f}.

**Injury scale, fit W2–W11 vs blind W12 (live base):** 1.0× {IS['x1']['fit']:.2f} / {IS['x1']['w12']:.2f}; 0.75× {IS['x0.75']['fit']:.2f} / {IS['x0.75']['w12']:.2f}; 0.5× {IS['x0.5']['fit']:.2f} / {IS['x0.5']['w12']:.2f}; 0× {IS['x0']['fit']:.2f} / {IS['x0']['w12']:.2f}. Halving only terms ≥1.5: {IS['big_only_x0.5']['fit']:.2f} / {IS['big_only_x0.5']['w12']:.2f}. W12 is neutral on scale.

**HFA scan (non-neutral HFA reset), fit / W12 / pool:** 2.0 {H['h2']['fit']:.2f} / {H['h2']['w12']:.2f} / {H['h2']['pool']:.2f}; 1.5 {H['h1.5']['fit']:.2f} / {H['h1.5']['w12']:.2f} / {H['h1.5']['pool']:.2f}; 1.0 {H['h1']['fit']:.2f} / {H['h1']['w12']:.2f} / {H['h1']['pool']:.2f}; 0.5 {H['h0.5']['fit']:.2f} / {H['h0.5']['w12']:.2f} / {H['h0.5']['pool']:.2f}.

**Gap buckets W12 (all 16):** <3 n={G['<3']['n']}, {G['<3']['beat']} beat ({G['<3']['model_mae']} vs {G['<3']['mkt_mae']}); 3–8 n={G['3-8']['n']}, {G['3-8']['beat']} ({G['3-8']['model_mae']} vs {G['3-8']['mkt_mae']}); 8+ n=1, 0 (7.25 vs 3.5). **W2–W12 locked:** <3 {Pg['<3']['beat']}/{Pg['<3']['n']} ({Pg['<3']['model_mae']} vs {Pg['<3']['mkt_mae']}); 3–8 {Pg['3-8']['beat']}/{Pg['3-8']['n']} ({Pg['3-8']['model_mae']} vs {Pg['3-8']['mkt_mae']}; 37/76 with DEN@PIT); 8+ **{Pg['8+']['beat']}/{Pg['8+']['n']}** ({Pg['8+']['model_mae']} vs {Pg['8+']['mkt_mae']}).

**Home field:** W2–W12 non-neutral home margin **{A['home_margin_nonneutral']['mean']:+.2f}** (n={A['home_margin_nonneutral']['n']}). W12 home 8–8 (7–8 on the locked 15, mean {A['home_w12']['mean']:+.2f}).

### Injury term
- Live: helped {A['inj_w12']['helped']}/{A['inj_w12']['n']}; W12 7.59 with vs {wd['injury']:.2f} without. Pool W2–W12 {A['inj_pool']['helped']}/{A['inj_pool']['n']}, {A['base_pool']:.3f} vs {dr['injury']:.3f}. By week: {', '.join(f'W{k} {v}' for k,v in A['inj_helped_by_week'].items())}.
- Shrunk base: helped {A['w12_helped_shrunk']}/15; W12 {A['shrunk']['w12']['injury_x1']:.2f} with vs {A['shrunk']['w12']['injury_x0']:.2f} without; pool {A['shrunk']['pool']['injury_x1']:.2f} vs {A['shrunk']['pool']['injury_x0']:.2f}.
- Big terms (≥1.5) W12: SEA@SF (−2.93, Purdy OUT + SF IR cluster) helped 2.25; NE@LAC (−1.73, Herbert vs Maye) helped 1.73; NYJ@MIA (−1.71, MIA IDL cluster + Achane) helped 1.71; BAL@HOU (+2.16, Lamar IR + Madubuike/Hawkins) hurt 2.16. Pool big terms {A['inj_pool_big_helped']}.
- Smaller misses worth noting: PHI@DAL (+1.40, Hurts IR) hurt 1.40; CAR@TB (+1.28, CAR CB cluster) hurt 1.28; NYG@IND (−1.08, IND CB/RT) hurt 1.08; TEN@JAX (+1.19) hurt 1.19.

## F. Emerging Patterns

- **The line ran too far from zero.** On the locked 15 the model over-projected favorites by {A['fav_overproj_w12']:+.2f} while the market was at {A['mkt_fav_overproj_w12']:+.2f}; mean |model| {A['mean_abs_model_w12']} vs |close| {A['mean_abs_close_w12']}. Pool W2–W12 is {A['fav_overproj_pool']:+.2f}. The fit-best compression variants won blind this week for the first time. One week; the standing shrink still lost.
- **IR-QB terms on experienced backups keep missing.** BAL (Brissett, third straight start) and PHI (Milton, second straight) covered in both W11 and W12, and the term hurt in all four. SF and LAC backups (new this week) were priced about right.
- **Backup-QB disagreement flag cooled off:** 3–1 this week after 0/6. Cumulative 3/10.
- **Home edge keeps shrinking:** +0.28 at n=154 after 8–8.
- **Process:** a game with no lock (DEN@PIT), and the late Sunday injury pull after the lock for the fifth straight week (no official line moved this time).

## G. Misleading / Redundant Variables

- **Rating × pff_ytd** remain correlated. pff_ytd's pool drop (9.48) is in-sample; the weekly drop record is now 5 helped / 3 hurt (W5–W8 and W12 helped, W9–W11 hurt). The DVOA shadow replaces half of the same "2026 performance" part, and it keeps winning on error, which points the same way.
- **Injury layer** is still near zero on the 162-game pool (49% helped). The misses this week were on IR-QB terms with experienced backups and a CB cluster, not on fresh OUTs.
- **HFA 2.0** looks over-sized against +0.28 observed, but HFA and the rating overlap (home results feed the rating), so the scan overstates it.

## H. Missing Information

- **A lock for every window** (Black Friday, and any future Saturday or international slot).
- **Backup track record** in the injury layer: starts and results for the replacement QB, so IR terms can decay toward what the backup has shown.
- **Snap counts** to grade Q rows properly (box stats undercount IDL/FB/rotation players; W12 54% is likely low).
- **Turnover-luck adjustment**: ARI 6, ATL 4, GB 3, DEN 3, LAC 3 this week.
- **Re-freeze after the late Sunday injury pull** when any priced row flips (fifth week).
- **Week 12 openers file** is missing, and the repo has no Week 12 closes yet (Tuesday fold).

## I. Recommended Changes (ranked by confidence)

1. **Process (Strong): freeze every window.** DEN@PIT never got a lock. Add Black Friday (and any off-slot game) to the freeze schedule.
2. **Extreme |gap| ≥8 = PASS / minimum units (Strong signal, keep).** 3/18 on error; TEN@JAX was an ATS win but lost to the close.
3. **Process (Strong): re-freeze Sunday locks after the ~10 AM pull** when a priced row flips. Fifth week running; no official line moved this week.
4. **Process (Strong): one written rule for which Thanksgiving/early-window snapshot is official** (KC@BUF lock +1 vs Thu pre-kick +0.5). Not a weight change.
5. **IR-QB term with an experienced backup (Emerging signal, new): Sandmoney test** decaying the IR term toward the backup's in-season results after 2+ starts. n=4 team-games, two teams.
6. **Injury layer at 0.5× (Emerging signal): keep the Sandmoney test.** W12 8/15 was neutral; pool 78/160. Live stays at 1.0× until the backtest and Brett's approval.
7. **HFA (Emerging signal, up from Insufficient): Sandmoney 1.0/1.5 test, priority up.** Home margin +0.28 at n=154 meets the first half of the W11 rule; the backtest is the other half.
8. **Backup-QB PASS flag (Emerging, weakened): keep in the Sandmoney replay, priority down.** 3–1 this week; 3/10 overall.
9. **Spread compression / pff_ytd weight (Insufficient evidence): Sandmoney only.** First blind week where the fit-best variants won (1.0/0 at {g('1.0/0')['w12']:.2f}, 0.6× at {A['whole_w12']['0.6']:.2f} vs live 7.59). Two more blind wins would make it Emerging.
10. **Q 0.35, Doubtful 1.0: unchanged.**
11. **All numeric weights and positional baselines: unchanged.**

## J. Cumulative Model-Learning Log (delta)

| Feature | Prior (W11) | Now | Label |
|---|---|---|---|
| Team-rating shrink (standing pick) | Third blind loss; net +2.0 against | Fourth blind loss; net +2.5 against | **Insufficient evidence** |
| Spread compression (fit-best 0.6× / 1.0-0 grid) | Lost W11 blind | Won W12 blind (7.10 / 7.00 vs 7.59) | Insufficient evidence |
| pff_ytd | W11 prefers 1.0 | W12 prefers 0; weekly 5–3 for dropping | Insufficient evidence |
| Extreme \\|gap\\|≥8 | Strong (3/17) | 3/18 | **Strong signal** |
| Mid-gap (3–8) | 32/66 | 37/76 | Insufficient evidence |
| Backup-QB disagreement games | Emerging (0/6) | 3–1 this week; 3/10 | Emerging signal (weakened) |
| IR-QB term on experienced backup | — | BAL, PHI hurt 4/4 (W11–W12) | **Emerging signal (new)** |
| Injury layer | Emerging (decrease candidate) | 8/15; pool 78/160 | Emerging signal (Sandmoney 0.5×) |
| Stacked injury clusters | Emerging (18/42) | 21/46 | Emerging signal |
| HFA 2.0 | Insufficient (+0.40, n=139) | +0.28, n=154 | **Emerging signal** (up) |
| Q = 0.35 | Emerging (66%) | W6–W12 65% | Emerging signal |
| Doubtful = 1.0 | Emerging (29/29) | 32/32 | Emerging signal |
| DVOA blend shadow | KEEP TESTING | W5–W12 {c['mae_shadow']} vs {c['mae_official']}; ATS still worse | KEEP TESTING |
| Lock coverage | — | DEN@PIT unfrozen | Strong (process) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

## K. Shadow vs official (DVOA 50/50 blend, post-window)

`node data/model/grade_shadow_blend.mjs` was run in the repo and graded **through W11** (99 games), because Week 12 finals are not yet in the repo's `nfl-2026.json`. That grades file (timestamp refresh only) is committed. `node data/model/check_model_history.mjs` passed ("published versions match the previous commit; all timestamps present"). To grade W12 with the grader's own method, the same script ran on a **scratch clone** with ESPN W12 finals patched into `nfl-2026.json` and `pull_closes.mjs --week 12`. Those numbers are below; nothing from the scratch clone was committed.

| Scope | Games | Shadow MAE | Official MAE | Close MAE | Shadow − official | ATS shadow | ATS official |
|---|---:|---:|---:|---:|---:|---|---|
| W12 (`by_week`) | {w['n']} | {w['mae_shadow']:.2f} | {w['mae_official']:.2f} | {w['mae_close']:.2f} | {w['shadow_minus_official']:+.2f} | {w['ats_shadow']} | {w['ats_official']} |
| W5–W12 (`cumulative`) | {c['n']} | {c['mae_shadow']:.2f} | {c['mae_official']:.2f} | {c['mae_close']:.2f} | {c['shadow_minus_official']:+.2f} | {c['ats_shadow']} | {c['ats_official']} |
| Window W5–W8 | 57 | 10.70 | 11.58 | 9.51 | −0.88 | 16–36–5 | 21–34–2 |

Gap to close, W12: shadow <3 {w['by_gap_shadow']['<3']['record']}, 3–8 {w['by_gap_shadow']['3-8']['record']}, 8+ {w['by_gap_shadow']['8+']['record']}; official <3 {w['by_gap_official']['<3']['record']}, 3–8 {w['by_gap_official']['3-8']['record']}, 8+ {w['by_gap_official']['8+']['record']}. W5–W12: shadow <3 {c['by_gap_shadow']['<3']['record']}, 3–8 {c['by_gap_shadow']['3-8']['record']}, 8+ {c['by_gap_shadow']['8+']['record']}; official <3 {c['by_gap_official']['<3']['record']}, 3–8 {c['by_gap_official']['3-8']['record']}, 8+ {c['by_gap_official']['8+']['record']}. Shadow and official took different sides in 3 W12 games (PHI@DAL, NYJ@MIA, WSH@ARI; shadow {w['sides_differ']['shadow_record']}); cumulative different-side games {c['sides_differ']['n']}, shadow {c['sides_differ']['shadow_record']}. The shadow was closer to the result in {w['shadow_closer']['closer']} of 16 W12 games ({c['shadow_closer']['closer']} of {c['n']} cumulative). `not_graded`: none. Flagged source: W12 DEN@PIT official from bs-line-history v6 (no lock).

**Call (window W5–W8, decision_ready true): KEEP TESTING.** On the default rule the window error passes (−0.88, at least 0.25 below official) and the shadow doesn't lose the 8+ bucket (1–1 vs 3–7, n=2 vs 10). But its ATS vs close (16–36–5) is worse than the official line's (21–34–2), so PROMOTE fails, and DROP doesn't apply. The Sandmoney PR #5 backtest leans the same way (−0.16 pts/game 2021–25, about zero out of sample on 2024–25). Post-window the error edge held (W12 {w['shadow_minus_official']:+.2f}; W5–W12 {c['shadow_minus_official']:+.2f} over {c['n']} games), but ATS vs close is still worse ({c['ats_shadow']} vs {c['ats_official']}). The sample is small: 57 window games and {c['n']} total. A promotion would still need Brett's approval. The official line, record, ATS and bet history are untouched.
"""
open(f'{PUB}/postmortem/weeks/2026-W12.md','w').write(md); print(len(md))
