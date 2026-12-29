#!/usr/bin/env python3
"""Write 2026-W16.md (A-K format) from 2026-W16.json and w16_summary.json."""
import json, os

PUB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = '/workspace/nfl-postmortem-w16'
D = json.load(open(f'{PUB}/postmortem/weeks/2026-W16.json'))
IV = json.load(open(f'{PUB}/injury-valuation/weeks/2026-W16.json'))
S = json.load(open(f'{W}/w16_summary.json'))
A = D['ablation']; T = D['findings']; rows = D['rows']; SH = D['shadow_vs_official']
sw = SH['w16']; sc = SH['cumulative_w5_w16']
L = []
def P(s):
    L.append(s.replace('~', chr(96)))
P("# 2026 Week 16 NFL Handicapping Model Postmortem\n")
P(f"*Generated {S['pulled_et']} ({S['pulled']}) · Sign convention: spread negative = home favored; projected home margin = −spread; actual = home − away; signed error = projected − actual.*\n")
aw, al, ap = [int(x) for x in S['ats_rec'].split('-')]
card = D['summary']['thu_card_unconfirmed']
PG = A['gap_buckets_w2_w16_locked']; GB = A['gap_buckets_w16']
N = sum(v['n'] for v in PG.values())
P("## A. Executive Summary\n")
P(f"- **Primary (MAE):** Model raw **{S['M']:.3f}** (official rounded **{S['O']:.3f}**, n=16: 14 locked before kick, 2 reconstructed) vs DraftKings close **{S['K']:.3f}** (delta **{S['M']-S['K']:+.3f}**). Beat the close in **{S['beat']}/16** ({D['summary']['model_tied_market']} ties). Cumulative W1–W16: model **{S['CUM_MODEL']:.3f}** (n={S['cum_m_n']}) vs market **{S['CUM_MKT']:.3f}** (n={S['cum_k_n']}).")
P(f"- **Reconstruction:** {T['lock']} Both rebuilt lines exactly match the published lines (−3.73 GB@CHI, −3.19 BUF@DEN). The 14 locked games alone: model {A['locked_only_w16']['model']:.3f} vs close {A['locked_only_w16']['close']:.3f}, beat close {A['locked_only_w16']['beat']}/14. All 16 finals and closes verified from ESPN; no ungraded games.")
P(f"- **Secondary (ATS & bias):** Model ATS vs DK close **{S['ats_rec']}** ({100*aw/(aw+al):.1f}% of decided games). The two pushes, GB@CHI and WSH@MIN, are games where the official line equaled the close (no side). Home teams went **{D['summary']['home_record']}** (mean home margin **{A['home_w16']['mean']:+.2f}**); model signed home bias **{S['SIGN']:+.2f}** (market **{S['MSIGN']:+.2f}**). Favorite-frame overprojection **{S['FAV']:+.2f}** (market **{S['MFAV']:+.2f}**; pool W2–W16 **{A['fav_overproj_w2_w16']:+.2f}**).")
P("- **Biggest model signals this week:**")
P(f"  - **~pff_ytd~:** dropping it improved W16 MAE from {A['w16_base']:.3f} to **{A['w16_only_drop_mae']['pff_ytd']:.3f}**; W2–W16 pool {A['base_model_mae']:.3f} → **{A['drop_layer_mae']['pff_ytd']:.3f}** (n={N}). **Emerging signal** for a reduction; test in shadow.")
P(f"  - **Whole-model 0.6× shrink:** W16 **{A['whole_model_scale_ex_hfa_w16']['0.6']:.3f}** vs live {A['w16_base']:.3f} ({A['whole_model_scale_ex_hfa_w16']['0.6']-A['w16_base']:+.3f}), fifth straight blind win but a smaller gain than W15. The standing shrink (prior 0.25×, pff_ytd 0) lost this week: **{A['out_of_sample_w16']['standing_pick_rating025_pffytd0_w16']:.3f}**. **Emerging signal**.")
P(f"  - **Injury layer reversed W14–W15:** helped {A['injury_live']['w16_helped']} games; MAE {A['w16_base']:.3f} with vs **{A['w16_only_drop_mae']['injury']:.3f}** without and {A['injury_scale_fit_vs_blind_w16']['x0.5']['w16']:.3f} at 0.5×. **Insufficient evidence** for reducing it.")
P(f"  - **Disagreement size:** gaps under 3 beat the close in {GB['<3']['beat']}/{GB['<3']['n']} games; gaps of 3–8 in {GB['3-8']['beat']}/{GB['3-8']['n']}; no 8+ gaps. **Insufficient evidence** for a new threshold.")
P(f"- **Lock-to-close movement:** {S['mv_txt']}")
tick = '; '.join(f"~{t['side']}~ {t['result']} (CLV {t['clv_points']:+g})" for t in D['tickets_unconfirmed'])
watch = '; '.join(f"{w['game']} {w['call']} → {w['result']}" for w in D['watches'])
dollar = chr(36)
P(f"- **Tickets (Thu card, placement unconfirmed):** {card['record']} ({S['CARD_PL']:+.2f} on {dollar}{card['spend']:g}): {tick}. Watches: {watch}. HOU@PHI was a PASS at lock. No card entries were recorded for the two reconstructed games. Model grade is independent of tickets.\n")

