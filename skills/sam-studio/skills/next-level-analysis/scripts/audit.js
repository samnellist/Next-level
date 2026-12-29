// Runs the app's own analysis code outside the browser and checks it.
//   node audit.js <folder with cricket.html ...> [sport] [--table]   needs esbuild installed in that folder (npm i --no-save esbuild)
const fs = require('fs'), path = require('path'), vm = require('vm'), { createRequire } = require('module');
const dir = path.resolve(process.argv[2] || '.'), only = process.argv.slice(3).find(a => !a.startsWith('--')), table = process.argv.includes('--table');
const esb = createRequire(path.join(dir, 'x.js'))('esbuild'), S = ['cricket', 'football', 'rugby', 'hockey', 'golf'].filter(s => !only || s === only);
let bad = 0; const note = (k, s, t) => { if (k === 'FAIL') bad++; console.log(`${k}  ${s}: ${t}`); };
for (const s of S) {
  const h = fs.readFileSync(path.join(dir, s + '.html'), 'utf8'), a = h.indexOf('<script type="text/babel"'), b = h.indexOf('>', a) + 1;
  if (a < 0) { note('FAIL', s, 'no JSX source found: this looks like a compiled copy, use the source file'); continue; }
  const js = esb.transformSync(h.slice(b, h.indexOf('</script>', b)), { loader: 'jsx', target: 'es2020' }).code, U = s.toUpperCase(), C = s[0].toUpperCase() + s.slice(1);
  const stub = () => new Proxy(function () {}, { get: (t, k) => k === Symbol.toPrimitive ? () => '' : k === 'length' ? 0 : k === Symbol.iterator ? function* () {} : stub(), apply: () => stub(), construct: () => stub(), set: () => true, has: () => true });
  const names = `metrics:typeof ${U}_RING_METRICS!=='undefined'?${U}_RING_METRICS:null,rules:${U}_COUNT_RULES,cards:${U}_ROLE_CARDS,chart:${U}_ROLE_CHART_CONFIG,fields:${U}_ROLE_FIELDS,meta:${U}_ROLE_META,role:analyse${C}Role,compare:compareToAverage,dir:statDirection,tips:buildTipCards,drills:drillsForItem`;
  const w = { console, setTimeout: () => 0, clearTimeout() {}, setInterval: () => 0, Map, Set, Math, JSON, Date, URL, localStorage: { getItem: () => null, setItem() {}, removeItem() {} }, navigator: { userAgent: '' }, location: { search: '', pathname: '/', hash: '' }, document: stub(), React: stub(), ReactDOM: stub(), firebase: stub() };
  w.window = w; w.self = w; w.globalThis = w; w.addEventListener = () => {}; w.matchMedia = () => ({ matches: false, addEventListener() {} });
  let A; try { A = vm.runInNewContext(`(function(){${js}\n;return {${names}}})()`, w); } catch (e) { note('FAIL', s, 'could not load: ' + e.message); continue; }
  const roles = Object.keys(A.fields), all = new Set(roles.flatMap(r => A.fields[r].map(f => f.key)));
  if (table) { for (const m of A.metrics) console.log(`${s} | ${m.label} | ${[].concat(m.num).join('+')} / ${m.den.join('+')}${m.mult !== undefined ? ' x' + m.mult : ' %'} | good ${m.lowerBetter ? '<=' : '>='}${m.good} ok ${m.ok} | min ${m.minN || 5}`); console.log(s, 'count rules:', A.rules.map(r => `${r.key}${r.perLog ? '/log' : ''} ${r.below !== undefined ? '<=' + r.below : '>=' + r.min} ${r.kind}`).join('; ')); console.log(s, 'roles:', roles.map(r => `${r}(${A.fields[r].length})`).join(' ')); }
  for (const m of A.metrics) {
    for (const k of [].concat(m.num, m.den)) if (!all.has(k)) note('FAIL', s, `metric "${m.label}" uses field ${k}, which no position logs`);
    if (m.lowerBetter ? m.good > m.ok : m.good < m.ok) note('FAIL', s, `metric "${m.label}" thresholds are the wrong way round`);
    if (!/{v}/.test(m.goodMsg || '{v}') || !/{v}/.test(m.badMsg || '{v}')) note('LOOK', s, `metric "${m.label}" message never shows the number`);
    for (const r of roles) { const F = new Set(A.fields[r].map(f => f.key)), miss = [].concat(m.num, m.den).filter(k => !F.has(k)); if (F.has([].concat(m.num)[0]) && miss.length && miss.length < [].concat(m.num, m.den).length && m.den.some(k => F.has(k))) note('FAIL', s, `${r}: "${m.label}" is worked out but ${miss.join(', ')} can't be logged there, so the figure is wrong`); }
  }
  for (const r of A.rules) if (!all.has(r.key)) note('FAIL', s, `count rule uses field ${r.key}, which no position logs`);
  for (const r of roles) {
    const F = A.fields[r], keys = F.map(f => f.key), dup = keys.filter((k, i) => keys.indexOf(k) !== i); if (dup.length) note('FAIL', s, `${r}: duplicate fields ${dup}`);
    for (const c of A.cards[r] || []) { if (c.key && !keys.includes(c.key)) note('FAIL', s, `${r}: card "${c.label}" uses ${c.key}, not logged there`); if (c.metric && !A.metrics.find(m => m.label === c.metric)) note('FAIL', s, `${r}: card "${c.label}" names a metric that doesn't exist`); }
    const mk = v => Object.assign({ id: 'x' + v, date: '2026-01-01' }, Object.fromEntries(keys.map(k => [k, v])));
    for (const [n, L] of [['nothing', []], ['all zeros', [mk(0)]], ['small', [mk(1), mk(3)]], ['large', [mk(40)]], ['text numbers', [Object.fromEntries(keys.map(k => [k, '4']))]], ['missing fields', [{ id: 1 }]]]) {
      try { const o = A.role(r, L); const t = JSON.stringify(o); if (/NaN|undefined|Infinity|{v}/.test(t || '')) note('FAIL', s, `${r} with ${n}: shows NaN, undefined or {v}`); if (n === 'all zeros' && o && (o.good.length || o.bad.length)) note('LOOK', s, `${r}: an empty log still gets a verdict: ${[...o.good, ...o.bad][0]}`); if (o) for (const c of A.tips(s, o, null)) if (!c.drills || !c.drills.length) note('LOOK', s, `${r}: "${c.title}" has no drill`); } catch (e) { note('FAIL', s, `${r} with ${n}: crashes: ${e.message}`); }
    }
  }
  const D = {}; for (const r of roles) for (const f of A.fields[r]) { D[f.key] = [A.dir(f.key), f.label]; }
  for (const [k, [d, l]] of Object.entries(D)) { const m = A.metrics.find(m => [].concat(m.num).includes(k) && !m.den.includes(k)); if (m && d === 1 && m.lowerBetter) note('FAIL', s, `"${l}" (${k}) counts as better when higher in "Compared with your average", but "${m.label}" treats it as bad`); if (m && d === -1 && !m.lowerBetter) note('FAIL', s, `"${l}" (${k}) counts as worse when higher in the comparison, but "${m.label}" treats it as good`); }
  const nums = new Set(A.metrics.filter(m => !m.lowerBetter).flatMap(m => [].concat(m.num)));
  for (const m of A.metrics) if (!m.lowerBetter) { for (const k of m.den) if (!nums.has(k) && D[k] && D[k][0] === 1 && m.den.some(q => nums.has(q))) note('FAIL', s, `more "${D[k][1]}" (${k}) shows as better in "Compared with your average", but it lowers "${m.label}"`); for (const k of [].concat(m.num)) if (D[k] && D[k][0] === 0) note('FAIL', s, `more "${D[k][1]}" (${k}) never shows as better, but it raises "${m.label}"`); }
  for (const r of A.rules) if (!r.perLog && r.kind === 'bad') note('LOOK', s, `"${r.key}" is judged on the total, so with enough logs the warning never goes away`);
  if (s === 'cricket') { const f = (o) => A.role('csb', [Object.assign(Object.fromEntries(A.fields.csb.map(f => [f.key, 0])), { id: 1, oversBowled: o, runsConceded: 27, wickets: 1 })]); const v = f(4.3).pcts['Economy']; if (Math.abs(v - 6) > .01) note('FAIL', s, `4.3 overs (27 balls) for 27 runs gives economy ${v.toFixed(2)}; it should be 6.00`); const t = A.role('csb', [4.3, 4.3].map((o, i) => Object.assign(Object.fromEntries(A.fields.csb.map(f => [f.key, 0])), { id: i, oversBowled: o, runsConceded: 27 }))).totals.oversBowled; if (Math.abs(t - 9) > .01) note('FAIL', s, `two spells of 4.3 overs add up to ${t}; it should be 9`); }
  if (table) console.log(s, 'higher is better:', Object.keys(D).filter(k => D[k][0] === 1).join(' '), '\n' + s, 'lower is better:', Object.keys(D).filter(k => D[k][0] === -1).join(' '), '\n' + s, 'neutral:', Object.keys(D).filter(k => D[k][0] === 0).join(' '));
  console.log(`${s}: ${A.metrics.length} metrics, ${A.rules.length} count rules, ${roles.length} positions checked`);
}
console.log(bad ? `${bad} problem(s)` : 'PASS'); process.exit(bad ? 1 : 0);
