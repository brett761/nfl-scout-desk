# Cumulative model-learning log — 2026

Beliefs about each input. Updated every Tuesday postmortem.

## 2026-W16 (complete — MNF settled) — 2026-12-29

**Headline:** Model MAE **8.32** (n=16: 14 locked, 2 reconstructed; official rounded 8.25) vs market MAE **7.84**. Lost to the close by 0.47; beat the close in **9/16**. Model ATS at close 9-5-2. Cumulative W1–W16: **10.000** (n=226) vs **9.227** (n=240). Signed bias home frame -0.71 (market -1.53); home teams 8-8-0. Fav-frame overprojection **-1.45** (market -3.66).
- Best: TEN@LV 0.07, LAC@MIA 0.21, LAR@SEA 1.62, GB@CHI 1.73, JAX@DAL 3.18.
- Worst: NE@NYJ 30.93, ARI@NO 15.64, WSH@MIN 13.92, CAR@PIT 13.74, TB@ATL 12.62.
- **Locks:** 14/16 games had individual pre-kick locks. GB@CHI and BUF@DEN (Christmas daytime) had none; both were graded on the last pre-kick published line from Fri 12/25 10:51 AM ET, with feature stacks reconstructed from pre-kick commit a1f2b6d. Post-lock sensitivity 8.318 vs 8.361.
- **Blind tests:** Twelfth blind week. Standing shrink (rating 0.25x, pff_ytd 0): W16 9.103 vs live 8.318. Fit-best grid 0.5/0: blind 8.638. Fit-best whole-model 0.6x: blind 8.272.
- **pff_ytd (Emerging signal):** Drop improves pool W2–W16 from 9.925 → 9.453 (-0.472) (n=223); W16 drop 8.318 → 8.026 (-0.292), fifth straight week dropping it improved MAE. Correlated with 2026 rating (+0.66).
- **Spread compression (Emerging signal):** Fit-best 0.6×: W16 8.272 vs live 8.318 (-0.046), fifth straight blind win but a much smaller gain than W15; pool 9.485 vs 9.925. W16 favorite-frame overprojection -1.45 (market -3.66); pool +2.82.
- **Injury layer:** W16 injury term helped 11/16; MAE 8.318 with vs 8.878 without and 8.593 at 0.5×. This reverses W14–W15. W11 rules: drop-half (>=60% helped) fired; confirm-half did not. Pool W2–W16 112/221, 9.925 with vs 9.901 without (0.5× 9.892).
- **QB replacements:** Removing each listed QB absence left the model worse in 2 of 6 cases: PHI (Jalen Hurts (QB1 IR -0.99)) → Tanner McKee 14/26: hurt 0.99; NO (Tyler Shough (QB1 OUT -0.74)) → Spencer Rattler 18/27: hurt 0.74; BAL (Lamar Jackson (QB1 IR -1.50), Tyler Huntley (QB1 IR -1.50)) → Jacoby Brissett 22/33: hurt 3.00; NE (Drake Maye (QB1 OUT -1.50)) → Tommy DeVito 9/13 + Behren Morton 0/1: helped 1.50; ATL (Michael Penix Jr. (QB1 IR -1.50)) → Daniel Jones 20/31: helped 1.50; NYG (Jaxson Dart (QB1 IR -0.49)) → J.J. McCarthy 16/29 + Jameis Winston 2/3: hurt 0.49. Replacement-QB sides vs close: 4-2-0 (W3–W16 33/58).
- **IR clusters:** Non-QB IR/PUP clusters of at least 1.5 team points: 14 of 25 reduced error, 11 increased it (each removed individually; both teams in a game can qualify). DET's Sewell/Campbell/Hutchinson cluster reduced error this week after hurting in W15.
- **Gaps:** No W16 game had an 8+ gap. Pool W2–W16 unchanged: 3/20 beat close; model MAE 14.33 vs market 7.1. W16 2/7 beat close (6.2 vs 4.14; beat: TEN@LV, SF@KC; lost: BUF@DEN, CAR@PIT, CLE@BAL, JAX@DAL, NYG@DET). Pool 44/98 (9.03 vs 8.39).
- **HFA:** W16 home teams 8-8-0 (mean margin +1.69); W2–W16 non-neutral home margin +1.00 (n=215). Pool HFA scan: 2.0 → 9.925, 1.5 → 9.92, 0 → 10.012; W16 2.0 → 8.318, 0 → 8.566.
- **Shadow (post-window):** W16 8.53 vs official 8.25 (+0.28, ATS 8-7-1 vs 9-5-2); W5–W16 9.54 vs 9.93 (-0.39, n=176, ATS 78-83-15 vs 86-82-8). **KEEP TESTING.**
- **Tickets (Thu card, placement unconfirmed):** 4-0-0, +560.90 on $600 for the four card bets recorded in the lock files.
- No live weight changes.

## 2026-W15 (complete — MNF settled) — 2026-12-22

**Headline:** Model MAE **9.58** (n=16, all locked; official rounded 9.59) vs market MAE **8.44**. Lost to the close by 1.14 and won **6/16** head-to-head. Model ATS at close 7-9-0. Cumulative W1–W15: **10.128** (n=210) vs **9.326** (n=224). Signed bias home frame +0.16 (market +0.94); home teams 7–8–1. Fav-frame overprojection **+6.34** (market +3.50).
- Best: DAL@LAR **1.89** (gap +5.39 confirmed), CHI@BUF 2.87, JAX@HOU 3.92 (gap −5.58 confirmed, Ewers won), DET@MIN 4.02 (SNF, beat close), MIA@GB 6.43 (beat close).
- Worst: CIN@CAR **30.58** (CAR won 45–20; CAR IR cluster −2.58 hurt), NO@TB 20.96 (TB 5 TOs), BAL@PIT 12.27 (sole 8+ gap +9.77 falsified, 13–13 tie, BAL Brissett +3.81 hurt 4th straight time), NE@KC 12.18 (MNF; KC −9 lost outright to DeVito, though B$ beat close 14.5), ATL@WSH 9.99 (WSH −9 lost outright to Dalton; WSH 3 TOs).
- **All 16 games locked.** Only `IND@TEN` moved post-lock (0.62→0.76, off 0.5→1.0); sensitivity 9.576 vs 9.584.
- **Eleventh blind test:** standing shrink (`0.25/0`) won blind (8.839 vs 9.576, −0.74), 3rd straight. Fit-best `1.0/0` (`pff_ytd` 0) won blind (**8.925**, −0.65), **4th straight**. Whole-model `0.6×` won blind (**8.225**, −1.35 — beat the 8.438 close!), **4th straight**.
- **`pff_ytd`:** Strong signal — drop cuts W2–W15 pool from 10.049 to **9.563** (−0.49, n=207). Sandmoney priority #1; no live change.
- **Injury layer:** 8/16 (9.576 with vs 9.201 without); blind 0.5× **9.388** beat live by **0.19** — **2nd straight confirm-half fire**. Pool W2–W15 101/205 (10.049 vs 9.980).
- **QB-absence terms:** 0/6 non-neutral helped (BAL Brissett −3.81 4th straight, PHI −2.01, NE DeVito −1.35, NO Rattler −0.56, NYG McCarthy −0.53, JAX Ewers −0.41; ATL Dalton neutral). Backup QB sides 7/8 vs close (29/52 W3–W15).
- **Season-long IR clusters:** DET (+3.60) and CAR (−2.58) both hurt — 4/4 hurt W14–W15.
- **8+ gap:** BAL@PIT (+9.77) falsified; 3/20 W2–W15 (14.33 vs 7.10).
- **HFA:** home 7–8–1 (+0.50); W2–W15 non-neutral +0.94 (n=199). Scan flat. Insufficient.
- **Shadow (post-window):** W15 9.13 vs official 9.59 (-0.46, ATS 6-10-0 vs 7-9-0); W5–W15 9.64 vs 10.10 (-0.46, n=160, ATS 70-76-14 vs 77-77-6). **KEEP TESTING.**
- **Tickets (Thu card, placement unconfirmed):** LAR −3.5 W; SEA −10.5, TB −6.5, WSH −5.5, CIN −3.5, DEN −7 L → 1–5, -451.47 on $600.