P("## B. Prediction Accuracy Table (all 16 games)\n")
P("| Game | Win | Final | Act | Model | Off | Close | Gap | Model AE | Mkt AE | Beat | ATS | Class | Inj | TO (A/H) |")
P("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---:|---|")
for r in rows:
    inj = r['feature_stack']['layers_home_minus_away'].get('injury', 0) or 0
    to = f"{r['turnovers'].get(r['away'],'n/a')}/{r['turnovers'].get(r['home'],'n/a')}"
    name = r['game'] + (' (R)' if r.get('reconstructed') else '')
    P(f"| {name} | {r['window']} | {r['away_score']}–{r['home_score']} | {r['actual_home_margin']:+d} | {r['model_home_spread']:+.2f} | {r['official_b_line']:+.1f} | {r['close_spread']:+.1f} | {r['model_vs_market_spread_gap']:+.2f} | {r['model_abs_error']:.2f} | {r['market_abs_error']:.1f} | {'Y' if r['model_beat_market'] else 'N'} | {r['model_ats_at_close']['result']} | {r['classification']} | {inj:+.2f} | {to} |")
P("")
PS = A['postlock_refreeze_sensitivity']
P("(R) = reconstructed; no individual lock file. Final scores are away–home. Windows and kick times follow ESPN and the lock files: CIN@IND and WSH@MIN were Saturday games; CAR@PIT and TB@ATL were Sunday 1:00 PM ET games.\n")
moved = '; '.join(f"{m[0]} {m[1]:+.2f}→{m[2]:+.2f}" for m in PS['moved'])
P(f"*Post-lock sensitivity: {len(PS['moved'])} games moved between lock and the last pre-kick snapshot ({moved}); MAE {PS['lock_mae']:.3f} at lock vs {PS['postlock_mae']:.3f} using the last pre-kick snapshots. The locks are graded.*\n")

rmap = {r['game']: r for r in rows}
iv = {g['game']: g for g in IV['games']}
notes = {
 'TEN@LV': ('**possible signal** (injury and rating disagreement with the market)', 'The model liked LV 4.57 points more than the close, and the market moved further toward TEN before kick. LV still won by 6.'),
 'LAC@MIA': ('**possible signal** (favored LAC less than the market)', 'The model expected LAC by 1.79 while the close had LAC by 4.5; LAC won by 2.'),
 'LAR@SEA': ('**possible signal** (LAR injury discount)', 'The +2.14 injury term (LAR, including Nacua on IR, was hit harder) reduced error by 2.14.'),
 'GB@CHI': ('**insufficient evidence** (the close was also within 1.5)', 'Reconstructed line. Model and close nearly agreed; the close was slightly better.'),
 'JAX@DAL': ('**possible signal** (current rating), with the close still marginally better', 'Prior and pff_ytd both favored JAX. The close (AE 3.0) was still 0.18 better.'),
 'NE@NYJ': ('**insufficient evidence**; both model and market missed', 'NE (Maye out, DeVito playing) lost 34–0. The injury term moved toward NYJ, but nowhere near this margin.'),
 'ARI@NO': ('**coincidental / turnover variance**', 'ARI committed 4 turnovers and NO none. The injury term favored NO and reduced error; the close missed by even more.'),
 'WSH@MIN': ('**insufficient evidence** (injury term hurt)', 'Both the model and the close had MIN by about 7; WSH won by 7. The +1.80 injury term toward MIN added 1.80 to the error.'),
 'CAR@PIT': ('**insufficient evidence**; the model disagreed with the market on the wrong side', 'The model favored PIT while the market favored CAR; CAR won by 10. The +1.24 injury term toward PIT also hurt.'),
 'TB@ATL': ('**possible signal** (ATL injuries)', 'ATL was without Penix, Bijan Robinson and London. The model leaned further toward TB than the close and beat the close, though both underestimated the margin.'),
}
for title, key in [('## C. Five Best Predictions\n', 'best_five'), ('## D. Five Worst Predictions\n', 'worst_five')]:
    P(title)
    P("Ranked by model absolute error.\n")
    for i, g in enumerate(D[key], 1):
        r = rmap[g]; fs = r['feature_stack']; ly = fs['layers_home_minus_away']
        lbl, txt = notes[g]
        P(f"{i}. **{g}** (AE {r['model_abs_error']:.2f} vs close {r['market_abs_error']:.1f}): Model {r['model_home_spread']:+.2f}, close {r['close_spread']:+.1f}; "
          f"{r['away']} {r['away_score']}, {r['home']} {r['home_score']} (actual home margin {r['actual_home_margin']:+d}). "
          f"Home-minus-away layers: prior {ly.get('prior',0):+.2f}, pff_ytd {ly.get('pff_ytd',0):+.2f}, injury {ly.get('injury',0):+.2f}, HFA {fs.get('hfa',0):+.2f}. "
          f"Without injury, AE would be {iv[g]['abs_err_without']:.2f}. Turnovers {r['away']} {r['turnovers'].get(r['away'],'n/a')}, {r['home']} {r['turnovers'].get(r['home'],'n/a')}. "
          f"{txt} Driver label: {lbl}.")
    P("")

