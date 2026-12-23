#!/usr/bin/env python3
"""Wednesday FINAL for Week 16 TNF HOU@PHI (2026-12-23b).
Official Wed Game Status:
- PHI: philadelphiaeagles.com/team/injury-report/ posted ~4:00 PM ET (confirmed by Jeff McLane, Aaron Wilson, Andrew DiCecco).
  OUT (6): Saquon Barkley (neck, placed on IR Wed), Darius Cooper (knee), Joe Milton III (ankle, placed on IR Wed),
  Will Shipley (abdomen), Riq Woolen (quad), Byron Young (pectoral, placed on IR Wed).
  QUESTIONABLE (3): Jalen Carter (neck, DNP/DNP/DNP), Jonathan Jones (ankle, LP/LP/LP), Kelee Ringo (hamstring, LP/LP/LP).
  CLEARED / no game status (dropped): Landon Dickerson (stale IR dropped; official Wed LP, UNSPECIFIED, ESPN Active),
  Nolan Smith Jr., Jihaad Campbell, Drew Kendall, Eli Stowers (+ Goedert/DeVonta/Trotter/Bell/Elliott/McWilliams already off).
- HOU: houstontexans.com / nfl.com / beat writers unposted for Wed at pull (~4:35 PM ET).
  Tue 12/22 official practice report + ESPN tags held (Ed Ingram DOUBTFUL; Klein, To'oTo'o, Togiai, Dell, Hall QUESTIONABLE)
  with full multi-source (Madden 27 + PFF 2026 snaps/grades) spread valuation. No invented designations.
- Non-TNF Week 16 clubs stay untouched on 2026-12-23a WORKING-WED.
Full valuation: data/injury-valuation/weeks/2026-W16-hou-phi.json (+ 2026-W16-hou-phi-official-raw.md).
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent
P = DATA / "injury-2026.json"
seed = json.loads(P.read_text())
SRC = {
    "PHI": "https://www.philadelphiaeagles.com/team/injury-report/",
    "HOU": "https://www.houstontexans.com/team/injury-report/",
}

def find(team, name):
    for r in seed["teams"][team]:
        if r["name"] == name:
            return r
    raise KeyError(f"{team}: {name}")

def drop(team, name):
    n = len(seed["teams"][team])
    seed["teams"][team] = [r for r in seed["teams"][team] if r["name"] != name]
    assert len(seed["teams"][team]) == n - 1, f"drop failed: {team} {name}"

def upd(team, name, status, injury, note, impact=None, pos=None):
    r = find(team, name)
    r.update(status=status, injury=injury, source=SRC[team], on=True, note=note)
    if pos:
        r["pos"] = pos
    if impact is not None:
        r.update(impact=impact, impact_source="manual")
    return r

# ---- PHI (Official Wed FINAL) ----
upd("PHI", "Saquon Barkley", "OUT", "Neck",
    "Official Wed FINAL OUT (DNP/DNP/DNP; placed on IR Wed afternoon). RB1 Madden 89, PFF 73.7 (274 snaps). With RB2 Will Shipley OUT and Dameon Pierce IR, Tank Bigsby (76, PFF 61.4) + newly signed A.J. Dillon (PFF 57.3) carry the backfield behind backup QB Tanner McKee. Full-miss ~0.35 (below 0.5 All-Pro auto cap given RB positional value & 2026 snap share, above 0.25 due to RB room wipeout). Manual 0.35 x 1.0 = 0.35 (was Q 0.5 x 0.35 = 0.175).",
    impact=0.35)

upd("PHI", "Riq Woolen", "OUT", "Quad",
    "Official Wed FINAL OUT (DNP/DNP/LP). Starting outside CB (Madden 80, PFF 53.7, 800 snaps) opposite Quinyon Mitchell. Replacement Mac McWilliams (71, PFF 65.2, 86 snaps) with Jonathan Jones (Q) and Kelee Ringo (Q) also dinged vs Stroud/Collins/Harrison/Dell. Manual 0.25 x 1.0 = 0.25 (was auto Q 0.20 x 0.35 = 0.07).",
    impact=0.25)

upd("PHI", "Byron Young", "OUT", "Pectoral",
    "Official Wed FINAL OUT (DNP/DNP/DNP; placed on IR Wed). Starting/rotational DT Madden 69, PFF 45.3 (338 snaps). Backups Ty Robinson (PFF 58.1, 189 snaps) and Gabe Hall (PFF 63.4) grade higher. Auto 0.25 too high; manual 0.10 x 1.0 = 0.10 (was Q 0.25 x 0.35 = 0.0875).",
    impact=0.10)

upd("PHI", "Darius Cooper", "OUT", "Knee",
    "Official Wed FINAL OUT (DNP/DNP/DNP). WR3 Madden 73, PFF 59.3 (547 snaps). DeVonta Smith (92, PFF 91.2) and Dallas Goedert (89, PFF 76.3) both cleared FP; Makai Lemon (77, 696 snaps) and Elijah Moore (PFF 63.0) active. Manual 0.08 x 1.0 = 0.08 (was Q 0.20 x 0.35 = 0.07).",
    impact=0.08)

upd("PHI", "Will Shipley", "OUT", "Abdomen",
    "Official Wed FINAL OUT (DNP/DNP/DNP). RB2 Madden 74, PFF 53.5 (241 snaps). Backfield room-thinning already priced on Barkley (0.35); incremental RB2 loss ~0.05. Manual 0.05 x 1.0 = 0.05 (was Q 0.20 x 0.35 = 0.07).",
    impact=0.05)

upd("PHI", "Joe Milton III", "OUT", "Ankle",
    "Official Wed FINAL OUT (DNP/DNP/DNP; placed on IR Wed). Backup QB (Madden 72, PFF 64.8) behind active starter Tanner McKee (PFF 65.6); Jalen Hurts QB drop (0.99) already priced on IR. Auto DEPTH 0.20 double-counts QB; manual 0.05 x 1.0 = 0.05 (was D 0.20).",
    impact=0.05)

upd("PHI", "Jalen Carter", "QUESTIONABLE", "Neck",
    "Official Wed FINAL Questionable (DNP/DNP/DNP). All-Pro DT Madden 86, PFF 73.4 (767 snaps), best healthy PHI defender with Byron Young OUT/IR. Three straight DNPs on a short week with a neck injury push P(miss) to ~0.65 (full-miss ~0.45-0.50 vs HOU weak interior OL -> ~0.26-0.31 expected). Manual 0.75 x Q 0.35 = 0.2625 (was auto 0.50 x 0.35 = 0.175).",
    impact=0.75)

upd("PHI", "Jonathan Jones", "QUESTIONABLE", "Ankle",
    "Official Wed FINAL Questionable (LP/LP/LP). Veteran rotational CB Madden 72, PFF 49.6 (147 snaps). Limited all three days, likely plays. Auto 0.25 too high; manual 0.10 x Q 0.35 = 0.035.",
    impact=0.10)

upd("PHI", "Kelee Ringo", "QUESTIONABLE", "Hamstring",
    "Official Wed FINAL Questionable (LP/LP/LP). Depth/ST CB Madden 73, PFF 42.1 (9 defensive snaps all season). Auto 0.25 way too high; manual 0.05 x Q 0.35 = 0.0175.",
    impact=0.05)

# Drop PHI cleared players & stale Landon Dickerson IR
for cleared in ("Landon Dickerson", "Nolan Smith Jr.", "Jihaad Campbell", "Drew Kendall", "Eli Stowers"):
    drop("PHI", cleared)

# ---- HOU (Wed unposted at pull; Tue official practice report + ESPN tags held with multi-source valuation) ----
upd("HOU", "Ed Ingram", "DOUBTFUL", "Ankle",
    "Wed official report unposted at pull; Tue DNP/DNP + ESPN Doubtful held. Starting RG Madden 77, PFF 68.5 (25/73, 668 snaps), HOU's best interior OL. Replacement Wyatt Teller (PFF 69.4) or Febechi Nwaiwu (71, PFF 48.2). Auto 0.20 (madden) x 1.0 = 0.20 kept.")

upd("HOU", "Marlin Klein", "QUESTIONABLE", "Concussion",
    "Wed official report unposted at pull; Mon LP / Tue DNP + ESPN Q held. TE3 Madden 64, PFF 59.4 (142 snaps) behind healthy Dalton Schultz (87, PFF 61.3), Brevin Jordan (67, PFF 65.7), Cade Stover (67, PFF 65.7), Foster Moreau. Auto 0.25 too high; manual 0.05 x Q 0.35 = 0.0175.",
    impact=0.05)

upd("HOU", "Henry To'oTo'o", "QUESTIONABLE", "Hand / Shoulder",
    "Wed official report unposted at pull; Mon DNP / Tue DNP + ESPN Q held (DeMeco Ryans noted he has played through broken hand & fractured scapula). Starting LB Madden 75, PFF 57.3 (597 snaps) with Azeez Al-Shaair on IR; backups Jake Hansen (64, PFF 66.0, 453 snaps) / Wade Woodaz (PFF 58.9). Manual 0.20 x Q 0.35 = 0.07 (was auto 0.25 -> 0.0875).",
    impact=0.20)

upd("HOU", "Tommy Togiai", "QUESTIONABLE", "Hip",
    "Wed official report unposted at pull; Mon DNP / Tue DNP + ESPN Q held. Starting DT Madden 77, PFF 66.8 (599 snaps) beside Sheldon Rankins (80, PFF 61.7); backups Naquan Jones (PFF 52.7) / Kayden McDonald (PFF 56.1). Auto 0.25 (pff) x Q 0.35 = 0.0875 kept.")

upd("HOU", "Tank Dell", "QUESTIONABLE", "Abdomen",
    "Wed official report unposted at pull; Mon LP / Tue LP + ESPN Q held. WR2 Madden 80, PFF 80.8 (20/123, 232 snaps) in a deep WR room (Nico Collins 89/83.8, Xavier Hutchinson 75/69.6, Marvin Harrison Jr. 76/67.0, Kayshon Boutte 70.1). Auto 0.20 (madden) x Q 0.35 = 0.07 kept.")

upd("HOU", "Logan Hall", "QUESTIONABLE", "Knee",
    "Wed official report unposted at pull; Mon LP / Tue LP + ESPN Q held. Rotational DL Madden 74, PFF 62.4 (319 snaps). Manual 0.15 x Q 0.35 = 0.0525 (was auto 0.20 -> 0.07).",
    impact=0.15)

seed["pulled"] = "2026-12-23b"
seed["phase"] = "FINAL"
seed["note"] = (
    "FINAL 2026-12-23b (Week 16 TNF HOU@PHI Thu 12/24: PHI official Wed Game Status FINAL from philadelphiaeagles.com ~4:00 PM ET — "
    "Barkley/Woolen/Young/Cooper/Shipley/Milton OUT [Barkley/Milton/Young to IR], Carter/Jones/Ringo Q, Dickerson stale IR + Nolan Smith/Campbell/Kendall/Stowers cleared; "
    "HOU Wed unposted at pull ~4:35 PM ET, Tue official practice + ESPN tags held with multi-source valuation; non-TNF Week 16 clubs untouched on 2026-12-23a WORKING-WED) | "
    "prior: 2026-12-23a WORKING-WED. Doubtful = 1.0 out. Preserve manuals. Cap team 6.0. No rumor moves."
)

P.write_text(json.dumps(seed, indent=2) + "\n")
print("Wrote", P, "pulled=", seed["pulled"], "phase=", seed["phase"])