## 2026-W14 (complete — MNF settled) — 2026-12-15

**Headline:** Model MAE **10.69** (n=15, all locked; official rounded 10.63) vs market MAE **10.47**. Lost to the close by 0.23 and won **8/15** head-to-head. Model ATS at close 7-6-2 (2 pushes = official equals close). Signed bias in the home frame -0.94 (market -2.13); home teams 8–7. Fav-frame overprojection **+1.98** (market +2.13): chalk lost for both.
- Best: BUF@GB **0.09** (SNF), MIN@NE 0.70 (TNF; gap +2.8 confirmed, market over-moved on Maye), DEN@NYJ 1.21, TB@BAL 2.80 (gap −6.3 confirmed), ATL@CLE 5.21 (gap +5.8 confirmed).
- Worst: IND@PHI **31.04** (PHI −4 lost 0–27), LAC@LV 30.45 (LV −7.5 lost by 23; rating + injury stacked toward LV), NYG@SEA 17.05 (beat the close), PIT@JAX 12.28 (MNF; on the market), TEN@DET 11.63 (8+ gap falsified).
- **All 15 games locked.** Seven Sunday locks (7:49 AM, injuries 12-11b) differ from the last pre-kick line-history versions after the 12-13a pull; official changed for LAC@LV (−7.5→−7) and NYG@SEA (−11→−10.5). Graded on the lock files. Sensitivity: 10.694 vs 10.655.
- **Tenth blind test:** standing shrink won blind (9.910 vs 10.694), second straight. Fit-best grid 1.0/0 (10.501) and whole-model 0.6× (10.016) beat live for the third straight week.
- **pff_ytd:** drop helped a third straight week (10.694→10.501); the W13 confirm condition is met. Top Sandmoney priority; no live change.
- **Injury layer:** 7/15 (10.694 with vs 10.566 without); blind 0.5× 10.541 beat live by 0.15 (confirm half fired, first time since W11); drop half did not. Pool W2–W14 93/189.
- **QB-absence terms:** split — ATL (Dalton) helped 2.35, PHI (Milton/McKee) helped 1.98, BAL (Brissett) hurt 2.24 (third time), NE (DeVito) neutral.
- **8+ gap:** TEN@DET (+9.1) falsified; 3/19.
- **HFA:** home 8–7, W2–W14 home margin +0.98 (n=183); blind W14 prefers 2.0. Insufficient.
- **Shadow (post-window):** W14 10.47 vs official 10.63; W5–W14 9.7 vs 10.15 (ATS 64-66-14 vs 70-68-6). KEEP TESTING.
- **Tickets (Thu card, placement unconfirmed):** CLE −3.5 W, CAR −5.5 W, HOU −3 L, PHI −2.5 L, LV −2.5 L → 2–3, -86.11 USD at listed stakes; CLV +0.4 avg.
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W13) | Now | Label |
|---|---|---|---|
| Team-rating shrink (standing pick) | Won W13 blind; net +1.8 against | Won W14 blind; net +1.0 against | Insufficient evidence |
| Spread compression (fit-best 0.6×) | Second straight blind win | Third straight blind win | Emerging signal |
| pff_ytd | W13 prefers 0; 6–3 | W14 prefers 0; 7–3; confirm condition met | Emerging signal (decrease; top Sandmoney priority) |
| Extreme \|gap\|≥8 | 3/18 | TEN@DET falsified; 3/19 | **Strong signal** |
| Mid-gap (3–8) | 37/81 | 39/84 | Insufficient evidence |
| QB-absence term with experienced backup | 6 team-games same direction | W14 split (ATL, PHI helped; BAL hurt; NE neutral) | Emerging signal (not strengthened) |
| Injury layer | 8/14; pool 86/174 | 7/15; pool 93/189; blind 0.5× −0.15 | Emerging signal (Sandmoney 0.5×) |
| Stacked injury clusters | 23/50 | 25/55 | Emerging signal |
| Rating + injury same-side stack | — | LAC@LV, LAC@TB, TEN@DET | Insufficient evidence (new) |
| HFA 2.0 | +0.78, n=168 | +0.98, n=183 | Insufficient evidence |
| Q = 0.35 | 67% (W6–W13) | W14 66%; W6–W14 67% | Emerging signal (lean slightly over-priced) |
| Doubtful = 1.0 | 35/35 | 40/40 | Emerging signal |
| DVOA blend shadow | W5–W13 9.61 vs 10.1 | W14 10.47 vs 10.63; W5–W14 9.7 vs 10.15 | KEEP TESTING |
| Lock snapshot | 6 Sunday locks older than the late snapshot | 7 Sunday locks older; official moved in 2 | Strong (process) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **pff_ytd 0 / 0.5:** confirm condition met on blind weeks; the Sandmoney replay (≥0.1/game gain) is the gate before Brett decides. Falsify: two straight weeks preferring 1.0.
- **Spread compression:** three straight blind wins; still needs the 2021–25 backtest.
- **QB-absence decay:** W14 went 2 helped / 1 hurt / 1 neutral; confirm only via the replay (≥0.3/game on QB-out games with ≥2 backup starts).
- **Injury 0.5×:** confirm half fired once (W14 −0.15); pool gain only 0.05. Keep testing.

## 2026-W13 (complete — MNF settled) — 2026-12-08