P(f"## E. Feature-Level Analysis & Light Ablation (W2–W16, n={N})\n")
P(f"Base pool MAE: **{A['base_model_mae']:.3f}** vs market **{A['market_mae']:.3f}** (W16: **{A['w16_base']:.3f}** vs **{A['w16_market']:.3f}**). Removing one layer at a time is descriptive; correlated layers overlap. Includes the 2 reconstructed W16 games.\n")
P("| Layer / Test | W2–W16 Pool MAE (Δ vs base) | W16 MAE (Δ vs live) | Read |")
P("|---|---:|---:|---|")
def line(label, p, w, read):
    P(f"| {label} | {p:.3f} ({p-A['base_model_mae']:+.3f}) | {w:.3f} ({w-A['w16_base']:+.3f}) | {read} |")
for k in ['pff_ytd','prior','injury','madden','pff','hfa','travel']:
    p=A['drop_layer_mae'][k]; w=A['w16_only_drop_mae'][k]; d=p-A['base_model_mae']
    read='Removing helps (Emerging signal)' if d < -.15 else ('Removing slightly helps' if d < -.01 else ('Layer helps' if d > .01 else 'Flat'))
    line(f'Drop ~{k}~',p,w,read)
G=A['grid_rating_x_pffytd']
line('Half ~pff_ytd~',A['half_layer_mae']['pff_ytd'],G['1.0/0.5']['w16'],'Pooled variant')
line('Half ~prior~',A['half_layer_mae']['prior'],G['0.5/1.0']['w16'],'Pooled variant')
line('Whole-model 0.6× (ex-HFA)',A['whole_model_scale_ex_hfa_pool']['0.6'],A['whole_model_scale_ex_hfa_w16']['0.6'],'5th straight blind win; small W16 gain')
line('Whole-model 0.8× (ex-HFA)',A['whole_model_scale_ex_hfa_pool']['0.8'],A['whole_model_scale_ex_hfa_w16']['0.8'],'Best of the tested whole-model scales in W16 (in hindsight)')
line('Standing shrink (~prior~ 0.25×, ~pff_ytd~ 0)',G['0.25/0']['pool_w2_w16'],G['0.25/0']['w16'],'Lost in W16')
O=A['out_of_sample_w16']; fg=G[O['best_grid_on_fit']]
line(f"Fit-best grid from W2–W15 (~prior~/~pff_ytd~ {O['best_grid_on_fit']})",fg['pool_w2_w16'],fg['w16'],'W16 blind result')
line('Injury term 0.5×',A['injury_scale_fit_vs_blind_w16']['x0.5']['pool'],A['injury_scale_fit_vs_blind_w16']['x0.5']['w16'],'Lost in W16')
P("")
P("**W16 cross-game feature read:**\n")
P("| Feature | W16 used: n, MAE | W16 unused: n, MAE | Heavy threshold | W16 heavy: n, MAE | W16 light: n, MAE | W2–W16 heavy: n, MAE | W2–W16 light: n, MAE |")
P("|---|---|---|---:|---|---|---|---|")
def cell(x):
    return f"{x['n']}, {x['mae']:.2f}" if x['n'] else '0, —'
for k,f in A['cross_game_features']['w16'].items():
    p=A['cross_game_features']['pool'][k]
    P(f"| ~{k}~ | {cell(f['used'])} | {cell(f['unused'])} | {f['heavy_threshold']:g} | {cell(f['heavy'])} | {cell(f['light'])} | {cell(p['heavy'])} | {cell(p['light'])} |")
