#!/usr/bin/env python3
"""Write 2026-W15.md (A-K format) from 2026-W15.json and w15_summary.json."""
import json, os

PUB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = '/workspace/nfl-postmortem-w15'
D = json.load(open(f'{PUB}/postmortem/weeks/2026-W15.json'))
S = json.load(open(f'{W}/w15_summary.json'))
A = D['ablation']
rows = D['rows']
sw = D['shadow_vs_official']['w15']
sc = D['shadow_vs_official']['cumulative_w5_w15']

L = []
P = L.append

P("# 2026 Week 15 NFL Handicapping Model Postmortem\n")
P(f"*Generated {S['pulled_et']} ({S['pulled']}) · Sign convention: spread negative = home favored; projected home margin = −spread; actual = home − away; signed error = projected − actual.*\n")

P("## A. Executive Summary\n")
P(f"- **Primary (MAE):** Model raw **{S['M']:.3f}** (official rounded **{S['O']:.3f}**, n=16, all 16 locked before kick) vs DraftKings close **{S['K']:.3f}** (delta **{S['M']-S['K']:+.3f}**). Beat the close in **{S['beat']}/16** (0 ties). Cumulative W1–W15: model **{S['CUM_MODEL']:.3f}** (n={S['cum_m_n']}) vs market **{S['CUM_MKT']:.3f}** (n={S['cum_k_n']}).")
P(f"- **Secondary (ATS & bias):** Model ATS vs DK close **{S['ats_rec']}** (43.8%). Home teams went **{D['summary']['home_record']}** (mean home margin **{A['home_w15']['mean']:+.2f}**); model signed home bias **{S['SIGN']:+.2f}** (market **{S['MSIGN']:+.2f}**). Favorite-frame overprojection jumped to **+{S['FAV']:.2f}** (market **+{S['MFAV']:.2f}**; pool W2–W15 **+{A['fav_overproj_w2_w15']:.2f}**).")
P("- **Biggest model signals this week:**")
P(f"  - **`pff_ytd` drop won blind for a 4th straight week:** W15 {A['w15_base']:.3f} → **{A['w15_only_drop_mae']['pff_ytd']:.3f}** (−0.651); W2–W15 pool {A['base_model_mae']:.3f} → **{A['drop_layer_mae']['pff_ytd']:.3f}** (−0.486, n=207). **Strong signal** (Sandmoney priority #1).")
P(f"  - **Whole-model 0.6× shrink won blind for a 4th straight week:** W15 **{A['whole_model_scale_ex_hfa_w15']['0.6']:.3f}** vs live {A['w15_base']:.3f} (−1.351, beating the {A['w15_market']:.3f} close!); pool **{A['whole_model_scale_ex_hfa_pool']['0.6']:.3f}**. **Strong signal** (Sandmoney priority #2).")
P(f"  - **Injury layer 0.5× confirm half fired a 2nd straight week:** W15 helped 8/16 (50%), MAE {A['w15_base']:.3f} with vs **{A['w15_only_drop_mae']['injury']:.3f}** without (−0.375); blind 0.5× **{A['injury_scale_fit_vs_blind_w15']['x0.5']['w15']:.3f}** (−0.188 vs live). Non-neutral QB-absence terms went **0/6** (BAL/Brissett overshot a 4th consecutive time at −3.81); backup QB sides covered **7/8** vs close (29/52 W3–W15). Season-long IR clusters (DET +3.60, CAR −2.58) hurt again (4/4 W14–W15). **Emerging signal**.")
P(f"  - **8+ gap bucket:** 0/1 (`BAL@PIT` +9.77, tied 13–13). Pool W2–W15 **{A['gap_buckets_w2_w15_locked']['8+']['beat']}/{A['gap_buckets_w2_w15_locked']['8+']['n']}** (MAE {A['gap_buckets_w2_w15_locked']['8+']['model_mae']} vs {A['gap_buckets_w2_w15_locked']['8+']['mkt_mae']}). **Strong signal**.")
P(f"- **Lock-to-close movement:** {S['mv_txt']}")
P(f"- **Tickets (Thu card, placement unconfirmed):** 1–5–0 (`LAR -3.5` W; `SEA -10.5`, `TB -6.5`, `WSH -5.5`, `CIN -3.5`, `DEN -7` L; **{S['CARD_PL']:+.2f}** on $600). Fri dog watches: `DET +4.5` would have won, `CLE +3` would have lost. Model grade is independent of tickets.\n")

