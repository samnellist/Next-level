// ---------- Play-Cricket: connect once, then games fill themselves in ----------
// Saved under one new key (cricket:playCricket). Games are added in the same
// shape as a typed log, so analysis, streaks, profile and trophies just work.
const PC_KEY = () => NL.ns + "cricket:playCricket";
async function pcLoad() {
  const r = await safeGet(PC_KEY());
  try {
    return r && r.value ? JSON.parse(r.value) : null;
  } catch (e) {
    return null;
  }
}
async function pcAsk(body) {
  if (typeof window.PC_DEMO === "function") return window.PC_DEMO(body);
  const res = await fetch("/.netlify/functions/playcricket", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  const data = await res.json().catch(() => ({ error: "play-cricket" }));
  if (data.error) throw new Error(data.error);
  return data;
}
function pcError(e) {
  if (e.message === "bad-code") return "That code isn't right. Check it with your club.";
  if (e.message === "not-set-up") return "Play-Cricket isn't switched on yet.";
  return "Couldn't reach Play-Cricket. Nothing was changed. Try again in a minute.";
}
async function pcFetchAll(code, done) {
  const games = [];
  const seen = new Set(done);
  let name = "";
  const now = new Date();
  const y = now.getFullYear();
  // First time, or before the new season starts, bring in last season as well.
  for (const season of !done.length || now.getMonth() < 4 ? [y - 1, y] : [y]) {
    let from = 0;
    for (let i = 0; i < 60 && from !== null; i++) {
      const r = await pcAsk({ code, done, from, season });
      name = r.name;
      r.games.forEach((g) => !seen.has(g.id) && (seen.add(g.id), games.push(g)));
      from = r.next;
    }
  }
  return { name, games: games.sort((a, b) => (a.date < b.date ? -1 : 1)) };
}
async function pcSaveGames(games, position) {
  const roleKey = CRICKET_POSITION_TO_ROLE[position];
  const key = `${NL.ns}cricket:${slugify(position)}`;
  const read = async (k, f) => {
    const r = await safeGet(k);
    return r && r.value ? JSON.parse(r.value) : f;
  };
  const matches = await read(NL.ns + "cricket:matches", []);
  const entries = await read(key, []);
  const act = await safeGet(`${key}:activeSeasonId`);
  let seasonId = act && act.value ? act.value : null;
  if (!seasonId) {
    const s = { ...emptySeason(""), yearGroup: "" };
    await window.storage.set(`${key}:seasons`, JSON.stringify([...(await read(`${key}:seasons`, [])), s]));
    await window.storage.set(`${key}:activeSeasonId`, s.id);
    seasonId = s.id;
  }
  games.forEach((g) => {
    const m = { ...emptyMatch(), date: g.date, opponent: g.opponent, result: g.result };
    matches.push(m);
    const e = makeEmptyCricketRoleEntry(roleKey);
    CRICKET_ROLE_FIELDS[roleKey].forEach((f) => {
      if (typeof g.stats[f.key] === "number") e[f.key] = g.stats[f.key];
    });
    entries.push({
      ...e, date: g.date, matchId: m.id, trainingId: null, mode: "match", category: null, ratings: emptyRatings(), logStyle: "quick",
      areaRatings: null, seasonId, goalWork: null, sharedWithTeam: false, sharedWithFamily: false, video: null, team: "", teamId: null,
      playCricket: { id: g.id, stats: g.stats },
    });
  });
  await window.storage.set(NL.ns + "cricket:matches", JSON.stringify(matches));
  await window.storage.set(key, JSON.stringify(entries));
  for (let i = 0; i < games.length; i++) await trackAchievement("match", "cricket");
}
function pcLine(s) {
  const out = [];
  if (s.runs !== undefined) out.push(`${s.runs}${s.timesOut ? "" : "*"}${s.ballsFaced !== undefined ? ` off ${s.ballsFaced}` : " runs"}`);
  if (s.oversBowled !== undefined) out.push(`${s.wickets || 0} for ${s.runsConceded || 0}`);
  const c = (s.catchesTaken || 0) + (s.keeperCatches || 0);
  if (c) out.push(`${c} catch${c === 1 ? "" : "es"}`);
  if (s.stumpings) out.push(`${s.stumpings} stumping${s.stumpings === 1 ? "" : "s"}`);
  return out.join(" · ") || "Played, no figures";
}
function PlayCricketCard({ position, onAdded }) {
  const [link, setLink] = useState(undefined);
  const [code, setCode] = useState("");
  const [open, setOpen] = useState(false);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const [added, setAdded] = useState(null);
  const [sure, setSure] = useState(false);
  const live = useRef(true);
  const working = useRef(false);
  const role = CRICKET_POSITION_TO_ROLE[position];
  useEffect(() => {
    live.current = true;
    pcLoad().then((l) => {
      if (!live.current) return;
      setLink(l);
      if (l && role && l.last !== skYmd(new Date())) get(l, true);
    });
    return () => {
      live.current = false;
    };
  }, []);
  async function get(l, quiet) {
    if (working.current) return;
    working.current = true;
    setBusy(true);
    setErr("");
    try {
      const { name, games } = await pcFetchAll(l.code, l.done || []);
      // Left the screen while it was loading: change nothing, it runs again next time.
      if (!live.current) return;
      if (games.length) await pcSaveGames(games, position);
      const next = { ...l, name, last: skYmd(new Date()), done: [...(l.done || []), ...games.map((g) => g.id)] };
      await window.storage.set(PC_KEY(), JSON.stringify(next));
      setLink(next);
      setOpen(false);
      if (games.length) {
        setAdded(games);
        nlSound("save");
        onAdded && onAdded();
      } else if (!quiet) nlToast("You're up to date. No new games.");
    } catch (e) {
      if (live.current && !quiet) setErr(pcError(e));
    } finally {
      working.current = false;
      if (live.current) setBusy(false);
    }
  }
  async function disconnect() {
    if (!sure) return setSure(true);
    setSure(false);
    const kept = { ...link, code: "", off: true };
    await window.storage.set(PC_KEY(), JSON.stringify(kept));
    setLink(kept);
  }
  if (link === undefined) return null;
  const on = !!(link && link.code);
  return (
    <section className="nl-panel pc-card">
      <div className="nl-panel-hd">
        <h2>Play-Cricket</h2>
        {on && <button type="button" className="nl-link" onClick={disconnect} onBlur={() => setSure(false)}>{sure ? "Tap again to disconnect" : "Disconnect"}</button>}
      </div>
      {!role ? (
        <p className="pc-p">Pick your cricket position in Settings first, then you can connect.</p>
      ) : on ? (
        <>
          <p className="pc-p">Connected as {link.name}. New games are added when you open the app.</p>
          <button type="button" className="nl-btn pc-go" disabled={busy} onClick={() => get(link)}>{busy ? "Getting your games…" : "Get my stats"}</button>
          {err && <p className="nl-err" role="alert">{err}</p>}
        </>
      ) : (
        <>
          <p className="pc-p">Connect once and your match stats fill themselves in.</p>
          <button type="button" className="nl-btn-ghost pc-go" onClick={() => setOpen(true)}>Connect Play-Cricket</button>
        </>
      )}
      {open && (
        <NLSheet title="Connect Play-Cricket" onClose={() => !busy && setOpen(false)}>
          <p className="pc-p">Type the private code your club gave you. It only opens your own stats.</p>
          <input className="pc-code" type="text" aria-label="Your club code" autoCapitalize="none" autoCorrect="off" spellCheck="false" value={code} onChange={(e) => (setCode(e.target.value), setErr(""))} />
          {err && <p className="nl-err" role="alert">{err}</p>}
          <button type="button" className="nl-btn pc-go" disabled={busy || !code.trim()} onClick={() => get({ ...(link || {}), off: false, code: code.trim() })}>{busy ? "Getting your games…" : "Connect"}</button>
        </NLSheet>
      )}
      {added && (
        <NLSheet title={`${added.length} game${added.length === 1 ? "" : "s"} added`} onClose={() => setAdded(null)}>
          <ul className="pc-list">
            {added.slice().reverse().map((g) => (
              <li key={g.id}><span><b>{g.opponent}</b><small>{skParse(g.date).toLocaleDateString("en-GB", { day: "numeric", month: "short" })} · {g.result}</small></span><strong>{pcLine(g.stats)}</strong></li>
            ))}
          </ul>
          <button type="button" className="nl-btn pc-go" onClick={() => setAdded(null)}>Done</button>
        </NLSheet>
      )}
    </section>
  );
}

