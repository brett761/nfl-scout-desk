#!/usr/bin/env python3
"""Prepend W15 entries to postmortem + injury-valuation learning logs (idempotent)."""
import json, os

PUB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = '/workspace/nfl-postmortem-w15'
S = json.load(open(f'{W}/w15_summary.json'))
A = json.load(open(f'{W}/w15_abl.json'))
SG = json.load(open(f'{PUB}/model/shadow-dvoa-blend-grades-2026.json'))
SW = [w for w in SG['by_week'] if w['week'] == 15][0]
SC = SG['cumulative']

pm = f"""## 2026-W15 (complete — MNF settled) — 2026-12-22

**Headline:** Model MAE **{S['M']:.2f}** (n=16, all locked; official rounded {S['O']:.2f}) vs market MAE **{S['K']:.2f}**. Lost to the close by {S['M']-S['K']:.2f} and won **{S['beat']}/16** head-to-head. Model ATS at close {S['ats_rec']}. Cumulative W1–W15: **{S['CUM_MODEL']:.3f}** (n={S['cum_m_n']}) vs **{S['CUM_MKT']:.3f}** (n={S['cum_k_n']}). Signed bias home frame {S['SIGN']:+.2f} (market {S['MSIGN']:+.2f}); home teams 7–8–1. Fav-frame overprojection **+{S['FAV']:.2f}** (market +{S['MFAV']:.2f}).
- Best: DAL@LAR **1.89** (gap +5.39 confirmed), CHI@BUF 2.87, JAX@HOU 3.92 (gap −5.58 confirmed, Ewers won), DET@MIN 4.02 (SNF, beat close), MIA@GB 6.43 (beat close).
- Worst: CIN@CAR **30.58** (CAR won 45–20; CAR IR cluster −2.58 hurt), NO@TB 20.96 (TB 5 TOs), BAL@PIT 12.27 (sole 8+ gap +9.77 falsified, 13–13 tie, BAL Brissett +3.81 hurt 4th straight time), NE@KC 12.18 (MNF; KC −9 lost outright to DeVito, though B$ beat close 14.5), ATL@WSH 9.99 (WSH −9 lost outright to Dalton; WSH 3 TOs).
- **All 16 games locked.** Only `IND@TEN` moved post-lock (0.62→0.76, off 0.5→1.0); sensitivity 9.576 vs 9.584.
- **Eleventh blind test:** standing shrink (`0.25/0`) won blind (8.839 vs 9.576, −0.74), 3rd straight. Fit-best `1.0/0` (`pff_ytd` 0) won blind (**8.925**, −0.65), **4th straight**. Whole-model `0.6×` won blind (**8.225**, −1.35 — beat the 8.438 close!), **4th straight**.
- **`pff_ytd`:** Strong signal — drop cuts W2–W15 pool from 10.049 to **9.563** (−0.49, n=207). Sandmoney priority #1; no live change.
- **Injury layer:** 8/16 (9.576 with vs 9.201 without); blind 0.5× **9.388** beat live by **0.19** — **2nd straight confirm-half fire**. Pool W2–W15 {A['inj_pool']['helped']}/{A['inj_pool']['n']} (10.049 vs 9.980).
- **QB-absence terms:** 0/6 non-neutral helped (BAL Brissett −3.81 4th straight, PHI −2.01, NE DeVito −1.35, NO Rattler −0.56, NYG McCarthy −0.53, JAX Ewers −0.41; ATL Dalton neutral). Backup QB sides 7/8 vs close (29/52 W3–W15).
- **Season-long IR clusters:** DET (+3.60) and CAR (−2.58) both hurt — 4/4 hurt W14–W15.
- **8+ gap:** BAL@PIT (+9.77) falsified; 3/20 W2–W15 (14.33 vs 7.10).
- **HFA:** home 7–8–1 ({A['home_w15']['mean']:+.2f}); W2–W15 non-neutral {A['home_margin_nonneutral']['mean']:+.2f} (n={A['home_margin_nonneutral']['n']}). Scan flat. Insufficient.
- **Shadow (post-window):** W15 {SW['mae_shadow']:.2f} vs official {SW['mae_official']:.2f} ({SW['shadow_minus_official']:+.2f}, ATS {SW['ats_shadow']['record']} vs {SW['ats_official']['record']}); W5–W15 {SC['mae_shadow']:.2f} vs {SC['mae_official']:.2f} ({SC['shadow_minus_official']:+.2f}, n={SC['n']}, ATS {SC['ats_shadow']['record']} vs {SC['ats_official']['record']}). **KEEP TESTING.**
- **Tickets (Thu card, placement unconfirmed):** LAR −3.5 W; SEA −10.5, TB −6.5, WSH −5.5, CIN −3.5, DEN −7 L → 1–5, {S['CARD_PL']:+.2f} on $600.

"""

