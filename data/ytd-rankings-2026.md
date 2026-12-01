# NFL Scout YTD rankings — 2026 (same scale as 2025 O/D/ST/TAKE/GIVE)

Pulled: **Dec 1, 2026, 11:26 AM ET** · Scored games: **179** (W1 all 16 + W2 all 16 + W3 all 16 + W4 all 16 + W5 all 15 + W6 all 14 + W7 all 14 + W8 all 14 + W9 all 15 + W10 all 14 + W11 all 13 + W12 all 16).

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
| 1 | JAX | 11 | +10.46 | +12.00 | -3.30 | +2.68 | +3.47 | +9.26 | 17 | 9 |
| 2 | SF | 11 | +12.00 | +6.28 | -4.00 | +3.21 | +1.03 | +7.35 | 18 | 12 |
| 3 | KC | 11 | +4.70 | +12.00 | -3.30 | +1.61 | +5.00 | +7.14 | 15 | 7 |
| 4 | BUF | 11 | +10.73 | +7.13 | -0.87 | +1.61 | -3.85 | +6.54 | 15 | 18 |
| 5 | CIN | 11 | +9.52 | +6.11 | -0.87 | +0.55 | +2.66 | +6.41 | 13 | 10 |
| 6 | LAR | 11 | +3.77 | +10.17 | -4.00 | +1.61 | -2.22 | +5.15 | 15 | 16 |
| 7 | DET | 11 | +10.33 | +0.19 | -0.87 | -1.05 | +4.28 | +4.51 | 10 | 8 |
| 8 | CHI | 11 | +7.38 | +4.76 | -2.24 | +2.15 | -5.00 | +4.19 | 16 | 20 |
| 9 | PIT | 11 | -0.65 | +9.16 | -4.00 | +2.68 | +3.47 | +3.83 | 17 | 9 |
| 10 | SEA | 11 | -0.78 | +11.02 | -0.87 | +1.08 | -3.85 | +3.54 | 14 | 18 |
| 11 | HOU | 11 | +5.24 | +2.56 | -2.24 | -1.05 | +5.00 | +3.51 | 10 | 6 |
| 12 | MIN | 11 | -4.26 | +12.00 | +0.87 | +4.81 | +1.03 | +3.51 | 21 | 12 |
| 13 | NYG | 11 | +1.89 | +2.73 | -0.87 | +1.61 | -2.22 | +1.61 | 15 | 16 |
| 14 | DEN | 11 | -0.65 | +3.92 | -4.00 | +1.08 | +1.84 | +1.48 | 14 | 11 |
| 15 | TB | 11 | -0.38 | +2.22 | -0.87 | +5.00 | -2.22 | +0.79 | 22 | 16 |
| 16 | WSH | 11 | -0.11 | +0.03 | -3.30 | +4.28 | +4.28 | +0.74 | 20 | 8 |
| 17 | CAR | 11 | +6.18 | -4.88 | -0.87 | +3.75 | -0.60 | +0.69 | 19 | 14 |
| 18 | DAL | 12 | +12.00 | -10.42 | -3.85 | -1.49 | +1.84 | +0.63 | 10 | 12 |
| 19 | NE | 11 | +1.36 | +1.38 | -4.00 | +0.55 | -5.00 | +0.38 | 13 | 21 |
| 20 | GB | 11 | -0.92 | +2.22 | -2.44 | +4.81 | -3.85 | +0.33 | 21 | 18 |
| 21 | CLE | 11 | -6.00 | +4.08 | -0.87 | +0.55 | +0.22 | -0.70 | 13 | 13 |
| 22 | NYJ | 12 | -2.97 | -0.96 | -2.24 | +0.46 | +3.33 | -1.13 | 14 | 10 |
| 23 | LV | 12 | +2.80 | -8.71 | -0.87 | +2.41 | +0.35 | -2.09 | 18 | 14 |
| 24 | BAL | 12 | -0.39 | -5.61 | -3.61 | -1.49 | -1.89 | -2.76 | 10 | 17 |
| 25 | NO | 11 | -2.92 | -2.68 | -4.00 | -0.52 | -5.00 | -2.94 | 11 | 20 |
| 26 | PHI | 11 | -5.33 | -2.51 | -0.87 | -3.18 | +1.84 | -3.07 | 6 | 11 |
| 27 | ATL | 11 | -4.13 | -4.37 | -4.00 | -0.52 | -5.00 | -4.06 | 11 | 23 |
| 28 | IND | 12 | -3.34 | -7.32 | -0.87 | -1.98 | -4.87 | -4.91 | 9 | 21 |
| 29 | MIA | 11 | -10.29 | -2.17 | -3.61 | +0.02 | -0.60 | -4.99 | 12 | 14 |
| 30 | TEN | 11 | -3.86 | -11.31 | -3.06 | +0.02 | -0.60 | -6.03 | 12 | 14 |
| 31 | LAC | 11 | -9.08 | -6.91 | -3.61 | +1.61 | -5.00 | -6.79 | 15 | 22 |
| 32 | ARI | 12 | -7.39 | -10.26 | -2.09 | -1.49 | -1.14 | -7.15 | 10 | 16 |

## Top / bottom overall

**Top 5:** JAX +9.26, SF +7.35, KC +7.14, BUF +6.54, CIN +6.41

**Bottom 5:** ARI -7.15, LAC -6.79, TEN -6.03, MIA -4.99, IND -4.91

## Offense

**Top 5:** DAL +12.00, SF +12.00, BUF +10.73, JAX +10.46, DET +10.33

**Bottom 5:** MIA -10.29, LAC -9.08, ARI -7.39, CLE -6.00, PHI -5.33

## Defense

**Top 5:** JAX +12.00, KC +12.00, MIN +12.00, SEA +11.02, LAR +10.17

**Bottom 5:** TEN -11.31, DAL -10.42, ARI -10.26, LV -8.71, IND -7.32

## Special teams

**Top 5:** MIN +0.87, BUF -0.87, CAR -0.87, CIN -0.87, CLE -0.87

**Bottom 5:** SF -4.00, PIT -4.00, NO -4.00, NE -4.00, LAR -4.00

## Takeaways

**Top 5:** TB +5.00, GB +4.81, MIN +4.81, WSH +4.28, CAR +3.75

**Bottom 5:** PHI -3.18, IND -1.98, DAL -1.49, BAL -1.49, ARI -1.49

## Giveaways

**Top 5:** HOU +5.00, KC +5.00, DET +4.28, WSH +4.28, JAX +3.47

**Bottom 5:** NO -5.00, NE -5.00, LAC -5.00, CHI -5.00, ATL -5.00

## Notes

- O/D PPG from `nfl-2026.json` scored finals. ST from `ytd-st-2026.json` (ESPN).
- Takeaways and giveaways from each scored final's ESPN summary. Giveaways = interceptions thrown + fumbles lost. Takeaways = the opponent's giveaways (defensive INTs + fumbles recovered).
- 0 FGA → FG% treated as 2025 league mean (neutral).
- Desk `currentRating` uses these five pillars (app.js), same weights as the 2025 prior.
- Files: `data/ytd-rankings-2026.json`, `data/ytd-rankings-2026.md`, `data/ytd-st-2026.json`, `data/_ytd-to-raw-2026.json`.

