# Injury valuation learning log — 2026

Track whether projected injury points improve margin error.

## 2026-W16 — 2026-12-29

**Games with injury stack:** 16/16 (14 locked: TNF 12-23b; Fri night/Sat 12-25b; Sunday 12-26a; SNF 12-27b; MNF 12-28b. GB@CHI and BUF@DEN reconstructed from pre-kick commit a1f2b6d, injuries 12-25a). The term reduced error in **11/16** live and **10/16** under the shrunk base. W16 MAE with injury 8.318, without 8.878, 0.5× 8.593. W2–W16 pool: 9.925 with vs 9.901 without (112/221 helped); 0.5× 9.892. W11 rules: drop half (>=60% helped) **fired**; confirm half (0.5× beats live by >=0.10) **did not fire**.

### Findings
| Game | Injury (home − away) | Actual home margin | AE with | AE without | AE 0.5× |
|---|---:|---:|---:|---:|---:|
| HOU@PHI | -0.72 | -4 | 5.27 | 4.55 | 4.91 |
| GB@CHI (R) | -0.88 | +2 | 1.73 | 2.61 | 2.17 |
| BUF@DEN (R) | +0.09 | -4 | 7.19 | 7.10 | 7.14 |
| LAR@SEA | +2.14 | +7 | 1.62 | 3.76 | 2.69 |
| CIN@IND | -0.77 | -18 | 7.76 | 8.53 | 8.14 |
| WSH@MIN | +1.80 | -7 | 13.92 | 12.12 | 13.02 |
| ARI@NO | +2.20 | +25 | 15.64 | 17.84 | 16.74 |
| CAR@PIT | +1.24 | -10 | 13.74 | 12.50 | 13.12 |
| CLE@BAL | -4.05 | +3 | 6.21 | 2.16 | 4.19 |
| LAC@MIA | -0.54 | -2 | 0.21 | 0.75 | 0.48 |
| NE@NYJ | +2.61 | +34 | 30.93 | 33.54 | 32.23 |
| TB@ATL | -1.21 | -17 | 12.62 | 13.83 | 13.22 |
| TEN@LV | +1.87 | +6 | 0.07 | 1.80 | 0.87 |
| SF@KC | +2.03 | +11 | 9.34 | 11.37 | 10.36 |
| JAX@DAL | +1.35 | -6 | 3.18 | 4.53 | 3.86 |
| NYG@DET | -1.41 | +7 | 3.65 | 5.06 | 4.36 |

(R) = reconstructed.

**Positions** (each group removed separately; one week, correlated):
- QB: 8.94 pts, 9 players; reduced error in 2/6 games; MAE 8.318 with vs 8.224 without.
- OL: 15.06 pts, 65 players; reduced error in 12/15 games; MAE 8.318 with vs 8.654 without.
- RB/WR/TE: 26.82 pts, 116 players; reduced error in 8/15 games; MAE 8.318 with vs 8.374 without.
- Defense: 44.73 pts, 201 players; reduced error in 11/16 games; MAE 8.318 with vs 8.604 without.
- Other: 3.77 pts, 20 players; reduced error in 5/10 games; MAE 8.318 with vs 8.338 without.

**Statuses:**
- IR: 71.71 pts, 273 players; reduced error in 12/16 games; MAE 8.318 with vs 8.776 without.
- PUP: 1.45 pts, 6 players; reduced error in 4/4 games; MAE 8.318 with vs 8.377 without.
- NFI: 0.20 pts, 1 players; reduced error in 0/1 games; MAE 8.318 with vs 8.305 without.
- OUT: 20.54 pts, 80 players; reduced error in 8/14 games; MAE 8.318 with vs 8.397 without.
- DOUBTFUL: 0.75 pts, 3 players; reduced error in 1/3 games; MAE 8.318 with vs 8.296 without.
- QUESTIONABLE: 4.67 pts, 48 players; reduced error in 7/13 games; MAE 8.318 with vs 8.321 without.

Player points recomputed from the git commit at each lock (GB@CHI and BUF@DEN: a1f2b6d); team totals match the locked injury terms. Group removals ignore the BAL −6.00 team cap (uncapped sum −6.13), a 0.13-point difference.

**Q designations (0.35):** W16 non-OL Q rows impact >=0.2: 17/27 (63%) with box stats vs 65% implied. W6–W16 236/357 (66%). All active Q rows: 24/48 with box stats; Q adjustments totaled 4.67 pts, removing them changed W16 MAE from 8.318 to 8.321.
**Doubtful (1.0):** W16 2/2 non-OL Doubtful rows (3/3 all) had no box stats (HOU Ed Ingram, CAR Darren Waller, BAL Nate Wiggins). Cumulative 44/44 (W4, W6–W16).

**Clusters:** Non-QB IR/PUP clusters of at least 1.5 team points: 14 of 25 reduced error, 11 increased it (each removed individually; both teams in a game can qualify). DET's Sewell/Campbell/Hutchinson cluster reduced error this week after hurting in W15. Big net terms >=1.5: 5/7 (LAR@SEA +2.14 helped; WSH@MIN +1.80 hurt; ARI@NO +2.20 helped; CLE@BAL -4.05 hurt; NE@NYJ +2.61 helped; TEN@LV +1.87 helped; SF@KC +2.03 helped); pool 32/68.

**QB absences and replacements** (each QB term removed by itself):
- PHI (HOU@PHI): Jalen Hurts (QB1 IR -0.99) → Tanner McKee 14/26; term -0.99. Actual home margin -4; QB term hurt by 0.99; team vs close W.
- NO (ARI@NO): Tyler Shough (QB1 OUT -0.74) → Spencer Rattler 18/27; term -0.74. Actual home margin +25; QB term hurt by 0.74; team vs close W.
- BAL (CLE@BAL): Lamar Jackson (QB1 IR -1.50), Tyler Huntley (QB1 IR -1.50) → Jacoby Brissett 22/33; term -3.00. Actual home margin +3; QB term hurt by 3.00; team vs close W.
- NE (NE@NYJ): Drake Maye (QB1 OUT -1.50) → Tommy DeVito 9/13, Behren Morton 0/1; term +1.50. Actual home margin +34; QB term helped by 1.50; team vs close L.
- ATL (TB@ATL): Michael Penix Jr. (QB1 IR -1.50) → Daniel Jones 20/31; term -1.50. Actual home margin -17; QB term helped by 1.50; team vs close L.
- NYG (NYG@DET): Jaxson Dart (QB1 IR -0.49) → J.J. McCarthy 16/29, Jameis Winston 2/3; term +0.49. Actual home margin +7; QB term hurt by 0.49; team vs close W.

- Replacement-QB sides vs close: 4/6 (PHI W, NO W, BAL W, NE L, ATL L, NYG W); cumulative W3–W16 33/58 (secondary measure).
- **Duplicate QB1 pricing:** BAL carried two default/full QB1 penalties: Lamar Jackson IR −1.50 and Tyler Huntley IR −1.50 (Huntley had no stored impact, so the QB1 default applied). NE carried Drake Maye OUT −1.50 plus Tommy DeVito QUESTIONABLE −0.52, again from the QB1 default.
- Non-QB replacements: records such as HOU Ed Ingram (Doubtful, replacement Wyatt Teller) are noted in the pre-lock injury file, but replacement quality is not stored as a separate numeric term, so it is not graded separately.

