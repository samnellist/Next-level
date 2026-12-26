# Makes a separate cricket test version. The real cricket.html is only read.
import subprocess, sys, pathlib
H = pathlib.Path(__file__).parent; R = H.parent; out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
t = (R / "cricket.html").read_text()
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80]); t = t.replace(a, b)
sub("// ---------- Home for players ----------\n", (H / "app-part.jsx").read_text() + "// ---------- Home for players ----------\n")
sub("  const [sheet, setSheet] = useState(null);\n  const team = useMyTeam();\n  const fam = useMyFamily();\n  const grouped", "  const [sheet, setSheet] = useState(null);\n  const [rev, setRev] = useState(0);\n  const team = useMyTeam();\n  const fam = useMyFamily();\n  const grouped")
sub("""      setD({ all, w: nlWeek(all), goal, stats, unlocked });
    })();
    return () => {
      live = false;
    };
  }, []);""", """      setD({ all, w: nlWeek(all), goal, stats, unlocked });
    })();
    return () => {
      live = false;
    };
  }, [rev]);""")
sub("""Log a session</button>
      </section>

      {!hideStart &&""", """Log a session</button>
      </section>

      <PlayCricketCard position={profile.mainPosition} onAdded={() => setRev((n) => n + 1)} />

      {!hideStart &&""")
sub("""            {mode === "match" && matchStage === "setup" && (
              <div className="card match-bar">
                <h3>{CRICKET_UI.matchWord}</h3>""", """            {mode === "match" && matchStage === "setup" && (
              <PlayCricketCard
                position={activeLabel}
                onAdded={async () => {
                  const get = async (k) => {
                    const r = await safeGet(k);
                    return r && r.value ? r.value : null;
                  };
                  setMatches(JSON.parse((await get(ns + "cricket:matches")) || "[]"));
                  setEntries(JSON.parse((await get(storageKey)) || "[]"));
                  setSeasons(JSON.parse((await get(`${storageKey}:seasons`)) || "[]"));
                  setActiveSeasonId(await get(`${storageKey}:activeSeasonId`));
                }}
              />
            )}
            {mode === "match" && matchStage === "setup" && (
              <div className="card match-bar">
                <h3>{CRICKET_UI.matchWord}</h3>""")
i = t.rindex("</style>"); 
j = t.index(".nl-goal > .nl-btn-ghost"); t = t[:j] + (H / "app-part.css").read_text() + t[j:]
import re
# Test only: no accounts or cloud, and its own separate storage.
t, n = re.subn(r'<script src="https://www\.gstatic\.com/firebasejs/[^"]+"></script>\n', "", t); assert n == 3
t, _ = re.subn(r'<link rel="manifest"[^>]*>\n', "", t)
box = """<script>
(() => {
  const K = "nl-playcricket-test";
  let m = {};
  try { m = JSON.parse(window.localStorage.getItem(K) || "{}"); } catch (e) {}
  const real = (() => { try { return window.localStorage; } catch (e) { return null; } })();
  const save = () => { try { real && real.setItem(K, JSON.stringify(m)); } catch (e) {} };
  if (!m["profile:data"]) {
    m = { "profile:data": JSON.stringify({ username: "sam", email: "sam@example.com", age: 19, mainPosition: "Batting All-Rounder", registrations: { cricket: ["player"] }, roles: { cricket: "player" }, positions: { cricket: "Batting All-Rounder" } }), "u:sam:cricket:teamSkipped": "1", "nlx:startHidden": "1", "nlx:tourDone": "1" };
    save();
  }
  const api = { getItem: (k) => (k in m ? m[k] : null), setItem: (k, v) => { m[k] = String(v); save(); }, removeItem: (k) => { delete m[k]; save(); }, clear: () => { m = {}; save(); }, key: (i) => Object.keys(m)[i] || null };
  const p = new Proxy(api, { get: (t, k) => (k === "length" ? Object.keys(m).length : k in t ? t[k] : m[k]), ownKeys: () => Object.keys(m), getOwnPropertyDescriptor: (t, k) => (k in m ? { value: m[k], enumerable: true, configurable: true } : undefined) });
  Object.defineProperty(window, "localStorage", { value: p, configurable: true });
  window.pcTestReset = () => { m = {}; save(); location.reload(); };
})();
""" + (H / "core.js").read_text() + (H / "demo.js").read_text() + "</script>\n"
k = t.index("<script"); t = t[:k] + box + t[k:]
note = '<div style="position:relative;z-index:5;padding:10px 72px 10px 16px;background:#15233B;color:#DDE3EA;font:600 14px/1.45 Barlow,sans-serif;">Test version. Everything here is made up.<br>Code to connect: TEST-CRICKET-1 <button type="button" onclick="pcTestReset()" style="margin-left:6px;min-height:32px;padding:0 12px;border:1px solid #34476A;border-radius:8px;background:none;color:#8AB6FF;font:inherit">Start again</button></div>\n'
t = t.replace('<div id="root">', note + '<div id="root">', 1); assert note in t
O = '<script type="text/babel" data-presets="react">'; a = t.index(O); b = t.index("</script>", a)
r = subprocess.run([str(R / "node_modules/.bin/esbuild"), "--loader=jsx", "--target=es2017", "--minify", "--legal-comments=none"], input=t[a + len(O):b], capture_output=True, text=True); assert r.returncode == 0, r.stderr[:900]
t = t[:a] + "<script>" + r.stdout.replace("</script", "<\\/script") + t[b:]
t = re.sub(r'<script src="[^"]*babel-standalone[^"]*"></script>\n', "", t)
t = re.sub(r"<title>.*?</title>", "<title>Next Level Cricket: Play-Cricket test</title>\n<meta name=\"claude:search\" content=\"A test version of a cricket stats app. Connect a made-up Play-Cricket account and match stats, analysis and charts fill in by themselves. Dark blue phone app.\">", t, count=1)
(out / "index.html").write_text(t); print("test version", len(t) // 1024, "KB")
