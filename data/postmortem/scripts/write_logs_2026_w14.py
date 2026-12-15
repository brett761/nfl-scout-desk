#!/usr/bin/env python3
"""Prepend W14 entries to postmortem + injury-valuation learning logs (idempotent). Adapted from write_logs_2026_w13.py."""
import json, os
PUB=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W='/workspace/nfl-postmortem-w14'
S=json.load(open(f'{W}/w14_summary.json')); A=json.load(open(f'{W}/w14_abl.json'))
J=json.load(open(f'{PUB}/postmortem/weeks/2026-W14.json')); w=J['summary']['shadow']['w14']; c=J['summary']['shadow']['cumulative_w5_w14']
PSt=A['postlock_sensitivity_w14']; PG=A['gap_pool_w2_w14_locked']; G=A['grid_rating_x_pffytd']
pm=f"""## 2026-W14 (complete — MNF settled) — 2026-12-15

**Headline:** Model MAE **{S['M']:.2f}** (n=15, all locked; official rounded {S['O']:.2f}) vs market MAE **{S['K']:.2f}**. Lost to the close by {S['M']-S['K']:.2f} and won **{S['beat']}/15** head-to-head. Model ATS at close {S['ats']} (2 pushes = official equals close). Signed bias in the home frame {S['SIGN']:+.2f} (market {S['MSIGN']:+.2f}); home teams 8–7. Fav-frame overprojection **{S['FAV']:+.2f}** (market {S['MFAV']:+.2f}): chalk lost for both.
- Best: BUF@GB **0.09** (SNF), MIN@NE 0.70 (TNF; gap +2.8 confirmed, market over-moved on Maye), DEN@NYJ 1.21, TB@BAL 2.80 (gap −6.3 confirmed), ATL@CLE 5.21 (gap +5.8 confirmed).
- Worst: IND@PHI **31.04** (PHI −4 lost 0–27), LAC@LV 30.45 (LV −7.5 lost by 23; rating + injury stacked toward LV), NYG@SEA 17.05 (beat the close), PIT@JAX 12.28 (MNF; on the market), TEN@DET 11.63 (8+ gap falsified).
- **All 15 games locked.** Seven Sunday locks (7:49 AM, injuries 12-11b) differ from the last pre-kick line-history versions after the 12-13a pull; official changed for LAC@LV (−7.5→−7) and NYG@SEA (−11→−10.5). Graded on the lock files. Sensitivity: {PSt['lock_mae']} vs {PSt['postlock_mae']}.
- **Tenth blind test:** standing shrink won blind (9.910 vs 10.694), second straight. Fit-best grid 1.0/0 ({G['1.0/0']['w14']}) and whole-model 0.6× ({A['whole_w14']['0.6']}) beat live for the third straight week.
- **pff_ytd:** drop helped a third straight week (10.694→{A['w14drop']['pff_ytd']}); the W13 confirm condition is met. Top Sandmoney priority; no live change.
- **Injury layer:** 7/15 ({A['base_w14']:.3f} with vs {A['w14drop']['injury']:.3f} without); blind 0.5× {A['injury_scale']['x0.5']['w14']:.3f} beat live by 0.15 (confirm half fired, first time since W11); drop half did not. Pool W2–W14 {A['inj_pool']['helped']}/{A['inj_pool']['n']}.
- **QB-absence terms:** split — ATL (Dalton) helped 2.35, PHI (Milton/McKee) helped 1.98, BAL (Brissett) hurt 2.24 (third time), NE (DeVito) neutral.
- **8+ gap:** TEN@DET (+9.1) falsified; {PG['8+']['beat']}/{PG['8+']['n']}.
- **HFA:** home 8–7, W2–W14 home margin +{A['home_margin_nonneutral']['mean']} (n={A['home_margin_nonneutral']['n']}); blind W14 prefers 2.0. Insufficient.
- **Shadow (post-window):** W14 {w['mae_shadow']} vs official {w['mae_official']}; W5–W14 {c['mae_shadow']} vs {c['mae_official']} (ATS {c['ats_shadow']} vs {c['ats_official']}). KEEP TESTING.
- **Tickets (Thu card, placement unconfirmed):** CLE −3.5 W, CAR −5.5 W, HOU −3 L, PHI −2.5 L, LV −2.5 L → 2–3, {S['CARD_PL']:+.2f} USD at listed stakes; CLV +0.4 avg.
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W13) | Now | Label |
|---|---|---|---|
| Team-rating shrink (standing pick) | Won W13 blind; net +1.8 against | Won W14 blind; net +1.0 against | Insufficient evidence |
| Spread compression (fit-best 0.6×) | Second straight blind win | Third straight blind win | Emerging signal |
| pff_ytd | W13 prefers 0; 6–3 | W14 prefers 0; 7–3; confirm condition met | Emerging signal (decrease; top Sandmoney priority) |
| Extreme \\|gap\\|≥8 | 3/18 | TEN@DET falsified; {PG['8+']['beat']}/{PG['8+']['n']} | **Strong signal** |
| Mid-gap (3–8) | 37/81 | {PG['3-8']['beat']}/{PG['3-8']['n']} | Insufficient evidence |
| QB-absence term with experienced backup | 6 team-games same direction | W14 split (ATL, PHI helped; BAL hurt; NE neutral) | Emerging signal (not strengthened) |
| Injury layer | 8/14; pool 86/174 | 7/15; pool {A['inj_pool']['helped']}/{A['inj_pool']['n']}; blind 0.5× −0.15 | Emerging signal (Sandmoney 0.5×) |
| Stacked injury clusters | 23/50 | {A['inj_pool_big_helped']} | Emerging signal |
| Rating + injury same-side stack | — | LAC@LV, LAC@TB, TEN@DET | Insufficient evidence (new) |
| HFA 2.0 | +0.78, n=168 | +{A['home_margin_nonneutral']['mean']}, n={A['home_margin_nonneutral']['n']} | Insufficient evidence |
| Q = 0.35 | 67% (W6–W13) | W14 66%; W6–W14 67% | Emerging signal (lean slightly over-priced) |
| Doubtful = 1.0 | 35/35 | 40/40 | Emerging signal |
| DVOA blend shadow | W5–W13 9.61 vs 10.1 | W14 {w['mae_shadow']} vs {w['mae_official']}; W5–W14 {c['mae_shadow']} vs {c['mae_official']} | KEEP TESTING |
| Lock snapshot | 6 Sunday locks older than the late snapshot | 7 Sunday locks older; official moved in 2 | Strong (process) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **pff_ytd 0 / 0.5:** confirm condition met on blind weeks; the Sandmoney replay (≥0.1/game gain) is the gate before Brett decides. Falsify: two straight weeks preferring 1.0.
- **Spread compression:** three straight blind wins; still needs the 2021–25 backtest.
- **QB-absence decay:** W14 went 2 helped / 1 hurt / 1 neutral; confirm only via the replay (≥0.3/game on QB-out games with ≥2 backup starts).
- **Injury 0.5×:** confirm half fired once (W14 −0.15); pool gain only 0.05. Keep testing.

"""
iv=f"""## 2026-W14 — 2026-12-15

**Games with injury stack at lock:** 15/15 (TNF 12-09b; Sunday 12-11b at the Sun 7:49 AM lock; SNF 12-13b; MNF 12-14a). The term reduced error in **{A['inj_w14']['helped']}** of 15 live and **{A['w14_helped_shrunk']}** under the shrunk base. W14 MAE with injury {A['base_w14']:.2f}, without {A['w14drop']['injury']:.2f}, 0.5× {A['injury_scale']['x0.5']['w14']:.2f}. W2–W14 pool (n={A['n_pool']}): live {A['base_pool']} with vs {A['drop']['injury']} without ({A['inj_pool']['helped']}/{A['inj_pool']['n']} helped, 49%); 0.5× {A['half']['injury']}. W11 rules: the drop half (a week ≥60% helped) did not fire; the confirm half (0.5× beats live by ≥0.1) fired for the first time since W11 (−0.15).

### Findings
- **QB-absence terms split.** ATL Penix IR (1.5) → Dalton: term +2.35 toward CLE, CLE won by 14, helped 2.35. PHI Hurts IR (1.0) + Baun IR + CB room OUT → Milton/McKee: term −1.98 toward IND, IND won 27–0, helped 1.98 (far too small). BAL Lamar IR (1.5) + Hendrickson OUT → Brissett: term −3.36 toward TB, TB won by 1, **hurt 2.24** — third BAL/Brissett game in a row where the term overshot (W11 2.81, W12 2.16). NE Maye OUT → DeVito: neutral (0.70 vs 0.69); the market moved ~9 pts on Maye while B$ priced 1.5 and was closer. Since W11: 7 hurt, 2 helped, 1 neutral. **Emerging signal** stays, not strengthened; the repeat miss is team/replacement-specific.
- **Q QB:** MIA Willis Q (1.5 × 0.35) sat; McCord covered +16.5; the term (−1.85 net toward CHI) hurt 1.85. Pricing Willis fully OUT would have hurt more, because the market had already moved MIA from +5.5 to +16.5.
- **Backup sides vs close: 2/8** (NE, MIA covered; ATL, PHI, NO, NYG, BAL, PIT did not). W3–W14 22/44.
- **Season-long IR clusters hurt twice:** LAC DB/OL IR (D. James, Slater, Biadasz, Perryman; Vidal D) −3.73 → net +2.49 toward LV, LAC won by 23, hurt 2.49. CAR CB/RT IR (Evans, Horn, Moton) −3.33 → net −1.09 toward NO, CAR won 52–35, hurt 1.09. Hypothesis: these long-term absences are already in a 2026 rating built without those players (double count). **Insufficient evidence** (two games); needs an IR-in-rating flag to test.
- **Big terms ≥1.5:** 2/5 this week (ATL@CLE, IND@PHI helped; LAC@LV, TB@BAL, CHI@MIA hurt); pool **{A['inj_pool_big_helped']}**.
- **Q designations (0.35):** non-OL Q rows with impact ≥0.2 showed box stats in **25/38 (66%)** — on the prior. Some Sunday Qs went OUT in the 12-13a pull after the lock (LAC Henley, IND McGowan); LAR Garrett was cleared as played-through but has no box line (box-stat undercount). W6–W14 **200/300 (67%)**.
- **Doubtful = 1.0:** 5/5 no stats (MIA Gordon, T. Moore, A. Jackson; LAC Vidal; BAL Bateman). **40/40** (W4, W6–W14). Keep.
- **Late pull after the lock, seventh straight week:** 12-13a (10:05 AM) after the 7:49 AM Sunday lock; later pre-kick versions moved raw B$ in 7 Sunday games and official in 2 (LAC@LV, NYG@SEA).

### Positional baselines
- **No `historical_adjustments` written.** The W14 QB evidence is split and the repeat miss is one team (BAL/Brissett); the IR-cluster misses are two games with a rating-overlap mechanism, not a position baseline. `positional-values.json` got only a `last_postmortem_review` stamp.

### Process recommendations (not weight edits)
1. One written rule for which Sunday snapshot is the official lock; re-freeze after the late-morning pull when a priced row flips (seven weeks running).
2. Add an IR-in-rating flag (was the player absent for most of the games the 2026 rating is built on?) so the double-count hypothesis can be tested.
3. Sandmoney: QB-absence term decay by backup track record / Q probability; injury team term at 0.5×.

### What would confirm/falsify
- **QB-absence decay:** confirmed if the replay beats live by ≥0.3/game on QB-out games with ≥2 backup starts; falsified if the next three such games go the term's way (W14: 2 of 4 did).
- **0.5× team term:** confirmed if the 2021–25 replay beats live by ≥0.1/game; dropped if a week helps ≥60% live.
- **IR double count:** emerging if season-long IR clusters ≥1.5 pts keep missing (≥4 of the next 6).
- **Q 0.35 too high:** >75% pooled play rate at n≥230 (now 200/300 = 67%; not met).

"""
for path,entry,anchor in [(f'{PUB}/postmortem/cumulative/learning-log.md',pm,'## 2026-W13'),(f'{PUB}/injury-valuation/cumulative/learning-log.md',iv,'## 2026-W13')]:
    s=open(path).read()
    if '## 2026-W14' in s: print('already',path); continue
    i=s.index(anchor); s=s[:i]+entry+s[i:]; open(path,'w').write(s); print('wrote',path)