P("## B. Prediction Accuracy Table (all 16 games)\n")
P("| Game | Win | Final | Act | Model | Off | Close | Gap | Model AE | Mkt AE | Beat | ATS | Class | Inj | TO (A/H) |")
P("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---:|---|")
for r in rows:
    inj = r['feature_stack']['layers_home_minus_away'].get('injury', 0) or 0
    to = f"{r['turnovers'].get(r['away'],0)}/{r['turnovers'].get(r['home'],0)}"
    P(f"| {r['game']} | {r['window']} | {r['away_score']}–{r['home_score']} | {r['actual_home_margin']:+d} | {r['model_home_spread']:+.2f} | {r['official_b_line']:+.1f} | {r['close_spread']:+.1f} | {r['model_vs_market_spread_gap']:+.2f} | {r['model_abs_error']:.2f} | {r['market_abs_error']:.1f} | {'Y' if r['model_beat_market'] else 'N'} | {r['model_ats_at_close']['result']} | {r['classification']} | {inj:+.2f} | {to} |")
P("")
P(f"*Post-lock re-freeze sensitivity: only `IND@TEN` moved between the Sun 7:47 AM lock (0.62 / off +0.5) and the last pre-kick snapshot (0.76 / off +1.0); sensitivity MAE {A['postlock_refreeze_sensitivity']['lock_mae']:.3f} vs {A['postlock_refreeze_sensitivity']['postlock_mae']:.3f}.*\n")

P("## C. Five Best Predictions\n")
rmap = {r['game']: r for r in rows}
best_notes = {
    'DAL@LAR': ('**Likely predictive signal** (rating + `pff_ytd` + injury trim aligned).', 'Model LAR −8.89 vs close −3.5 (+5.39 gap); LAR won 30–23 (+7, AE **1.89** vs close 3.5). Notably, the −2.90 LAR IR term (Nacua/McClendon/Ford) trimmed an over-projected LAR −11.79 down to −8.89 and saved 2.90 pts of error.'),
    'CHI@BUF': ('**Possible signal** (injury + HFA aligned with market).', 'Model BUF −3.13 vs close −3.5; BUF won 34–28 (+6, AE **2.87** vs close 2.5). CHI IR/OUT cluster (+1.79 toward BUF) helped by 1.79 pts.'),
    'JAX@HOU': ('**Likely predictive signal** (prior rating resisted market overreaction to QB out).', 'Model JAX −2.08 vs close HOU −3.5 (−5.58 gap); JAX won 16–10 with Quinn Ewers (AE **3.92** vs close 9.5, beat close by 5.58). HOU 3 TOs amplified the margin, but B$ stayed on the better underlying team even with Lawrence OUT.'),
    'DET@MIN': ('**Possible signal** (prior + `pff_ytd` beat close despite +3.60 DET injury drag).', 'SNF: Model MIN −1.02 vs close MIN −3.5 (−2.48 gap); DET won 27–24 (AE **4.02** vs close 6.5). Without DET\'s +3.60 IR cluster term, model would have been DET −2.58 (AE 0.42!).'),
    'MIA@GB': ('**Possible signal** (full stack confirmed big favorite).', 'Model GB −14.57 vs close −13.5 (+1.07 gap); GB won 28–7 (+21, AE **6.43** vs close 7.5; 0 TO each). Willis Q (0.52) played; +1.32 injury term helped. *(Note: `SF@LAC` had lower AE 5.46 and ATS W, but lost to a 0.5-pt close on SF −9.5.)*'),
}
for g in D['best_five']:
    r = rmap[g]; lbl, txt = best_notes[g]
    P(f"1. **{g}** (AE {r['model_abs_error']:.2f} vs close {r['market_abs_error']:.1f}, {r['away_score']}–{r['home_score']}): {txt} Driver label: {lbl}")
P("")

