#!/usr/bin/env python3
"""Prepend W12 entries to postmortem + injury-valuation learning logs (idempotent)."""
import json
PUB='/workspace/nfl-scout-desk-publish/data'; W='/workspace/nfl-postmortem-w12'
S=json.load(open(f'{W}/w12_summary.json')); A=json.load(open(f'{W}/w12_abl.json'))
J=json.load(open(f'{PUB}/postmortem/weeks/2026-W12.json')); w=J['summary']['shadow']['w12']; c=J['summary']['shadow']['cumulative_w5_w12']
pm=f"""## 2026-W12 (complete — MNF settled) — 2026-12-01

**Headline:** Model MAE **{S['M']:.2f}** (n=16; official rounded {S['O']:.2f}) vs market MAE **{S['K']:.2f}**. Lost to the close by {S['M']-S['K']:.2f} and won **{S['beat']}/16** head-to-head; on the 15 locked games {S['M15']:.2f} vs {S['K15']:.2f}. Model ATS at close {S['ats']}. Signed bias in the home frame {S['SIGN16']:+.2f} (market {S['MSIGN16']:+.2f}); home teams 8–8. Fav-frame overprojection **{S['FAV16']:+.2f}** (locked 15 {A['fav_overproj_w12']:+.2f} vs market {A['mkt_fav_overproj_w12']:+.2f}).
- Best: SEA@SF **0.34** (gap +4.2 confirmed), WSH@ARI 2.24 (ARI 6 TO), NO@CIN 3.22, ATL@MIN 3.62 (gap +3.9 confirmed), GB@LAR 4.10 (gap +6.4 confirmed).
- Worst: CAR@TB **22.98** (MNF, agreement game), DEN@PIT 19.94 (no lock; beat the close by 6.6), NE@LAC 18.11 (beat the close), PHI@DAL 11.10 (DAL −10 lost outright), BAL@HOU 9.94 (gap +6.4 falsified).
- **DEN@PIT had no lock** (Black Friday fell between the Wed and Sunday freezes). Graded on bs-line-history v6; left out of the ablation.
- **Eighth blind test:** old standing shrink lost again (8.07 vs 7.59; net +2.5 against). Fit-best grid 1.0/0 (7.00) and whole-model 0.6× (7.10) both won blind, first time.
- **Injury layer:** 8/15 (7.59 with vs 7.68 without); neither W11 rule fired. Pool W2–W12 78/160.
- **Backup QBs:** model 3–1 ATS in |gap|≥3 backup-QB games (3/10 overall). BAL and PHI IR-QB terms on experienced backups hurt for the second straight week (4/4).
- **HFA:** home margin +0.28 at n=154; up to Emerging, backtest needed.
- **Shadow (post-window, scratch-graded W12):** W12 {w['mae_shadow']} vs official {w['mae_official']}; W5–W12 {c['mae_shadow']} vs {c['mae_official']} (ATS {c['ats_shadow']} vs {c['ats_official']}). KEEP TESTING.
- **Closes:** DK pickcenter post-final, identical to pull_closes.mjs --week 12; repo closes/2026-w12.json waits for the Tuesday fold.
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W11) | Now | Label |
|---|---|---|---|
| Team-rating shrink (standing pick) | Third blind loss; net +2.0 against | Fourth blind loss; net +2.5 against | Insufficient evidence |
| Spread compression (fit-best) | Lost W11 blind | Won W12 blind | Insufficient evidence |
| pff_ytd | W11 prefers 1.0 | W12 prefers 0; weekly 5–3 for dropping | Insufficient evidence |
| Extreme \\|gap\\|≥8 | Strong (3/17) | 3/18 | **Strong signal** |
| Mid-gap (3–8) | 32/66 | 37/76 | Insufficient evidence |
| Backup-QB disagreement games | Emerging (0/6) | 3/10 | Emerging signal (weakened) |
| IR-QB term on experienced backup | — | BAL, PHI 4/4 hurt | Emerging signal (new) |
| Injury layer | Emerging (decrease candidate) | 8/15; pool 78/160 | Emerging signal (Sandmoney 0.5×) |
| Stacked injury clusters | 18/42 | 21/46 | Emerging signal |
| HFA 2.0 | Insufficient (+0.40, n=139) | +0.28, n=154 | Emerging signal (up) |
| Q = 0.35 | 66% | 65% (W6–W12) | Emerging signal |
| Doubtful = 1.0 | 29/29 | 32/32 | Emerging signal |
| DVOA blend shadow | KEEP TESTING | W5–W12 {c['mae_shadow']} vs {c['mae_official']} | KEEP TESTING |
| Lock coverage | — | DEN@PIT unfrozen | Strong (process) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Spread compression / pff_ytd 0:** Emerging if the fit-best variant wins blind in W13 and W14 too; dropped after two more blind losses.
- **IR-QB decay:** confirm if a replay of IR-QB games with ≥2 backup starts shows a decayed term beats live by ≥0.3/game; falsify if the next three such games go the term's way.
- **HFA:** promote a cut to a Brett decision only if the 2021–25 backtest prefers ≤1.5.
- **Injury 0.5×:** unchanged from W11 (replay or W13 blind ≥0.1 better; drop if W13 helps ≥60%).

"""
iv=f"""## 2026-W12 — 2026-12-01

**Games with injury stack at lock:** 15/16 (11-25b Wed/Thanksgiving; 11-28a Sunday at the Sun 7:55 AM re-stamp; 11-29a SNF; 11-30a MNF). **DEN@PIT had no lock**, so it is not graded here. Non-zero term in all 15. The term reduced error in **{A['inj_w12']['helped']}** of 15 live and **{A['w12_helped_shrunk']}** under the shrunk base. W12 MAE with injury {A['base_w12']:.2f}, without {A['w12drop']['injury']:.2f}, 0.5× {A['injury_scale']['x0.5']['w12']:.2f}. W2–W12 pool (n={A['n_pool']}): live {A['base_pool']:.3f} with vs {A['drop']['injury']:.3f} without ({A['inj_pool']['helped']}/{A['inj_pool']['n']} helped, 49%); 0.5× {A['half']['injury']:.3f}. Neither W11 rule fired: not ≥60% (so the 0.5× idea stays), and 0.5× did not beat live by 0.1 (so it isn't confirmed either).

### Findings
- **IR-QB terms on experienced backups hurt again (4/4 over W11–W12).** BAL@HOU: BAL term (Lamar IR 1.5 cap + Madubuike OUT + Hawkins OUT) netted +2.16 toward HOU; Brissett (third straight start) covered +6.5 and lost by 3; hurt 2.16. PHI@DAL: PHI term (Hurts IR 0.76 + Baun IR) netted +1.40 toward DAL; Milton won 39–38 as a 9.5-pt dog; hurt 1.40. Both teams covered in W11 too (terms hurt 2.81 and 2.65). **Emerging signal** that IR terms should decay toward what the backup has shown; it is two teams, so no QB1 baseline change.
- **Fresh QB1 OUTs priced about right.** SEA@SF: Purdy OUT 1.5 plus SF IR cluster netted −2.93 and helped 2.25 (SF still won by 3 with Mac Jones). NE@LAC: Herbert OUT 1.5 vs Maye OUT 1.5 netted −1.73 toward NE and helped 1.73 (NE won by 25). ARI Beck OUT (manual 0.45) helped 0.78.
- **Backup sides vs close: 4/5** (PHI, BAL, NYG, SF covered; ARI didn't). NE@LAC (both backups), MIA and MIN (no live QB term) excluded. **W3–W12: 17/32.** Model ATS in backup-QB games with |gap|≥3: **3–1** (cumulative 3/10).
- **Clusters:** MIA's IDL cluster (Sieler, Biggers, Grant, Phillips IR) + Achane helped 1.71 in NYJ@MIA. CAR's CB cluster (Evans, Horn IR; Okereke OUT) pushed CAR@TB 1.28 toward TB and CAR won by 18. Big terms ≥1.5: 3/4 this week, pool **{A['inj_pool_big_helped']}** (46%).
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

"""
for path,entry,anchor in [(f'{PUB}/postmortem/cumulative/learning-log.md',pm,'## 2026-W11'),(f'{PUB}/injury-valuation/cumulative/learning-log.md',iv,'## 2026-W11')]:
    s=open(path).read()
    if '## 2026-W12' in s: print('already',path); continue
    i=s.index(anchor); s=s[:i]+entry+s[i:]; open(path,'w').write(s); print('wrote',path)
