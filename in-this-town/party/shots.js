import { Person, box, basketball, emote, burst, car, put, people, crowd, bunch, disco, rain, tint, vignette, sign, banner, THREE, ease, lerp } from 'town';
const N = -7.4, Y = .2, X = 1200, kid = { button: 0 }, STEP = .17;
export function setup(scene) {
  const c = { ...people(22), me: new Person({ shirt: '#ff7a1a', trim: '#fff3df', pants: '#2b3f73', hair: '#5a321c', style: 'spiky', hoodie: 1, phones: '#2fd3c5', print: '#fff3df', ...kid }), gus: new Person({ shirt: '#2fae5b', trim: '#ffe14d', pants: '#5b5f6b', hair: '#1d1a1a', style: 'fringe', hoodie: 1, hat: '#ffe14d', skin: '#8a5a3a', ...kid }), dad: new Person({ shirt: '#3b78c9', pants: '#6b5640', style: 'fringe', ...kid }), mum: new Person({ shirt: '#e0554b', trim: '#ffe1d6', pants: '#3a3f55', style: 'long', hair: '#7a3b1e', ...kid }), dale: new Person({ shirt: '#ffd257', trim: '#8c5a1e', pants: '#4c5a3c', style: 'bald', skin: '#ffd6b0', ...kid }), big: new Person({ shirt: '#5a2fb0', trim: '#ffd400', pants: '#1d1a24', hair: '#1d1a1a', style: 'fringe', size: 1.55, ...kid }),
    z: emote('ZZZ', '#9fd0ff'), party: burst(90), party2: burst(70), ball: basketball(), bald: basketball(), lamp: new THREE.Group(), pizza: new THREE.Group(), car: car('#e33d35'), s1: sign('US 41|THEM 42', 6, '#ffd400', '#1a1d28'), s2: sign('US 43|THEM 42', 7, '#5ad469', '#1a1d28') };
  for (let i = 0; i < 12; i++) c['k' + i] = basketball(); c.bald.clear(); const bm = new THREE.Mesh(new THREE.SphereGeometry(.72, 24, 16), new THREE.MeshStandardMaterial({ color: '#f3b083', roughness: .25 })); bm.castShadow = true; c.bald.add(bm);
  for (let i = 0; i < 90; i++) { const a = i * 2.4, u = 1 - 2 * (i + .5) / 90, r = Math.sqrt(1 - u * u); const b = box(.34, .34, .1, new THREE.MeshStandardMaterial({ color: '#fff', emissive: ['#ff5fc0', '#58b7ff', '#ffe14d', '#fff'][i % 4], emissiveIntensity: .9 }), Math.cos(a) * r * 1.6, u * 1.6, Math.sin(a) * r * 1.6, 0); b.lookAt(0, 0, 0); b.castShadow = false; c.lamp.add(b); } c.lamp.add(box(.06, 9, .06, '#ccc', 0, 5.6, 0, 0));
  for (const [r, h, q, y] of [[1.4, .16, '#e2a24a', 0], [1.2, .1, '#ffd257', .1]]) { const x = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 20), new THREE.MeshStandardMaterial({ color: q })); x.position.y = y; c.pizza.add(x); } for (let i = 0; i < 6; i++) c.pizza.add(box(.36, .08, .36, '#d8322f', Math.cos(i * 1.05) * .75, .17, Math.sin(i * 1.05) * .75, .04));
  for (const o of Object.values(c)) scene.add(o.root || o); return c;
}
const D = (g, t) => disco(g, t), V = g => vignette(g, .55);
const dance = (c, t, n = 15, x = 0, z = -4) => { crowd(c, n, bunch(x, z, 0, .05, 5, 3), t, 'dance', i => i % 3 ? 'happy' : 'smug'); put(c.lamp, x, 11 + Math.sin(t) * .2, z - 3, 0, t * 2, 0); };
const street = (c, t) => { crowd(c, 15, i => [-4 + Math.floor(i / 5) * 3.4, (i % 5 - 2) * 2.5, -1.57, .05], t, 'dance', i => i % 3 ? 'happy' : 'smug'); put(c.lamp, 1, 13 + Math.sin(t) * .2, 0, 0, t * 2, 0); };
// p bounces ball b; beat = seconds a bounce (STEP = flat out)
const drib = (p, b, x, y, z, t, r = .3, beat = .28, face = 'angry', low = 0) => { const s = p.size; p.beat = beat; p.at(x, y, z, r).pose('dribble', t).face(face); const q = Math.abs(Math.cos(t * Math.PI / beat)), fx = -1.5 * s, fz = 1.7 * s; put(b, x + fx * Math.cos(r) + fz * Math.sin(r), y + .72 * s + q * (low || 1.9) * s, z - fx * Math.sin(r) + fz * Math.cos(r), t * 14); b.scale.setScalar(s); };
// six "huss"es in one breath: three very quick shots, two bounces each, and the words pile up
const HC = ['#fff', '#ffd400', '#ff7a1a'];
const pile = n => (g, t) => { const k = Math.min(5, n * 2 + Math.floor(t / STEP)); for (let i = Math.max(0, k - 1); i <= k; i++) { const age = i === k ? t - (i - n * 2) * STEP : 1; g.save(); g.globalAlpha = i === k ? 1 : .55; banner(g, 'HUSS', Math.max(.05, age), HC[i % 3], 440 - (k - i) * 210); g.restore(); } };
const HUSS = (y, x, z, mood) => [{ mood, cam: [[x + 1.6, y + 4.6, z + 7.4], [x + 1.3, y + 4.5, z + 6.8]], look: [[x - .5, y + 3.3, z]], boom: 0, play: (c, t) => drib(c.me, c.ball, x, y, z, t, .1, STEP), over: pile(0) },
  { mood, cam: [[x + 3.6, y + 2.4, z + 6.6], [x + 3.3, y + 2.4, z + 6.1]], look: [[x - .4, y + 3.4, z]], boom: 0, play: (c, t) => drib(c.me, c.ball, x, y, z, t, -.3, STEP), over: pile(1) },
  { mood, cam: [[x + .2, y + 5, z + 5.6], [x + .1, y + 5, z + 5]], look: [[x - .3, y + 4, z]], boom: 0, shake: .05, play: (c, t) => drib(c.me, c.ball, x, y, z, t, 0, STEP), over: pile(2) }];