**Headline:** Model MAE **10.62** (n=14, all locked; official rounded 10.68) vs market MAE **9.21**. Lost to the close by 1.41 and won **4/14** head-to-head. Model ATS at close 6-8-0. Signed bias in the home frame -6.46 (market -6.86); home teams 10–4. Fav-frame overprojection **+2.88** (market -1.36).
- Best: HOU@PIT **0.04** (SNF; gap +5.5 confirmed), SF@NYG 3.27, DET@ATL 3.32, PHI@ARI 5.02, LAC@TB 5.77 (right side, too big).
- Worst: CIN@CLE **25.73** (CIN −8.5 lost outright 10–27), JAX@CHI 22.94 (gap 7.9 falsified; JAX 4 TO), DAL@SEA 18.55 (MNF; SEA won by 26, DAL 3 TO; beat the close), WSH@TEN 15.30 (WSH −8.5 lost outright), MIA@DEN 13.40 (DEN won by 31; beat the close).
- **All 14 games locked** (TNF, Sunday 11, SNF, MNF). But six Sunday locks (7:49 AM, injuries 12-05a) differ from the 10:59 AM pre-kick line-history snapshot; official changed for PHI@ARI (4→4.5) and SF@NYG (6.5→7.5). Graded on the lock files. Sensitivity: 10.62 vs 10.623.
- **Ninth blind test:** old standing shrink won blind (9.917 vs 10.62), first time in five weeks. Fit-best grid 1.0/0 (10.211) and whole-model 0.6× (10.087) also beat live; 0.6× second straight blind win.
- **Injury layer:** 8/14 (10.62 with vs 10.61 without); neither rule fired. Pool W2–W13 86/174.
- **QB-absence terms:** NE Maye OUT (DeVito) hurt 3.28 in BUF@NE; LAC Herbert Q (played) hurt 2.85 in LAC@TB. Follows BAL/PHI 4/4 in W11–W12.
- **HFA:** home 10–4, W2–W13 home margin +0.78 (n=168); back to Insufficient.
- **Shadow (post-window):** W13 9.5 vs official 10.68; W5–W13 9.61 vs 10.1 (ATS 56-60-13 vs 63-62-4). KEEP TESTING.
- **Tickets:** DET −5 W (CLV +1.5), WSH −3.5 L (CLV 0); advised ledger only, placement unconfirmed.
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W12) | Now | Label |
|---|---|---|---|
| Team-rating shrink (standing pick) | Fourth blind loss; net +2.5 against | Won W13 blind; net +1.8 against | Insufficient evidence |
| Spread compression (fit-best 0.6×) | Won W12 blind | Second straight blind win | Emerging signal (up) |
| pff_ytd | W12 prefers 0; 5–3 for dropping | W13 prefers 0; 6–3 | Emerging signal (decrease) |
| Extreme \|gap\|≥8 | 3/18 | No W13 game; 3/18 | **Strong signal** |
| Mid-gap (3–8) | 37/76 | 37/81 | Insufficient evidence |
| QB-absence term with experienced backup | BAL, PHI 4/4 hurt | + NE (DeVito), LAC (Herbert Q played) | Emerging signal |
| Injury layer | 8/15; pool 78/160 | 8/14; pool 86/174 | Emerging signal (Sandmoney 0.5×) |
| Stacked injury clusters | 21/46 | 23/50 | Emerging signal |
| HFA 2.0 | Emerging (+0.28, n=154) | +0.78, n=168 | Insufficient evidence (down) |
| Q = 0.35 | 65% (W6–W12) | W13 75%; W6–W13 67% | Emerging signal (lean over-priced) |
| Doubtful = 1.0 | 32/32 | 35/35 | Emerging signal |
| DVOA blend shadow | KEEP TESTING | W13 9.5 vs 10.68; W5–W13 9.61 vs 10.1 | KEEP TESTING |
| Lock snapshot | DEN@PIT unfrozen | All locked; 6 Sunday locks older than 10:59 AM snapshot | Strong (process) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Spread compression / pff_ytd 0:** Emerging now (two straight blind wins for 0.6×). Needs the 2021–25 backtest before any Brett decision.
- **QB-absence decay:** confirm if a replay of QB-out games with ≥2 backup starts shows a decayed term beats live by ≥0.3/game.
- **HFA:** the first half of the W11 rule (home margin below +1.0 at n≥150) still holds (+0.78 at n=168), but the W13 home 10–4 week and the blind W13 preference for 2.0 cut the priority back to Insufficient; the backtest is still the other half.
- **Injury 0.5×:** unchanged (neither rule fired in W12 or W13).

## 2026-W12 (complete — MNF settled) — 2026-12-01

**Headline:** Model MAE **8.36** (n=16; official rounded 8.34) vs market MAE **8.25**. Lost to the close by 0.11 and won **8/16** head-to-head; on the 15 locked games 7.58 vs 7.03. Model ATS at close 11-4-1. Signed bias in the home frame +3.81 (market +1.50); home teams 8–8. Fav-frame overprojection **+1.81** (locked 15 +3.26 vs market -0.43).
- Best: SEA@SF **0.34** (gap +4.2 confirmed), WSH@ARI 2.24 (ARI 6 TO), NO@CIN 3.22, ATL@MIN 3.62 (gap +3.9 confirmed), GB@LAR 4.10 (gap +6.4 confirmed).
- Worst: CAR@TB **22.98** (MNF, agreement game), DEN@PIT 19.94 (no lock; beat the close by 6.6), NE@LAC 18.11 (beat the close), PHI@DAL 11.10 (DAL −10 lost outright), BAL@HOU 9.94 (gap +6.4 falsified).
- **DEN@PIT had no lock** (Black Friday fell between the Wed and Sunday freezes). Graded on bs-line-history v6; left out of the ablation.
- **Eighth blind test:** old standing shrink lost again (8.07 vs 7.59; net +2.5 against). Fit-best grid 1.0/0 (7.00) and whole-model 0.6× (7.10) both won blind, first time.
- **Injury layer:** 8/15 (7.59 with vs 7.68 without); neither W11 rule fired. Pool W2–W12 78/160.
- **Backup QBs:** model 3–1 ATS in |gap|≥3 backup-QB games (3/10 overall). BAL and PHI IR-QB terms on experienced backups hurt for the second straight week (4/4).
- **HFA:** home margin +0.28 at n=154; up to Emerging, backtest needed.
- **Shadow (post-window, scratch-graded W12):** W12 7.78 vs official 8.34; W5–W12 9.62 vs 10.03 (ATS 48-56-11 vs 57-54-4). KEEP TESTING.
- **Closes:** DK pickcenter post-final, identical to pull_closes.mjs --week 12; repo closes/2026-w12.json waits for the Tuesday fold.
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W11) | Now | Label |
|---|---|---|---|
| Team-rating shrink (standing pick) | Third blind loss; net +2.0 against | Fourth blind loss; net +2.5 against | Insufficient evidence |
| Spread compression (fit-best) | Lost W11 blind | Won W12 blind | Insufficient evidence |
| pff_ytd | W11 prefers 1.0 | W12 prefers 0; weekly 5–3 for dropping | Insufficient evidence |
| Extreme \|gap\|≥8 | Strong (3/17) | 3/18 | **Strong signal** |
| Mid-gap (3–8) | 32/66 | 37/76 | Insufficient evidence |
| Backup-QB disagreement games | Emerging (0/6) | 3/10 | Emerging signal (weakened) |
| IR-QB term on experienced backup | — | BAL, PHI 4/4 hurt | Emerging signal (new) |
| Injury layer | Emerging (decrease candidate) | 8/15; pool 78/160 | Emerging signal (Sandmoney 0.5×) |
| Stacked injury clusters | 18/42 | 21/46 | Emerging signal |
| HFA 2.0 | Insufficient (+0.40, n=139) | +0.28, n=154 | Emerging signal (up) |
| Q = 0.35 | 66% | 65% (W6–W12) | Emerging signal |
| Doubtful = 1.0 | 29/29 | 32/32 | Emerging signal |
| DVOA blend shadow | KEEP TESTING | W5–W12 9.62 vs 10.03 | KEEP TESTING |
| Lock coverage | — | DEN@PIT unfrozen | Strong (process) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Spread compression / pff_ytd 0:** Emerging if the fit-best variant wins blind in W13 and W14 too; dropped after two more blind losses.
- **IR-QB decay:** confirm if a replay of IR-QB games with ≥2 backup starts shows a decayed term beats live by ≥0.3/game; falsify if the next three such games go the term's way.
- **HFA:** promote a cut to a Brett decision only if the 2021–25 backtest prefers ≤1.5.
- **Injury 0.5×:** unchanged from W11 (replay or W13 blind ≥0.1 better; drop if W13 helps ≥60%).

