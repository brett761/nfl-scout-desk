#!/usr/bin/env node
/**
 * Freeze Week 14 2026 Sunday AM, Sunday PM, SNF, MNF pre-kick model locks (working locks after Friday FINAL).
 * Model line from live site app.js via site_parity_harness.mjs; injury-2026.json 2026-12-11b FINAL.
 * Street = ESPN DraftKings scoreboard (book of record), fetched to /tmp/sb14.json at freeze.
 * Usage: node data/freeze_w14_sunday_locks.mjs /tmp/sb14.json
 */
import fs from "fs"; import path from "path"; import { fileURLToPath } from "url";
import { init } from "./site_parity_harness.mjs";
import { officialHomeSpread, roundHalfAwayFromZero } from "./record/round_half.mjs";
const DATA = path.dirname(fileURLToPath(import.meta.url));
const LOCK_DIR = path.join(DATA, "postmortem/locks");
const sb = JSON.parse(fs.readFileSync(process.argv[2] || "/tmp/sb14.json", "utf8"));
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
  // Week 14: no international Sunday AM game. SNF BUF@GB 8:20 PM ET; MNF PIT@JAX.
  const et = new Date(g.date).toLocaleString("en-US", { timeZone: "America/New_York", weekday: "short", hour: "numeric", hour12: false });
  if (et.startsWith("Mon")) return "MNF";
  const h = Number(et.split(" ").pop());
  if (h < 12) return "SUN_AM";
  return h >= 19 ? "SNF" : "SUN_PM";
}
const now = new Date();
const etStamp = now.toLocaleString("en-US", { timeZone: "America/New_York", dateStyle: "medium", timeStyle: "short" }) + " ET (America/New_York)";
const TNF_NOTE = "TNF MIN@NE FINAL MIN 10-9 (frozen 2026-12-09b in 2026-w14-min-ne.json; card NE +5 covered; not re-frozen)";
const CARD_TICKETS = {  // Thursday card 2026-12-10 (advised only; desk ticket ledger data/tickets-2026.json has no Week 14 fills on file). Friday status per 2026-12-11b FINAL run.
  "NO@CAR": ["2026-12-10 Thu card: CAR -5.5 -108 $150 (B$ -7.5); optional $50 CAR+HOU parlay"],
  "HOU@WSH": ["2026-12-10 Thu card: HOU -3 -110 $150 (B$ -5); optional $50 CAR+HOU parlay"],
  "IND@PHI": ["2026-12-10 Thu card: PHI -2.5 -107 $75 (B$ -5)"],
  "ATL@CLE": ["2026-12-10 Thu card: CLE -3.5 +100 b365 $75 (B$ -8.5)"],
  "LAC@LV": ["2026-12-10 Thu card: LV -2.5 -118 $75 (B$ -7)"],
  "TB@BAL": ["2026-12-10 Thu card dog WATCH: TB +3 (B$ TB -4)"],
  "KC@CIN": ["2026-12-10 Thu card dog WATCH: CIN +3 at -110 or better (B$ CIN -0.5; Burrow Q Thu)"],
  "LAR@SF": ["2026-12-10 Thu card dog WATCH: LAR +7/+6.5 -110 (B$ SF -5)"],
  "PIT@JAX": ["2026-12-10 Thu card MNF dog WATCH: PIT +7 (B$ JAX -5)"],
  "TEN@DET": ["2026-12-10 Thu card PASS: DET -9.5"],
  "CHI@MIA": ["2026-12-10 Thu card PASS"],
  "DEN@NYJ": ["2026-12-10 Thu card PASS"],
  "NYG@SEA": ["2026-12-10 Thu card PASS: SEA -7.5"],
  "BUF@GB": ["2026-12-10 Thu card SNF PASS"],
};
const summary = [];
for (const e of sb.events) {
  const c = e.competitions[0];
  if (e.status.type.name !== "STATUS_SCHEDULED") continue;
  const g = api.getNfl().games.find((x) => String(x.id) === String(e.id));
  if (!g) throw new Error("missing game " + e.id);
  if (Date.now() >= Date.parse(g.date)) { console.log("skip past kick", e.id); continue; }
  const o = (c.odds || [])[0] || {};
  const street = Number(o.spread), ou = Number(o.overUnder);
  const away = team(g.away), home = team(g.home);
  const hfa = g.neutral ? 0 : api.getHfa();
  const coach = r2(api.coachTerm(g)), prep = r2(api.prepNet(g)), ats = r2(api.atsNet(g)), sched = r2(api.schedNet(g)), matchup = r2(api.matchupNet(g));
  const model = api.ourHomeSpread(g, api.getHfa());
  const rawModel = r2(-model) === 0 ? 0 : r2(model);
  const official = officialHomeSpread(14, rawModel);
  const shadowRaw = api.dvoaBlendShadowHomeSpread ? api.dvoaBlendShadowHomeSpread(g) : null;
  const layers = {}; for (const k of Object.keys(L)) layers[k] = r2(home[k] - away[k]);
  const slug = `2026-w14-${g.away.toLowerCase()}-${g.home.toLowerCase()}`;
  const lock = {
    week: 14, season: 2026, game_id: `${g.away}@${g.home}`, kick: g.date,
    away: g.away, home: g.home, espn_id: String(g.id), venue: g.venue, neutral: !!g.neutral, window: windowFor(g),
    model_home_spread: rawModel, model_home_spread_rounded: official, official_b_line: official, official_rounded: true,
    model_home_spread_source: "desk_compute",
    model_home_spread_method: "site_parity_harness.mjs → live app.js ourHomeSpread(game, hfa). official_b_line rounded with data/record/round_half.mjs (nearest 0.5, .25/.75 away from zero).",
    street_home_spread: street, close_at_lock: street, ou_street: ou,
    street_note: `Working pre-kick freeze ${etStamp} after Friday FINAL Game Status. ESPN DraftKings scoreboard: ${o.details} / ou ${ou}. Refresh pre-kick if street or model moves materially.`,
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
    injury_valuation: "data/injury-valuation/weeks/2026-W14-sunday.json",
    frozen_at: now.toISOString(), frozen_at_et: etStamp, tickets: [], card_tickets: CARD_TICKETS[`${g.away}@${g.home}`] || [],
  };
  fs.writeFileSync(path.join(LOCK_DIR, slug + ".json"), JSON.stringify(lock, null, 2) + "\n");
  summary.push({ slug, game: lock.game_id, window: lock.window, kick: g.date, model: rawModel, official, street, ou, edge_home: lock.edge_home, edge_home_rounded: lock.edge_home_rounded, shadow: lock.shadow_dvoa_blend && lock.shadow_dvoa_blend.rounded, card_tickets: lock.card_tickets, inj_away: away.injury, inj_home: home.injury });
}
const summaryObj = { week: 14, season: 2026, frozen_at: now.toISOString(), frozen_at_et: etStamp, injury_pulled: inj.pulled, injury_phase: inj.phase,
  street_source: "ESPN DraftKings scoreboard site.api.espn.com week=14 year=2026", tnf: TNF_NOTE, n: summary.length, games: summary };
fs.writeFileSync(path.join(LOCK_DIR, "2026-w14-sunday-freeze-summary.json"), JSON.stringify(summaryObj, null, 2) + "\n");
console.log(JSON.stringify(summary, null, 1));
