# NFL Scout YTD rankings — 2026 (same scale as 2025 O/D/ST/TAKE/GIVE)

Pulled: **Dec 8, 2026, 11:29 AM ET** · Scored games: **193** (W1 all 16 + W2 all 16 + W3 all 16 + W4 all 16 + W5 all 15 + W6 all 14 + W7 all 14 + W8 all 14 + W9 all 15 + W10 all 14 + W11 all 13 + W12 all 16 + W13 all 14).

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
| 1 | JAX | 12 | +7.95 | +10.82 | -3.30 | +1.93 | +1.10 | +7.47 | 17 | 13 |
| 2 | SF | 12 | +12.00 | +5.86 | -4.00 | +3.39 | +1.10 | +7.21 | 20 | 13 |
| 3 | KC | 12 | +3.66 | +12.00 | -3.30 | +0.95 | +4.08 | +6.57 | 15 | 9 |
| 4 | BUF | 12 | +10.04 | +6.17 | -0.87 | +0.95 | -3.38 | +5.91 | 15 | 19 |
| 5 | CHI | 12 | +7.34 | +6.64 | -2.24 | +3.39 | -4.12 | +5.10 | 20 | 20 |
| 6 | CIN | 12 | +7.21 | +5.09 | -0.87 | +0.46 | +1.84 | +5.01 | 14 | 12 |
| 7 | DET | 12 | +9.18 | +1.98 | -0.87 | -0.52 | +4.82 | +4.87 | 12 | 8 |
| 8 | SEA | 12 | +0.96 | +12.00 | -0.87 | +1.93 | -2.63 | +4.81 | 17 | 18 |
| 9 | LAR | 12 | +1.94 | +10.36 | -4.00 | +1.93 | -1.14 | +4.67 | 17 | 16 |
| 10 | MIN | 12 | -2.97 | +12.00 | +0.87 | +3.88 | +1.10 | +3.95 | 21 | 13 |
| 11 | PIT | 12 | -1.74 | +10.51 | -4.00 | +2.41 | +3.33 | +3.90 | 18 | 10 |
| 12 | HOU | 12 | +3.29 | +4.00 | -2.24 | -1.01 | +5.00 | +3.32 | 11 | 7 |
| 13 | DEN | 12 | +1.69 | +5.71 | -4.00 | +0.46 | +2.59 | +3.13 | 14 | 11 |
| 14 | TB | 12 | -0.64 | +3.84 | -0.87 | +5.00 | -2.63 | +1.27 | 24 | 18 |
| 15 | GB | 12 | +0.47 | +2.60 | -2.44 | +5.00 | -3.38 | +1.08 | 24 | 19 |
| 16 | NYG | 12 | +1.82 | +1.05 | -0.87 | +1.44 | -2.63 | +0.87 | 16 | 18 |
| 17 | CLE | 12 | -4.93 | +5.86 | -0.87 | +0.95 | +0.35 | +0.45 | 15 | 14 |
| 18 | NE | 12 | +1.69 | +1.21 | -4.00 | +0.46 | -4.87 | +0.45 | 14 | 21 |
| 19 | WSH | 12 | -0.39 | -0.50 | -3.30 | +3.39 | +4.08 | +0.34 | 20 | 9 |
| 20 | CAR | 12 | +5.01 | -5.46 | -0.87 | +3.39 | +0.35 | +0.10 | 20 | 14 |
| 21 | DAL | 13 | +10.70 | -11.38 | -3.85 | -1.87 | +0.47 | -0.44 | 10 | 15 |
| 22 | NYJ | 12 | -2.97 | -0.96 | -2.24 | +0.46 | +3.33 | -1.13 | 14 | 10 |
| 23 | LV | 12 | +2.80 | -8.71 | -0.87 | +2.41 | +0.35 | -2.09 | 18 | 14 |
| 24 | BAL | 12 | -0.39 | -5.61 | -3.61 | -1.49 | -1.89 | -2.76 | 10 | 17 |
| 25 | PHI | 12 | -2.97 | -4.68 | -0.87 | -1.98 | +0.35 | -3.09 | 9 | 14 |
| 26 | NO | 12 | -2.97 | -3.91 | -4.00 | -0.52 | -5.00 | -3.43 | 12 | 23 |
| 27 | ATL | 12 | -5.06 | -3.44 | -4.00 | -1.01 | -5.00 | -4.09 | 11 | 25 |
| 28 | IND | 12 | -3.34 | -7.32 | -0.87 | -1.98 | -4.87 | -4.91 | 9 | 21 |
| 29 | TEN | 12 | -2.97 | -9.80 | -3.06 | -0.03 | +0.35 | -4.98 | 13 | 14 |
| 30 | MIA | 12 | -10.94 | -4.68 | -3.61 | -0.52 | +0.35 | -6.14 | 12 | 14 |
| 31 | LAC | 12 | -9.60 | -5.77 | -3.61 | +1.93 | -5.00 | -6.52 | 17 | 24 |
| 32 | ARI | 13 | -4.93 | -11.53 | -2.09 | -0.52 | -2.29 | -6.76 | 13 | 19 |

## Top / bottom overall

**Top 5:** JAX +7.47, SF +7.21, KC +6.57, BUF +5.91, CHI +5.10

**Bottom 5:** ARI -6.76, LAC -6.52, MIA -6.14, TEN -4.98, IND -4.91

## Offense

**Top 5:** SF +12.00, DAL +10.70, BUF +10.04, DET +9.18, JAX +7.95

**Bottom 5:** MIA -10.94, LAC -9.60, ATL -5.06, CLE -4.93, ARI -4.93

## Defense

**Top 5:** KC +12.00, MIN +12.00, SEA +12.00, JAX +10.82, PIT +10.51

**Bottom 5:** ARI -11.53, DAL -11.38, TEN -9.80, LV -8.71, IND -7.32

## Special teams

**Top 5:** MIN +0.87, BUF -0.87, CAR -0.87, CIN -0.87, CLE -0.87

**Bottom 5:** SF -4.00, PIT -4.00, NO -4.00, NE -4.00, LAR -4.00

## Takeaways

**Top 5:** GB +5.00, TB +5.00, MIN +3.88, CAR +3.39, CHI +3.39

**Bottom 5:** PHI -1.98, IND -1.98, DAL -1.87, BAL -1.49, HOU -1.01

## Giveaways

**Top 5:** HOU +5.00, DET +4.82, KC +4.08, WSH +4.08, NYJ +3.33

**Bottom 5:** NO -5.00, LAC -5.00, ATL -5.00, NE -4.87, IND -4.87

## Notes

- O/D PPG from `nfl-2026.json` scored finals. ST from `ytd-st-2026.json` (ESPN).
- Takeaways and giveaways from each scored final's ESPN summary. Giveaways = interceptions thrown + fumbles lost. Takeaways = the opponent's giveaways (defensive INTs + fumbles recovered).
- 0 FGA → FG% treated as 2025 league mean (neutral).
- Desk `currentRating` uses these five pillars (app.js), same weights as the 2025 prior.
- Files: `data/ytd-rankings-2026.json`, `data/ytd-rankings-2026.md`, `data/ytd-st-2026.json`, `data/_ytd-to-raw-2026.json`.