## 2026-W11 (complete — MNF settled) — 2026-11-24

**Headline:** Model MAE **7.69** (n=13; official rounded 7.69) vs market MAE **7.92**. Beat the close by 0.23 and won **7/13** head-to-head; third straight week at or under the market. Model ATS at close 8–5. Signed bias in the home frame −6.43 (market −6.23); home teams 11–1 non-neutral. Fav-frame overprojection **−0.38**.
- Best: NYJ@LAC **0.64** (gap −6.6 confirmed), MIA@BUF 1.33, NO@CHI 1.82, ARI@KC 5.58 (gap +6.9, beat market by 6.9), TB@DET 3.95.
- Worst: MIN@SF **21.24** (Mexico City, agreement game), JAX@NYG 14.44, PIT@PHI 13.44 (gap −6.9 falsified), CIN@WSH 10.78 (MNF), TEN@DAL 10.20 (beat market).
- **Seventh blind test lost:** old standing shrink (rating 0.25×/pff_ytd 0) took W11 to **9.39** vs live 7.69. Third straight loss; seven-week net +2.0 against the shrink.
- **Injury layer:** helped 4/13 (7.69 with vs 7.03 without). Second week under 50%, so the W10 falsify rule is met. Pool W2–W11 70/145, 10.23 vs 10.18. Now a Sandmoney 0.5× decrease candidate (blind W11 0.5× 7.28). No live change.
- **Backup-QB games:** model 0/6 ATS when a QB1 is OUT/IR and |gap|≥3 (W9–W10 too bullish on the backup, W11 too bearish on PHI, NYG, BAL). Backup sides W3–W11 13/27.
- **HFA:** home 11–1 swung W2–W11 home margin to +0.40 (n=139); back to Insufficient.
- **Shadow (post-window, scratch-graded W11):** W11 7.42 vs official 7.69; W5–W11 9.92 vs 10.30 (ATS 39–51–9 vs 46–50–3). KEEP TESTING.
- **Closes:** no repo closes/2026-w11.json yet; DK pickcenter post-final closes pulled directly and saved to desk closes/2026-w11.json (matches pull_closes.mjs).
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W10) | Now | Label |
|---|---|---|---|
| Team-rating shrink | Insufficient (two blind losses) | Third blind loss; net +2.0 against over seven | Insufficient evidence |
| pff_ytd | Insufficient (decrease withdrawn) | W11 prefers 1.0 again | Insufficient evidence |
| Extreme \|gap\|≥8 | Strong (3/17) | No W11 game; 3/17 | **Strong signal** |
| Mid-gap (3–8) | Insufficient (29/60) | 32/66 | Insufficient evidence |
| QB1 OUT / backup-QB games | Emerging (10/23; 0/3) | 13/27; model 0/6 ATS at \|gap\|≥3 | **Emerging signal** |
| Injury layer | Emerging (on watch) | 4/13; falsify rule met; pool slightly negative | **Emerging signal (decrease candidate, Sandmoney 0.5×)** |
| Stacked injury clusters | Insufficient | BAL@CAR, PIT@PHI hurt ~2.7 each; 18/42 | Emerging signal (over-weight) |
| HFA 2.0 | Emerging (−0.57, n=127) | +0.40 (n=139) | Insufficient evidence (down) |
| Q = 0.35 | Emerging (67%) | W6–W11 66% | Emerging signal |
| Doubtful = 1.0 | Emerging (25/25) | 29/29 | Emerging signal |
| DVOA blend shadow | KEEP TESTING | W5–W11 9.92 vs 10.30; ATS worse | KEEP TESTING |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Injury 0.5×:** promote to a Brett decision only if the 2021–25 Sandmoney replay or W12–W13 blind shows 0.5× at least 0.1/game better; drop the idea if W12 helps ≥60% live.
- **Backup-QB flag:** confirm if deferring to the close / PASS at |gap|≥3 with a QB1 OUT/IR beats the live line by ≥0.5/game on the 27-game replay; falsify if the next three such games go the model's way.
- **HFA:** promote a cut only if home margin is <1.0 at n≥150 and the backtest agrees.

## 2026-W10 (complete — MNF settled) — 2026-11-17

