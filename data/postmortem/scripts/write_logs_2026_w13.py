#!/usr/bin/env python3
"""Prepend W13 entries to postmortem + injury-valuation learning logs (idempotent). Adapted from write_logs_2026_w12.py."""
import json, os
PUB=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W='/workspace/nfl-postmortem-w13'
S=json.load(open(f'{W}/w13_summary.json')); A=json.load(open(f'{W}/w13_abl.json'))
J=json.load(open(f'{PUB}/postmortem/weeks/2026-W13.json')); w=J['summary']['shadow']['w13']; c=J['summary']['shadow']['cumulative_w5_w13']
PSt=A['postlock_sensitivity_w13']
pm=f"""## 2026-W13 (complete — MNF settled) — 2026-12-08

**Headline:** Model MAE **{S['M']:.2f}** (n=14, all locked; official rounded {S['O']:.2f}) vs market MAE **{S['K']:.2f}**. Lost to the close by {S['M']-S['K']:.2f} and won **{S['beat']}/14** head-to-head. Model ATS at close {S['ats']}. Signed bias in the home frame {S['SIGN']:+.2f} (market {S['MSIGN']:+.2f}); home teams 10–4. Fav-frame overprojection **{S['FAV']:+.2f}** (market {S['MFAV']:+.2f}).
- Best: HOU@PIT **0.04** (SNF; gap +5.5 confirmed), SF@NYG 3.27, DET@ATL 3.32, PHI@ARI 5.02, LAC@TB 5.77 (right side, too big).
- Worst: CIN@CLE **25.73** (CIN −8.5 lost outright 10–27), JAX@CHI 22.94 (gap 7.9 falsified; JAX 4 TO), DAL@SEA 18.55 (MNF; SEA won by 26, DAL 3 TO; beat the close), WSH@TEN 15.30 (WSH −8.5 lost outright), MIA@DEN 13.40 (DEN won by 31; beat the close).
- **All 14 games locked** (TNF, Sunday 11, SNF, MNF). But six Sunday locks (7:49 AM, injuries 12-05a) differ from the 10:59 AM pre-kick line-history snapshot; official changed for PHI@ARI (4→4.5) and SF@NYG (6.5→7.5). Graded on the lock files. Sensitivity: {PSt['lock_mae']} vs {PSt['postlock_mae']}.
- **Ninth blind test:** old standing shrink won blind (9.917 vs 10.62), first time in five weeks. Fit-best grid 1.0/0 (10.211) and whole-model 0.6× ({A['whole_w13']['0.6']}) also beat live; 0.6× second straight blind win.
- **Injury layer:** 8/14 ({A['base_w13']:.2f} with vs {A['w13drop']['injury']:.2f} without); neither rule fired. Pool W2–W13 {A['inj_pool']['helped']}/{A['inj_pool']['n']}.
- **QB-absence terms:** NE Maye OUT (DeVito) hurt 3.28 in BUF@NE; LAC Herbert Q (played) hurt 2.85 in LAC@TB. Follows BAL/PHI 4/4 in W11–W12.
- **HFA:** home 10–4, W2–W13 home margin +{A['home_margin_nonneutral']['mean']} (n={A['home_margin_nonneutral']['n']}); back to Insufficient.
- **Shadow (post-window):** W13 {w['mae_shadow']} vs official {w['mae_official']}; W5–W13 {c['mae_shadow']} vs {c['mae_official']} (ATS {c['ats_shadow']} vs {c['ats_official']}). KEEP TESTING.
- **Tickets:** DET −5 W (CLV +1.5), WSH −3.5 L (CLV 0); advised ledger only, placement unconfirmed.
- **No numeric weight edits.**

### Belief deltas
| Feature | Prior (W12) | Now | Label |
|---|---|---|---|
| Team-rating shrink (standing pick) | Fourth blind loss; net +2.5 against | Won W13 blind; net +1.8 against | Insufficient evidence |
| Spread compression (fit-best 0.6×) | Won W12 blind | Second straight blind win | Emerging signal (up) |
| pff_ytd | W12 prefers 0; 5–3 for dropping | W13 prefers 0; 6–3 | Emerging signal (decrease) |
| Extreme \\|gap\\|≥8 | 3/18 | No W13 game; 3/18 | **Strong signal** |
| Mid-gap (3–8) | 37/76 | 37/81 | Insufficient evidence |
| QB-absence term with experienced backup | BAL, PHI 4/4 hurt | + NE (DeVito), LAC (Herbert Q played) | Emerging signal |
| Injury layer | 8/15; pool 78/160 | 8/14; pool {A['inj_pool']['helped']}/{A['inj_pool']['n']} | Emerging signal (Sandmoney 0.5×) |
| Stacked injury clusters | 21/46 | {A['inj_pool_big_helped']} | Emerging signal |
| HFA 2.0 | Emerging (+0.28, n=154) | +{A['home_margin_nonneutral']['mean']}, n={A['home_margin_nonneutral']['n']} | Insufficient evidence (down) |
| Q = 0.35 | 65% (W6–W12) | W13 75%; W6–W13 67% | Emerging signal (lean over-priced) |
| Doubtful = 1.0 | 32/32 | 35/35 | Emerging signal |
| DVOA blend shadow | KEEP TESTING | W13 9.5 vs 10.68; W5–W13 {c['mae_shadow']} vs {c['mae_official']} | KEEP TESTING |
| Lock snapshot | DEN@PIT unfrozen | All locked; 6 Sunday locks older than 10:59 AM snapshot | Strong (process) |
| Numeric weights / baselines | No edits | **No edits** | Strong (process) |

### What would change minds
- **Spread compression / pff_ytd 0:** Emerging now (two straight blind wins for 0.6×). Needs the 2021–25 backtest before any Brett decision.
- **QB-absence decay:** confirm if a replay of QB-out games with ≥2 backup starts shows a decayed term beats live by ≥0.3/game.
- **HFA:** the first half of the W11 rule (home margin below +1.0 at n≥150) still holds (+0.78 at n=168), but the W13 home 10–4 week and the blind W13 preference for 2.0 cut the priority back to Insufficient; the backtest is still the other half.
- **Injury 0.5×:** unchanged (neither rule fired in W12 or W13).

"""
iv=f"""## 2026-W13 — 2026-12-08

**Games with injury stack at lock:** 14/14 (TNF 12-02b; Sunday 12-05a at the Sun 7:49 AM lock; SNF 12-06b; MNF 12-07a). The term reduced error in **{A['inj_w13']['helped']}** of 14 live and **{A['w13_helped_shrunk']}** under the shrunk base. W13 MAE with injury {A['base_w13']:.2f}, without {A['w13drop']['injury']:.2f}, 0.5× {A['injury_scale']['x0.5']['w13']:.2f}. W2–W13 pool (n={A['n_pool']}): live {A['base_pool']} with vs {A['drop']['injury']} without ({A['inj_pool']['helped']}/{A['inj_pool']['n']} helped, 49%); 0.5× {A['half']['injury']}. Neither W11 rule fired.

### Findings
- **QB-absence terms on replacements with prior starts hurt again.** BUF@NE: NE term −4.44 (Maye OUT 1.5 + A.J. Brown IR + CBs), net −3.28 toward BUF; NE won 26–24 with DeVito (started W10, W12); hurt 3.28. LAC@TB: LAC term −4.64 incl. Herbert Q manual 0.85; Herbert played; TB won by 8, but the term (with a big rating) made B$ TB −13.77 vs close −6; hurt 2.85. Adds to BAL/PHI IR-QB terms (4/4 W11–W12). **Emerging signal**: decay QB-absence terms by backup track record and by Q play probability.
- **Other backup-QB games:** NO Rattler (Shough OUT 1.0) lost 33–20, term +0.70 toward NO hurt 0.70; NYG McCarthy (Dart IR 0.5) lost 33–23, +0.79 hurt 0.79; PHI Milton (Hurts IR) lost 39–38, net +0.08 neutral; ARI Slovis (Beck OUT) won 39–38, neutral. PIT Rudolph (no QB row) won 13–10, HOU-side term +2.30 helped 2.30.
- **Backup sides vs close: 3/4** (NE, ARI, PIT yes; NO no). W3–W13 20/36.
- **Non-QB clusters:** MIA IDL cluster (+ Achane IR) helped 2.84 in MIA@DEN; HOU Hunter OUT / RT helped 2.30; CAR CB/RT IR cluster helped 1.16. Big terms ≥1.5: 2/4 this week; pool **{A['inj_pool_big_helped']}** (46%).
- **Q designations (0.35):** non-OL Q rows with impact ≥0.2 showed box stats in **40/53 (75%)**; many Sunday Qs cleared in the 12-06a pull after the lock. W6–W13 **175/262 (67%)** vs 65% implied. Lean over-priced; snaps needed.
- **Doubtful = 1.0:** 3/3 no stats (Deablo ATL, Tracy NYG, Bigsby PHI). **35/35** (W4, W6–W13). Keep.
- **Home 10–4** this week (mean +6.29): home sweep-ish week, the opposite of W12.
- **Late pull after the lock, sixth straight week:** 12-06a (10:10 AM) after the 7:49 AM Sunday lock; the 10:59 AM line-history snapshot moved raw B$ in 6 Sunday games and official in 2 (PHI@ARI, SF@NYG).

### Positional baselines
- **No `historical_adjustments` written.** The QB-absence pattern (6 team-games, several teams) is about replacement quality and Q probability, not a position baseline; the layer-level evidence ({A['inj_pool']['helped']}/{A['inj_pool']['n']}) is a team-term scale question for Sandmoney. `positional-values.json` got only a `last_postmortem_review` stamp.

### Process recommendations (not weight edits)
1. One written rule for which Sunday snapshot is the official lock; re-freeze after the late-morning pull when a priced row flips (six weeks running).
2. Align the shadow source with the lock snapshot (PHI@ARI, SF@NYG differ).
3. Sandmoney: QB-absence term decay by backup track record / Q probability; injury team term at 0.5×.

### What would confirm/falsify
- **QB-absence decay:** confirmed if the replay beats live by ≥0.3/game on QB-out games with ≥2 backup starts; falsified if the next three such games go the term's way.
- **0.5× team term:** confirmed if the 2021–25 replay beats live by ≥0.1/game; dropped if a week helps ≥60% live.
- **Q 0.35 too high:** >75% pooled play rate at n≥230 (now 175/262 = 67%).

"""
for path,entry,anchor in [(f'{PUB}/postmortem/cumulative/learning-log.md',pm,'## 2026-W12'),(f'{PUB}/injury-valuation/cumulative/learning-log.md',iv,'## 2026-W12')]:
    s=open(path).read()
    if '## 2026-W13' in s: print('already',path); continue
    i=s.index(anchor); s=s[:i]+entry+s[i:]; open(path,'w').write(s); print('wrote',path)
