#!/usr/bin/env python3
"""Prepend W16 entries to postmortem + injury-valuation learning logs (idempotent)."""
import json, os

PUB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open(f'{PUB}/postmortem/weeks/2026-W16.json'))
IV = json.load(open(f'{PUB}/injury-valuation/weeks/2026-W16.json'))
S = D['summary']; T = D['findings']; A = D['ablation']; V = IV['summary']
R = {r['game']: r for r in D['rows']}
sw = D['shadow_vs_official']['w16']; sc = D['shadow_vs_official']['cumulative_w5_w16']
rank = lambda ks: ', '.join(f"{k} {R[k]['model_abs_error']:.2f}" for k in ks)
card = S['thu_card_unconfirmed']
dollar = chr(36)

pm = f"""## 2026-W16 (complete — MNF settled) — 2026-12-29

**Headline:** Model MAE **{S['model_mae']:.2f}** (n=16: 14 locked, 2 reconstructed; official rounded {S['official_rounded_mae']:.2f}) vs market MAE **{S['market_mae']:.2f}**. Lost to the close by {S['model_minus_market']:.2f}; beat the close in **{S['model_beat_market']}/16**. Model ATS at close {S['model_ats_at_close']}. Cumulative W1–W16: **{S['cumulative_model_mae_w1_w16']:.3f}** (n={S['cumulative_n_model']}) vs **{S['cumulative_market_mae_w1_w16']:.3f}** (n={S['cumulative_n_market']}). Signed bias home frame {S['model_signed_home']:+.2f} (market {S['market_signed_home']:+.2f}); home teams {S['home_record']}. Fav-frame overprojection **{S['fav_frame_overprojection']:+.2f}** (market {S['market_fav_frame_overprojection']:+.2f}).
- Best: {rank(D['best_five'])}.
- Worst: {rank(D['worst_five'])}.
- **Locks:** {T['lock']} Post-lock sensitivity {A['postlock_refreeze_sensitivity']['lock_mae']:.3f} vs {A['postlock_refreeze_sensitivity']['postlock_mae']:.3f}.
- **Blind tests:** {A['out_of_sample_w16']['note']}
- **pff_ytd (Emerging signal):** {T['pff']}
- **Spread compression (Emerging signal):** {T['shrink']}
- **Injury layer:** {T['inj']}
- **QB replacements:** {T['qb']}
- **IR clusters:** {T['cluster']}
- **Gaps:** {T['gap8']} {T['mid']}
- **HFA:** {T['hfa']}
- **Shadow (post-window):** W16 {sw['mae_shadow']:.2f} vs official {sw['mae_official']:.2f} ({sw['shadow_minus_official']:+.2f}, ATS {sw['ats_shadow']} vs {sw['ats_official']}); W5–W16 {sc['mae_shadow']:.2f} vs {sc['mae_official']:.2f} ({sc['shadow_minus_official']:+.2f}, n={sc['n']}, ATS {sc['ats_shadow']} vs {sc['ats_official']}). **{D['shadow_vs_official']['call'].split(' (')[0]}.**
- **Tickets (Thu card, placement unconfirmed):** {card['record']}, {card['pl']:+.2f} on {dollar}{card['spend']:g} for the four card bets recorded in the lock files.
- No live weight changes.

"""

rows = '\n'.join(
 f"| {g['game']}{' (R)' if g['reconstructed'] else ''} | {g['injury_home_minus_away']:+.2f} | {g['actual_home_margin']:+d} | {g['abs_err_with']:.2f} | {g['abs_err_without']:.2f} | {g['abs_err_half']:.2f} |"
 for g in IV['games'])
def groups(d):
 return '\n'.join(f"- {k}: {v['points']:.2f} pts, {v['players']} players; reduced error in {v['helped']}/{v['nonzero']} games; MAE {v['mae_with']:.3f} with vs {v['mae_without']:.3f} without." for k,v in d.items())
qb = '\n'.join(f"- {q['team']} ({q['game']}): {q['qb']}; term {q['term']:+.2f}. {q['result']}" for q in IV['qb_cases'])
qa = V['q_all_w16']
rules = V['w11_rules']