**Headline:** Model MAE **10.14** (n=14; official rounded 10.18) vs market MAE **10.25**. Beat the close by 0.11 and won **8/14** head-to-head. Signed bias in the home frame +3.44 (market +3.75); home teams 3–10 non-neutral. Fav-frame overprojection **−2.30** (the model's big favorites were right again: JAX, KC, LAR).
- Best: SF@DAL **0.11**, JAX@TEN 1.24 (gap −7.7 confirmed), SEA@LV 1.77, CAR@NO 2.90, MIA@IND 3.40.
- Worst: MIN@GB **21.80** (GB 4 TO), NE@DET 20.13 (Maye hurt in game), PIT@CIN 19.15 (SNF, straight miss), LAR@ARI 15.28, KC@ATL 13.93 (last two beat market).
- **Sixth blind test lost:** standing shrink (rating 0.25×/pff_ytd 0) took W10 to **12.77** vs live 10.14. Second straight loss, so the W9 falsify rule is met. Six-week net +0.3 against the shrink.
- **Backup-QB favorites:** model ≥5 above the close on a backup-QB team is 0/3 straight-up (W9 MIN, W10 NYG, BAL).
- **Shadow (post-window, scratch-graded W10):** W10 10.64 vs official 10.18; W5–W10 10.30 vs 10.69. KEEP TESTING.
- **Closes:** no repo closes/2026-w10.json yet; DK pickcenter post-final closes pulled directly.
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W09) | Now | Label |
|---|---|---|---|
| Team-rating shrink | Emerging (first blind loss) | Second blind loss; net +0.3 against over six | **Insufficient evidence** (downgraded) |
| pff_ytd | Insufficient (decrease on hold) | W10 prefers 1.0 again; decrease withdrawn | Insufficient evidence |
| Extreme \|gap\|≥8 | Strong (3/17) | No W10 game; 3/17 | **Strong signal** |
| Mid-gap (3–8) | Insufficient (26/53) | 29/60 | Insufficient evidence |
| QB1 OUT cap / IR decay | Emerging (8/19) | 10/23; backup-QB favorites 0/3 | **Emerging signal** |
| HFA 2.0 | Insufficient (+0.27, n=114) | −0.57 (n=127) | **Emerging signal** (up) |
| Injury layer | Emerging (keep) | 6/13; pool flat 66/132 | Emerging signal (on watch) |
| Q = 0.35 | Emerging | W6–W10 67% | Emerging signal |
| Doubtful = 1.0 | Emerging (14/14) | 25/25 | Emerging signal |
| DVOA blend shadow | KEEP TESTING | W5–W10 10.30 vs 10.69; ATS worse | KEEP TESTING |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **HFA:** Sandmoney 1.0/1.5 test; promote only if home margin stays <1.0 at n≥150 and the backtest agrees.
- **Backup-QB filter:** confirm if the 23-game replay at card value / IR hold beats the live term by ≥0.5/game; falsify if the next three such games cover.
- **Injury layer:** falsified if W11 is a second week under 50%.

## 2026-W09 (complete — MNF settled) — 2026-11-10

**Headline:** Model MAE **7.82** (n=15; official rounded 7.80) vs market MAE **8.73**. First week of 2026 the model beat the close on MAE; it won **10/15** head-to-head. Signed bias in the home frame +3.56 (market +4.47): home teams 5–9 non-neutral. Fav-frame overprojection **−1.13** (the model's big favorites were right).
- Best: CLE@NO **0.30**, LAR@WSH 0.63, TB@CHI 0.70, DET@MIA 1.80, NYG@PHI 1.99 (four mid-gap disagreements validated).
- Worst: GB@NE **23.04** (NE −4 TO), BUF@MIN 21.71 (MNF; Murray OUT priced 0.28), NYJ@KC 14.79, HOU@LAC 13.92, JAX@BAL 11.60 (last two beat market).
- **Fifth blind test lost:** rating 0.25×/pff_ytd 0, fit on W2–W8, took W9 to **11.46** vs live 7.82. Five-week net still −2.3 for the shrink.
- **Shadow (post-window):** W9 8.47 vs official 7.80; W5–W9 10.23 vs 10.79. KEEP TESTING.
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W08) | Now | Label |
|---|---|---|---|
| Team-rating shrink | Strong (four blind wins) | First blind loss (+3.6) | **Emerging signal** (downgraded) |
| pff_ytd | Emerging (leans 0) | W9 prefers 1.0 at every scale | **Insufficient evidence** |
| Extreme \|gap\|≥8 | Strong (3/16) | 3/17 | **Strong signal** |
| Mid-gap (3–8) | Emerging (no edge, 19/46) | 26/53 (W9 7/7) | **Insufficient evidence** |
| QB1 OUT cap | Emerging (7/16) | 8/19; Murray priced 0.28 (bug) | **Emerging signal** + process fix |
| HFA 2.0 | Insufficient (+0.83, n=100) | +0.27 (n=114) | Insufficient evidence |
| Injury layer | Insufficient (leaning keep) | 8/15 live, 10/15 shrunk | **Emerging signal** (keep) |
| Q = 0.35 | Emerging | 66% ex post-lock OUTs | Emerging signal |
| Doubtful = 1.0 | Emerging (10/10) | 14/14 | Emerging signal |
| DVOA blend shadow | KEEP TESTING | W5–W9 10.23 vs 10.79 | KEEP TESTING |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Shrink:** falsified if W10 is a second straight blind loss to live. Sandmoney should test 0.5× and 0.8× as well as 0.25×.
- **pff_ytd:** W10 preferring 1.0 again completes the W8 falsify rule.
- **Mid-gap:** >55% over the next 20 would make it a lean again.

### Open work
- Add a QB1-OUT floor in the injury layer (Murray OUT at 0.28 Madden auto).
- Re-freeze Sunday locks after the ~10 AM pull when any priced row flips (second straight week).
- W9 is not yet in the repo's `nfl-2026.json` finals or the official record; closes saved at `closes/2026-w09.json` in this desk only, and the shadow grader still stops at W8.

## 2026-W08 (complete — MNF settled) — 2026-11-03

**Headline:** Model MAE **12.13** (n=14; official rounded 12.14) vs market MAE **10.79**. The model beat the market in **3/14** games, and model minus close was **+1.34**. Signed bias in the home frame was −3.85 (market −4.64): home teams went 10–4 and averaged +8.8, the mirror of W7. Fav-frame overprojection was **+1.96**.
- Best: LAC@LAR **0.95** (extreme gap hit), MIN@DET 3.47, NE@MIA 4.66, CAR@GB 5.38, CLE@PIT 13.20 (gap +4.3 validated; market 17.5).
- Worst: BAL@BUF **27.52** (Lamar hurt on his first throw, BAL −3 TO), CHI@SEA 22.46 (MNF), PHI@WSH 15.36 (McKee third flop), ARI@DAL 14.58 (rating +6.3), ATL@TB 13.83 (ATL −4 TO).
- **Fourth blind test:** rating 0.25×/pff_ytd 0, fit on W2–W7, cut W8 to **11.33** (close 10.79).
- **Shadow window closed:** W5–W8 shadow 10.70 vs official 11.58 (close 9.51); ATS 16–36–5 vs 21–34–2. **KEEP TESTING.**
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W07) | Now | Label |
|---|---|---|---|
| Team-rating scale (`prior`) | Strong (three blind weeks) | Fourth blind win (−0.8); pool shrunk 9.49 vs close 9.31 | **Strong signal** → Sandmoney promote test |
| pff_ytd | Insufficient (leans 0) | 0 best under shrink in 3 of 4 blind weeks; best single drop W8 | **Emerging signal** (decrease candidate) |
| Extreme \|gap\|≥8 filter | Strong (2/15) | 3/16 (W8 1/1) | **Strong signal** |
| QB1 OUT cap 1.5 | Emerging (7/15) | 7/16; PHI −11, −17, −17 with McKee while the Hurts term fell 1.3 → 0.79 | **Emerging signal** (stronger) |
| Mid-gap (3–8) | Insufficient (17/39) | 19/46, MAE 10.38 vs 9.50; falsify rule met | **Emerging signal** (no edge; drop as a lean) |
| HFA 2.0 | Emerging (−0.47, n=86) | Home +0.83 (n=100); W8 drop hurts | **Insufficient evidence** (downgraded) |
| Injury layer pts | Insufficient (helped W7) | Helped 8/14 live, 9/14 shrunk; pool shrunk 9.49 vs 9.53 | Insufficient evidence (leaning keep) |
| Q = 0.35 | Insufficient (54% floor) | 25/36 non-OL with stats (69%); W6–W8 63% | **Emerging signal** (supported) |
| Doubtful = 1.0 | Emerging (9/9) | 10/10 | Emerging signal (keep) |
| Non-QB clusters ≥1.5 | Insufficient (4/10) | 5/12 | Insufficient evidence |
| DVOA blend shadow | Cum W5–W7 10.41 vs 11.40 | Window 10.70 vs 11.58; ATS worse | **KEEP TESTING** (decision made) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Shrink:** the Sandmoney 2021–25 backtest sizes it (0.25× vs 0.5×, with pff_ytd 0). Falsified if the shrunk line loses to live two weeks running.
- **pff_ytd:** Sandmoney prefers ≥1.0× with YTD PFF history, or W9–W10 prefer 1.0 under the shrink.
- **QB1 cap:** the card-value replay on 16 games beats the cap by ≥0.5/game, or a hold-until-absorbed variant does.
- **Shadow:** promote only if it matches official ATS vs close over a longer stretch (W9–W12) while keeping the ≥0.25 error edge.

