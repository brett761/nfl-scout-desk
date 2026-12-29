#!/usr/bin/env node
/**
 * Monday-evening MNF pre-kick refresh of the Week 16 MNF lock (NYG@DET).
 * Model line from live site app.js via site_parity_harness.mjs; injury-2026.json current seed at freeze.
 * Street = Action Network DraftKings (book 68), because site.api.espn.com returned 403.
 * Usage: node data/freeze_w16_mnf_refresh.mjs /workspace/mnf-w16-lock/street.json
 */
import fs from "fs"; import path from "path"; import { fileURLToPath } from "url";
import { init } from "./site_parity_harness.mjs";
import { officialHomeSpread, roundHalfAwayFromZero } from "./record/round_half.mjs";
const DATA = path.dirname(fileURLToPath(import.meta.url));
const LOCK_DIR = path.join(DATA, "postmortem/locks");
const input = JSON.parse(fs.readFileSync(process.argv[2] || "/workspace/mnf-w16-lock/street.json", "utf8"));
if (input.id !== 291068 || input.week !== 16 || input.status !== "scheduled") throw new Error("unexpected or non-scheduled MNF game");
if (typeof input.DK?.spread !== "number" || typeof input.DK?.total !== "number" || input.DK.live) throw new Error("missing pregame DraftKings street");
if (!Number.isFinite(Date.parse(input.fetched_at)) || Date.now() - Date.parse(input.fetched_at) > 15 * 60 * 1000) throw new Error("stale street input");
const sb = { events: [{ id: "401873155", date: input.start_time, status: { type: { name: "STATUS_SCHEDULED" } }, competitions: [{ odds: [{ spread: input.DK.spread, overUnder: input.DK.total }] }] }] };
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
  // Week 16 MNF NYG@DET, Monday Dec 28, 2026.
  const et = new Date(g.date).toLocaleString("en-US", { timeZone: "America/New_York", weekday: "short", hour: "numeric", hour12: false });
  if (et.startsWith("Mon")) return "MNF";
  const h = Number(et.split(" ").pop());
  if (h < 12) return "SUN_AM";
  return h >= 19 ? "MNF" : "SUN_PM";
}
const now = new Date();
const etStamp = now.toLocaleString("en-US", { timeZone: "America/New_York", dateStyle: "medium", timeStyle: "short" }) + " ET (America/New_York)";
const summary = [];
const SUMMARY_PATH = path.join(LOCK_DIR, "2026-w16-sunday-freeze-summary.json");
const prevSummary = JSON.parse(fs.readFileSync(SUMMARY_PATH, "utf8"));
const prevLocks = new Map();
for (const name of fs.readdirSync(LOCK_DIR)) {
  if (!name.startsWith("2026-w16-") || !name.endsWith(".json") || name.includes("summary")) continue;
  const prev = JSON.parse(fs.readFileSync(path.join(LOCK_DIR, name), "utf8"));
  if (prev.game_id) prevLocks.set(prev.game_id, prev);
}
for (const e of sb.events) {
  const c = e.competitions[0];
  if (e.status.type.name !== "STATUS_SCHEDULED") continue;
  const g = api.getNfl().games.find((x) => String(x.id) === String(e.id));
  if (!g) throw new Error("missing game " + e.id);
  if (Date.now() >= Date.parse(g.date) || Date.now() >= Date.parse(e.date)) { console.log("skip past kick", e.id); continue; }
  if (Date.parse(g.date) !== Date.parse(e.date) || g.week !== 16) throw new Error("schedule mismatch");
  if (windowFor(g) !== "MNF") continue;
  const o = (c.odds || [])[0] || {};
  const street = Number(o.spread), ou = Number(o.overUnder);
  if (!Number.isFinite(street) || !Number.isFinite(ou)) throw new Error("missing street for " + e.id);
  const away = team(g.away), home = team(g.home);
  const hfa = g.neutral ? 0 : api.getHfa();
  const coach = r2(api.coachTerm(g)), prep = r2(api.prepNet(g)), ats = r2(api.atsNet(g)), sched = r2(api.schedNet(g)), matchup = r2(api.matchupNet(g));
  let model = null, modelError = null;
  try { model = api.ourHomeSpread(g, api.getHfa()); } catch (err) { modelError = String(err?.message || err); }
  const computed = typeof model === "number" && Number.isFinite(model);
  const rawModel = computed ? (r2(-model) === 0 ? 0 : r2(model)) : null;
  const official = computed ? officialHomeSpread(16, rawModel) : null;
  const shadowRaw = api.dvoaBlendShadowHomeSpread ? api.dvoaBlendShadowHomeSpread(g) : null;
  const layers = {}; for (const k of Object.keys(L)) layers[k] = r2(home[k] - away[k]);
  const slug = `2026-w16-${g.away.toLowerCase()}-${g.home.toLowerCase()}`;
  const prior = prevLocks.get(`${g.away}@${g.home}`) || {};
  const lock = {
    week: 16, season: 2026, game_id: `${g.away}@${g.home}`, kick: g.date,
    away: g.away, home: g.home, espn_id: String(g.id), venue: g.venue, neutral: !!g.neutral, window: windowFor(g),
    model_home_spread: rawModel, model_home_spread_rounded: official, official_b_line: official, official_rounded: true,
    model_home_spread_source: computed ? "desk_compute" : "null_reason",
    model_home_spread_method: computed ? "site_parity_harness.mjs → live app.js ourHomeSpread(game, hfa). official_b_line rounded with data/record/round_half.mjs (nearest 0.5, .25/.75 away from zero)." : `Could not compute desk model line: ${modelError || "ourHomeSpread returned no finite number"}.`,
    street_home_spread: street, close_at_lock: street, ou_street: ou,
    street_note: `Working pre-kick freeze ${etStamp} MNF pre-kick refresh (injuries ${inj.pulled} ${inj.phase}). Action Network DraftKings (book 68), fetched ${input.fetched_at}: ${g.home} home spread ${street} (${input.DK.odds}) / ou ${ou}. Consensus home spread ${input.Cons?.spread ?? "n/a"} / ou ${input.Cons?.total ?? "n/a"}. ESPN scoreboard site.api.espn.com returned 403; used established Action Network desk source. Refresh pre-kick if street or model moves materially.`,
    edge_home: computed ? r2(street - rawModel) : null, edge_home_rounded: computed ? r2(street - official) : null,
    edge_note: computed ? `edgeHome = street − model = ${street} − (${rawModel}) = ${r2(street - rawModel)}; positive → home (${g.home}) value. Rounded B$ ${official} vs ${street} = ${r2(street - official)}.` : "edgeHome = street − model; unavailable because model line is null.",
    shadow_dvoa_blend: shadowRaw === null ? null : { raw: r2(shadowRaw), rounded: roundHalfAwayFromZero(shadowRaw), weight: api.DVOA_BLEND_SHADOW_WEIGHT, in_b_line: false },
    feature_stack: {
      formula: "ourHomeLine = -(eff(home) - eff(away) + HFA + coach + prep + ats + sched + matchup); eff = algorithmBase + fa + draft + madden + pff + pffPre + pffYtd + sos + return + injury. 2025 prior locked at 0 from Week 5; Last-year SOS out.",
      injury_pulled: inj.pulled, injury_phase: inj.phase,
      [`away_${g.away}`]: away, [`home_${g.home}`]: home,
      layers_home_minus_away: layers, rating_diff_home_minus_away: r2(home.eff - away.eff),
      hfa, coach, prep, ats, travel: sched, matchup, gap: computed ? r2(model) : null,
    },
    injury_valuation: prior.injury_valuation || "data/injury-valuation/weeks/2026-W16-sunday.json",
    frozen_at: now.toISOString(), frozen_at_et: etStamp, tickets: prior.tickets || [], card_tickets: prior.card_tickets || [],
  };
  fs.writeFileSync(path.join(LOCK_DIR, slug + ".json"), JSON.stringify(lock, null, 2) + "\n");
  summary.push({ slug, game: lock.game_id, window: lock.window, kick: g.date, model: rawModel, official, street, ou, edge_home: lock.edge_home, edge_home_rounded: lock.edge_home_rounded, shadow: lock.shadow_dvoa_blend && lock.shadow_dvoa_blend.rounded, card_tickets: lock.card_tickets, inj_away: away.injury, inj_home: home.injury, gap_note: null });
}
if (!summary.length) throw new Error("no MNF game frozen");
const kept = prevSummary.games.filter((x) => !summary.some((y) => y.slug === x.slug));
const summaryObj = { ...prevSummary, week: 16, season: 2026, frozen_at: now.toISOString(), frozen_at_et: etStamp, injury_pulled: inj.pulled, injury_phase: inj.phase,
  street_source: "NYG@DET MNF: Action Network DraftKings (book 68), week=16 season=2026; other entries kept from earlier ESPN DraftKings freezes", n: summary.length + kept.length, games: [...summary, ...kept] };
summaryObj.note = (prevSummary.note ? prevSummary.note + " | " : "") + "MNF pre-kick refresh at " + etStamp + " (other entries kept).";
fs.writeFileSync(SUMMARY_PATH, JSON.stringify(summaryObj, null, 2) + "\n");
console.log(JSON.stringify(summary, null, 1));
