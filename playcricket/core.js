// Turns one official Play-Cricket scorecard into one player's Next Level numbers.
// Only ever returns the player asked for, never anyone else on the card.
function pcStatsFor(detail, memberId) {
  const id = String(memberId);
  const arr = (x) => (Array.isArray(x) ? x : []);
  const num = (v) => (v === "" || v === null || v === undefined || isNaN(Number(v)) ? null : Number(v));
  const code = (v) => String(v || "").toLowerCase().trim();
  const sheet = { home: [], away: [] };
  arr(detail.players).forEach((p) => {
    sheet.home.push(...arr(p.home_team));
    sheet.away.push(...arr(p.away_team));
  });
  const innings = arr(detail.innings);
  const onSheet = (list) => list.find((p) => String(p.player_id) === id);
  let side = onSheet(sheet.home) ? "home" : onSheet(sheet.away) ? "away" : null;
  if (!side) {
    const batted = innings.find((i) => arr(i.bat).some((b) => String(b.batsman_id) === id));
    if (batted) side = String(batted.team_batting_id) === String(detail.home_team_id) ? "home" : "away";
  }
  if (!side) return null;
  const keeper = !!(onSheet(sheet[side]) || {}).wicket_keeper;
  const s = {};
  const add = (k, v) => {
    if (v !== null) s[k] = (s[k] || 0) + v;
  };
  // 4.5 overs means 4 overs and 5 balls, so add up in balls.
  const balls = (o) => Math.floor(o) * 6 + Math.round((o % 1) * 10);
  let bowled = 0;
  innings.forEach((inn) => {
    arr(inn.bat).forEach((b) => {
      const how = code(b.how_out);
      if (String(b.batsman_id) === id && !/^(dnb|did not bat|absent)$/.test(how)) {
        add("runs", num(b.runs));
        add("ballsFaced", num(b.balls));
        add("fours", num(b.fours));
        add("sixes", num(b.sixes));
        add("timesOut", /^(no|not out|rtno|retired not out|retired hurt|)$/.test(how) ? 0 : 1);
      }
      if (String(b.fielder_id) === id) {
        if (/^(ct|caught)$/.test(how)) add(keeper ? "keeperCatches" : "catchesTaken", 1);
        if (/^(st|stumped)$/.test(how)) add("stumpings", 1);
        if (/^(ro|run out)$/.test(how)) add("runOutsEffected", 1);
      }
      if (String(b.bowler_id) === id && /^(c ?& ?b|cb|caught and bowled)$/.test(how) && String(b.fielder_id) !== id) add("catchesTaken", 1);
    });
    arr(inn.bowl).forEach((b) => {
      if (String(b.bowler_id) !== id) return;
      if (num(b.overs) !== null) bowled += balls(num(b.overs));
      add("maidens", num(b.maidens));
      add("runsConceded", num(b.runs));
      add("wickets", num(b.wickets));
      add("wides", num(b.wides));
      add("noBalls", num(b.no_balls));
    });
  });
  if (bowled) s.oversBowled = Number(Math.floor(bowled / 6) + "." + (bowled % 6));
  const other = side === "home" ? "away" : "home";
  const r = code(detail.result);
  const mine = String(detail.result_applied_to) === String(detail[side + "_team_id"]);
  const d = String(detail.match_date || "").split("/");
  return {
    id: String(detail.match_id || detail.id),
    date: d.length === 3 ? `${d[2]}-${d[1].padStart(2, "0")}-${d[0].padStart(2, "0")}` : "",
    opponent: [detail[other + "_club_name"], detail[other + "_team_name"]].filter(Boolean).join(" "),
    result: r === "w" ? (mine ? "Win" : "Loss") : r === "l" ? (mine ? "Loss" : "Win") : /^(d|t)$/.test(r) ? "Draw/Tie" : /^(a|c)$/.test(r) ? "Abandoned" : "In Progress",
    stats: s,
  };
}
if (typeof module !== "undefined") module.exports = { pcStatsFor };
