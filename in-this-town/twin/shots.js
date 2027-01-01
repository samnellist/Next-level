import { Person, Monster, box, emote, burst, smoke, blaster, bow, put, people, crowd, bunch, tint, vignette, sign, banner, followCard, THREE, ease, lerp } from 'town';
// The clue for part 2: my real sister's pink bow is on HER LEFT side (right of the picture). The monster copies like a mirror, so its bow is on the other side.
const N = -7.4, Y = .2, b0 = { button: 0 }, SIS = { shirt: '#ffd23f', trim: '#ff8fb8', pants: '#8e5bd6', hair: '#5a321c', style: 'long', size: .78, ...b0 };
export function setup(scene) {
  const twin = { shirt: '#6fa8ee', pants: '#40454f', hair: '#c4561f', style: 'curly', ...b0 };
  const c = { ...people(15), me: new Person({ shirt: '#ff7a1a', trim: '#fff3df', pants: '#2b3f73', hair: '#5a321c', style: 'spiky', hoodie: 1, phones: '#2fd3c5', print: '#fff3df', ...b0 }), a: new Person(SIS), b: new Person(SIS), x1: new Person(twin), x2: new Person(twin), mum: new Person({ shirt: '#e0554b', trim: '#ffe1d6', pants: '#3a3f55', style: 'long', hair: '#7a3b1e', ...b0 }), mon: new Monster(),
    puff: smoke(30, '#8a6ac0'), fog: smoke(40), fog2: smoke(40), ba: emote('BEANS', '#fff'), bb: emote('BEANS', '#fff'), n1: emote('♪', '#ffd400'), n2: emote('♪', '#ffd400'), q: emote('?', '#ffd400'), q2: emote('?', '#ffd400'), rule: sign('CAME HOME|TWICE?|SHOOT|THEM BOTH', 6.4, '#fff3df', '#5a3d28'), pole: box(.5, 9, .5, '#4a3220', 0, 4.5, 0, .05), bear: new THREE.Group() };
  for (const [p, s] of [[c.a, 1], [c.b, -1]]) { const w = bow(); w.scale.setScalar(1.35); w.position.set(s * .62, 1.42, .55); w.rotation.z = s * -.35; p.head.add(w); }
  const g = blaster(); g.visible = false; c.me.aR.add(g); c.me.gun = g;
  for (const [r, x, y, z] of [[.5, 0, .5, 0], [.4, 0, 1.3, 0], [.16, .3, 1.65, 0], [.16, -.3, 1.65, 0], [.2, .5, .7, 0], [.2, -.5, .7, 0]]) { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 16, 12), new THREE.MeshStandardMaterial({ color: '#b07a48' })); m.position.set(x, y, z); m.castShadow = true; c.bear.add(m); }
  for (const o of Object.values(c)) scene.add(o.root || o); return c;
}
const V = g => vignette(g, .6), me = (c, x, y, z, r, gun = 0) => { c.me.gun.visible = !!gun; return c.me.at(x, y, z, r); };
const pair = (c, x, z, t, pose = 'stand', face = 'sad', r = 0, y = Y, d = 1.55) => { c.a.at(x - d, y, z, r).pose(pose, t).face(face); c.b.at(x + d, y, z, r).pose(pose, t).face(face); };
const mob = (c, t, pose = 'pump', face = 'angry', n = 14) => crowd(c, n, i => [(i % 2 ? 1 : -1) * (1.5 + (i >> 1) % 4 * 2.5), -5.4 - Math.floor(i / 8) * 2.6 + (i >> 1) % 2 * .7, 0, .05], t, pose, face);
const room = (c, t) => pair(c, 401.9, -1.4, t, 'stand', 'sad', -.2, 0, 1.5);
export const shots = [
  // a monster can turn into anyone you love
  [{ mood: 'sunset', cam: [[-25, 5, 1], [-22, 5, 1]], look: [[0, 6, -.5]], shake: .06, play: (c, t) => { c.mon.at(1 - t * 4, .05, -1, -1.57).pose('walk', t); crowd(c, 8, i => [-7 - (i >> 1) * 2.6 - t * 5, (i % 2 ? 1 : -1) * (2.6 + i % 3), -1.57, .05], t, 'run', 'shock'); } },
   { mood: 'sunset', cam: [[1, 5.6, 9.4], [.6, 5.2, 7.4]], look: [[0, 5.4, -4], [0, 4.6, -4]], boom: .75, play: (c, t) => { if (t < .75) c.mon.at(0, .05, -5, 0).pose('roar', t); else c.mum.at(0, .05, -4, 0).pose('wave', t).face('smile'); if (t > .55) c.puff.at(0, 1, -4.6, t - .55, t > .95 ? Math.max(.01, 1 - (t - .95) * 1.6) : 1); }, over: V }],
  // there is one rule
  [{ mood: 'sunset', cam: [[1.8, 6, 8.6], [1.4, 6.2, 7.2]], look: [[.8, 5.6, -4]], play: (c, t) => { put(c.pole, 0, 0, -4.4); put(c.rule, 0, 7, -4); me(c, 4, .05, -2.6, -.6).pose('stand', t).face('nervous'); } }],
  // home twice, shoot both
  [{ cam: [[0, 5, 3.4], [0, 4.9, 2]], look: [[0, 4.2, N]], play: (c, t) => { c.x1.at(-1.7, Y, N, 0).pose('wave', t).face('happy'); c.x2.at(1.7, Y, N, 0).pose('wave', t).face('happy'); } },
   { cam: [[-3, 5, 8], [-2, 5, 6.6]], look: [[0, 4.4, -3]], play: (c, t) => { crowd(c, 8, bunch(0, -3, 0, .05, 4), t, 'aim', 'angry'); } }],
  // nobody risks it
  [{ cam: [[3, 5, 7], [2, 5, 6]], look: [[0, 4.4, -3]], play: (c, t) => crowd(c, 10, bunch(0, -3, 0, .05), t, i => i % 2 ? 'shrug' : 'stand', 'nervous') }],
  // it ate half the town
  [{ mood: 'night', rubble: 1, cam: [[-3, 3, 13], [-1, 3, 11]], look: [[0, 6.6, -5]], shake: .16, boom: .25, play: (c, t) => { c.mon.at(0, .05, -5, 0, 1.5).pose('roar', t); crowd(c, 6, i => [(i % 2 ? 1 : -1) * (4 + t * 3 + (i >> 1) * 2), 1 + i % 3, (i % 2 ? 1 : -1) * 1.3, .05], t, 'run', 'shock'); } }],
  // little sister disappeared in the night
  [{ mood: 'dark', cam: [[397.4, 7.4, 9], [396.8, 7, 7.4]], look: [[394.4, 4.6, -5]], play: (c, t) => { c.a.at(392, 2.95, -3.2).pose('lie', t).face('closed'); c.mon.at(398.8, 0, -6, -.75, .88).pose('reach', t); }, over: V },
   { mood: 'dark', cam: [[399, 7, 4], [397.4, 6.4, 1.6]], look: [[392, 3.4, -4.6]], play: c => put(c.bear, 393.4, 2.5, -3, 0, .5), over: V }],
  // midday knock
  [{ cam: [[403, 5, 8], [402, 5, 6]], look: [[400, 4.6, 0]], boom: .7, play: (c, t) => { me(c, 400, 0, 0, t < .7 ? -.6 : .2).pose('stand', t).face(t < .7 ? 'sad' : 'shock'); }, over: (g, t) => banner(g, 'KNOCK KNOCK', t - .7) }],
  // It was her
  [{ cam: [[1.2, 4.1, -2.6], [1, 4, -4]], look: [[.9, 3.3, -10.4]], play: (c, t) => c.a.at(.9, .05, -10.4, 0).pose('wave', t).face('happy') }],
  // Twice
  [{ cam: [[1.8, 4.2, -.6], [1.7, 4, -1.4]], look: [[1.6, 3.2, -10.4]], boom: .05, play: (c, t) => pair(c, 1.6, -10.4, t, 'wave', 'happy', 0, .05, 1.45) }],
  // both crying, both called me Beans
  [{ cam: [[1.8, 4.2, -1], [1.7, 4, -2]], look: [[1.6, 3.3, -10.4]], play: (c, t) => pair(c, 1.6, -10.4, t, 'sad', 'sad', 0, .05, 1.45) },
   { cam: [[1.6, 4.2, -1.2], [1.6, 4, -2]], look: [[1.6, 3.6, -10.4]], play: (c, t) => { pair(c, 1.6, -10.4, t, 'hug', 'sad', 0, .05, 1.45); c.ba.at(.2, 5.9, -10.4, t - .3, 1.9); c.bb.at(3, 5.9, -10.4, t - .3, 1.9); } }],
  // nobody else calls me Beans
  [{ cam: [[1, 5, -11.2], [1.4, 5, -10.8]], look: [[1.6, 4.7, -4]], play: (c, t) => me(c, 1.6, .05, -5, Math.PI).pose('stand', t).face('shock') }],
  // until sunset
  [{ cam: [[-2, 6, 9], [-1, 5.6, 7.6]], look: [[0, 4.4, -4]], play: (c, t) => mob(c, t, i => i % 3 ? 'stand' : 'point', 'angry') }],
  // handshake
  [{ cam: [[399.8, 5, 11.4], [399.8, 4.9, 10.6]], look: [[399.8, 3.9, 0]], play: (c, t) => { me(c, 397.4, 0, 0, 1.57).pose('pump', t).face('nervous'); c.a.at(400, 0, 0, -1.57).pose('pump', t).face('smile'); c.b.at(402.6, 0, 0, -1.57).pose('pump', t).face('smile'); } }],
  // three blinks
  [{ cam: [[400, 4.6, 5.4], [400, 4.5, 4.4]], look: [[400, 3.6, -1.4]], play: (c, t) => { const u = Math.max(0, t - .7), f = u % .5 < .25 && u > 0 && u < 1.5 ? 'closed' : 'nervous'; pair(c, 400, -1.4, t, 'stand', f, 0, 0, 1.45); for (const p of [c.a, c.b]) { p.t = .8 - p.seed; p.face(f); } }, over: (g, t) => { const u = t - .7; if (u > 0) { const n = Math.min(3, 1 + Math.floor(u / .5)); banner(g, String(n), n < 3 ? u % .5 : u - 1, '#ffd400', 380); } } }],
  // song
  [{ cam: [[398, 5.2, 6], [398.4, 5, 5]], look: [[398, 4.4, -1]], play: (c, t) => { me(c, 398, 0, -1, .2).pose('wave', t).face('closed'); c.n1.at(399.6, 6.8, -1, t, 1.8); } },
   { cam: [[400, 4.6, 5.6], [400, 4.5, 4.6]], look: [[400, 3.8, -1.4]], play: (c, t) => { pair(c, 400, -1.4, t, 'dance', 'happy', 0, 0, 1.55); c.n1.at(399.1, 6.1, -1.4, t, 1.3); c.n2.at(400.9, 6.1, -1.4, t, 1.3); } }],
  // where she hides her sweets
  [{ cam: [[402, 5.4, 11.4], [401.6, 5.2, 10.4]], look: [[400, 4, -.6]], play: (c, t) => { room(c, t); me(c, 396.8, 0, .2, 1.2).pose('hold', t).face('flat'); c.q.at(396.8, 6.9, .2, t, 1.7); } }],
  // Under your bed
  [{ cam: [[400, 4.6, 5.6], [400, 4.5, 4.4]], look: [[400, 3.8, -1.4]], boom: .05, play: (c, t) => pair(c, 400, -1.4, t, 'point', 'happy', -.5, 0, 1.55) }],
  // I didn't even know that one
  [{ cam: [[397.4, 5, 5], [397.2, 5, 4]], look: [[397, 4.7, 0]], play: (c, t) => me(c, 397, 0, 0, .1).pose('shrug', t).face('flat') }],
  // all day couldn't work it out
  [{ cam: [[-.6, 5, 9], [-.4, 4.8, 8]], look: [[.4, 3.8, N]], play: (c, t) => { me(c, -3.2, Y, N, .9).pose('hold', t).face('nervous'); c.a.at(.6, Y, N, 0).pose('sad', t).face('sad'); c.b.at(3.4, Y, N, 0).pose('sad', t).face('sad'); } },
   { mood: 'sunset', cam: [[0, 4.5, 2.2], [0, 4.4, 1.4]], look: [[0, 3.8, -4]], play: (c, t) => { pair(c, 0, -4, t, 'stand', 'sad', 0, .05, 1.45); c.q.at(-1.2, 5.9, -4, t, 1.3); c.q2.at(1.2, 5.9, -4, t, 1.3); } }],
  // the sun going down
  [{ mood: 'sunset', cam: [[-26, 8, 0], [-22, 6, 0]], look: [[10, 6, 0]], play: (c, t) => crowd(c, 14, i => [-12 + (i >> 1) * 3.4 - t, (i % 2 ? 1 : -1) * (2.4 + i % 3), -1.57, .05], t, 'walk', 'angry') }],
  // Shoot them both!
  [{ mood: 'sunset', cam: [[2, 5.2, 5], [1, 5, 3.4]], look: [[0, 4.5, -6]], boom: .05, shake: .08, play: (c, t) => mob(c, t) }],
  // hands shaking
  [{ mood: 'sunset', cam: [[3.4, 5.4, -5.6], [2.6, 5.2, -4.4]], look: [[-.3, 4.2, 3]], shake: .07, play: (c, t) => { me(c, 0, .05, 3, Math.PI).pose('aim', t).face('nervous'); c.me.aR.rotation.z += Math.sin(t * 40) * .05; c.me.aR.rotation.x += Math.sin(t * 53) * .04; }, over: V }],
  // one whispered
  [{ mood: 'sunset', cam: [[-1, 4.3, 1.6], [-1.2, 4.1, .6]], look: [[-1.45, 3.5, -4]], play: (c, t) => pair(c, 0, -4, t, 'hug', 'sad', 0, .05, 1.45), over: V }],
  // the other one said it too
  [{ mood: 'sunset', cam: [[1, 4.3, 1.6], [1.2, 4.1, .6]], look: [[1.45, 3.5, -4]], play: (c, t) => pair(c, 0, -4, t, 'hug', 'sad', 0, .05, 1.45), over: V }],
  // that's when I saw it
  [{ mood: 'sunset', cam: [[.6, 5, -3.6], [.3, 5, -1]], look: [[0, 4.5, 3]], boom: .5, play: (c, t) => me(c, 0, .05, 3, Math.PI).pose('stand', t).face(t < .5 ? 'nervous' : 'shock'), over: V }],
  // one tiny thing wrong
  [{ mood: 'sunset', cam: [[-.5, 4.5, 2.4], [.5, 4.5, 2]], linear: 1, look: [[0, 3.8, -4]], play: (c, t) => pair(c, 0, -4, t, 'stand', 'sad', 0, .05, 1.45), over: (g, t) => { V(g); banner(g, 'LOOK CLOSE', t - .3, '#ffd400', 330); } }],
  // I knew
  [{ mood: 'sunset', cam: [[1, 5, -3], [.6, 5, -2.2]], look: [[0, 4.5, 3]], play: (c, t) => me(c, 0, .05, 3, Math.PI).pose('stand', t).face('angry'), over: V }],
  // closed my eyes
  [{ mood: 'sunset', cam: [[2, 5.4, -4], [1.2, 5.2, -2.2]], look: [[-.2, 4.4, 3]], play: (c, t) => me(c, 0, .05, 3, Math.PI, 1).pose('aim', 0).face(t < .5 ? 'nervous' : 'closed'), over: g => vignette(g, .85) }],
  // took the shot
  [{ mood: 'sunset', cam: [[-7, 5, 3.6], [-8, 5, 3.6]], look: [[-.4, 4.2, .6]], boom: .45, shake: .1, play: (c, t) => { me(c, 0, .05, 3, Math.PI, 1).pose('aim', 0).face('closed'); if (t > .45) { c.me.aR.rotation.x -= .5 * Math.exp(-(t - .45) * 5); c.fog.at(0, .4, -6, t - .45, 1.15); } }, over: (g, t) => { if (t > .45) tint(g, `rgba(190,255,245,${Math.max(0, 1 - (t - .45) * 2.2)})`); } }],
  // smoke everywhere
  [{ mood: 'sunset', cam: [[0, 5.4, 10], [0, 5.2, 7]], look: [[0, 4, -4]], play: (c, t) => { c.fog.at(-1.5, .2, -5, t + 1, 1); c.fog2.at(1.5, 1.6, -7.5, t + 1, 1.25); }, over: V },
   { mood: 'sunset', cam: [[1.4, 5, -2.4], [1, 5, -1.6]], look: [[0, 4.6, 3]], play: (c, t) => { me(c, 0, .05, 3, Math.PI).pose('stand', t).face('nervous'); c.fog.at(0, .6, 9, t + 1, 1.2); }, over: (g, t) => { tint(g, 'rgba(215,218,226,.22)'); V(g); } }],
  // a little hand held mine
  [{ mood: 'sunset', cam: [[-.2, 2.9, 7.2], [-.4, 2.7, 5.9]], look: [[-1.9, 1.85, 0]], play: (c, t) => { me(c, 0, .05, 0, 0).pose('stand', 0).face('flat'); c.a.at(-3.1 - Math.max(0, .6 - t), .05, .1, 0).pose('stand', 0); c.a.aL.rotation.z = .35; c.a.head.visible = false; c.fog.at(-3.3, 2.9, 1.3, t + .6, .55); }, over: (g, t) => { tint(g, 'rgba(215,218,226,.15)'); V(g); } }],
  // Good choice, Beans
  [{ mood: 'sunset', cam: [[.6, 5.2, 6], [.2, 5.1, 4]], look: [[0, 4.4, 0]], play: (c, t) => { me(c, 0, .05, 0, 0).pose('stand', 0).face(t < .5 ? 'flat' : 'shock'); c.fog.at(0, .6, -7, t + 1, 1.2); }, over: V }],
  // Follow for part two
  [{ mood: 'sunset', cam: [[1.4, 5.4, 8.4], [1, 5.2, 7]], look: [[0, 3.8, -.6]], play: (c, t) => { me(c, 0, .05, -1.2, 0).pose('stand', 0).face('shock'); c.a.at(-.2, .05, 2.2, Math.PI).pose('stand', 0); for (const w of c.a.head.children) if (w.isGroup) w.visible = false; c.fog.at(0, .2, -8, t + 1, 1.2); }, over: (g, t) => { vignette(g, .6); followCard(g, t); } }],
];
// the last two pictures of her hide the bow (and her head): put both back for every other shot
shots.forEach((l, i) => l.forEach(s => { const p = s.play; s.play = (c, t, k) => { c.me.gun.visible = false; c.a.head.visible = true; for (const w of c.a.head.children) w.visible = true; p(c, t, k); }; }));