iv = f"""## 2026-W16 — 2026-12-29

**Games with injury stack:** 16/16 (14 locked: TNF 12-23b; Fri night/Sat 12-25b; Sunday 12-26a; SNF 12-27b; MNF 12-28b. GB@CHI and BUF@DEN reconstructed from pre-kick commit a1f2b6d, injuries 12-25a). The term reduced error in **{V['helped_live']}** live and **{V['helped_shrunk']}** under the shrunk base. W16 MAE with injury {V['mae_with']:.3f}, without {V['mae_without']:.3f}, 0.5× {V['mae_half']:.3f}. W2–W16 pool: {V['pool_mae_with']:.3f} with vs {V['pool_mae_without']:.3f} without ({V['pool_w2_w16_helped']} helped); 0.5× {V['pool_mae_half']:.3f}. W11 rules: drop half (>=60% helped) **{'fired' if rules['drop_half_fired'] else 'did not fire'}**; confirm half (0.5× beats live by >=0.10) **{'fired' if rules['confirm_half_fired'] else 'did not fire'}**.

### Findings
| Game | Injury (home − away) | Actual home margin | AE with | AE without | AE 0.5× |
|---|---:|---:|---:|---:|---:|
{rows}

(R) = reconstructed.

**Positions** (each group removed separately; one week, correlated):
{groups(IV['position_groups'])}

**Statuses:**
{groups(IV['status_groups'])}

{IV['player_detail_note']}

**Q designations (0.35):** {T['q']} All active Q rows: {qa['played']}/{qa['n']} with box stats; Q adjustments totaled {qa['points']:.2f} pts, removing them changed W16 MAE from {IV['status_groups']['QUESTIONABLE']['mae_with']:.3f} to {IV['status_groups']['QUESTIONABLE']['mae_without']:.3f}.
**Doubtful (1.0):** {T['d']}

**Clusters:** {T['cluster']} Big net terms >=1.5: {V['big_terms_w16']}; pool {V['big_terms_pool']}.

**QB absences and replacements** (each QB term removed by itself):
{qb}

- Replacement-QB sides vs close: {V['backup_qb_sides_vs_close_w16']}; cumulative W3–W16 {V['backup_qb_sides_vs_close_w3_w16']} (secondary measure).
- **Duplicate QB1 pricing:** {T['dup']}
- Non-QB replacements: records such as HOU Ed Ingram (Doubtful, replacement Wyatt Teller) are noted in the pre-lock injury file, but replacement quality is not stored as a separate numeric term, so it is not graded separately.

### Actions
1. **No positional baseline edits** (positional-values.json last_postmortem_review updated only; historical_adjustments unchanged).
2. **Keep the live injury weight.** W16 reversed the W14–W15 case for halving it; pooled differences remain small (Insufficient evidence for a change).
3. **Monitor:** QB1 tagging when a team lists multiple quarterbacks; QB replacement quality; IR duration. Test any change in shadow first.

"""

for path, entry, anchor in [
    (f'{PUB}/postmortem/cumulative/learning-log.md', pm, '## 2026-W15'),
    (f'{PUB}/injury-valuation/cumulative/learning-log.md', iv, '## 2026-W15'),
]:
    s = open(path).read()
    if '## 2026-W16' in s:
        print('already', path)
        continue
    i = s.index(anchor)
    s = s[:i] + entry + s[i:]
    open(path, 'w').write(s)
    print('wrote', path)

readme = f'{PUB}/postmortem/README.md'
s = open(readme).read()
if 'Week 16 grade:' not in s:
    with open(readme, 'a') as f:
        f.write(('' if s.endswith('\n') else '\n') + f"Week 16 grade: Tue Dec 29, 2026 (W16 including MNF NYG@DET; GB@CHI and BUF@DEN reconstructed from pre-kick history): model MAE {S['model_mae']:.2f} vs DK close {S['market_mae']:.2f}, beat close {S['model_beat_market']}/16 — [2026-W16](weeks/2026-W16.md).\n")
    print('wrote', readme)