P("## D. Five Worst Predictions\n")
worst_notes = {
    'CIN@CAR': ('**Coincidental / variance + possible IR double-count.**', 'Model CIN −5.58 vs close −3.5; CAR won 45–20 (AE **30.58** vs close 28.5). Both model and market missed a 25-pt blowout (CIN 1 TO, CAR 0), but CAR\'s −2.58 IR/OUT cluster (Evans/Moton/Lloyd) added 2.58 pts of extra error — second straight week CAR IR cluster hurt.'),
    'NO@TB': ('**Coincidental (extreme turnover variance).**', 'Model TB −8.96 vs close −6.5; NO won 32–20 with Spencer Rattler (AE **20.96** vs close 18.5). TB committed **5 turnovers** (NO 1), which explains ~18–20 pts of swing; model only modestly wider than market (+2.46).'),
    'BAL@PIT': ('**Likely predictive deficiency** (8+ gap + BAL/Brissett overshoot + spread amplitude).', 'Model PIT −12.27 vs close −2.5 (sole **8+ gap** at +9.77); tied 13–13 (AE **12.27** vs close 2.5). BAL\'s +3.81 injury term (Lamar IR → Brissett + Hendrickson/Wiggins) hurt 3.81 — **4th consecutive BAL/Brissett overshoot** (W11, W12, W14, W15).'),
    'NE@KC': ('**Possible signal (QB-out over-penalty) + favorite overprojection.**', 'MNF: Model KC −9.18 vs close −11.5; NE won 23–20 outright with Tommy DeVito (AE **12.18** vs close 14.5). B$ actually beat the close by 2.32 (market over-moved on Maye again), but KC −9 losing outright is still a catastrophe and the +1.35 NE injury term hurt.'),
    'ATL@WSH': ('**Possible signal (favorite overprojection) + turnover variance.**', 'Model WSH −8.99 vs close −5.5 (+3.49 gap falsified); ATL won 22–21 with Andy Dalton (AE **9.99** vs close 6.5). WSH 3 TOs vs ATL 2 TOs flipped a tight game, but B$ pushed WSH 3.5 pts past the market via `prior` (+5.08) + `pff_ytd` (+1.11). *(Also note `NYJ@ARI` AE 12.66, though B$ beat the 16.5 close by 3.84.)*'),
}
for g in D['worst_five']:
    r = rmap[g]; lbl, txt = worst_notes[g]
    P(f"1. **{g}** (AE {r['model_abs_error']:.2f} vs close {r['market_abs_error']:.1f}, {r['away_score']}–{r['home_score']}): {txt} Driver label: {lbl}")
P("")

P("## E. Feature-Level Analysis & Light Ablation (W2–W15, n=207 locked)\n")
P(f"Base locked pool MAE: **{A['base_model_mae']:.3f}** vs market **{A['market_mae']:.3f}** (W15: **{A['w15_base']:.3f}** vs **{A['w15_market']:.3f}**).\n")
P("| Layer / Test | W2–W15 Pool MAE (Δ vs base) | W15 Blind MAE (Δ vs live) | Read |")
P("|---|---:|---:|---|")
for k, label in [('pff_ytd', 'Drop `pff_ytd`'), ('prior', 'Drop `prior`'), ('injury', 'Drop `injury`'), ('madden', 'Drop `madden`'), ('pff', 'Drop `pff`'), ('hfa', 'Drop `hfa`')]:
    p_val = A['drop_layer_mae'][k]; w_val = A['w15_only_drop_mae'][k]
    P(f"| {label} | {p_val:.3f} ({p_val-A['base_model_mae']:+.3f}) | {w_val:.3f} ({w_val-A['w15_base']:+.3f}) | {'Strong harm' if p_val < A['base_model_mae']-0.15 else ('Slight harm' if p_val < A['base_model_mae']-0.03 else ('Slight help' if p_val > A['base_model_mae']+0.03 else 'Flat'))} |")
P(f"| Whole-model `0.6×` (ex-HFA) | {A['whole_model_scale_ex_hfa_pool']['0.6']:.3f} ({A['whole_model_scale_ex_hfa_pool']['0.6']-A['base_model_mae']:+.3f}) | {A['whole_model_scale_ex_hfa_w15']['0.6']:.3f} ({A['whole_model_scale_ex_hfa_w15']['0.6']-A['w15_base']:+.3f}) | **4th straight blind win** (beat close!) |")
P(f"| Standing shrink (`prior` 0.25×, `pff_ytd` 0) | {A['grid_rating_x_pffytd']['0.25/0']['pool_w2_w15']:.3f} ({A['grid_rating_x_pffytd']['0.25/0']['pool_w2_w15']-A['base_model_mae']:+.3f}) | {A['out_of_sample_w15']['standing_pick_rating025_pffytd0_w15']:.3f} ({A['out_of_sample_w15']['standing_pick_rating025_pffytd0_w15']-A['w15_base']:+.3f}) | **3rd straight blind win** |")
P(f"| Injury term `0.5×` | {A['injury_scale_fit_vs_blind_w15']['x0.5']['pool']:.3f} ({A['injury_scale_fit_vs_blind_w15']['x0.5']['pool']-A['base_model_mae']:+.3f}) | {A['injury_scale_fit_vs_blind_w15']['x0.5']['w15']:.3f} ({A['injury_scale_fit_vs_blind_w15']['x0.5']['w15']-A['w15_base']:+.3f}) | **2nd straight confirm-half fire** |")
P("")
P(f"**Injury-valuation fold-in (W15):** Injury layer helped **8/16 (50%)** live (7/16 under shrunk base); big terms >=1.5 went **2/6** (`CHI@BUF`, `DAL@LAR` helped; `BAL@PIT`, `DET@MIN`, `CIN@CAR`, `SEA@PHI` hurt; pool **{S['big_pool_helped']}/{S['big_pool_n']}**). Non-neutral QB-absence terms went **0/6** (BAL Brissett 4th straight overshoot, PHI, NE DeVito, NO Rattler, NYG McCarthy, JAX Ewers; ATL Dalton neutral). Backup QB sides went **7/8 ATS vs close** (29/52 W3–W15). Q 0.35 non-OL impact >=0.2 played **{S['q_played']}/{S['q_n']} ({round(100*S['q_played']/S['q_n'])}%)** (W6–W15 **{S['cum_q_played']}/{S['cum_q_n']} = {round(100*S['cum_q_played']/S['cum_q_n'])}%**); Doubtful 1.0 stayed **100% out** ({S['cum_d_n']}/{S['cum_d_n']}).\n")

