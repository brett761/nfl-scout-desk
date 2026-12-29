# NFL Scout YTD rankings — 2026 (same scale as 2025 O/D/ST/TAKE/GIVE)

Pulled: **Dec 29, 2026, 11:21 AM ET** · Scored games: **240** (W1 all 16 + W2 all 16 + W3 all 16 + W4 all 16 + W5 all 15 + W6 all 14 + W7 all 14 + W8 all 14 + W9 all 15 + W10 all 14 + W11 all 13 + W12 all 16 + W13 all 14 + W14 all 15 + W15 all 16 + W16 all 16).

## Scale (mirrors 2025 prior)

| Pillar | Output | Inputs | 2025 raw anchors | Weight in composite |
|---|---|---|---|---|
| Offense | −12…+12 | YTD PPG scored | 14.2…30.5 ppg | 38.75% |
| Defense | −12…+12 | YTD PPG allowed (invert) | 17.2…30.1 ppg | 38.75% |
| Special teams | −4…+4 | `2×ret TD + (FG%−85.53)/8` → 2025 comp endpoints | comp -1.766…7.384 | 2.5% |
| Takeaways | −5…+5 | YTD takeaways per game | 4…33 in 17 games | 7.5% |
| Giveaways | −5…+5 | YTD giveaways per game (fewer is better) | 11…30 in 17 games | 12.5% |

Composite = `(0.3875·off + 0.3875·def + 0.025·st + 0.075·take + 0.125·give) / 1`. Same weights as the 2025 prior. Take/give rates use the 2025 season totals divided by 17 as the per-game anchors. League even.

## Overall (by composite)

| # | Team | n | Off | Def | ST | TAKE | GIVE | Comp | Takes | Gives |
|---|------|--:|----:|----:|---:|-----:|-----:|-----:|------:|------:|
| 1 | JAX | 15 | +6.94 | +12.00 | -3.30 | +2.61 | +0.65 | +7.54 | 23 | 17 |
| 2 | SF | 15 | +9.89 | +6.91 | -4.00 | +3.39 | +0.05 | +6.67 | 25 | 18 |
| 3 | KC | 15 | +2.23 | +12.00 | -3.30 | +1.44 | +3.04 | +5.92 | 20 | 13 |
| 4 | SEA | 15 | +2.33 | +12.00 | -0.87 | +2.22 | +0.05 | +5.70 | 22 | 18 |
| 5 | BUF | 15 | +11.07 | +3.19 | -0.87 | -0.13 | -3.53 | +5.05 | 16 | 24 |
| 6 | DET | 15 | +8.12 | +3.19 | -0.87 | -0.91 | +4.82 | +4.90 | 14 | 10 |
| 7 | CHI | 15 | +6.94 | +4.68 | -2.24 | +2.61 | -2.33 | +4.35 | 23 | 22 |
| 8 | CIN | 15 | +8.12 | +1.95 | -0.87 | +2.22 | +2.44 | +4.35 | 22 | 14 |
| 9 | LAR | 15 | +0.37 | +8.40 | -4.00 | +0.66 | -1.14 | +3.21 | 18 | 20 |
| 10 | MIN | 15 | -4.64 | +12.00 | +0.87 | +2.61 | -1.14 | +2.93 | 23 | 20 |
| 11 | HOU | 15 | +0.56 | +5.67 | -2.24 | -1.30 | +4.23 | +2.79 | 13 | 11 |
| 12 | DEN | 15 | +2.13 | +3.94 | -4.00 | +0.26 | +1.84 | +2.50 | 17 | 15 |
| 13 | CAR | 15 | +8.52 | -3.13 | -0.87 | +4.56 | +0.65 | +2.49 | 28 | 17 |
| 14 | PIT | 15 | -5.23 | +10.26 | -4.00 | +3.00 | +0.05 | +2.08 | 24 | 18 |
| 15 | GB | 15 | +2.04 | +2.45 | -2.44 | +4.17 | -1.74 | +1.77 | 27 | 21 |
| 16 | NYJ | 15 | -0.02 | +3.32 | -2.24 | +1.05 | +2.44 | +1.60 | 19 | 14 |
| 17 | TB | 15 | +0.66 | +2.82 | -0.87 | +4.95 | -3.53 | +1.26 | 29 | 24 |
| 18 | WSH | 15 | -1.01 | +2.08 | -3.30 | +3.39 | +3.63 | +1.04 | 25 | 12 |
| 19 | CLE | 15 | -4.64 | +6.42 | -0.87 | +0.26 | +0.05 | +0.69 | 17 | 18 |
| 20 | NYG | 15 | -1.10 | +1.21 | -0.87 | +1.83 | -1.14 | +0.01 | 21 | 20 |
| 21 | NE | 15 | -2.09 | +1.83 | -4.00 | +0.66 | -4.12 | -0.67 | 18 | 25 |
| 22 | DAL | 15 | +9.50 | -11.44 | -3.85 | -2.08 | +0.05 | -1.00 | 11 | 18 |
| 23 | NO | 15 | +1.64 | -5.24 | -4.00 | +1.83 | -4.72 | -1.95 | 21 | 26 |
| 24 | BAL | 15 | -0.22 | -3.88 | -3.61 | -1.30 | -2.93 | -2.14 | 13 | 23 |
| 25 | LV | 15 | +1.94 | -8.34 | -0.87 | +2.61 | +1.25 | -2.15 | 23 | 16 |
| 26 | IND | 15 | -2.97 | -4.62 | -0.87 | -2.08 | -5.00 | -3.74 | 11 | 28 |
| 27 | PHI | 15 | -6.01 | -3.50 | -0.87 | -2.47 | +0.05 | -3.89 | 10 | 18 |
| 28 | TEN | 15 | -3.66 | -6.60 | -3.06 | -0.52 | +1.25 | -3.94 | 15 | 16 |
| 29 | ATL | 15 | -6.31 | -3.13 | -4.00 | -0.52 | -5.00 | -4.42 | 15 | 28 |
| 30 | LAC | 15 | -6.01 | -4.37 | -3.61 | +1.83 | -5.00 | -4.60 | 21 | 27 |
| 31 | MIA | 15 | -10.43 | -4.74 | -3.61 | -1.30 | +1.25 | -5.91 | 13 | 16 |
| 32 | ARI | 15 | -5.72 | -12.00 | -2.09 | -0.13 | -4.72 | -7.52 | 16 | 26 |

