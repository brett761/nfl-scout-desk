# Week 13 Sunday card — Friday FINAL scrape notes

Pulled 2026-12-04 ~4:20-4:25 PM ET (America/New_York). ESPN injuries API (timestamp 2026-12-04T21:20:31Z) used as primary after the official ~4:00 p.m. ET Friday Game Status report, cross-checked against official club injury reports (<club>.com/team/injury-report via curl; home club page carries both teams). NFL.com reg13 page Game Status was blank for every Sunday/SNF/MNF club except MIN at pull, so club sites were the official fallback.

- Club Friday Game Status posted: ATL, DET, TB, LAC, CHI, JAX, CLE, NYG, GB, NE, BUF, PIT, HOU, TEN, MIN, CAR. Partial: CIN (Burrow Q, Higgins Q, Knight Q).
- UNSPECIFIED at pull (ESPN tags as-is): ARI, PHI, SF, NO, DEN, MIA, WSH; DAL/SEA (MNF, Thu-Sat schedule, Saturday report).
- QBs: LAC Justin Herbert Q (concussion; LP/FP/FP, needs neurologist clearance); CIN Joe Burrow Q (ankle; LP/FP/LP); ATL Michael Penix Jr. Q (back; DNP Fri, MRI; Dalton if out); ARI Carson Beck OUT, Kedon Slovis starts; NO Tyler Shough OUT (Rattler); NE Drake Maye OUT (DeVito); SF Brock Purdy no status (will start); NYG Jameis Winston no status.
- Others: HOU Danielle Hunter OUT; PHI Dallas Goedert Doubtful (ESPN); PIT DK Metcalf no status, Freiermuth Q, Pittman Q; BUF James Cook no status; SEA Kupp/E. Jones/Lawrence/Nwosu Q (ESPN, Thursday LP); SF Deebo Samuel OUT; TB Antoine Winfield Jr. OUT.
- Official overrides applied: 32 (see 2026-W13-sunday.json).
- Kick times in nfl-2026.json match ESPN scoreboard (no fixes needed).