### Actions
1. **No positional baseline edits** (positional-values.json last_postmortem_review updated only; historical_adjustments unchanged).
2. **Keep the live injury weight.** W16 reversed the W14–W15 case for halving it; pooled differences remain small (Insufficient evidence for a change).
3. **Monitor:** QB1 tagging when a team lists multiple quarterbacks; QB replacement quality; IR duration. Test any change in shadow first.

## 2026-W15 — 2026-12-22

**Games with injury stack at lock:** 16/16 (TNF 12-16b; SAT 12-18b; Sunday 12-19a at Sun 7:47 AM lock; SNF 12-20b; MNF 12-21b). The term reduced error in **8** of 16 live and **7** under the shrunk base. W15 MAE with injury 9.58, without 9.20, 0.5× 9.39. W2–W15 pool (n=207, 205 nonzero): live 10.049 with vs 9.980 without (101/205 helped, 49%); 0.5× 9.992. W11 rules: drop half (>=60% helped) did not fire; **confirm half (0.5× beats live by >=0.10) fired for the second consecutive week (−0.19)**.

### Findings
- **QB-absence terms went 0/6 on non-neutral games.** BAL Lamar IR (1.5) → Brissett: term +3.81 toward PIT, tied 13–13, **hurt 3.81** — **4th consecutive BAL/Brissett overshoot** (W11, W12, W14, W15). PHI Hurts IR (1.0) → Milton/McKee: −2.01 toward SEA, SEA won by 8 (PHI covered +11.5), **hurt 2.01**. NE Maye OUT (1.5) → DeVito: +1.35 toward KC, NE won 23–20 outright, **hurt 1.35** (though B$ beat close by 2.32). NO Shough OUT (0.75) → Rattler (+0.56, hurt 0.56), NYG Dart IR (0.5) → McCarthy (−0.53, hurt 0.53), JAX Lawrence OUT (1.5) → Ewers (+0.41, hurt 0.41; B$ beat close by 5.58). ATL Penix IR (1.5) → Dalton: net −0.04 vs WSH IRs, neutral (+0.04). MIA Willis Q (1.5×0.35) played (9/15), GB won 28–7, helped 1.32. Since W11: 13 hurt, 2 helped, 2 neutral. **Emerging signal** strengthened: decay by backup track record / replacement quality, not QB1 baseline.
- **Backup sides vs close: 7/8** (PHI, ATL, BAL, NYG, JAX, NO, NE covered; only PIT Rudolph did not). Cumulative W3–W15: **29/52 (55.8%)**.
- **Season-long IR clusters hurt twice more:** DET IR cluster (Sewell, Campbell, Hutchinson) → net +3.60 toward MIN, DET won 27–24, **hurt 3.60**. CAR IR/OUT cluster (Evans, Moton IR; Lloyd OUT) → net −2.58 toward CIN, CAR won 45–20, **hurt 2.58** (2nd straight CAR IR miss). Now **4/4 hurt** across W14–W15 (LAC, CAR×2, DET), while LAR IR cluster (−2.90) helped by trimming an over-projected LAR favorite. **Emerging signal** (needs IR-in-rating flag).
- **Big terms >=1.5:** 2/6 this week (`CHI@BUF` +1.79, `DAL@LAR` −2.90 helped; `BAL@PIT`, `DET@MIN`, `CIN@CAR`, `SEA@PHI` hurt); pool **27/61**.
- **Q designations (0.35):** non-OL Q rows impact >=0.2: **19/30 (63%)** with box stats vs 65% implied. Pooled W6–W15: **219/330 (66%)** — well-calibrated.
- **Doubtful (1.0):** **2/2** non-OL (3/3 all) had no box stats (CAR Waller, MIA Trader). Cumulative **42/42** out.

### Actions
1. **No positional baseline edits** (`positional-values.json` `last_postmortem_review` updated only).
2. **Sandmoney priorities:** (a) injury team term at 0.5× (confirm half fired 2 straight weeks); (b) QB-absence decay by backup starts/track record; (c) IR-in-rating flag for season-long IR clusters.

## 2026-W14 — 2026-12-15

**Games with injury stack at lock:** 15/15 (TNF 12-09b; Sunday 12-11b at the Sun 7:49 AM lock; SNF 12-13b; MNF 12-14a). The term reduced error in **7** of 15 live and **11** under the shrunk base. W14 MAE with injury 10.69, without 10.57, 0.5× 10.54. W2–W14 pool (n=191): live 10.089 with vs 10.045 without (93/189 helped, 49%); 0.5× 10.043. W11 rules: the drop half (a week ≥60% helped) did not fire; the confirm half (0.5× beats live by ≥0.1) fired for the first time since W11 (−0.15).

### Findings
- **QB-absence terms split.** ATL Penix IR (1.5) → Dalton: term +2.35 toward CLE, CLE won by 14, helped 2.35. PHI Hurts IR (1.0) + Baun IR + CB room OUT → Milton/McKee: term −1.98 toward IND, IND won 27–0, helped 1.98 (far too small). BAL Lamar IR (1.5) + Hendrickson OUT → Brissett: term −3.36 toward TB, TB won by 1, **hurt 2.24** — third BAL/Brissett game in a row where the term overshot (W11 2.81, W12 2.16). NE Maye OUT → DeVito: neutral (0.70 vs 0.69); the market moved ~9 pts on Maye while B$ priced 1.5 and was closer. Since W11: 7 hurt, 2 helped, 1 neutral. **Emerging signal** stays, not strengthened; the repeat miss is team/replacement-specific.
- **Q QB:** MIA Willis Q (1.5 × 0.35) sat; McCord covered +16.5; the term (−1.85 net toward CHI) hurt 1.85. Pricing Willis fully OUT would have hurt more, because the market had already moved MIA from +5.5 to +16.5.
- **Backup sides vs close: 2/8** (NE, MIA covered; ATL, PHI, NO, NYG, BAL, PIT did not). W3–W14 22/44.
- **Season-long IR clusters hurt twice:** LAC DB/OL IR (D. James, Slater, Biadasz, Perryman; Vidal D) −3.73 → net +2.49 toward LV, LAC won by 23, hurt 2.49. CAR CB/RT IR (Evans, Horn, Moton) −3.33 → net −1.09 toward NO, CAR won 52–35, hurt 1.09. Hypothesis: these long-term absences are already in a 2026 rating built without those players (double count). **Insufficient evidence** (two games); needs an IR-in-rating flag to test.
- **Big terms ≥1.5:** 2/5 this week (ATL@CLE, IND@PHI helped; LAC@LV, TB@BAL, CHI@MIA hurt); pool **25/55**.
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

## 2026-W13 — 2026-12-08

**Games with injury stack at lock:** 14/14 (TNF 12-02b; Sunday 12-05a at the Sun 7:49 AM lock; SNF 12-06b; MNF 12-07a). The term reduced error in **8** of 14 live and **10** under the shrunk base. W13 MAE with injury 10.62, without 10.61, 0.5× 10.62. W2–W13 pool (n=176): live 10.037 with vs 10.001 without (86/174 helped, 49%); 0.5× 10.001. Neither W11 rule fired.