P("## F. Emerging Patterns\n")
P(f"- **Spread amplitude / favorite overprojection (Strong signal):** W15 mean |model| **{A['mean_abs_model_vs_close']['w15'][0]:.2f}** vs |close| **{A['mean_abs_model_vs_close']['w15'][1]:.2f}** (pool {A['mean_abs_model_vs_close']['pool'][0]:.2f} vs {A['mean_abs_model_vs_close']['pool'][1]:.2f}); fav-frame overprojection **+{S['FAV']:.2f}** in W15 (pool **+{A['fav_overproj_w2_w15']:.2f}**). Whole-model 0.6× has now won 4 straight blind weeks.")
P(f"- **Extreme 8+ gaps remain a trap (Strong signal):** 0/1 in W15 (`BAL@PIT`), now **{A['gap_buckets_w2_w15_locked']['8+']['beat']}/{A['gap_buckets_w2_w15_locked']['8+']['n']}** across W2–W15 (MAE {A['gap_buckets_w2_w15_locked']['8+']['model_mae']} vs {A['gap_buckets_w2_w15_locked']['8+']['mkt_mae']}). Mid gaps 3–8 are flat ({A['gap_buckets_w2_w15_locked']['3-8']['beat']}/{A['gap_buckets_w2_w15_locked']['3-8']['n']}).")
P("- **Injury 0.5× confirm rule triggered back-to-back (Emerging signal):** Blind 0.5× beat live by 0.15 in W14 and **0.19** in W15.")
P("- **Season-long IR clusters double-counting (Emerging signal):** DET (+3.60) and CAR (−2.58) both hurt in W15 — now **4/4 hurt** across W14–W15 (LAC, CAR×2, DET). Players out for months are already baked into 2026 ratings.")
P("- **Backup QB resilience vs static QB-out penalties (Emerging signal):** 0/6 non-neutral QB-out terms helped in W15; BAL/Brissett has overshot 4 straight times; backup sides covered 7/8 vs close.\n")

P("## G. Misleading / Redundant Variables\n")
P("- **`pff_ytd` (Strong signal):** Redundant with `prior` (2026 rating) and inflates spreads on favorites. Removing it cuts pool MAE by **0.486 pts** (n=207) and has won 4 consecutive blind weeks.")
P("- **Season-long IR players in `injury` (Emerging signal):** Charging full IR points on players who missed most of 2026 double-counts absences already reflected in team ratings (`DET`, `CAR`, `LAC`).")
P("- **Unscaled QB1-out penalty for multi-start backups (Emerging signal):** Charging full QB1 drop-off for Brissett, DeVito, Rattler, McCarthy after multiple starts ignores both replacement competence and market/rating adjustment.\n")

P("## H. Missing Information\n")
P("- **Backup QB starts / replacement-quality decay:** Mechanism: after >=2 starts, backup performance is partly in the rating and competent backups (Brissett, Dalton, Rattler) do not produce full QB1-to-street drop-off.")
P("- **IR-in-rating flag (weeks missed):** Mechanism: discount or zero out injury points for players who have already missed >=4–6 games of the current season's rating sample.")
P("- **True snap counts for Q-check:** Box-score participation undercounts OL and low-touch defenders; snap data would sharpen the Q 0.35 calibration (currently 66% pooled vs 65% implied).\n")

