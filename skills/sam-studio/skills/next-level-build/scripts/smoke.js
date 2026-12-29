// Opens the built apps on a phone-size screen with made-up people and taps through every main page.
//   node smoke.js <folder with dist/> <output folder> [sport]
// The real database is cut off, so no real account or data can be touched. PASS = no crash, no "undefined"/"NaN", nothing off the side.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), cp = require('child_process');
const dir = path.resolve(process.argv[2]), out = path.resolve(process.argv[3]), only = process.argv[4]; fs.mkdirSync(out, { recursive: true });
const S = ['cricket', 'football', 'rugby', 'hockey', 'golf'].filter(s => !only || s === only), nm = path.join(dir, 'node_modules');
if (!fs.existsSync(nm + '/react/umd')) cp.execSync('npm i --no-save --silent esbuild react@18.2.0 react-dom@18.2.0', { cwd: dir, stdio: 'inherit' });
const lib = u => /react-dom/.test(u) ? nm + '/react-dom/umd/react-dom.production.min.js' : /\/react\//.test(u) ? nm + '/react/umd/react.production.min.js' : null;
(async () => {
  const b = await chromium.launch(); let bad = 0; const fail = t => { bad++; console.log('FAIL  ' + t); };
  for (const s of S) for (const role of ['new visitor', 'player', 'coach']) {
    const c = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1, serviceWorkers: 'block' }), p = await c.newPage(), who = `${s} ${role}`; let page = 'start';
    await p.route('**/*', r => { const u = r.request().url(); if (u.startsWith('http://app.test/')) { const n = new URL(u).pathname, f = ['dist', 'site', '.'].map(d => path.join(dir, d, n)).find(f => fs.existsSync(f)); return f ? r.fulfill({ path: f, contentType: f.endsWith('.html') ? 'text/html' : undefined }) : r.fulfill({ status: 404, body: '' }); } const f = lib(u); return f ? r.fulfill({ path: f, contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' } }) : r.abort(); });
    p.on('pageerror', e => fail(`${who}, ${page}: ${e.message.slice(0, 200)}`)); p.on('dialog', d => d.dismiss());
    if (role !== 'new visitor') await p.addInitScript(([s, role]) => { const n = 'Test ' + role; if (!localStorage['profile:data']) { localStorage['profile:data'] = JSON.stringify({ username: n, email: 'test@example.com', age: 16, sex: 'male', role, registrations: { [s]: [role] }, roles: { [s]: role }, joinedAt: 1767225600000 }); localStorage['nlx:tourDone'] = '1'; } }, [s, role]);
    await p.goto(`http://app.test/${s}.html`); await p.waitForTimeout(700);
    const look = async n => {
      page = n; const r = await p.evaluate(() => { const t = document.body.innerText, w = document.documentElement.clientWidth, B = [...document.querySelectorAll('button,a[href]')].filter(e => e.offsetParent), scroller = e => { for (e = e.parentElement; e; e = e.parentElement) if (/(auto|scroll|hidden)/.test(getComputedStyle(e).overflowX)) return true; }; return { len: t.trim().length, odd: (t.match(/.{0,25}\b(undefined|NaN|\[object Object\]|Infinity)\b.{0,25}/) || [])[0], wide: document.documentElement.scrollWidth > w + 1 && ([...document.querySelectorAll('body *')].find(e => e.getBoundingClientRect().right > w + 2 && !scroller(e)) || {}).className, blank: B.filter(e => !e.innerText.trim() && !e.getAttribute('aria-label') && !e.getAttribute('aria-labelledby') && !e.title).length, small: B.filter(e => { const r = e.getBoundingClientRect(); return r.height < 32 && r.height > 0; }).length }; });
      if (r.len < 20) fail(`${who}, ${n}: page is blank`); if (r.odd) fail(`${who}, ${n}: shows "${r.odd.trim()}"`); if (r.wide !== false) fail(`${who}, ${n}: runs off the side (${r.wide || 'unknown part'})`); if (r.blank) fail(`${who}, ${n}: ${r.blank} button(s) with no name for screen readers`); if (r.small) console.log(`LOOK  ${who}, ${n}: ${r.small} button(s) under 32 px tall`);
      await p.screenshot({ path: `${out}/${s}_${role.replace(' ', '_')}_${n.toLowerCase().replace(/[^a-z]+/g, '-')}.jpg`, type: 'jpeg', quality: 70 });
    };
    await look('start');
    if (role !== 'new visitor') {
      const tabs = await p.$$eval('.bottom-nav button', B => B.map(e => e.innerText.trim())); if (tabs.length < (role === 'coach' ? 2 : 5)) fail(`${who}: only ${tabs.length} tabs in the bottom bar`);
      for (let i = 0; i < tabs.length; i++) { await p.click(`.bottom-nav button >> nth=${i}`); await p.waitForTimeout(350); await look(tabs[i]); }
      await p.click('.bottom-nav button >> nth=0'); await p.waitForTimeout(250);
      const log = p.locator('button:visible', { hasText: role === 'coach' ? /team|player/i : /log/i }).first(); if (await log.count()) { await log.click(); await p.waitForTimeout(500); await look(role === 'coach' ? 'first team button' : 'first log button'); }
    }
    await c.close(); console.log(`done  ${who}`);
  }
  await b.close(); console.log(bad ? `${bad} problem(s)` : `PASS. Now look at the pictures in ${out}`); process.exit(bad ? 1 : 0);
})();
