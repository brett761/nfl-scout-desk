# NFL Scout YTD rankings — 2026 (same scale as 2025 O/D/ST/TAKE/GIVE)

Pulled: **Dec 15, 2026, 11:25 AM ET** · Scored games: **208** (W1 all 16 + W2 all 16 + W3 all 16 + W4 all 16 + W5 all 15 + W6 all 14 + W7 all 14 + W8 all 14 + W9 all 15 + W10 all 14 + W11 all 13 + W12 all 16 + W13 all 14 + W14 all 15).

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
| 1 | JAX | 13 | +7.87 | +12.00 | -3.30 | +1.74 | +0.47 | +7.80 | 18 | 15 |
| 2 | SF | 13 | +11.94 | +7.08 | -4.00 | +3.54 | +1.84 | +7.77 | 22 | 13 |
| 3 | KC | 13 | +3.11 | +12.00 | -3.30 | +0.84 | +2.53 | +6.15 | 16 | 12 |
| 4 | SEA | 13 | +2.66 | +12.00 | -0.87 | +2.19 | -1.60 | +5.62 | 19 | 18 |
| 5 | BUF | 13 | +11.26 | +3.79 | -0.87 | +0.38 | -3.66 | +5.38 | 15 | 21 |
| 6 | CIN | 13 | +7.53 | +5.22 | -0.87 | +1.29 | +1.84 | +5.24 | 17 | 13 |
| 7 | CHI | 13 | +7.53 | +6.22 | -2.24 | +2.64 | -3.66 | +5.01 | 20 | 21 |
| 8 | DET | 13 | +9.45 | +1.78 | -0.87 | -0.97 | +5.00 | +4.88 | 12 | 8 |
| 9 | LAR | 13 | +0.62 | +9.08 | -4.00 | +1.29 | -1.60 | +3.55 | 17 | 18 |
| 10 | MIN | 13 | -4.14 | +12.00 | +0.87 | +3.99 | -0.22 | +3.34 | 23 | 16 |
| 11 | DEN | 13 | +1.75 | +5.50 | -4.00 | -0.07 | +2.53 | +3.02 | 14 | 12 |
| 12 | HOU | 13 | +2.66 | +3.93 | -2.24 | -1.42 | +5.00 | +3.01 | 11 | 8 |
| 13 | PIT | 13 | -3.12 | +9.22 | -4.00 | +2.64 | +3.22 | +2.87 | 20 | 11 |
| 14 | TB | 13 | +0.62 | +2.35 | -0.87 | +5.00 | -2.29 | +1.22 | 27 | 19 |
| 15 | CLE | 13 | -4.03 | +6.93 | -0.87 | +0.38 | +0.47 | +1.19 | 15 | 15 |
| 16 | CAR | 13 | +7.98 | -6.66 | -0.87 | +3.54 | +1.15 | +0.90 | 22 | 14 |
| 17 | GB | 13 | +2.09 | +0.06 | -2.44 | +5.00 | -2.29 | +0.86 | 26 | 19 |
| 18 | WSH | 13 | -0.40 | +0.21 | -3.30 | +3.09 | +4.60 | +0.65 | 21 | 9 |
| 19 | NE | 13 | +0.05 | +3.07 | -4.00 | +1.29 | -5.00 | +0.58 | 17 | 23 |
| 20 | DAL | 13 | +10.70 | -11.38 | -3.85 | -1.87 | +0.47 | -0.44 | 10 | 15 |
| 21 | NYG | 13 | +0.28 | -1.08 | -0.87 | +0.84 | -2.98 | -0.64 | 16 | 20 |
| 22 | NYJ | 13 | -2.78 | -0.94 | -2.24 | +0.38 | +3.91 | -0.98 | 15 | 10 |
| 23 | BAL | 13 | +0.73 | -6.52 | -3.61 | -1.42 | -2.98 | -2.81 | 11 | 20 |
| 24 | IND | 13 | -2.55 | -3.37 | -0.87 | -1.42 | -4.35 | -2.97 | 11 | 22 |
| 25 | LV | 13 | +2.09 | -10.53 | -0.87 | +2.19 | +1.15 | -2.98 | 19 | 14 |
| 26 | PHI | 13 | -5.27 | -4.80 | -0.87 | -1.87 | -0.22 | -4.09 | 10 | 16 |
| 27 | NO | 13 | -1.31 | -7.66 | -4.00 | -0.97 | -5.00 | -4.27 | 12 | 25 |
| 28 | ATL | 13 | -5.73 | -3.66 | -4.00 | -0.97 | -5.00 | -4.43 | 12 | 25 |
| 29 | TEN | 13 | -2.55 | -10.10 | -3.06 | -0.52 | +1.15 | -4.87 | 13 | 14 |
| 30 | LAC | 13 | -6.74 | -4.52 | -3.61 | +1.29 | -5.00 | -4.98 | 17 | 25 |
| 31 | MIA | 13 | -10.03 | -5.09 | -3.61 | -0.52 | +1.15 | -5.84 | 13 | 14 |
| 32 | ARI | 13 | -4.93 | -11.53 | -2.09 | -0.52 | -2.29 | -6.76 | 13 | 19 |

## Top / bottom overall

**Top 5:** JAX +7.80, SF +7.77, KC +6.15, SEA +5.62, BUF +5.38

**Bottom 5:** ARI -6.76, MIA -5.84, LAC -4.98, TEN -4.87, ATL -4.43

## Offense

**Top 5:** SF +11.94, BUF +11.26, DAL +10.70, DET +9.45, CAR +7.98

**Bottom 5:** MIA -10.03, LAC -6.74, ATL -5.73, PHI -5.27, ARI -4.93

## Defense

**Top 5:** JAX +12.00, KC +12.00, MIN +12.00, SEA +12.00, PIT +9.22

**Bottom 5:** ARI -11.53, DAL -11.38, LV -10.53, TEN -10.10, NO -7.66

## Special teams

**Top 5:** MIN +0.87, BUF -0.87, CAR -0.87, CIN -0.87, CLE -0.87

**Bottom 5:** SF -4.00, PIT -4.00, NO -4.00, NE -4.00, LAR -4.00

## Takeaways

**Top 5:** GB +5.00, TB +5.00, MIN +3.99, CAR +3.54, SF +3.54

**Bottom 5:** PHI -1.87, DAL -1.87, IND -1.42, HOU -1.42, BAL -1.42

## Giveaways

**Top 5:** DET +5.00, HOU +5.00, WSH +4.60, NYJ +3.91, PIT +3.22

**Bottom 5:** NO -5.00, NE -5.00, LAC -5.00, ATL -5.00, IND -4.35

## Notes

- O/D PPG from `nfl-2026.json` scored finals. ST from `ytd-st-2026.json` (ESPN).
- Takeaways and giveaways from each scored final's ESPN summary. Giveaways = interceptions thrown + fumbles lost. Takeaways = the opponent's giveaways (defensive INTs + fumbles recovered).
- 0 FGA → FG% treated as 2025 league mean (neutral).
- Desk `currentRating` uses these five pillars (app.js), same weights as the 2025 prior.
- Files: `data/ytd-rankings-2026.json`, `data/ytd-rankings-2026.md`, `data/ytd-st-2026.json`, `data/_ytd-to-raw-2026.json`.