const fans = (c, t, pose = 'cheer', face = 'happy', n = 22, from = 0) => crowd(c, n, i => [X - 15 + (i % 11) * 3, -21 - Math.floor(i / 11) * 2.6, 0, 1.35 + Math.floor(i / 11) * 1.3], t, pose, face);
const arcTo = (b, a, e, h, k, t) => put(b, lerp(a[0], e[0], k), lerp(a[1], e[1], k) + Math.sin(k * Math.PI) * h, lerp(a[2], e[2], k), -t * 9);
const HOOP = [X, 9.4, -13.5];
const everyone = (c, t, beat = .28) => { const L = [c.gus, c.mum, c.dad, c.dale, c.p0, c.p1, c.p2, c.p3, c.p4, c.p5, c.p6, c.p7]; L.forEach((p, i) => drib(p, c['k' + i], -5 + (i >> 1) * 4.4, .05, (i % 2 ? 1 : -1) * (2.7 + (i >> 1) % 2 * 1.3), t + (beat === STEP ? 0 : i * .07), -1.57, beat, 'angry')); };
export const shots = [
  [{ mood: 'night', cam: [[-34, 13, 0], [-22, 8.4, 0]], look: [[2, 7, 0], [2, 6.4, 0]], play: (c, t) => { street(c, t); c.party.at(-2, 11, 0, t, 5); }, over: D },
   { mood: 'night', cam: [[-5, 4.4, 8], [4, 4.4, 8]], linear: 1, look: [[-2, 4.4, -4], [2, 4.4, -4]], play: (c, t) => dance(c, t + 3), over: D }],
  // except me
  [{ mood: 'night', cam: [[3, 5, 11], [2, 4.8, 8]], look: [[-.3, 3.8, 0]], play: (c, t) => drib(c.me, c.ball, 0, .05, 0, t, .1) }],
  HUSS(.05, 0, 0, 'night'),
  // Friday
  [{ mood: 'night', cam: [[3, 5, 12], [-1, 4.8, 10]], look: [[0, 4.6, -5]], play: (c, t) => { dance(c, t + 5); c.party2.at(-3, 9, -2, t, 5); }, over: D }],
  // I dribbled till midnight
  [{ mood: 'night', cam: [[7, 18, 104], [5, 17.6, 103]], look: [[-.4, 16.6, 94]], play: (c, t) => drib(c.me, c.ball, 0, 13.8, 94, t, .2) }],
  HUSS(13.8, 0, 94, 'night'),
  // pizza
  [{ cam: [[602, 6, 12], [601, 5.6, 10]], look: [[600, 4.6, -1]], play: (c, t) => { crowd(c, 5, i => [594 + i * 3, -2.4, 0, 0], t, i => i % 2 ? 'cheer' : 'wave', 'happy'); put(c.pizza, 600, 3.45, 1.4, 0, t); } }],
  // free throws
  [{ cam: [[X + 5, 5.4, 4], [X + 4, 5.6, 3]], look: [[X, 7, -9]], play: (c, t) => { c.me.at(X, .05, -5, Math.PI).pose('shoot', t).face('angry'); const k = Math.min(1, Math.max(0, (t - .15) / .7)); if (k < 1) arcTo(c.ball, [X, 6.4, -5.8], HOOP, 3, k, t); else put(c.ball, X, Math.max(.8, 9.4 - (t - .85) * 14), -13.5, t * 5); } }],
  // Gus
  [{ mood: 'sunset', cam: [[2, 5, 9], [1, 4.9, 7.4]], look: [[0, 4.1, N]], play: (c, t) => { c.gus.at(2.4, Y, N, -.7).pose(t < .8 ? 'wave' : 'shrug', t).face('happy'); drib(c.me, c.ball, -1.8, Y, N, t, .2); } }],
  // one more shot
  [{ mood: 'sunset', cam: [[X - 7, 4.4, 2], [X - 6, 4.8, 1]], look: [[X - .6, 6.6, -8]], play: (c, t) => { c.me.at(X, .05, -5, Math.PI - .2).pose('shoot', t).face('smug'); const k = Math.min(1, Math.max(0, (t - .3) / .7)); arcTo(c.ball, [X, 6.4, -5.8], HOOP, 3, k, t); } }],
  // mum and dad
  [{ mood: 'night', cam: [[-2, 4.8, 7], [1, 4.8, 6]], look: [[0, 4.4, -2]], play: (c, t) => { crowd(c, 10, bunch(0, -5, 0, .05, 5, 3), t, 'dance', 'happy'); c.dad.at(-1.9, .05, -1.4, .1).pose('dance', t).face('happy'); c.mum.at(1.9, .05, -1.4, -.1).pose('dance', t + .4).face('happy'); put(c.lamp, 0, 11, -5, 0, t * 2); }, over: D }],
  // Mr. Dale
  [{ mood: 'night', cam: [[3, 4, 11], [1.4, 4.6, 9]], look: [[0, 5.4, -2]], play: (c, t) => { put(c.car, 0, .05, -2); c.dale.at(-.3, 2.95, -2, 0).pose('dance', t).face('happy'); crowd(c, 8, i => [(i % 2 ? 1 : -1) * (4.6 + (i >> 1) * 1.8), -3 - (i >> 1) * 1.6, 0, .05], t, 'cheer', 'happy'); c.party.at(0, 7, -2, t, 5); }, over: D }],
  // waved
  [{ cam: [[603.4, 5, 7], [602.6, 5, 5.6]], look: [[600, 4.6, -3]], play: (c, t) => crowd(c, 8, bunch(600, -3, 0, 0, 4, 2.7, 1.9), t, 'wave', 'happy'), over: D }],
  // I was busy
  [{ mood: 'night', cam: [[2.6, 4.8, 3], [1.8, 4.8, 1.6]], look: [[-.4, 3.9, N]], play: (c, t) => drib(c.me, c.ball, 0, Y, N, t, .1) }],
  HUSS(.2, 0, N, 'night'),
  // dark, rain
  [{ mood: 'dark', cam: [[X + 3, 5, 5], [X + 2, 4.8, 4]], look: [[X - .5, 3.8, -5]], play: (c, t) => drib(c.me, c.ball, X, .05, -5, t, .1, .22) },
   { mood: 'storm', cam: [[X - 4, 4.4, 5], [X - 3, 4.4, 4]], look: [[X - .5, 3.8, -5]], play: (c, t) => drib(c.me, c.ball, X, .05, -5, t, -.1, .22), over: (g, t) => { rain(g, t); vignette(g, .45); } }],
  // ball went bald
  [{ mood: 'sunset', cam: [[.4, 4.6, 7], [.2, 4.5, 5]], look: [[0, 3.9, 0]], play: (c, t) => { c.me.at(0, .05, 0, 0).pose('hold', t).face('flat'); put(c.bald, 0, 2.95, 1.9, 0, t); } }],
  // big game
  [{ cam: [[X - 9, 9, 24], [X - 5, 7, 18]], look: [[X, 5.6, -10]], play: (c, t) => { fans(c, t); c.party.at(X, 9, -8, t, 5); c.me.at(X - 4, .05, -2, Math.PI).pose('stand', t); c.gus.at(X - 7, .05, -5, Math.PI).pose('stand', t); c.big.at(X + 3, .05, -8, 0).pose('proud', t).face('smug'); c.dad.at(X + 8, .05, -4, Math.PI); } }],
  // ten seconds left, one point down
  [{ cam: [[X + 1.4, 8.6, 4], [X + 1, 8.4, 2]], look: [[X, 7.2, -10]], boom: .05, play: (c, t) => { put(c.s1, X, 9, -10); fans(c, t, 'stand', 'nervous'); }, over: V },
   { cam: [[X + 1, 5, 2.6], [X + .6, 5, 1.6]], look: [[X, 4.4, -4]], play: (c, t) => { c.me.at(X, .05, -4, 0).pose('stand', t).face('nervous'); fans(c, t, 'stand', 'nervous'); }, over: (g, t) => banner(g, String(10 - Math.floor(t * 3)), (t * 3 % 1) / 3, '#ff4d3d', 340) }],
  // too tired to run
  [{ cam: [[X - 3, 5, 8], [X + 1, 4.8, 6.6]], look: [[X, 2.6, -3]], play: (c, t) => { crowd(c, 4, i => [X - 4.6 + i * 3, -3 - i % 2, 0, .05], t, i => i % 2 ? 'sit' : 'sad', i => i % 2 ? 'closed' : 'sad'); c.z.at(X - 1.6, 6.4, -4, t, 2.2); } }],
  // Gus passed
  [{ cam: [[X, 5, 9.4], [X, 4.9, 8.4]], look: [[X, 4.2, -3]], play: (c, t) => { c.gus.at(X - 2.9, .05, -3, 1.3).pose('hug', t).face('happy'); c.me.at(X + 2.9, .05, -3, -1.3).pose('hug', t).face('shock'); arcTo(c.ball, [X - 1.3, 4, -2.4], [X + 1.2, 3.8, -2.4], 1.4, Math.min(1, t * 1.5), t); } }],
  // twice my size
  [{ cam: [[X + 13.4, 4.4, -3.6], [X + 12, 4.6, -3.6]], look: [[X, 4.4, -4.8]], play: (c, t) => { c.big.at(X, .05, -7.6, .5).pose('proud', t).face('smug'); drib(c.me, c.ball, X, .05, -2, t, Math.PI - .6, .22, 'nervous'); } }],
  HUSS(.05, X, 0, 'day'),
  // left right through his legs
  [{ cam: [[X + .6, 6, 9.6], [X + .4, 6, 8.6]], look: [[X, 4, -4]], lines: 1, play: (c, t) => { c.big.at(X, .05, -5, 0).pose('shrug', t).face('smug'); drib(c.me, c.ball, X + lerp(.6, -2.3, ease(t * 2.2)), .05, -t, t, Math.PI - .5, STEP); } },
   { cam: [[X - .6, 6, 9.6], [X - .4, 6, 8.6]], look: [[X, 4, -4]], lines: 1, play: (c, t) => { c.big.at(X, .05, -5, 0).pose('shrug', t).face('nervous'); drib(c.me, c.ball, X + lerp(-2.3, 2.5, ease(t * 2.2)), .05, -.4 - t, t, Math.PI + .5, STEP); } },
   { cam: [[X + 1, 2, -14], [X + .6, 2, -13]], look: [[X, 3.2, -5]], lines: 1, boom: .3, play: (c, t) => { c.big.at(X, .05, -6, Math.PI).pose('stand', t).face('shock'); c.big.lL.rotation.z = .42; c.big.lR.rotation.z = -.42; c.big.body.position.y = -.2; put(c.ball, X, .8 + Math.abs(Math.sin(t * 8)) * .5, -1 - t * 13, -t * 14); } }],
  // three two one
  [3, 2, 1].map((n, i) => ({ cam: [[[X + 3, 4.8, -12], [X + .4, 5, -10.8], [X - 2, 3, -11.6]][i], [[X + 2.7, 4.8, -11.6], [X + .3, 5, -10.2], [X - 1.8, 3, -11]][i]], look: [[X, 4.2, -4]], boom: .03, play: (c, t) => { drib(c.me, c.ball, X, .05, -4, t, Math.PI, .2); c.big.at(X - 1, .05, 4, Math.PI).pose('run', t).face('angry'); c.me.root.rotation.y = Math.PI * 2; c.me.at(X, .05, -4, Math.PI).pose('dribble', t); }, over: (g, t) => banner(g, String(n), t, '#ffd400', 380) })),
  // I jumped
  [{ cam: [[X + 7, 3, -3], [X + 6.4, 4, -3.6]], look: [[X, 5.4, -7], [X, 7.4, -8]], play: (c, t) => { const j = ease(t * 1.6); c.me.at(X, .05 + j * 3.2, -6, Math.PI).pose('shoot', t).face('angry'); c.me.lL.rotation.x = -.5; c.me.lR.rotation.x = .5; put(c.ball, X, 6.3 + j * 3.2, -7); fans(c, t, 'stand', 'shock'); } }],
  // town went quiet
  [{ cam: [[X - 6, 5.8, -12.4], [X - 6, 5.6, -13.6]], look: [[X - 6, 4.8, -22]], play: (c, t) => fans(c, 0, 'stand', 'shock'), over: V },
   { cam: [[X + 7, 8, 1], [X + 5, 9.4, -3]], look: [[X, 10, -10]], play: (c, t) => { fans(c, 0, 'stand', 'shock'); const k = Math.min(1, t / 1.2); arcTo(c.ball, [X, 9.6, -7], [X + .9, 9.9, -12.9], 4, k, t * .5); if (k === 1) { const a = (t - 1.2) * 7; put(c.ball, X + Math.cos(a) * 1.1, 10.1, -13.5 + Math.sin(a) * 1.1, a); } }, over: V }],
  // it went in
  [{ cam: [[X + 2, 3.6, -7.4], [X + 1.6, 3.6, -8]], look: [[X, 8.2, -13.5]], boom: .2, play: (c, t) => { fans(c, t); put(c.ball, X, Math.max(.8, 10 - t * 13), -13.5, t * 8); } }],
  // wild
  [{ cam: [[X + 3, 5, 9], [X, 5.4, 7]], look: [[X, 5.6, -5]], boom: .05, play: (c, t) => { fans(c, t); put(c.s2, X, 11, -6); c.me.at(X, .05, -2, 0).pose('cheer', t).face('happy'); [c.gus, c.mum, c.dad, c.dale].forEach((p, i) => p.at(X + [-2.8, 2.8, 5.4, -5.4][i], .05, -3.4, 0).pose('cheer', t + i * .2).face('happy')); c.party.at(X, 6, -4, t, 7); } }],
  // next day
  [{ cam: [[2.4, 5, -2], [2, 5, -3]], look: [[1.6, 4, -11]], play: (c, t) => { c.me.at(2.4, .5 - Math.min(.45, t * .4), -13 + t * 2.4, 0).pose('walk', t).face('smile'); put(c.ball, 1, 2.6, -12.2 + t * 2.4); } }],
  // nobody partying
  [{ cam: [[2, 5, -1], [1.6, 5, -2.4]], look: [[1.6, 4.3, N]], boom: .5, play: (c, t) => { c.me.at(1.6, Y, N, 0).pose('stand', t).face(t < .5 ? 'smile' : 'shock'); } }],
  // whole town outside with a ball
  [{ cam: [[-22, 9, 0], [-17, 7, 0]], look: [[4, 3.4, 0]], play: (c, t) => everyone(c, t) },
   { cam: [[-13, 11, 4], [-9, 11, 3]], look: [[3, 1, 0]], play: (c, t) => everyone(c, t) }],
  // town chant
  [{ cam: [[-16, 6, 0], [-15, 6, 0]], look: [[2, 3.6, 0]], boom: 0, play: (c, t) => { everyone(c, t, STEP); drib(c.me, c.ball, -8.6, .05, 0, t, -1.57, STEP); }, over: pile(0) },
   { cam: [[-10, 4.6, 5], [-9.6, 4.6, 4.6]], look: [[-3, 3.6, -2]], boom: 0, play: (c, t) => everyone(c, t, STEP), over: pile(1) },
   { cam: [[-15, 4.8, 0], [-13.6, 4.8, 0]], look: [[-6, 3.9, 0]], boom: 0, play: (c, t) => { everyone(c, t, STEP); drib(c.me, c.ball, -8, .05, 0, t, -1.57, STEP, t > .34 ? 'smug' : 'angry'); }, over: pile(2) }],
];