## Top / bottom overall

**Top 5:** JAX +7.54, SF +6.67, KC +5.92, SEA +5.70, BUF +5.05

**Bottom 5:** ARI -7.52, MIA -5.91, LAC -4.60, ATL -4.42, TEN -3.94

## Offense

**Top 5:** BUF +11.07, SF +9.89, DAL +9.50, CAR +8.52, CIN +8.12

**Bottom 5:** MIA -10.43, ATL -6.31, PHI -6.01, LAC -6.01, ARI -5.72

## Defense

**Top 5:** JAX +12.00, KC +12.00, MIN +12.00, SEA +12.00, PIT +10.26

**Bottom 5:** ARI -12.00, DAL -11.44, LV -8.34, TEN -6.60, NO -5.24

## Special teams

**Top 5:** MIN +0.87, BUF -0.87, CAR -0.87, CIN -0.87, CLE -0.87

**Bottom 5:** SF -4.00, PIT -4.00, NO -4.00, NE -4.00, LAR -4.00

## Takeaways

**Top 5:** TB +4.95, CAR +4.56, GB +4.17, SF +3.39, WSH +3.39

**Bottom 5:** PHI -2.47, IND -2.08, DAL -2.08, MIA -1.30, HOU -1.30

## Giveaways

**Top 5:** DET +4.82, HOU +4.23, WSH +3.63, KC +3.04, CIN +2.44

**Bottom 5:** LAC -5.00, IND -5.00, ATL -5.00, NO -4.72, ARI -4.72

## Notes

- O/D PPG from `nfl-2026.json` scored finals. ST from `ytd-st-2026.json` (ESPN).
- Takeaways and giveaways from each scored final's ESPN summary. Giveaways = interceptions thrown + fumbles lost. Takeaways = the opponent's giveaways (defensive INTs + fumbles recovered).
- 0 FGA → FG% treated as 2025 league mean (neutral).
- Desk `currentRating` uses these five pillars (app.js), same weights as the 2025 prior.
- Files: `data/ytd-rankings-2026.json`, `data/ytd-rankings-2026.md`, `data/ytd-st-2026.json`, `data/_ytd-to-raw-2026.json`.