P("## I. Recommended Changes (ranked by confidence)\n")
for i, c in enumerate(D['candidate_changes'], 1):
    P(f"{i}. **{c['feature']}** — *{c['bucket']}* (**{c['confidence']}**, n={c['n']}): {c['evidence']}")
    if c['confirm_if'] or c['falsify_if']:
        P(f"   - *Confirm if:* {c['confirm_if'] or '—'} | *Falsify if:* {c['falsify_if'] or '—'}")
P("")

P("## J. Cumulative Model-Learning Log (delta this week)\n")
P(f"- Cumulative W1–W15: model **{S['CUM_MODEL']:.3f}** (n={S['cum_m_n']}) vs market **{S['CUM_MKT']:.3f}** (n={S['cum_k_n']}).")
P("- Strengthened to **Strong signal**: `pff_ytd` drop (4th straight blind win, −0.486 pool) and whole-model `0.6×` spread compression (4th straight blind win, −0.470 pool, beat W15 close).")
P("- Strengthened to **Emerging signal**: injury `0.5×` scale (2nd straight confirm-half fire), QB-absence decay (0/6 W15, BAL 4th straight), season-long IR double-count (4/4 W14–W15).")
P("- No live weight or positional-baseline changes made. Updated `postmortem/cumulative/features.json`, `postmortem/cumulative/learning-log.md`, `injury-valuation/weeks/2026-W15.json`, `injury-valuation/cumulative/learning-log.md`, and `injury-valuation/positional-values.json` (`last_postmortem_review` only).\n")

P("## K. Shadow vs official (DVOA blend)\n")
def gb(d):
    return ', '.join(f"{k}: {d[k]['record']} (n={d[k]['n']})" for k in ['<3', '3-8', '8+'])
P("| Scope | Games | Shadow MAE | Official MAE | Close MAE | Shadow − Official | Shadow ATS | Official ATS | Sides differ (Shadow rec) |")
P("|---|---:|---:|---:|---:|---:|---|---|---|")
P(f"| W15 | {sw['n']} | {sw['mae_shadow']:.2f} | {sw['mae_official']:.2f} | {sw['mae_close']:.2f} | {sw['shadow_minus_official']:+.2f} | {sw['ats_shadow']} | {sw['ats_official']} | {sw['sides_differ']['n']} ({sw['sides_differ']['shadow_record']}) |")
P(f"| W5–W15 cum | {sc['n']} | {sc['mae_shadow']:.2f} | {sc['mae_official']:.2f} | {sc['mae_close']:.2f} | {sc['shadow_minus_official']:+.2f} | {sc['ats_shadow']} | {sc['ats_official']} | {sc['sides_differ']['n']} ({sc['sides_differ']['shadow_record']}) |")
P("")
P(f"Gap to close, W15: shadow {gb(sw['by_gap_shadow'])}; official {gb(sw['by_gap_official'])}. W5–W15: shadow {gb(sc['by_gap_shadow'])}; official {gb(sc['by_gap_official'])}. Shadow and official took different sides in {sw['sides_differ']['n']} W15 game (`NYJ@ARI`; shadow 0–1–0); cumulative different-side games {sc['sides_differ']['n']}, shadow {sc['sides_differ']['shadow_record']}. Shadow was closer to the result in {sw['shadow_closer']['closer']} of 16 W15 games ({sc['shadow_closer']['closer']} of {sc['n']} cumulative). `not_graded`: none. Flagged sources: none for W15 official (all 16 locked); `IND@TEN` moved from 0.5 to 1.0 between 7:47 AM lock and Sun 10:50 AM snapshot.\n")
P(f"**Call (window W5–W8, decision_ready true): KEEP TESTING.** On the default rule, window error (−0.88) and 8+ bucket (1–1 vs 3–7) pass, but window ATS (16–36–5 vs 21–34–2) fails \"no worse\" so PROMOTE does not trigger (and DROP does not apply). Post-window W15 shadow beat official by {sw['shadow_minus_official']:+.2f} MAE ({sw['mae_shadow']:.2f} vs {sw['mae_official']:.2f}) and W5–W15 is {sc['shadow_minus_official']:+.2f} at n={sc['n']}, but cumulative ATS still trails ({sc['ats_shadow']} vs {sc['ats_official']}). Sample is small (57 window / {sc['n']} total); any promotion requires Brett's approval. Official line, record, ATS, and bet history are untouched.")

open(f'{PUB}/postmortem/weeks/2026-W15.md', 'w').write('\n'.join(L) + '\n')
print('WROTE 2026-W15.md lines:', len(L))