### Findings
- **QB-absence terms on replacements with prior starts hurt again.** BUF@NE: NE term −4.44 (Maye OUT 1.5 + A.J. Brown IR + CBs), net −3.28 toward BUF; NE won 26–24 with DeVito (started W10, W12); hurt 3.28. LAC@TB: LAC term −4.64 incl. Herbert Q manual 0.85; Herbert played; TB won by 8, but the term (with a big rating) made B$ TB −13.77 vs close −6; hurt 2.85. Adds to BAL/PHI IR-QB terms (4/4 W11–W12). **Emerging signal**: decay QB-absence terms by backup track record and by Q play probability.
- **Other backup-QB games:** NO Rattler (Shough OUT 1.0) lost 33–20, term +0.70 toward NO hurt 0.70; NYG McCarthy (Dart IR 0.5) lost 33–23, +0.79 hurt 0.79; PHI Milton (Hurts IR) lost 39–38, net +0.08 neutral; ARI Slovis (Beck OUT) won 39–38, neutral. PIT Rudolph (no QB row) won 13–10, HOU-side term +2.30 helped 2.30.
- **Backup sides vs close: 3/4** (NE, ARI, PIT yes; NO no). W3–W13 20/36.
- **Non-QB clusters:** MIA IDL cluster (+ Achane IR) helped 2.84 in MIA@DEN; HOU Hunter OUT / RT helped 2.30; CAR CB/RT IR cluster helped 1.16. Big terms ≥1.5: 2/4 this week; pool **23/50** (46%).
- **Q designations (0.35):** non-OL Q rows with impact ≥0.2 showed box stats in **40/53 (75%)**; many Sunday Qs cleared in the 12-06a pull after the lock. W6–W13 **175/262 (67%)** vs 65% implied. Lean over-priced; snaps needed.
- **Doubtful = 1.0:** 3/3 no stats (Deablo ATL, Tracy NYG, Bigsby PHI). **35/35** (W4, W6–W13). Keep.
- **Home 10–4** this week (mean +6.29): home sweep-ish week, the opposite of W12.
- **Late pull after the lock, sixth straight week:** 12-06a (10:10 AM) after the 7:49 AM Sunday lock; the 10:59 AM line-history snapshot moved raw B$ in 6 Sunday games and official in 2 (PHI@ARI, SF@NYG).

### Positional baselines
- **No `historical_adjustments` written.** The QB-absence pattern (6 team-games, several teams) is about replacement quality and Q probability, not a position baseline; the layer-level evidence (86/174) is a team-term scale question for Sandmoney. `positional-values.json` got only a `last_postmortem_review` stamp.

### Process recommendations (not weight edits)
1. One written rule for which Sunday snapshot is the official lock; re-freeze after the late-morning pull when a priced row flips (six weeks running).
2. Align the shadow source with the lock snapshot (PHI@ARI, SF@NYG differ).
3. Sandmoney: QB-absence term decay by backup track record / Q probability; injury team term at 0.5×.

### What would confirm/falsify
- **QB-absence decay:** confirmed if the replay beats live by ≥0.3/game on QB-out games with ≥2 backup starts; falsified if the next three such games go the term's way.
- **0.5× team term:** confirmed if the 2021–25 replay beats live by ≥0.1/game; dropped if a week helps ≥60% live.
- **Q 0.35 too high:** >75% pooled play rate at n≥230 (now 175/262 = 67%).

## 2026-W12 — 2026-12-01

