// The small server between Next Level and the official Play-Cricket link.
// The club's key lives in Netlify's settings, never in the app. Settings needed:
//   PLAY_CRICKET_TOKEN    the club's key from the ECB
//   PLAY_CRICKET_SITE     the club's site number
//   PLAY_CRICKET_PLAYERS  private code:member number:first name, separated by commas
//                         (use long random codes; each opens one player's stats only)
const { pcStatsFor } = require("../../core.js");
const BASE = "https://www.play-cricket.com/api/v2/";
const PER_CALL = 8;
const cache = new Map();

const reply = (statusCode, body) => ({ statusCode, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" }, body: JSON.stringify(body) });

function findPlayer(code) {
  const want = String(code || "").trim();
  if (want.length < 12) return null;
  for (const row of String(process.env.PLAY_CRICKET_PLAYERS || "").split(",")) {
    const [c, member, name] = row.split(":").map((x) => (x || "").trim());
    if (c && c === want && /^\d+$/.test(member)) return { member, name: name || "Player" };
  }
  return null;
}

async function ask(path, params, keepMs) {
  const q = new URLSearchParams(params).toString();
  const hit = cache.get(path + q);
  if (hit && Date.now() - hit.at < keepMs) return hit.data;
  const res = await fetch(`${BASE}${path}?${q}&api_token=${encodeURIComponent(process.env.PLAY_CRICKET_TOKEN)}`, { signal: AbortSignal.timeout(8000) });
  if (!res.ok) throw new Error("play-cricket " + res.status);
  const data = await res.json();
  if (cache.size > 500) cache.clear();
  cache.set(path + q, { at: Date.now(), data });
  return data;
}

exports.handler = async (event) => {
  if (event.httpMethod !== "POST") return reply(405, { error: "method" });
  if (!process.env.PLAY_CRICKET_TOKEN || !process.env.PLAY_CRICKET_SITE) return reply(503, { error: "not-set-up" });
  let body;
  try {
    body = JSON.parse(event.body || "{}");
  } catch (e) {
    return reply(400, { error: "bad-request" });
  }
  const player = findPlayer(body.code);
  if (!player) return reply(403, { error: "bad-code" });
  const season = Number(body.season) || new Date().getFullYear();
  if (season < 2015 || season > new Date().getFullYear() + 1) return reply(400, { error: "bad-request" });
  const skip = new Set((Array.isArray(body.done) ? body.done : []).slice(0, 500).map(String));
  const from = Math.max(0, Math.floor(Number(body.from) || 0));
  try {
    const list = await ask("result_summary.json", { site_id: process.env.PLAY_CRICKET_SITE, season }, 10 * 60e3);
    const all = (list.result_summary || []).filter((m) => m.status !== "Deleted");
    const slice = all.slice(from, from + PER_CALL);
    const games = [];
    await Promise.all(
      slice
        .filter((m) => !skip.has(String(m.id)))
        .map(async (m) => {
          const d = await ask("match_detail.json", { match_id: m.id }, 60 * 60e3);
          const g = d.match_details && d.match_details[0] && pcStatsFor(d.match_details[0], player.member);
          if (g && g.date && g.result !== "In Progress") games.push({ ...g, id: String(m.id) });
        })
    );
    const next = from + PER_CALL < all.length ? from + PER_CALL : null;
    return reply(200, { name: player.name, games, next });
  } catch (e) {
    return reply(502, { error: "play-cricket" });
  }
};
