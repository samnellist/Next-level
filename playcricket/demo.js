// Made-up season in the official Play-Cricket format. No real people or clubs.
const PC_DEMO_CODE = "TEST-CRICKET-1";
// The last finished summer, so no made-up game is in the future.
const PC_DEMO_YEAR = new Date().getFullYear() - (new Date().getMonth() < 8 ? 1 : 0);
const PC_DEMO_MATCHES = (() => {
  const me = "9001", mate = "9002", y = PC_DEMO_YEAR;
  const mk = (i, date, opp, res, bat, bowl, ct) => ({
    id: 70000 + i, match_id: String(70000 + i), status: "New", match_date: date + "/" + y, home_team_id: "1", home_club_name: "Oakfield CC", home_team_name: "2nd XI", away_team_id: "2", away_club_name: opp, away_team_name: "2nd XI",
    result: res === "D" ? "D" : "W", result_applied_to: res === "W" ? "1" : res === "L" ? "2" : "",
    players: [{ home_team: [{ position: 1, player_name: "Sam Tester", player_id: 9001, wicket_keeper: false }, { position: 2, player_name: "Team Mate", player_id: 9002, wicket_keeper: true }] }, { away_team: [{ position: 1, player_name: "Other Player", player_id: 9100 }] }],
    innings: [
      { team_batting_id: "1", bat: [{ batsman_id: me, how_out: bat[4], runs: String(bat[0]), balls: String(bat[1]), fours: String(bat[2]), sixes: String(bat[3]), fielder_id: "", bowler_id: "9100" }, { batsman_id: mate, how_out: "b", runs: "14", balls: "22", fours: "1", sixes: "0", fielder_id: "", bowler_id: "9100" }], bowl: [{ bowler_id: "9100", overs: "8", maidens: "1", runs: "31", wickets: "2", wides: "1", no_balls: "0" }] },
      { team_batting_id: "2", bat: Array.from({ length: Math.max(1, ct) }, (_, k) => ({ batsman_id: String(9100 + k), how_out: ct ? "ct" : "b", runs: "9", balls: "15", fours: "1", sixes: "0", fielder_id: ct ? me : "", bowler_id: mate })), bowl: bowl ? [{ bowler_id: me, overs: String(bowl[0]), maidens: String(bowl[1]), runs: String(bowl[2]), wickets: String(bowl[3]), wides: "2", no_balls: "0" }] : [] },
    ],
  });
  return [
    mk(1, "02/05", "Riverside CC", "W", [23, 38, 3, 0, "ct"], [5, 0, 24, 1], 1), mk(2, "16/05", "Hillbrook CC", "L", [8, 17, 1, 0, "b"], [6, 1, 31, 0], 0),
    mk(3, "06/06", "Marsh Green CC", "W", [47, 58, 6, 1, "lbw"], [4.3, 0, 19, 2], 0), mk(4, "27/06", "Kingsley CC", "D", [31, 44, 4, 0, "no"], null, 1),
    mk(5, "18/07", "Westfold CC", "W", [62, 71, 8, 1, "no"], [7, 2, 22, 3], 2), mk(6, "15/08", "Riverside CC", "L", [19, 25, 2, 0, "ct"], [5, 0, 33, 1], 0),
  ];
})();
window.PC_DEMO = async (body) => {
  await new Promise((r) => setTimeout(r, 300));
  if (body.code.toUpperCase() !== PC_DEMO_CODE) throw new Error("bad-code");
  if (body.season !== PC_DEMO_YEAR) return { name: "Sam", next: null, games: [] };
  // One game is held back so "Get my stats" has something new to find.
  const played = PC_DEMO_MATCHES.slice(0, body.done.length ? 6 : 5);
  return { name: "Sam", next: null, games: played.filter((m) => !body.done.includes(String(m.id))).map((m) => pcStatsFor(m, "9001")) };
};