P("")
P("These slices reflect game difficulty as well as the feature; use the ablation above for incremental value.\n")
P(f"**Injury-valuation fold-in (W16):** big terms >=1.5: {IV['summary']['big_terms_w16']}; pool **{S['big_pool_helped']}/{S['big_pool_n']}**. Under the standing shrunk base, the injury term helped {A['injury_under_shrunk_base']['w16_helped_shrunk']} games.\n")
P("| Injury group (removed separately) | Players | Points | Games helped / with nonzero term | W16 MAE without group |")
P("|---|---:|---:|---:|---:|")
for kind in ('position_groups','status_groups'):
    for k,v in IV[kind].items():
        P(f"| {k} | {v['players']} | {v['points']:.2f} | {v['helped']}/{v['nonzero']} | {v['mae_without']:.3f} |")
P("")
P(f"Live W16 MAE {S['M']:.3f}. {T['q']} {T['d']} Box-score participation undercounts players who took the field without recording a stat.\n")

P("## F. Emerging Patterns\n")
P(f"- **~pff_ytd~ redundancy:** {T['pff']}")
P(f"- **Spread amplitude:** W16 mean |model| **{A['mean_abs_model_vs_close']['w16'][0]:.2f}** vs |close| **{A['mean_abs_model_vs_close']['w16'][1]:.2f}** (pool {A['mean_abs_model_vs_close']['pool'][0]:.2f} vs {A['mean_abs_model_vs_close']['pool'][1]:.2f}). {T['shrink']}")
hf=[r for r in rows if r['model_home_spread']<0]; af=[r for r in rows if r['model_home_spread']>0]
avg=lambda R: sum(r['model_abs_error'] for r in R)/len(R)
P(f"- **Home vs away favorites (Insufficient evidence):** model home favorites {len(hf)} games, MAE {avg(hf):.2f}; away favorites {len(af)} games, MAE {avg(af):.2f}. NE@NYJ (30.93) accounts for part of the home-favorite error.")
P(f"- **Injury layer:** {T['inj']}")
P(f"- **QB replacements:** {T['qb']}")
P(f"- **Extreme gaps:** {T['gap8']}")
P(f"- **Mid gaps:** {T['mid']}")
P("- **Recency / late-season context:** one week cannot separate late-season motivation or rest from noise; no adjustment proposed.\n")

C=A['layer_correlations_w2_w16']
P("## G. Misleading / Redundant Variables\n")
P(f"- **~pff_ytd~ and current rating (Emerging signal):** correlation W2–W16 {C['prior/pff_ytd']:+.2f}. Dropping ~pff_ytd~ alone improved W16 MAE; dropping ~prior~ alone worsened it ({A['w16_base']:.3f} → {A['w16_only_drop_mae']['prior']:.3f}).")
P(f"- **Madden and preseason PFF (Insufficient evidence):** correlation {C['madden/pff']:+.2f}. The two were not removed together in a separate test.")
P(f"- **Repeated QB1 injury charges (Insufficient evidence):** {T['dup']}")
P(f"- **Season-long IR clusters (Insufficient evidence):** {T['cluster']}")
P("- **ATS as a learning signal:** the model won 9 of 14 decided ATS games and beat the close in 9/16, yet its MAE was still worse than the close. NE@NYJ is an example: the model beat the close by 0.57 but missed by 30.93.\n")

P("## H. Missing Information\n")
P("- **Backup QB track record / replacement quality:** a competent replacement can make a default QB1 penalty too large, especially when multiple quarterbacks on the same team are listed.")
P("- **Weeks already missed by IR players:** would allow a test of whether long absences are already embedded in the 2026 rating; this week's results do not by themselves support a discount.")
P("- **Late-season participation and rest:** in Weeks 16–18, teams out of contention may rest starters after the morning lock. Sunday locks used Saturday injury data (2026-12-26a).")
P("- **Snap counts for Q checks:** box-score stats undercount offensive linemen and low-touch defenders.\n")

P("## I. Recommended Changes (ranked by confidence)\n")
for i,c in enumerate(D['candidate_changes'],1):
    P(f"{i}. **{c['feature']}** — *{c['bucket']}* (**{c['confidence']}**, n={c['n']}): {c['evidence']}")
    if c['confirm_if'] or c['falsify_if']:
        P(f"   - *Confirm if:* {c['confirm_if'] or '—'} | *Falsify if:* {c['falsify_if'] or '—'}")
P("")