**Games with injury stack at lock:** 15/16 (11-25b Wed/Thanksgiving; 11-28a Sunday at the Sun 7:55 AM re-stamp; 11-29a SNF; 11-30a MNF). **DEN@PIT had no lock**, so it is not graded here. Non-zero term in all 15. The term reduced error in **8** of 15 live and **8** under the shrunk base. W12 MAE with injury 7.58, without 7.68, 0.5× 7.61. W2–W12 pool (n=162): live 9.987 with vs 9.948 without (78/160 helped, 49%); 0.5× 9.948. Neither W11 rule fired: not ≥60% (so the 0.5× idea stays), and 0.5× did not beat live by 0.1 (so it isn't confirmed either).

### Findings
- **IR-QB terms on experienced backups hurt again (4/4 over W11–W12).** BAL@HOU: BAL term (Lamar IR 1.5 cap + Madubuike OUT + Hawkins OUT) netted +2.16 toward HOU; Brissett (third straight start) covered +6.5 and lost by 3; hurt 2.16. PHI@DAL: PHI term (Hurts IR 0.76 + Baun IR) netted +1.40 toward DAL; Milton won 39–38 as a 9.5-pt dog; hurt 1.40. Both teams covered in W11 too (terms hurt 2.81 and 2.65). **Emerging signal** that IR terms should decay toward what the backup has shown; it is two teams, so no QB1 baseline change.
- **Fresh QB1 OUTs priced about right.** SEA@SF: Purdy OUT 1.5 plus SF IR cluster netted −2.93 and helped 2.25 (SF still won by 3 with Mac Jones). NE@LAC: Herbert OUT 1.5 vs Maye OUT 1.5 netted −1.73 toward NE and helped 1.73 (NE won by 25). ARI Beck OUT (manual 0.45) helped 0.78.
- **Backup sides vs close: 4/5** (PHI, BAL, NYG, SF covered; ARI didn't). NE@LAC (both backups), MIA and MIN (no live QB term) excluded. **W3–W12: 17/32.** Model ATS in backup-QB games with |gap|≥3: **3–1** (cumulative 3/10).
- **Clusters:** MIA's IDL cluster (Sieler, Biggers, Grant, Phillips IR) + Achane helped 1.71 in NYJ@MIA. CAR's CB cluster (Evans, Horn IR; Okereke OUT) pushed CAR@TB 1.28 toward TB and CAR won by 18. Big terms ≥1.5: 3/4 this week, pool **21/46** (46%).
- **Q designations (0.35):** non-OL Q rows with impact ≥0.2 showed box stats in **15/28 (54%)**; none of the no-stat Sunday Qs flipped after the lock (checked 11-29a). Box stats undercount IDL/FB rotation. W6–W12 **135/209 (65%)** vs 65% implied. Keep.
- **Doubtful = 1.0:** 3/3 no stats (incl. Mesidor LAC, Jalen Davis CIN). **32/32** (W4, W6–W12). Keep.
- **No home-sweep confound** this week (home 8–8).
- **Late pull after the lock, fifth straight week:** 11-29a (10:10 AM) after the 7:55 AM re-stamp; no official line changed.

### Positional baselines
- **No `historical_adjustments` written.** The multi-game evidence (BAL/PHI IR-QB terms, 4 team-games) is about replacement quality for two teams, not a position baseline; the layer-level evidence (78/160) is a team-term scale question for Sandmoney. Q and Doubtful support the status priors. `positional-values.json` got only a `last_postmortem_review` stamp.

### Process recommendations (not weight edits)
1. Freeze every window, including Black Friday (DEN@PIT had no lock).
2. Re-freeze Sunday locks after the late-morning pull when a priced row flips (five weeks running).
3. Sandmoney: IR-QB term decay after 2+ backup starts; injury team term at 0.5×; stacked IR-QB + cluster cap.

### What would confirm/falsify
- **IR-QB decay:** confirmed if the replay beats live by ≥0.3/game on IR-QB games with ≥2 backup starts; falsified if the next three such games go the term's way.
- **0.5× team term:** confirmed if the 2021–25 replay or W13 blind beats live by ≥0.1/game; dropped if W13 helps ≥60% live.
- **Stacked-term cap:** confirmed if big terms stay ≤45% helpful at n≥50 (now 21/46).
- **Q 0.35 too high:** >75% play rate at n≥230.

## 2026-W11 — 2026-11-24

**Games with injury stack at lock:** 13/13 (injuries 11-18b TNF; 11-20b Sunday at the Friday 4:25 PM freeze, five re-stamped Sun 7:47 AM on street moves; 11-22a SNF; 11-23a MNF). Non-zero term in all 13. The term reduced error in **4** of 13 live and **5** under the shrunk base. W11 MAE with injury 7.69, without 7.03. Shrunk base: 9.39 with, 9.10 without. W2–W11 pool (n=147): live 10.232 with vs 10.180 without (70/145 helped, 48%); 0.5× 10.186; shrunk 9.99 vs 10.01. Second straight week under 50%: the W10 falsify rule for "earns its keep" is met.

### Findings
- **Stacked IR-QB + defensive cluster terms over-adjusted, twice.** BAL@CAR: BAL −5.60 (Lamar IR 1.5 cap + Madubuike manual 0.45, Humphrey, Hawkins OUT) vs CAR −2.79, net +2.81; CAR won by only 2 (despite BAL's 4 TO) and the term hurt 2.81. PIT@PHI: PHI −3.62 (Hurts IR 0.77 + Baun OUT, Mondon D, Wicks OUT) vs PIT −0.97, net −2.65; PHI won 19–16 with Joe Milton and the term hurt 2.65. Big terms ≥1.5 pool 18/42 (43%). **Emerging signal** that stacked team terms run hot; it's a team-term scale question, not one position.
- **QB1 OUT backups: 3/4 vs close.** PHI (Milton for Hurts, IR 0.77) won outright as a 3.5-pt dog; NYG (McCarthy for Dart, IR 0.52) won outright as a 6-pt dog; BAL (Brissett for Lamar, 1.5) covered +2.5; MIN (Cousins for Murray, manual 0.3) lost by 25 as a 3.5-pt dog. MIA (McCord, Willis IR, no live term) excluded. **W3–W11: 13/27.**
- **Backup-QB disagreement games: model 0/6 ATS.** W9 MIN, W10 NYG, BAL had the model ≥5 more bullish than the close on the backup team; W11 PHI (−6.9), NYG (−3.4), BAL (+4.6) had it ≥3 more bearish. The market won all six. That points at rating noise around QB changes more than at the QB1 cap size. **Emerging signal** for a PASS / defer-to-close flag.
- **QB1 OUT pricing rule:** Murray's auto jumped to 1.5 (he lost his Madden row in the 11-17 rebuild) and a manual set 0.3 because the market had priced Cousins. The 1.5 would have cut MIN@SF error by ~1.2. Three straight weeks of Murray pricing by exception; needs one written rule.
- **QB Q:** Mayfield (TB, manual 1.5 ×0.35) played; Beck (ARI, manual 1.0 ×0.35) flipped OUT on 11-22a after the lock and Josh Johnson started (full price would have helped ~0.65).
- **Q designations (0.35):** non-OL Q rows with impact ≥0.2 showed box stats in **20/36 (56%)**; four flipped OUT/IR on 11-22a after the lock (Beck, Henley, Herbig, Spears), so **20/32 (63%)** vs 65% implied. W6–W11 **120/181 (66%)**. **Emerging signal** that 0.35 is calibrated.
- **Doubtful = 1.0:** Simpson, Trader Jr. (MIA), Kincaid (BUF), Mondon (PHI) no stats. **29/29** (W4, W6–W11). Keep.
- **Confound:** home teams went 11–1. Terms that favored the road team hurt in 7 of 8 such games; home-favoring terms helped 3/5. Part of the W11 result is the home sweep, not valuation.
- **Late pull after the lock, fourth straight week:** 11-22a (10:15 AM) after the 7:47 AM re-stamp.

### Positional baselines
- **No `historical_adjustments` written.** The multi-game evidence (stacked terms 18/42; injury layer 70/145) is about the size of the team term, not one position's baseline, and goes to a Sandmoney 0.5× / stacked-term cap test first. Q and Doubtful support the current status priors. `positional-values.json` got only a `last_postmortem_review` stamp.

### Process recommendations (not weight edits)
1. Write one QB1-OUT pricing rule (floor vs market-already-priced manual).
2. Re-freeze Sunday locks after the late-morning pull when any priced row flips (four weeks running).
3. Sandmoney: injury team term at 0.5×, and a cap on stacked IR-QB + cluster terms; replay the 27 QB1-OUT games with a defer-to-close flag at |gap|≥3.

### What would confirm/falsify
- **0.5× team term:** confirmed if the 2021–25 replay or W12–W13 blind beats live by ≥0.1/game; dropped if W12 helps ≥60% live.
- **Stacked-term cap:** confirmed if big terms stay ≤45% helpful at n≥50.
- **Q 0.35 too high:** >75% play rate at n≥200.

## 2026-W10 — 2026-11-17

**Games with injury stack at lock:** 14/14 (injuries 11-11b TNF; 11-14a Munich + Sunday at the 7:53 AM freeze; 11-15a SNF; 11-16a MNF). Non-zero term in 13 (NE@DET netted 0). The term reduced error in **6** of 13 live and **6** under the shrunk base. W10 MAE with injury 10.14, without 10.18. Shrunk base: 12.77 with, 12.74 without. W2–W10 pool (n=134): live 10.478 with vs 10.485 without (66/132 helped); shrunk 10.05 vs 10.10. About neutral; the W9 "≥55% through W10" confirm rule was not met.

### Findings
- **QB1 OUT floor still missing: Kyler Murray (MIN) priced 0.28 again** (Madden auto) on 11-14a. This week MIN won 30–10 with Cousins, so a 1.5 floor would have added ~1.2 of error. It's still a consistency bug: fix it regardless of one result.
- **QB1 OUT backups: 2/4 vs close.** SEA (Lock for Darnold, 1.5) won by 8 and covered −6.5 (Lock 2/2). MIN (Cousins) won by 20 as a 2.5-pt dog. NYG (McCarthy for Dart, IR term 0.53) lost by 3 at −1.5; B$ had NYG −7.5. BAL (Brissett for Lamar, IR 1.5 cap) lost by 3 at −3.5; B$ had BAL −8.5. MIA (McCord, Willis IR, no live term) excluded. **W3–W10: 10/23.**
- **New multi-game pattern (n=3, same direction):** when the model is ≥5 pts more bullish than the close on a team starting a backup QB, that team is 0/3 straight-up (W9 MIN −4.7 vs +3.5; W10 NYG −7.4 vs −1.5; W10 BAL −8.7 vs −3.5). The market prices the QB loss harder than our cap plus decayed IR term. **Emerging signal**, confounded with the rating (it hasn't absorbed the backup's games).
- **Clusters ≥1.5 (live):** HOU@CLE (+2.90; HOU Hunter, Al-Shaair, MHJ OUT) helped 2.9 as CLE won outright; BUF@NYJ (−1.80; NYJ WR/EDGE/CB Qs) helped; WSH@NYG (+1.50) hurt 1.5; SEA@LV (+3.02; Darnold plus Nelson OG, L. Williams IDL) hurt 0.5. JAX@TEN (TEN OL/LB OUTs, −1.40) helped. Big terms pool 18/39. **Insufficient evidence.**
- **Q designations (0.35):** non-OL Q rows with impact ≥0.2 showed box stats in **35/44 (80%)** vs 65% implied. Two no-stat Qs (Walker KC, Montgomery HOU) went OUT on 11-15a after the freeze; others without stats: Addison, Metellus (MIN), Garrett (LAR), Nahshon Wright, Ossai, Omar Cooper Jr. (NYJ), Darrell Baker Jr. (MIA). OL Qs (5) can't be checked by box stats. W6–W10 **100/149 (67%)**: 0.35 still calibrated. **Emerging signal.**
- **Doubtful = 1.0:** 11/11 Doubtful rows recorded no stats (incl. Deablo, Zaire Franklin, Mike Jackson, Spencer Brown, Iosivas, Jalen Davis). **25/25** (W4, W6–W10). Keep.
- **Late pull after the lock, third straight week:** 11-15a (10:09 AM) after the 7:53 AM freeze.
- **Variance:** GB 4 TO, in-game QB injuries to Drake Maye (NE) and Geno Smith (NYJ).

### Positional baselines
- **No `historical_adjustments` written.** The backup-QB pattern is multi-game (3, one direction), but it's a cap/decay vs rating interaction, not a QB1 baseline shift, and it goes to a Sandmoney replay first. Q and Doubtful support the current status priors. Nothing else is multi-game in one direction. `positional-values.json` got only a `last_postmortem_review` stamp.

### Process recommendations (not weight edits)
1. Land the QB1-OUT floor (two weeks running).
2. Re-freeze Sunday locks after the late-morning pull when any priced row flips (three weeks running).
3. Sandmoney: replay the 23 QB1-OUT games at card value, with an IR hold-until-absorbed variant, and test a PASS flag for "model ≥5 above close on a backup-QB team".
4. Tag in-game QB injuries (Maye, Geno Smith) as variance.

### What would confirm/falsify
- **IR hold / cap too small:** replay beats live by ≥0.5 pts/game on the 23-game set.
- **Injury layer earns its keep:** ≥55% help in W11; falsified at <50% for a second straight week.
- **Q 0.35 too high:** >75% play rate at n≥200.

## 2026-W09 — 2026-11-10

**Games with injury stack at lock:** 15/15 (injuries 11-04b TNF; 11-07a Madrid + Sunday at the 8:10 AM refresh; 11-08a SNF; 11-09a MNF). The term reduced error in **8** games on the live line and **10** under the shrunk base. W9 MAE with injury 7.82, without 8.17. Shrunk base: 11.46 with, 11.67 without. W2–W9 pool (n=120): live 10.52 with vs 10.52 without; shrunk 9.73 vs 9.79. Third straight week ≥60% help under the shrunk base (64%, 64%, 67%).

### Findings
- **QB1 OUT valuation bug: Kyler Murray (MIN).** Ruled OUT Saturday, priced **0.28** (Madden auto: the drop to Wentz looked small on ratings). Wentz went 8/25 and BUF won 23–6. At a 1.5 QB1 value the B$ line moves ~1.2 toward BUF (MIN −3.5), still the wrong side, so it explains part of the 21.7 error. **Process fix:** QB1 OUT should never price below the QB1 baseline.
- **QB1 OUT backups: 1/3 vs close.** SEA (Lock for Darnold, 1.5 manual) won by 14 and covered −9.5. BAL (Fagnano for Lamar, 1.5) lost by 23 as a 9.5-pt dog; the model was closer than the market. MIN (above) lost by 17. NYG@PHI had backups on both sides (Dart IR 0.53, Hurts IR 0.78) and is excluded; NYG won by 8. **W3–W9: 8/19.** IR terms keep fading. **Emerging signal.**
- **Clusters ≥1.5 (live):** DET@MIA (DET defensive OUTs, +2.31) helped; NYG@PHI (PHI WR room, −2.43) helped; JAX@BAL (Lamar plus depth, −3.09) helped; LV@SF (SF Evans/CMC/Deebo Q, −2.14) hurt as SF won by 21 with LV −5 TO. Big terms pool 16/35. **Insufficient evidence.**
- **Q designations (0.35):** non-OL Q rows with impact ≥0.2 showed box stats in 19/32 (59%); three of the 13 no-stat rows (Ossai, Nahshon Wright, Haulcy) went OUT on 11-08a after the lock, so 19/29 = **66%** vs 65% implied. Pickens and McDuffie (Q) showed no stats. **Emerging signal** that 0.35 is calibrated.
- **Doubtful = 1.0:** Thompson, Awosika, Cardona, Skattebo no stats. **14/14** (W4, W6–W9). Keep.
- **Late pull after the lock, second straight week:** 11-08a (10:06 AM) flipped three priced Qs to OUT after the 8:10 AM freeze.
- **Variance:** NE 4 TO (GB@NE), LV 5 TO, CHI 5 TO in a win, MIN 3, BAL 3.

### Positional baselines
- **No `historical_adjustments` written.** The QB1 evidence is a floor/valuation bug (n=1) plus the cap/decay question (8/19), not a positional baseline shift. Q and Doubtful support current status priors. Nothing else is multi-game in one direction.

### Process recommendations (not weight edits)
1. QB1-OUT floor: a QB1 ruled OUT prices at no less than the QB1 baseline (1.5 cap or card value), whatever the Madden diff says.
2. Re-freeze Sunday locks after the late-morning pull when any priced row flips.
3. Sandmoney: replay the 19 QB1-OUT games at card value and with a hold-until-absorbed IR term.

### What would confirm/falsify
- **Injury layer earns its keep:** ≥55% help under the shrunk base through W10 (on pace).
- **Cap/decay too small:** card-value or hold-until-absorbed replay beats the live term by ≥0.5 pts/game on the 19-game set.
- **Cluster damping:** ≤35% help at n≥15.

## 2026-W08 — 2026-11-03

**Games with injury stack at lock:** 14/14 (injuries 10-28b TNF; 10-31a Sunday at the 8:01 AM refresh; 11-01a SNF; 11-02a MNF). The injury term reduced error in **8** games on the live line and **9** under the shrunk base. W8 MAE with injury 12.13, without 12.32. Under the shrunk base (rating 0.25×, pff_ytd 0): 11.33 with, 11.41 without. W2–W8 pool (n=105): live 10.90 with vs 10.86 without; shrunk 9.49 with vs 9.53 without. A small positive under the shrunk base for the second straight week (64% both weeks).

### Findings
- **QB1 OUT: one case, and it failed again.** PHI (Hurts IR, McKee's fourth start) lost 27–10 at WSH. The Hurts term is now **0.79** (1.3 in W7), and B$ had WSH −1.5 vs a −5.5 close. With McKee, PHI has lost by 11, 17 and 17. The term is fading faster than the team rating absorbs the loss. **W3–W8 backup side covered 7/16.** **Emerging signal** (stronger) that the cap and decay under-price a QB-built rating. BAL is excluded: Lamar was cleared Friday, started, and left after one throw (IR Monday). That's in-game variance.
- **Late pull after the lock:** 11-01a (10:04 AM Sunday) moved NE A.J. Brown and TreVeyon Henderson, KC Mansoor Delane and L'Jarius Sneed, and ATL Billy Bowman Jr. and Divine Deablo from Q to OUT/IR after the 8:01 AM freeze. No QB1 changed, so the W7 re-freeze rule didn't fire. Each affected team was off by about 0.3–0.5 pts. NE won anyway.
- **Non-QB clusters ≥1.5 (shrunk base):** LV@NYJ (NYJ front seven + RT) helped. NE@MIA (NE A.J. Brown/Henderson/Davis Q) hurt; NE won by 5. Terms of 1.3–1.4 also hurt in KC@DEN (DEN won) and MIN@DET (DET won). **W4–W8: 5/12 = 42%.** **Insufficient evidence.**
- **Q designations (0.35):** non-OL Q rows with impact ≥0.2 recorded box stats in **25/36 (69%)** vs 65% implied. Five of the 11 no-stat rows went OUT/IR post-lock. Skill-position Qs (Pickens, Waddle, DJ Moore, Kincaid, Meyers, McDuffie) all played. W6–W8: 46/73 (63%). **Emerging signal** that 0.35 is calibrated.
- **Doubtful = 1.0:** David Bailey (NYJ) recorded no stats. W4/W6/W7/W8 **10/10**. Supports the live rule.
- **Variance:** ATL 4 TO (ATL@TB), BAL 3 TO plus the in-game QB injury, IND 3 TO, CIN 4 TO in a win. Not injury stories.

### Positional baselines
- **No `historical_adjustments` written.** The QB1 evidence is multi-game (PHI ×3, BAL ×2 earlier), but it's a cap, decay and rating interaction rather than a positional baseline, and the 16-game set is 7/16. It goes to a Sandmoney replay first. Q and Doubtful support the current status priors. Nothing else is multi-game in one direction.

### Process recommendations (not weight edits)
1. **Re-freeze Sunday locks after the late-morning pull when any priced row flips,** not only on QB1 changes.
2. Sandmoney: replay the 16 QB1-OUT games (W3–W8) at card value vs the 1.5 cap. Add a variant that holds the IR term until the rating has absorbed the starter's loss.
3. Tag in-game QB injuries (Lamar W8) as variance in the ledger.
4. Keep Doubtful = 1.0 and Q = 0.35. Pull snap counts to check Q properly.

### What would confirm/falsify
- **Cap/decay too small:** a card-value or hold-until-absorbed replay beats the live term on the 16-game set by ≥0.5 pts/game.
- **Cluster damping:** ≤35% help at n≥15.
- **Injury layer earns its keep:** ≥55% help under the shrunk base through W10 (W7 64%, W8 64%).

## 2026-W07 — 2026-10-27

**Games with injury stack at lock:** 14/14 (injuries 10-21b TNF; 10-24a Dublin + Sunday PM at the 7:56 AM refresh; 10-25a SNF; 10-26a MNF). The injury term reduced error in **9** games and added error in **5**. W7 MAE with injury 13.16, without 13.40. Under the shrunk base (rating 0.25×, pff_ytd 0) it helped the same 9/14 (11.05 with, 11.49 without). W2–W7 pool (n=91): live 10.72 with vs 10.63 without; shrunk 9.21 with vs 9.24 without. Overall: about neutral, and this week it helped.

### Findings
- **QB1 OUT, three cases. Backups 1/3, and the same two teams failed again.** BAL: Lamar was **Q at the 7:56 AM lock** (priced 0.53). He was ruled OUT at 10:10 AM (10-25a), and the Sunday PM locks were not re-frozen. CIN won 35–13 at BAL, and the market had moved from BAL −3.5 to CIN −3. Even re-priced as OUT at the 1.5 cap, B$ would still have had BAL as a ~3-pt favorite, so the card's 4–7 range was closer. PHI (Hurts IR, McKee) lost 38–21 at home, and the 1.3 term left PHI near a pick'em vs a DAL −4.5 close. NYG (Dart IR, McCarthy) won 27–21 at HOU as a 10-pt dog. The model (HOU −6) beat the market there. **W3–W7 backup side covered 7/15.** BAL and PHI have now flopped two weeks running with team ratings built around the QB1. **Emerging signal** that the cap under-prices when the starter built the rating. Overall direction is still mixed, so no baseline edit.
- **Non-QB clusters ≥1.5 (shrunk base):** NE@CHI (NE OL + CB room) helped, IND@MIN (Gardner, Warren, Gould) helped, LAR@LV (Garrett IR, Landman, McDuffie/Nacua Q) hurt, since LAR won by 14. **W4–W7: 4/10 = 40%**, above the ≤35% damping trigger. Downgraded to **Insufficient evidence**.
- **Q designations (0.35):** non-OL Q rows with impact ≥0.2 recorded box stats in **15/28 (54%)** vs 65% implied. Defenders can play without recording a stat, so this is a floor. Skill-position Qs (Nacua, Saquon, Mayfield, Dowdle) all played. Lamar's Q turned into an OUT. **Insufficient evidence.** Needs snap counts.
- **Doubtful = 1.0:** T.J. Edwards, Theo Johnson and Robert Beal Jr. recorded no stats. W4/W6/W7 **9/9**. Supports the live rule.
- **Safeties OUT:** TB (Winfield), DEN (Hufanga) and DET (Kerby Joseph) all won. No signal at n=3.
- **Variance:** TB@CAR (CAR 4 TO, 40.8 error) and SF@ATL (SF 4 TO) were not injury stories.

### Positional baselines
- **No `historical_adjustments` written.** The QB1 read is multi-game (BAL ×2, PHI ×2), but it's a cap/rating interaction rather than a positional baseline, and the 15-game set is 7/15. It goes to a Sandmoney replay first. The cluster read weakened. Nothing else is multi-game.

### Process recommendations (not weight edits)
1. **Re-freeze any game whose QB1 status changes before kick.** CIN@BAL was graded on a lock that still had Lamar Q.
2. Sandmoney: replay the 15 QB1-OUT games (W3–W7) at card value vs the 1.5 cap, with and without the rating shrink. Add a "rating built with QB1" scaler as a variant.
3. Keep Doubtful = 1.0 and Q = 0.35. Pull snap counts to check Q properly.

### What would confirm/falsify
- **Cap too small:** the card-value replay beats the cap on the 15-game set by ≥0.5 pts/game.
- **Cluster damping:** ≤35% help at n≥15.
- **Injury layer earns its keep:** W8 helps ≥60% again (W7 was 64%).

## 2026-W06 — 2026-10-20

**Games with injury stack at lock:** 14/14 (injuries 10-14b TNF; 10-17a Sunday AM refresh; 10-18a SNF; 10-19a MNF). Injury term reduced error in **7** and added error in **7**. W6 MAE with injury 9.16, without 8.90. W2–W6 pool (n=77): removing injury lowers MAE slightly on the live line (10.27 → 10.13), but **with the rating shrunk first it's neutral** (8.87 with, 8.83 without, 8.83 at half). Big terms ≥1.5 helped 10/25 under the shrunk base.

### Findings
- **QB1 OUT, three cases — backups 0/3, injury card closer each time:** BAL (Lamar OUT, Huntley) lost 13–10 at CLE as a 3-pt fav; B$ had BAL −7.5 and the Friday card flagged it as "a cap artifact." PHI (Hurts OUT, McKee) lost 25–14 at home as a 3-pt dog. TB (Mayfield OUT, Jalon Daniels) lost 26–19 to PIT as a 2.5 dog. This reverses W5 (backups 3 of 4 fine). **W3–W6 cumulative: backup side covered 6/12.** **Insufficient evidence** either way. Mechanism to test: the team rating was built with QB1 playing, so a 1.5 cap leaves most of his value in (BAL rating edge +5.81 with Lamar out).
- **Non-QB clusters ≥1.5 (W4–W6, shrunk base): helped 2/7.** DAL@GB (GB Parsons/Hargrave/Jacobs OUT; GB won by 10) and HOU@JAX (HOU Montgomery/Pitre OUT; HOU won) went the wrong way this week; NE@BUF, LV@NE (NE CB room) and LAC@SEA earlier; DEN@LAC and LAC@KC helped. Five teams, so it's no longer an NE quirk. **Emerging signal** of over-weighting stacked non-QB outs.
- **Q designations (0.35):** box-score check 6/9 Q players played (Caleb, Evans, Henderson, Moss, Metcalf, Dowdle; no stats for Saquon, Bosa, Warren) vs 65% implied. Calibrated. Caleb Q at 0.525 against CHI was an overprice — he went 30/36 and CHI won by 8.
- **Doubtful = 1.0:** Jalyx Hunt, Benjamin Morrison, Marques Sigle recorded no stats (Freeling OT not verifiable). W4 + W6 non-OL: **6/6** sat. Supports the live rule.
- **OT cluster, CAR:** Moton and Ekwonu OUT, Freeling D (manual 0.5, unit interaction) — CAR still won by 11 at PHI. One game; the QB-out on the other side dominated. **Insufficient evidence.**

### Positional baselines
- **No `historical_adjustments` written.** The QB1-OUT evidence is now 6/12 (no direction). The non-QB cluster read is multi-game (n=7, five teams) but entangled with the rating overscale, and it's a size/stacking question rather than one position's baseline. Logged as Emerging; revisit at n≥10.

### Process recommendations (not weight edits)
1. Sandmoney: replay the 12 QB1-OUT games (W3–W6) at card value vs the 1.5 cap, with and without the rating shrink.
2. Sandmoney: test a stacking damper on non-QB team terms above ~1.5 once n≥10.
3. Keep the inactives-time Q refresh, knowing it cuts both ways (Caleb played W6).
4. Keep Doubtful = 1.0 and Q = 0.35.

### What would confirm/falsify
- **Cap too small:** card-value replay beats the cap on the 12-game set by ≥0.5 pts/game.
- **Cluster damping:** ≤35% of non-QB ≥1.5 terms help at n≥10.
- **Falsify:** W7–W8 injury term reduces error in ≥60% of games under the shrunk base.

## 2026-W05 — 2026-10-13

**Games with injury stack at lock:** 15/15 (injuries 10-07b TNF; 10-10a Sunday AM; 10-11a SNF; 10-12a MNF). |injury_home_minus_away|≥2: **2** (LV@NE −2.97, BAL@ATL +2.09), injury term added error in **both**. Across the slate the term reduced error in **5** and added error in **10**. W5 MAE with injury 11.76, without 11.20. W2–W5 pool (n=63): removing injury now **lowers** MAE slightly (10.52 → 10.40) — flipped from W4's small positive. |inj|≥2 across W2–W5: helped **5/14**.

### Findings
- **QB1 OUT, W5 four cases — market over-moved:** BAL (Lamar OUT, Huntley) won 30–23 as a 3-pt road dog; the desk's 1.5 cap kept BAL a slight favorite and was closer than the market (BAL −3.5 Monday → ATL −3) and far closer than the injury card's 4–7 pt range. TB (Mayfield OUT, Jalon Daniels) won 24–16 at DAL as an 8.5 dog — second competitive week from that backup. NYG (Dart IR, Winston) tied 27–27 as a 3.5 dog. CHI (Caleb Q, did not play) lost by 24 with 5 turnovers. **W3–W5 cumulative n=9: backup side fine in 6.** **Emerging signal** that the 1.5 cap is not too small; do not raise it toward full-valuation ranges.
- **QB Questionable at the Sunday AM freeze:** Caleb priced Q 0.35 × 1.5 = 0.525 at 7:57 AM; he sat. Second Caleb designation miss (W3 D→OUT). **Process** — refresh at inactives.
- **CB cluster, NE:** term −3.96 at lock (league-largest; CB room out). NE won 45–17. W4 NE (Gonzalez CB1 OUT cluster) also the biggest term, NE won outright at BUF. **Insufficient evidence** — one team, two games; no CB baseline change. Watch for a non-NE CB cluster case.
- **LAC (−3.93) vs DEN:** term pointed toward DEN, DEN won by 6 — injury helped (+1.98). Offsets NE as a "big term" example.
- **Doubtful = 1.0:** W5 Doubtful rows were mostly interior OL (GB Banks/Monk) — not verifiable from box score. No new evidence either way.
- **Status parsing:** a couple of rows read OUT/IR against notes that said questionable or full practice (CHI Kyler Gordon CB1, HOU Braden Smith RT). Small point values, but audit the parser.

### Positional baselines
- **No `historical_adjustments` written.** The multi-game QB1-OUT evidence (n=9) argues for *no change* (keep cap 1.5). CB cluster evidence is single-team. Nothing else is multi-game.

### Process recommendations (not weight edits)
1. Refresh QB Q/D tags at inactives for Sunday games and re-lock on a QB1 change.
2. Keep the 1.5 QB cap; when the injury card's range is far above it (Lamar 4–7), flag but don't override — W5 says the cap was right.
3. Audit status parsing for rows whose note contradicts the status.
4. Track big CB-cluster terms (≥0.75 combined) across teams to get beyond NE.

### What would confirm/falsify
- **Confirm cap OK:** market keeps over-moving on QB1 OUT through W8 (now 6/9).
- **Confirm injury overweight:** removing injury keeps lowering MAE through W8 *and* the excess is spread across teams/positions.
- **Falsify:** W6–W7 injury term reduces error in ≥60% of games.

## 2026-W04 — 2026-10-06

**Games with injury stack at lock:** 16/16. |injury_home_minus_away|≥2: **1** (LAC@SEA, lost to market); ≥1.5: **3** (IND@WSH, NE@BUF, LAC@SEA), beat market **0/3**. Per game the injury layer reduced error in 8 and added error in 7. Across W2–W4 (n=48) removing the injury layer raises MAE slightly (10.13 → 10.16): small positive value, not a reason to resize.

### Findings
- **QB1 OUT, three cases, mixed:** CHI (Caleb OUT −1.5, Bagent) won by 11 — the model was closer than the market. WSH (Daniels OUT −1.11, Kaliakmanis) lost by 17 in London — direction right, size small. TB (Mayfield OUT −1.5 cap, Jalon Daniels) lost 17–14 to GB, but the model still had TB −4.8 while the market had GB −2.5. Cumulative QB1-OUT read (W3–W4, n=5): the team lost or failed to cover in 2, was fine in 3. **Insufficient evidence** for a QB1 cap change.
- **QB1 mapping:** LAC "Trey Lance QB1 Q" was priced −0.52 but Justin Herbert played; LV "O'Connell QB1 Q" (−0.52) didn't appear and Kirk Cousins started. NE still carries A.J. Brown WR1 IR (flagged W2). **Process (seed/roster map)**, not a baseline issue.
- **Doubtful:** all 3 W4 Doubtful rows (Al-Shaair HOU, T.J. Sanders BUF, Cam Lewis CHI) recorded no box-score stats. Supports the Doubtful = 1.0 change already live from W5 (PR #21). n=3.
- **NE@BUF (+1.90):** NE term −2.72 (Gonzalez CB1 OUT, A.J. Brown IR, Q cluster); NE won outright. Injury stacked with rating/pff_ytd/sos in the same direction. **Possible oversize when stacked** — Insufficient.
- **LAC@SEA (+2.06):** direction OK (SEA won by 7) but part of a 20-pt projection; includes the Lance mapping error.
- **Freshness:** W4 pulls 09-30b (TNF), 10-03a (Sun AM refresh), 10-04a (SNF), 10-05a (MNF). Holding. The Sunday AM refresh wrote to the stale `/workspace/nsd` copy — copied into desk locks.

### Positional baselines
- **No `historical_adjustments` written.** QB1, CB1, WR1 still single-game / mixed / mapping-contaminated.

### Process recommendations (not weight edits)
1. Depth-chart audit of every team's QB1 tag before W5 freezes (LAC, LV first); fix NE A.J. Brown.
2. Keep same-day injury JSON before every freeze (holding).
3. Point the Sunday AM refresh at the desk locks folder.
4. When QB1 is OUT and the market moved ≥2 more than our term, flag the game for a manual look rather than auto-FIRE (GB@TB).

### What would confirm/falsify
- **Confirm QB1 cap too small:** ≥4 more clean (correctly mapped) QB1-OUT games where the market's move beats our term on margin.
- **Confirm Doubtful = 1.0:** Doubtful players keep sitting ≥85% through W8.
- **Falsify mapping alarm:** depth-chart audit shows LAC/LV tags were right.

## 2026-W03 — 2026-09-29

**Games with injury stack at lock:** 16/16 (full-slate freezes). Large |injury_home_minus_away|≥2: **1** game (SEA@WSH); model beat market on **0/1**.

### Findings
- **ATL@GB (−1.32):** GB OL/WR cluster (Reed/Banks/Bako/Brinson OUT; manuals). Actual ATL +21. Direction toward ATL OK; size tiny vs blowout; market also MAE 25.5. **Shared variance** — **Insufficient evidence** for RT/WR1 baseline cut.
- **SEA@WSH (−2.34):** Daniels OUT (manual 1.11). Model SEA by ~16 vs street ~8.5; WSH won 33–31. Injury contributed to falsified disagreement with prior/pff_ytd. **Possible oversize** when stacked with huge prior — still **Insufficient** for QB1 baseline cut (cap already 1.5 / manual 1.11).
- **PHI@CHI (−1.16):** Caleb priced Doubtful in Fri/WORKING-MON seeds; **OUT** at kick (Keenum started). CHI term −2.5 still left model/market on PHI; actual CHI +20. Designation process miss on full OUT; outcome also shows replacement/variance (Keenum ballgame). **Emerging process** — **no** QB1 baseline edit.
- **LAC@BUF (+1.65):** LAC IDL/OL outs. Actual BUF +8; model −14.71 vs close −7 (mkt MAE 1.0). Direction OK, **oversized** with pff_ytd +4. **Insufficient evidence.**
- **NE@JAX (+1.41):** toward JAX; JAX +29. Direction OK; both model/market undersized vs blowout.
- **Freshness:** W3 locks used same-day injury JSON (09-23b / 09-25b / 09-27a / 09-28a). Streak continues; QB D→OUT reconciliation is the remaining gap.

### Positional baselines
- **No `historical_adjustments` written.** Mixed / process-contaminated / single-game evidence only.
- QB1 / RT / WR1 / EDGE: **Insufficient evidence.**

### Process recommendations (not weight edits)
1. Keep same-day `injury-2026.json` before every freeze (holding).
2. At freeze, force QB1 Doubtful → confirm inactive/OUT (Caleb MNF lesson).
3. Align freeze scripts so FA/PFF-pre OFF matches site on all windows.
4. Continue logging material |inj_net|≥2 games (done in `injury-valuation/weeks/2026-W03.json`).

### What would confirm/falsify
- **Confirm QB D→OUT process:** ≥3 freezes where D pricing misses final OUT by ≥1.0 expected pts.
- **Confirm cluster size OK:** ≥4 more capped multi-OUT OL/DB clusters that beat market MAE.
- **Falsify freshness alarm:** Same-day pulls matching inactives for 4 straight weeks (W2–W3 holding; QB designation asterisk).

## 2026-W02 — 2026-09-22

**Games with injury stack at lock:** 16/16 (full-slate freezes). Large |injury_home_minus_away|≥2: **10** games; model beat market on **5/10** of those.

### Findings
- **DET@BUF (+5.18):** DET safety/OL cluster capped −6.0. Actual BUF +10. Model MAE **0.72** vs market 4.5. **Possible signal** for large confirmed-OUT / PUP clusters when status correct — still **n=1**.
- **PIT@NE (−4.78):** NE team term −6.0 (Davis OUT + WR1 IR seed + EDGE PUP). Actual NE +17. Disagreement falsified. **Investigate** whether AJ Brown IR on NE is a roster-map bug before any CB1/WR1 baseline cut.
- **WSH@DAL (+5.0):** Direction OK (DAL +17); model MAE 11.38 barely beat market — size maybe high, **Insufficient evidence**.
- **GB@NYJ (+2.21), CLE@TB (+2.8), LV@LAC (+2.79), PHI@TEN (+2.07), CIN@HOU (−3.56), NO@BAL (−2.76), JAX@DEN (−2.4):** Mixed; injury rarely the sole driver vs prior/FA/pff_ytd.
- **Freshness:** W2 locks used same-day injury JSON (09-16b TNF; 09-20a/b Sun; SNF/MNF). W1 stale-pull process gap largely closed.

### Positional baselines
- **No `historical_adjustments` written.** Mixed hit/miss on large swings; PIT case may be seed-contaminated; DET is single-game cluster evidence only.
- S / CB1 / WR1 / LT: **Insufficient evidence.**

### Process recommendations (not weight edits)
1. Keep same-day `injury-2026.json` before every freeze (holding).
2. Audit NE W2 lock roster mapping (AJ Brown on NE) before interpreting CB/WR baselines.
3. Continue logging material |inj_net|≥2 games in weekly injury-valuation file (done for W02).

### What would confirm/falsify
- **Confirm cluster size OK:** ≥4 more capped multi-OUT defensive-back / OL clusters that beat market MAE.
- **Confirm CB1/WR1 cut:** ≥5 clean (seed-verified) CB1 or WR1 OUT games where model overstates injury pts vs market/margin.
- **Falsify freshness alarm:** Same-day pulls matching inactives for 4 straight weeks (W2 started the streak).

## 2026-W01 — 2026-09-15

**Games with injury stack at lock:** NE@SEA, DEN@KC (n=2).

### Findings
- **NE@SEA:** Injury net +0.18 (near wash). **Insufficient evidence.**
- **DEN@KC:** Injury net −1.24 (toward DEN). Layer used seed pulled **2026-09-09d** for Sep 14 kick.
  - Josh Simmons priced **QUESTIONABLE** (0.35×) but was **OUT** → underweighted LT miss.
  - R Mason Thomas priced **Q** but was **active** → overweighted.
  - Marvin Mims priced **Q** but no game designation → overweighted.
  - Chamarri Conner **OUT** missing from layer.
- Outcome: KC won by 21 without Simmons. Injury direction favored DEN; wrong vs margin. Dominant issue is **stale status**, not LT baseline size.

### Positional baselines
- **No `historical_adjustments` written.** Single-game (and process-contaminated) evidence only.
- LT / EDGE / WR2: **Insufficient evidence.**

### Process recommendations (not weight edits)
1. Refresh `injury-2026.json` same day before each lock freeze.
2. At freeze, reconcile Q/OUT/Doubtful to expected inactives; full OUT = 1.0× impact.
3. Log realized active/inactive in weekly `injury-valuation/weeks/` file (done for W01).

### What would confirm/falsify
- **Confirm Q over/under systematic:** ≥6 Q rows across weeks where priced status ≠ realized active/inactive and |injury pts| ≥0.4.
- **Confirm LT baseline cut:** ≥5 LT OUT games where replacement holds and model overstates injury pts vs market/margin.
- **Falsify freshness alarm:** Same-day pulls matching inactives for 4 straight weeks.