### Open work
- Re-freeze Sunday locks after the late-morning injury pull when any priced row flips (11-01a moved A.J. Brown, Henderson, KC CBs to OUT after the 8:01 AM lock).
- LAR current rating 1.17 vs DVOA #1 (+8.2). Check the rating build.
- W8 is not in the official record or the repo's `nfl-2026.json` finals (scratch ATS 3–11). The closes and shadow grades files are committed to the publish repo.
- Tag in-game QB injuries (Lamar W8) as variance so they stay out of QB1-cap studies.

## 2026-W07 (complete — MNF settled) — 2026-10-27

**Headline:** Model MAE **13.16** (n=14; official rounded 13.21) vs market MAE **10.00**. The model beat the market in **3/14** games, and model minus close was **+3.16** (season-widest). Signed bias in the home frame was +7.00 (market +5.93): road teams went 8–5 in non-neutral games. Fav-frame overprojection was **+7.45**.
- Best: CLE@TEN **0.61**, PIT@NO 2.02 (gap −5 validated), GB@DET 3.09, NE@CHI 4.44, IND@MIN 6.56.
- Worst: TB@CAR **40.84** (CAR −4 TO), CIN@BAL 26.27 (Lamar OUT after the lock), KC@SEA 20.27, MIA@NYJ 16.82 (the week's one extreme gap), DAL@PHI 16.41.
- **Third blind test:** rating 0.25×/pff_ytd 0, fit on W2–W6, cut W7 to **11.05** (close 10.00).
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W06) | Now | Label |
|---|---|---|---|
| Team-rating scale (`prior`) | Strong (two blind weeks) | Third blind win (−2.1); still behind close | **Strong signal** → Sandmoney promote test |
| Extreme \|gap\|≥8 filter | Strong (2/14) | 2/15 | **Strong signal** |
| HFA 2.0 | Insufficient (+0.38, n=73) | Home −0.47 (n=86); drop-HFA 10.72→10.47 | **Emerging signal** (decrease candidate) |
| QB1 OUT cap 1.5 | Insufficient (6/12) | 7/15; BAL and PHI flopped again with QB-built ratings | **Emerging signal** (cap too small in that case) |
| Injury layer pts | Neutral under shrink | Helped 9/14 W7; pool shrunk 9.21 vs 9.24 | Insufficient evidence (keep) |
| Non-QB clusters ≥1.5 | Emerging (2/7) | 4/10 | **Insufficient evidence** (downgraded) |
| Mid-gap (3–8) | Insufficient (15/31) | 17/39 | Insufficient evidence (no edge) |
| pff_ytd | Insufficient (flip-flop) | Under shrink, 0 best again (2 of 3 blind weeks) | Insufficient evidence (leans 0) |
| Doubtful = 1.0 | Emerging (6/6) | 9/9 | Emerging signal (keep) |
| Q = 0.35 | Insufficient (6/9) | 15/28 non-OL with stats (54%, floor) | Insufficient evidence |
| DVOA blend shadow | Cum 9.78 vs 10.52 | Cum W5–W7 10.41 vs 11.40; ATS 14–25–4 vs 18–23–2 | Insufficient evidence (W8 decision) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Shrink:** the Sandmoney 2021–25 backtest sizes it. Falsified if the W8 shrunk line loses to live.
- **HFA:** home margin stays <1.0 at n≥120 and a backtest prefers ≤1.5.
- **QB1 cap:** the card-value replay on 15 games beats the cap by ≥0.5/game.

### Open work
- Re-freeze locks on QB1 status changes (CIN@BAL was graded on a Lamar-Q lock).
- LAR current rating ~0 (W6 0.00, W7 0.09) while DVOA ranks LAR #1. Check the rating build.
- W7 is not in the official record or the repo's `nfl-2026.json` finals (scratch ATS 3–9–2). Commit the shadow grades file with that fold-in.
- W8 ends the shadow window. Make the PROMOTE / KEEP TESTING / DROP call next Tuesday.

## 2026-W06 (complete — MNF settled) — 2026-10-20

**Headline:** Model MAE **9.16** (n=14; official rounded 9.14) vs market MAE **6.75**. Beat market **5/14**; model minus close **+2.41** (season-widest). Best: NYJ@NE **2.34**, PIT@TB 2.36, LAC@KC 5.42 (extreme gap hit), BUF@LV 4.68, CAR@PHI 7.19. Worst: ARI@LAR **17.63** (every layer on LAR; LAR rating reads 0.00 — check), NO@NYG 15.32 (gap 9.8), WSH@SF 12.76 (MNF, gap 11.3), BAL@CLE 10.69 (Lamar cap), CHI@ATL 10.65. |gap|≥8 **1/3** (cum 2/14). Fav-frame overprojection **+7.46**. **Second blind test:** shrinks fit on W2–W5 cut W6 to 6.84–7.04 vs live 9.16 (close 6.75). **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W05) | Now | Label |
|---|---|---|---|
| Team-rating scale (`prior`) | Emerging (one blind week) | Beat live blind again, by 2.1–2.3 | **Strong signal** → Sandmoney promote test |
| Extreme \|gap\|≥8 filter | Near-confirmed (1/11) | 2/14, rule met at 86% | **Strong signal** (PASS / min units) |
| Mid-gap (3–8) value | Emerging thin (15/28) | 15/31 (W6 0/3) | **Insufficient evidence** (downgraded) |
| pff_ytd | Insufficient | W6 wants it at 0 under shrink; W5 wanted 1.0 | Insufficient evidence |
| Injury layer pts | Slight negative | Neutral once rating shrunk (8.87 vs 8.83) | Insufficient evidence |
| Non-QB clusters ≥1.5 | NE-only (Insufficient) | Helped 2/7 W4–W6, five teams | **Emerging signal** |
| QB1 OUT cap 1.5 | Emerging (keep) | W6 backups 0/3; card closer; W3–W6 6/12 | **Insufficient evidence** (downgraded) |
| Doubtful = 1.0 | Supported | 6/6 non-OL Doubtful sat (W4, W6) | Emerging signal (keep) |
| HFA 2.0 | Insufficient | Home +0.38 (n=73) | Insufficient evidence |
| DVOA blend shadow | 11.30 vs 11.80 | Cum 9.78 vs 10.52; ATS 9–16–4 vs 15–13–1 | Insufficient evidence (W8) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Shrink:** a third blind week (W7) plus the 2021–25 Sandmoney backtest sizing it; falsify if W7–W8 shrunk lines lose to live.
- **QB1 cap:** Sandmoney replay of the 12 QB1-OUT games at card value vs cap.
- **Clusters:** ≤35% helped at n≥10 → propose a damping test.

