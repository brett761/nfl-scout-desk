#!/usr/bin/env node
/**
 * Freeze Week 16 2026 Fri PM (LAR@SEA), Saturday, Sunday, SNF, MNF pre-kick model locks (after Friday FINAL 2026-12-25b).
 * Model line from live site app.js via site_parity_harness.mjs; injury-2026.json 2026-12-25b FINAL.
 * Street = ESPN DraftKings scoreboard (book of record), fetched to /workspace/nfl-w16-fri/sb16.json at freeze.
 * Usage: node data/freeze_w16_sunday_locks.mjs /workspace/nfl-w16-fri/sb16.json
 */
import fs from "fs"; import path from "path"; import { fileURLToPath } from "url";
import { init } from "./site_parity_harness.mjs";
import { officialHomeSpread, roundHalfAwayFromZero } from "./record/round_half.mjs";
const DATA = path.dirname(fileURLToPath(import.meta.url));
const LOCK_DIR = path.join(DATA, "postmortem/locks");
const sb = JSON.parse(fs.readFileSync(process.argv[2] || "/workspace/nfl-w16-fri/sb16.json", "utf8"));
const api = await init();
const r2 = (n) => Math.round(Number(n) * 100) / 100;
const inj = JSON.parse(fs.readFileSync(path.join(DATA, "injury-2026.json"), "utf8"));
const L = { prior: "algorithmBase", fa: "faTerm", draft: "draftTerm", madden: "maddenTerm", pff: "pffTerm", pff_pre: "pffPreTerm", pff_ytd: "pffYtdTerm", sos: "sosTerm", return: "returnTerm", injury: "injuryTerm" };
function team(abbr) {
  const o = {}; for (const [k, f] of Object.entries(L)) o[k] = r2(api[f](abbr));
  o.eff = r2(api.eff(abbr)); o.taper = api.taperFor(abbr); o.current_rating = r2(api.currentRating(abbr));
  return o;
}
function windowFor(g) {
  const d = new Date(g.date);
  const parts = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", weekday: "short", hour: "numeric", hour12: false }).formatToParts(d).map(p => [p.type, p.value]));
  if (parts.weekday === "Fri") return "FRI_PM";
  if (parts.weekday === "Sat") return "SAT";
  if (parts.weekday === "Mon") return "MNF";
  const h = Number(parts.hour);
  if (h < 15) return "SUN_AM";
  return h >= 19 ? "SNF" : "SUN_PM";
}
const now = new Date();
const etStamp = now.toLocaleString("en-US", { timeZone: "America/New_York", dateStyle: "medium", timeStyle: "short" }) + " ET (America/New_York)";
const ALREADY_NOTE = "TNF HOU@PHI FINAL HOU 17, PHI 13 (frozen 2026-12-23b in 2026-w16-hou-phi.json; PASS); Fri GB@CHI FINAL CHI 21, GB 19 (already final); Fri BUF@DEN kicked 4:30 PM ET (past kick, not re-frozen).";
const CARD_TICKETS = {
  "LAR@SEA": ["2026-12-24 Thu card Fri: SEA -3.5 -109 DK $150 (B$ -5.5)"],
  "CIN@IND": ["2026-12-24 Thu card Sat: PASS"],
  "WSH@MIN": ["2026-12-24 Thu card Sat: PASS"],
  "TB@ATL":  ["2026-12-24 Thu card Sun: PASS"],
  "LAC@MIA": ["2026-12-24 Thu card Sun: PASS"],
  "ARI@NO":  ["2026-12-24 Thu card Sun: NO -6.5 -105 FD/MGM/B365 $150 (B$ -9)"],
  "NE@NYJ":  ["2026-12-24 Thu card Sun: PASS"],
  "CAR@PIT": ["2026-12-24 Thu card Sun dog WATCH: PIT +3 -110 FD/MGM"],
  "CLE@BAL": ["2026-12-24 Thu card Sun dog WATCH: CLE +3 -109 DK (86% public)"],
  "TEN@LV":  ["2026-12-24 Thu card Sun: LV -3 +100 MGM $150 (B$ -6.5)"],
  "SF@KC":   ["2026-12-24 Thu card Sun dog WATCH: KC +3 +100 MGM (SF Evans/Deebo OUT; B$ KC -1.5)"],
  "JAX@DAL": ["2026-12-24 Thu card SNF WATCH: JAX -3.5 -112 MGM (Trevor Lawrence CLEARED; B$ JAX -9.5)"],
  "NYG@DET": ["2026-12-24 Thu card MNF: DET -5.5 -115 FD/B365 $150 (B$ -10.5)"],
};
const summary = [];
const skipped = [];
for (const e of sb.events) {
  const c = e.competitions[0];
  const g = api.getNfl().games.find((x) => String(x.id) === String(e.id));
  if (!g) throw new Error("missing game " + e.id);
  if (e.status.type.name !== "STATUS_SCHEDULED" || Date.now() >= Date.parse(g.date)) {
    skipped.push(`${g.away}@${g.home} (${e.status.type.name}, kick=${g.date})`);
    continue;
  }
  const o = (c.odds || [])[0] || {};
  const street = Number(o.spread), ou = Number(o.overUnder);
  const away = team(g.away), home = team(g.home);
  const hfa = g.neutral ? 0 : api.getHfa();
  const coach = r2(api.coachTerm(g)), prep = r2(api.prepNet(g)), ats = r2(api.atsNet(g)), sched = r2(api.schedNet(g)), matchup = r2(api.matchupNet(g));
  const model = api.ourHomeSpread(g, api.getHfa());
  const rawModel = r2(-model) === 0 ? 0 : r2(model);
  const official = officialHomeSpread(16, rawModel);
  const shadowRaw = api.dvoaBlendShadowHomeSpread ? api.dvoaBlendShadowHomeSpread(g) : null;
  const layers = {}; for (const k of Object.keys(L)) layers[k] = r2(home[k] - away[k]);
  const slug = `2026-w16-${g.away.toLowerCase()}-${g.home.toLowerCase()}`;
  const lock = {
    week: 16, season: 2026, game_id: `${g.away}@${g.home}`, kick: e.date,
    away: g.away, home: g.home, espn_id: String(g.id), venue: g.venue, neutral: !!g.neutral, window: windowFor(e),
    model_home_spread: rawModel, model_home_spread_rounded: official, official_b_line: official, official_rounded: true,
    model_home_spread_source: "desk_compute",
    model_home_spread_method: "site_parity_harness.mjs → live app.js ourHomeSpread(game, hfa). official_b_line rounded with data/record/round_half.mjs (nearest 0.5, .25/.75 away from zero).",
    street_home_spread: street, close_at_lock: street, ou_street: ou,
    street_note: `Working pre-kick freeze ${etStamp} after Friday FINAL Game Status (2026-12-25b). ESPN DraftKings scoreboard: ${o.details} / ou ${ou}. Refresh pre-kick if street or model moves materially.`,
    edge_home: r2(street - rawModel), edge_home_rounded: r2(street - official),
    edge_note: `edgeHome = street − model = ${street} − (${rawModel}) = ${r2(street - rawModel)}; positive → home (${g.home}) value. Rounded B$ ${official} vs ${street} = ${r2(street - official)}.`,
    shadow_dvoa_blend: shadowRaw === null ? null : { raw: r2(shadowRaw), rounded: roundHalfAwayFromZero(shadowRaw), weight: api.DVOA_BLEND_SHADOW_WEIGHT, in_b_line: false },
    feature_stack: {
      formula: "ourHomeLine = -(eff(home) - eff(away) + HFA + coach + prep + ats + sched + matchup); eff = algorithmBase + fa + draft + madden + pff + pffPre + pffYtd + sos + return + injury. 2025 prior locked at 0 from Week 5; Last-year SOS out.",
      injury_pulled: inj.pulled, injury_phase: inj.phase,
      [`away_${g.away}`]: away, [`home_${g.home}`]: home,
      layers_home_minus_away: layers, rating_diff_home_minus_away: r2(home.eff - away.eff),
      hfa, coach, prep, ats, travel: sched, matchup, gap: r2(model),
    },
    injury_valuation: "data/injury-valuation/weeks/2026-W16-sunday.json",
    frozen_at: now.toISOString(), frozen_at_et: etStamp, tickets: [], card_tickets: CARD_TICKETS[`${g.away}@${g.home}`] || [],
  };
  fs.writeFileSync(path.join(LOCK_DIR, slug + ".json"), JSON.stringify(lock, null, 2) + "\n");
  summary.push({ slug, game: lock.game_id, window: lock.window, kick: e.date, model: rawModel, official, street, ou, edge_home: lock.edge_home, edge_home_rounded: lock.edge_home_rounded, shadow: lock.shadow_dvoa_blend && lock.shadow_dvoa_blend.rounded, card_tickets: lock.card_tickets, inj_away: away.injury, inj_home: home.injury });
}
const summaryObj = { week: 16, season: 2026, frozen_at: now.toISOString(), frozen_at_et: etStamp, injury_pulled: inj.pulled, injury_phase: inj.phase,
  street_source: "ESPN DraftKings scoreboard site.api.espn.com week=16 year=2026", already_kicked_note: ALREADY_NOTE, skipped, n: summary.length, games: summary };
fs.writeFileSync(path.join(LOCK_DIR, "2026-w16-sunday-freeze-summary.json"), JSON.stringify(summaryObj, null, 2) + "\n");
console.log(`Frozen ${summary.length} Week 16 games. Skipped (${skipped.length}): ${skipped.join(", ")}`);
for (const x of summary) {
  console.log(`  ${x.slug} [${x.window}] | B$ ${x.model} (off ${x.official}) vs DK ${x.street} (OU ${x.ou}) | edge_home=${x.edge_home} (off ${x.edge_home_rounded}) | sh=${x.shadow}`);
}