iv = f"""## 2026-W15 — 2026-12-22

**Games with injury stack at lock:** 16/16 (TNF 12-16b; SAT 12-18b; Sunday 12-19a at Sun 7:47 AM lock; SNF 12-20b; MNF 12-21b). The term reduced error in **8** of 16 live and **7** under the shrunk base. W15 MAE with injury 9.58, without 9.20, 0.5× 9.39. W2–W15 pool (n=207, 205 nonzero): live 10.049 with vs 9.980 without ({A['inj_pool']['helped']}/{A['inj_pool']['n']} helped, 49%); 0.5× 9.992. W11 rules: drop half (>=60% helped) did not fire; **confirm half (0.5× beats live by >=0.10) fired for the second consecutive week (−0.19)**.

### Findings
- **QB-absence terms went 0/6 on non-neutral games.** BAL Lamar IR (1.5) → Brissett: term +3.81 toward PIT, tied 13–13, **hurt 3.81** — **4th consecutive BAL/Brissett overshoot** (W11, W12, W14, W15). PHI Hurts IR (1.0) → Milton/McKee: −2.01 toward SEA, SEA won by 8 (PHI covered +11.5), **hurt 2.01**. NE Maye OUT (1.5) → DeVito: +1.35 toward KC, NE won 23–20 outright, **hurt 1.35** (though B$ beat close by 2.32). NO Shough OUT (0.75) → Rattler (+0.56, hurt 0.56), NYG Dart IR (0.5) → McCarthy (−0.53, hurt 0.53), JAX Lawrence OUT (1.5) → Ewers (+0.41, hurt 0.41; B$ beat close by 5.58). ATL Penix IR (1.5) → Dalton: net −0.04 vs WSH IRs, neutral (+0.04). MIA Willis Q (1.5×0.35) played (9/15), GB won 28–7, helped 1.32. Since W11: 13 hurt, 2 helped, 2 neutral. **Emerging signal** strengthened: decay by backup track record / replacement quality, not QB1 baseline.
- **Backup sides vs close: 7/8** (PHI, ATL, BAL, NYG, JAX, NO, NE covered; only PIT Rudolph did not). Cumulative W3–W15: **29/52 (55.8%)**.
- **Season-long IR clusters hurt twice more:** DET IR cluster (Sewell, Campbell, Hutchinson) → net +3.60 toward MIN, DET won 27–24, **hurt 3.60**. CAR IR/OUT cluster (Evans, Moton IR; Lloyd OUT) → net −2.58 toward CIN, CAR won 45–20, **hurt 2.58** (2nd straight CAR IR miss). Now **4/4 hurt** across W14–W15 (LAC, CAR×2, DET), while LAR IR cluster (−2.90) helped by trimming an over-projected LAR favorite. **Emerging signal** (needs IR-in-rating flag).
- **Big terms >=1.5:** 2/6 this week (`CHI@BUF` +1.79, `DAL@LAR` −2.90 helped; `BAL@PIT`, `DET@MIN`, `CIN@CAR`, `SEA@PHI` hurt); pool **{S['big_pool_helped']}/{S['big_pool_n']}**.
- **Q designations (0.35):** non-OL Q rows impact >=0.2: **{S['q_played']}/{S['q_n']} ({round(100*S['q_played']/S['q_n'])}%)** with box stats vs 65% implied. Pooled W6–W15: **{S['cum_q_played']}/{S['cum_q_n']} ({round(100*S['cum_q_played']/S['cum_q_n'])}%)** — well-calibrated.
- **Doubtful (1.0):** **{S['d_n']}/{S['d_n']}** non-OL ({S['d_all']}/{S['d_all']} all) had no box stats (CAR Waller, MIA Trader). Cumulative **{S['cum_d_n']}/{S['cum_d_n']}** out.

### Actions
1. **No positional baseline edits** (`positional-values.json` `last_postmortem_review` updated only).
2. **Sandmoney priorities:** (a) injury team term at 0.5× (confirm half fired 2 straight weeks); (b) QB-absence decay by backup starts/track record; (c) IR-in-rating flag for season-long IR clusters.

"""

for path, entry, anchor in [
    (f'{PUB}/postmortem/cumulative/learning-log.md', pm, '## 2026-W14'),
    (f'{PUB}/injury-valuation/cumulative/learning-log.md', iv, '## 2026-W14'),
]:
    s = open(path).read()
    if '## 2026-W15' in s:
        print('already', path)
        continue
    i = s.index(anchor)
    s = s[:i] + entry + s[i:]
    open(path, 'w').write(s)
    print('wrote', path)