### Open work
- Check LAR current rating 0.00 in the rating build.
- W5 and W6 are not in the official record or the repo's `nfl-2026.json` finals (W6 scratch ATS 7–7); commit the shadow grades file with that fold-in.
- Re-check QB Q tags at inactives (cuts both ways: Caleb Q played W6).

## 2026-W05 (complete — MNF settled) — 2026-10-13

**Headline:** Model MAE **11.76** (n=15; official rounded 11.80) vs market MAE **10.43**. Beat market **7/15**. Best: CLE@NYJ **0.88**, DEN@LAC 1.49, MIN@NO 2.29 (gap −5.2 validated), SF@SEA 3.45, BAL@ATL 6.48 (Lamar OUT; cap beat the market). Worst: CHI@GB **36.63** (rating −12.59; Caleb Q did not play; CHI −5 TO), LV@NE 33.80 (rating −6.55 + NE injury −2.97), HOU@TEN 19.57, TB@DAL 17.93, DET@ARI 17.34 (shared). |gap|≥8 **0/3** (cum 1/11). Fav-frame overprojection **+4.67**. **First blind test of W4 findings:** W2–W4 shrink fits cut W5 MAE to 11.04–11.11. **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W04) | Now | Label |
|---|---|---|---|
| Team-rating scale (`prior`) | Emerging, in-sample | Beat live on W5 out of sample (−0.65 to −0.72) | **Emerging signal (strengthened)** → Sandmoney priority |
| Extreme \|gap\|≥8 filter | Emerging (1/8) | 1/11; confirm rule met early | **Emerging signal (near-confirmed)** |
| Mid-gap (3–8) value | Emerging thin (11/21) | 15/28 | **Emerging signal** (thin) |
| pff_ytd | Emerging (redundancy) | W5 wants it kept once rating shrunk | **Insufficient evidence** (downgraded) |
| Injury layer pts | Small positive | Slight negative (pool drop 10.52→10.40; W5 hurt 10/15) | Insufficient evidence |
| QB1 OUT cap 1.5 | Insufficient | Market over-moved in 6/9 backup-QB games | **Emerging signal** (keep cap) |
| QB Q at inactives | — | Caleb Q → did not play (2nd Caleb case) | **Strong (process)** |
| HFA 2.0 | Unchanged | Home teams +0.45 avg W2–W5 (n=60, noisy) | Insufficient evidence (Monitor) |
| sos | Monitor | Out of the line from W5; ablation agreed | Consistent |
| DVOA blend shadow | — | W5 11.30 vs official 11.80; 0.5× shrink 11.03 | Insufficient evidence (tracking to W8) |
| Numeric weights / positional baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Confirm rating shrink:** W6 blind test again beats live by ≥0.4 and the Sandmoney backtest agrees.
- **Confirm extreme-gap filter:** W6 doesn't flip it (falsify = 4+ straight |gap|≥8 wins vs close).
- **Revive pff_ytd cut:** only if W6 again rewards dropping it after the rating shrink.
- **Injury resize:** only if removing injury keeps helping through W8 and the miss isn't one team/cluster.

### Open work
- Re-check QB Q tags at inactives (~90 min pre-kick) for Sunday games; re-lock on QB1 change.
- Audit injury status parsing (CHI Kyler Gordon, HOU Braden Smith rows read OUT/IR against their notes).
- Week 5 is not yet in the official record or `data/nfl-2026.json` finals (scratch grade: 8–7 ATS); commit the shadow grades file with that fold-in.
- This desk folder (`/workspace/nfl-scout/desk/data`) is a stale Oct 8 copy for everything except the postmortem ledger; W5 locks/closes/shadow grades were copied in from the live repo.
- Formal ablation at W6 (n≈78).

## 2026-W04 (complete — MNF settled) — 2026-10-06

**Headline:** Model MAE **8.396** (n=16) vs market MAE **7.219**. Beat market **6/16**. Best: JAX@CIN **0.48** (disagreement −7.0 validated), LAR@PHI 0.66, KC@LV 0.79. Worst: ATL@NO 24.30 (shared), IND@WSH 15.02, MIA@MIN 14.71 (mkt 5.0), NE@BUF 14.18 (outright loss as 11-pt fav), LAC@SEA 13.23 (mkt 0.0). |gap|≥8 **1/3** (cum 1/8). Model too wide: fav-frame overprojection **+4.41** (W2–W4 +3.75). Light ablation run (W2–W4, n=48, descriptive). **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W03) | Now | Label |
|---|---|---|---|
| Team-rating scale (`prior`, 100% 2026 current at W4) | Unchanged | Overscaled ~2× early; in-sample 0.25–0.5× best (W3, W4) | **Emerging signal** → Sandmoney |
| Large \|model−close\|≥8 filter | Emerging | 1/8 cumulative; size not direction | **Emerging signal** (strengthening) |
| Mid-gap (3–8) value | — | 11/21 beat mkt (add) | **Emerging signal** (thin) |
| pff_ytd | Emerging thin | Biggest drop gain but correlated with rating | **Emerging signal** (redundancy) |
| sos | Unchanged | Drop helps in-sample; echoes rating | Insufficient evidence (Monitor) |
| Injury layer pts | Monitor | Removing it hurts slightly (small value) | Insufficient evidence |
| QB1 roster map | — | LAC/LV QB1 tags wrong; NE A.J. Brown persists | **Emerging signal** (process) |
| Doubtful = 1.0 (live W5) | — | 3/3 W4 Doubtful no box-score stats | Insufficient evidence (supportive) |
| HFA / draft / madden / return / coach / travel | Unchanged | Unchanged (HFA/draft removal hurts) | Insufficient evidence |
| Numeric weights / positional baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Confirm rating shrink:** Sandmoney 2021–25 early-season regression backtest beats current on Weeks 4–8 MAE out-of-sample.
- **Confirm extreme-gap filter:** |gap|≥8 keeps losing to market ≥70% through W6 (now 88%).
- **Confirm pff_ytd cut:** pff_ytd still adds error after rating shrink (partial ablation W6).
- **Falsify:** W5–W6 extreme gaps beat the close on size, or shrink shows no gain in backtest.