P("## J. Cumulative Model-Learning Log (delta this week)\n")
prev=json.load(open(f'{PUB}/postmortem/weeks/2026-W15.json'))['summary']
P(f"- Cumulative W1–W16: model **{S['CUM_MODEL']:.3f}** (n={S['cum_m_n']}) vs market **{S['CUM_MKT']:.3f}** (n={S['cum_k_n']}); through W15, {prev['cumulative_model_mae_w1_w15']:.3f} vs {prev['cumulative_market_mae_w1_w15']:.3f}.")
P("- **~pff_ytd~ reduction and spread compression:** still supported, labeled **Emerging signal** this week because several proposed shrink variants lost in W16 and the changes overlap; keep any change to a shadow test.")
P("- **Injury 0.5× scale:** weakened; W16 favored the full live injury weight. Hold unchanged.")
P("- **QB-absence decay and IR double-counting:** weakened by W16 results; monitor.")
P("- **Lock coverage:** 14/16, down from 16/16 in W15.")
P("- No live weight or positional-baseline changes made. Updated ~postmortem/cumulative/features.json~, ~postmortem/cumulative/learning-log.md~, ~injury-valuation/weeks/2026-W16.json~, ~injury-valuation/cumulative/learning-log.md~, and ~injury-valuation/positional-values.json~ (~last_postmortem_review~ only).\n")

P("## K. Shadow vs official (DVOA blend)\n")
def gb(d):
    return ', '.join(f"{k}: {d[k]['record']} (n={d[k]['n']})" for k in ['<3','3-8','8+'])
P("| Scope | Games | Shadow MAE | Official MAE | Close MAE | Shadow − Official | Shadow ATS | Official ATS | Sides differ (Shadow rec) |")
P("|---|---:|---:|---:|---:|---:|---|---|---|")
for label,s in [('W16',sw),('W5–W16 cum',sc)]:
    P(f"| {label} | {s['n']} | {s['mae_shadow']:.2f} | {s['mae_official']:.2f} | {s['mae_close']:.2f} | {s['shadow_minus_official']:+.2f} | {s['ats_shadow']} | {s['ats_official']} | {s['sides_differ']['n']} ({s['sides_differ']['shadow_record']}) |")
P("")
games=', '.join(f"~{g}~" for g in sw['sides_differ']['games']) or 'none'
P(f"Gap to close, W16: shadow {gb(sw['by_gap_shadow'])}; official {gb(sw['by_gap_official'])}. W5–W16: shadow {gb(sc['by_gap_shadow'])}; official {gb(sc['by_gap_official'])}. Shadow and official took different sides in {sw['sides_differ']['n']} W16 games ({games}); cumulative different-side games {sc['sides_differ']['n']}, shadow {sc['sides_differ']['shadow_record']}. Shadow was closer to the result in {sw['shadow_closer']['closer']} of {sw['n']} W16 games ({sc['shadow_closer']['closer']} of {sc['n']} cumulative).")
P("")
ng=SH['not_graded']
P(f"~not_graded~: {'none' if not ng else json.dumps(ng)}. Flagged sources:")
for f in SH['flagged_sources']:
    P(f"- {f}")
P("")
bt=SH.get('sandmoney_pr5_backtest') or {}
B=SH['window_w5_w8']
call='KEEP TESTING' if SH['call'].startswith('KEEP TESTING') else SH['call'].split(' ')[0]
bttxt=''
if bt:
    b=bt['w5_18_mae']
    bttxt=f" Sandmoney 2021–25 backtest (W5–W18): blend {b['blend_50_50']} vs replica B$ {b['b_line_replica']}; 2024–25 out-of-sample delta {bt['out_of_sample_2024_25_w5_18_vs_b']['delta']:+.2f}."
P(f"**Call (window W5–W8, decision_ready {str(SH['tracking_window']['decision_ready']).lower()}): {call}.** Window MAE shadow {B['mae_shadow']:.2f} vs official {B['mae_official']:.2f} ({B['mae_shadow']-B['mae_official']:+.2f}, passes); window ATS {B['ats_shadow']} vs {B['ats_official']} fails \"no worse\"; window 8+ bucket {B['gap8_shadow']} vs {B['gap8_official']}.{bttxt} The W16 shadow was worse than the official line. Cumulatively the shadow still has lower MAE ({sc['shadow_minus_official']:+.2f}) but trails on ATS. Sample is small ({B['n']} window / {sc['n']} total); any promotion requires Brett's approval. Official line, record, ATS, and bet history are untouched.")
open(f'{PUB}/postmortem/weeks/2026-W16.md','w').write('\n'.join(L)+'\n')
print('WROTE 2026-W16.md lines:',len(L))
