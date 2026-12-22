# NFL Scout YTD rankings — 2026 (same scale as 2025 O/D/ST/TAKE/GIVE)

Pulled: **Dec 22, 2026, 11:22 AM ET** · Scored games: **224** (W1 all 16 + W2 all 16 + W3 all 16 + W4 all 16 + W5 all 15 + W6 all 14 + W7 all 14 + W8 all 14 + W9 all 15 + W10 all 14 + W11 all 13 + W12 all 16 + W13 all 14 + W14 all 15 + W15 all 16).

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
| 1 | SF | 14 | +12.00 | +6.92 | -4.00 | +3.67 | +1.20 | +7.66 | 24 | 15 |
| 2 | JAX | 14 | +6.64 | +12.00 | -3.30 | +2.41 | +0.56 | +7.39 | 21 | 16 |
| 3 | KC | 14 | +2.64 | +12.00 | -3.30 | +0.74 | +3.12 | +6.04 | 17 | 12 |
| 4 | SEA | 14 | +2.74 | +12.00 | -0.87 | +2.00 | -0.71 | +5.75 | 20 | 18 |
| 5 | BUF | 14 | +11.68 | +2.94 | -0.87 | -0.10 | -3.27 | +5.23 | 15 | 22 |
| 6 | DET | 14 | +9.27 | +1.61 | -0.87 | -0.52 | +5.00 | +4.78 | 14 | 8 |
| 7 | CHI | 14 | +7.58 | +4.40 | -2.24 | +2.41 | -2.63 | +4.44 | 21 | 21 |
| 8 | LAR | 14 | +1.38 | +8.52 | -4.00 | +1.16 | -0.71 | +3.73 | 18 | 18 |
| 9 | CIN | 14 | +6.74 | +2.01 | -0.87 | +0.74 | +1.84 | +3.65 | 17 | 14 |
| 10 | MIN | 14 | -3.67 | +12.00 | +0.87 | +3.25 | -0.71 | +3.40 | 23 | 18 |
| 11 | DEN | 14 | +2.53 | +4.27 | -4.00 | -0.10 | +1.84 | +2.76 | 15 | 14 |
| 12 | PIT | 14 | -3.88 | +9.98 | -4.00 | +2.41 | +2.48 | +2.75 | 21 | 13 |
| 13 | HOU | 14 | +1.17 | +4.66 | -2.24 | -1.35 | +3.76 | +2.57 | 12 | 11 |
| 14 | CAR | 14 | +9.79 | -5.70 | -0.87 | +3.25 | +1.84 | +2.04 | 23 | 14 |
| 15 | GB | 14 | +2.53 | +2.27 | -2.44 | +4.51 | -1.35 | +1.97 | 26 | 19 |
| 16 | NE | 14 | +0.12 | +3.34 | -4.00 | +0.74 | -4.55 | +0.72 | 17 | 24 |
| 17 | CLE | 14 | -4.72 | +6.79 | -0.87 | -0.10 | -0.71 | +0.68 | 15 | 18 |
| 18 | WSH | 14 | -0.52 | +0.41 | -3.30 | +3.25 | +3.12 | +0.51 | 23 | 12 |
| 19 | TB | 14 | +0.33 | +1.08 | -0.87 | +5.00 | -4.55 | +0.33 | 28 | 24 |
| 20 | NYG | 14 | +0.12 | +0.41 | -0.87 | +1.58 | -1.99 | +0.05 | 19 | 20 |
| 21 | NYJ | 14 | -1.25 | +0.41 | -2.24 | +1.16 | +2.48 | +0.02 | 18 | 13 |
| 22 | DAL | 14 | +10.00 | -11.42 | -3.85 | -2.19 | +0.56 | -0.74 | 10 | 16 |
| 23 | BAL | 14 | -0.30 | -4.64 | -3.61 | -0.94 | -2.63 | -2.40 | 13 | 21 |
| 24 | LV | 14 | +2.74 | -10.75 | -0.87 | +2.41 | +1.20 | -2.79 | 21 | 15 |
| 25 | IND | 14 | -3.25 | -2.64 | -0.87 | -1.77 | -3.91 | -2.93 | 11 | 23 |
| 26 | NO | 14 | -0.20 | -6.63 | -4.00 | +0.74 | -5.00 | -3.32 | 17 | 26 |
| 27 | ATL | 14 | -5.35 | -3.04 | -4.00 | -0.10 | -5.00 | -3.99 | 15 | 27 |
| 28 | TEN | 14 | -2.62 | -8.09 | -3.06 | -0.52 | +1.84 | -4.04 | 14 | 14 |
| 29 | PHI | 14 | -5.46 | -4.64 | -0.87 | -2.19 | -0.08 | -4.11 | 10 | 17 |
| 30 | LAC | 14 | -6.40 | -5.17 | -3.61 | +1.58 | -5.00 | -5.08 | 19 | 27 |
| 31 | MIA | 14 | -10.93 | -5.30 | -3.61 | -0.94 | +1.84 | -6.22 | 13 | 14 |
| 32 | ARI | 14 | -5.46 | -12.00 | -2.09 | +0.32 | -3.27 | -7.20 | 16 | 22 |

## Top / bottom overall

**Top 5:** SF +7.66, JAX +7.39, KC +6.04, SEA +5.75, BUF +5.23

**Bottom 5:** ARI -7.20, MIA -6.22, LAC -5.08, PHI -4.11, TEN -4.04

## Offense

**Top 5:** SF +12.00, BUF +11.68, DAL +10.00, CAR +9.79, DET +9.27

**Bottom 5:** MIA -10.93, LAC -6.40, PHI -5.46, ARI -5.46, ATL -5.35

## Defense

**Top 5:** JAX +12.00, KC +12.00, MIN +12.00, SEA +12.00, PIT +9.98

**Bottom 5:** ARI -12.00, DAL -11.42, LV -10.75, TEN -8.09, NO -6.63

## Special teams

**Top 5:** MIN +0.87, BUF -0.87, CAR -0.87, CIN -0.87, CLE -0.87

**Bottom 5:** SF -4.00, PIT -4.00, NO -4.00, NE -4.00, LAR -4.00

## Takeaways

**Top 5:** TB +5.00, GB +4.51, SF +3.67, CAR +3.25, MIN +3.25

**Bottom 5:** PHI -2.19, DAL -2.19, IND -1.77, HOU -1.35, MIA -0.94

## Giveaways

**Top 5:** DET +5.00, HOU +3.76, KC +3.12, WSH +3.12, NYJ +2.48

**Bottom 5:** NO -5.00, LAC -5.00, ATL -5.00, TB -4.55, NE -4.55

## Notes

- O/D PPG from `nfl-2026.json` scored finals. ST from `ytd-st-2026.json` (ESPN).
- Takeaways and giveaways from each scored final's ESPN summary. Giveaways = interceptions thrown + fumbles lost. Takeaways = the opponent's giveaways (defensive INTs + fumbles recovered).
- 0 FGA → FG% treated as 2025 league mean (neutral).
- Desk `currentRating` uses these five pillars (app.js), same weights as the 2025 prior.
- Files: `data/ytd-rankings-2026.json`, `data/ytd-rankings-2026.md`, `data/ytd-st-2026.json`, `data/_ytd-to-raw-2026.json`.