### Open work
- Fix QB1 / roster mapping (LAC, LV, NE A.J. Brown) before W5 freezes.
- Make the Sunday AM refresh write to the desk locks folder (it wrote to stale `/workspace/nsd`).
- Log W4 ticket stakes (tickets-2026.json has no W4 rows).
- Full ablation at W6 (n≈80).

## 2026-W03 (complete — MNF settled) — 2026-09-29T14:34:11Z

**Headline:** Model MAE **9.129** (n=16) vs market MAE **8.25** (n=16). Beat market on **8/16**. Best: TEN@NYG MAE **0.14**; MIN@TB **0.72** (disagreement validated). Worst shared: ATL@GB / PHI@CHI. Worst model-vs-market: LAR@DEN **13.61** vs mkt 2.5; SEA@WSH **17.93** vs mkt 10.5. |gap|≥8 went **0/2**. FA/PFF-pre **site OFF**. **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W02) | Now | Label |
|---|---|---|---|
| Large \|model−close\| filter | Emerging | Emerging (W3 still mostly loses at ≥8; MIN@TB validated mid-gap) | **Emerging signal** |
| pff_ytd early weight | Emerging thin | Emerging thin | **Emerging signal** (thin) |
| FA | Monitor | Site OFF / Sunday lock lag | Insufficient evidence (policy OFF) |
| Injury layer pts | Monitor | Monitor | Insufficient evidence |
| Injury freshness / Q→OUT | Emerging | Emerging (QB D→OUT checklist) | **Emerging signal** (process) |
| Late injury/QB lock process | Emerging | Emerging (Caleb MNF) | **Emerging signal** (process) |
| HFA / all other layers | Unchanged | Unchanged | Insufficient evidence |
| Numeric weights / positional baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Confirm extreme-gap filter:** |gap|≥8 loses to market MAE on ≥70% through W6.
- **Confirm pff_ytd taper:** pff_ytd-driven |gap|≥3 loses to market for 4+ more weeks.
- **Confirm QB D→OUT process:** ≥3 freezes where D pricing misses final OUT by ≥1.0 pts vs inactives.
- **Falsify blowout overfit:** Ignore ATL@GB / PHI@CHI / NE@JAX single-game variance for weight math until n≥30 (model n now 34 — still prefer ablation wait).

### Open work
- Align Sunday freeze scripts to site FA/PFF-pre OFF (MNF already).
- Freeze Week 4+ locks every window; keep same-day injury JSON + inactive reconcile for QB.
- Capture multi-book closes pre-kick when possible (AN modal).
- Log W3 tickets into tickets-2026.json.
- Ablation only from ~Week 6+ / adequate n.

## 2026-W02 (complete — MNF settled) — 2026-09-22T13:56:44Z

**Headline:** Model MAE **12.857** (n=16) vs market MAE **11.75** (n=16). Beat market on **8/16**. Best: DET@BUF MAE **0.72** (injury-driven). Worst model-vs-market: JAX@DEN **19.52** vs mkt 4.5; GB@NYJ **11.72** vs mkt 0.5. Extreme |gap|≥8 went **0/3** vs market. **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W01) | Now | Label |
|---|---|---|---|
| Large \|model−close\| filter | — | Monitor (add) | **Emerging signal** |
| pff_ytd early weight | — | Monitor (add) | **Emerging signal** (thin) |
| FA | Monitor | Monitor | Insufficient evidence |
| Injury layer pts | Monitor | Monitor | Insufficient evidence |
| Injury freshness / Q→OUT | Emerging | Emerging (process improved W2) | **Emerging signal** (process) |
| Late injury/QB lock process | Emerging | Emerging | **Emerging signal** (process) |
| HFA / all other layers | Unchanged | Unchanged | Insufficient evidence |
| Numeric weights / positional baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Confirm extreme-gap filter:** |gap|≥8 loses to market MAE on ≥70% through W6.
- **Confirm pff_ytd taper:** pff_ytd-driven |gap|≥3 loses to market for 4+ more weeks.
- **Confirm FA cut:** FA-driven |gap|≥2 lose to market through W6 (still not there).
- **Confirm injury size:** large confirmed-OUT swings beat market on 6+ games.
- **Falsify blowout overfit:** Ignore CAR@ATL / SEA@ARI single-game variance for weight math until n≥30.

### Open work
- Freeze Week 3+ locks every window; keep same-day injury JSON.
- Capture multi-book closes pre-kick when possible (AN modal).
- Ablation only from ~Week 6+ / adequate n.

## 2026-W01 (complete — MNF settled) — 2026-09-15T14:15:00Z

**Headline:** Model MAE **13.335** (n=2) vs market MAE **11.312** (n=16). Market beat model on both locked games. DEN@KC catastrophe: desk DEN +2.87 vs street KC −2.5; final KC 31–10 (home margin +21); model abs 23.87, market abs 18.5. FA + stale injury seed were the main wrong-side drivers. **No numeric weight edits.**

### Belief deltas
| Feature | Prior (Mon AM partial) | Now | Label |
|---|---|---|---|
| FA (W1 full weight) | Monitor | Monitor (thickened, n=2) | Insufficient evidence |
| Injury layer pts | Monitor | Monitor | Insufficient evidence |
| Injury freshness / Q→OUT | — | Monitor (add checklist) | **Emerging signal** (process) |
| Late injury/QB lock process | Emerging | Emerging | **Emerging signal** (process) |
| HFA / neutral | Unchanged | Unchanged | Insufficient evidence |
| All other layers | Unchanged | Unchanged | Insufficient evidence |
| Numeric weights / positional baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Confirm FA cut:** FA-driven |model−close| ≥2 disagreements lose to market MAE for 6+ weeks.
- **Confirm injury freshness process:** ≥3 locks with stale pull >48h or Q status wrong vs inactives.
- **Confirm late-injury process:** ≥3 games where starter flip after desk lock moves close ≥2 pts against our number.
- **Falsify blowout overfit:** Ignore Melbourne/CHI/LAC/DEN@KC single-game catastrophes for weight math until n≥30.
- **LT baseline:** Do not cut after Simmons OUT + KC +21; need multi-game replacement evidence.

### Open work
- Freeze Week 2+ locks every window (TNF DET@BUF street freeze already on desk).
- Injury JSON same-day before each freeze; align Q/OUT to inactives.
- Ablation only from ~Week 6+ / adequate n.

## 2026-W01 (partial — MNF pending) — 2026-09-14T13:11:24Z

**Headline:** Model MAE **2.8** (n=1, NE@SEA) vs market MAE **10.833** (n=15, SNF in). Market beat model on the only locked game. Superseded by complete W01 entry above.
