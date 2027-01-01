import { Person, Dog, box, rewind, emote, burst, car, house, tornado, THREE, ease, lerp } from 'town';
// c.p = the crowd; on(false) = grey button. Cameras are wide: full bodies, houses and sky in most shots.
const SH = ['#ff9ec0', '#3f9e63', '#e33d35', '#6fa8ee', '#ffd257', '#b79af0', '#ff9d5c', '#2f6fd8', '#f4f4f0', '#1fa8a0'], HA = ['#5a321c', '#1d1a1a', '#f2c14e', '#c4561f', '#8a8a92', '#2b1a12'], SK = ['#f3bd8e', '#8a5a3a', '#ffd6b0', '#c98d5e'], ST = ['fringe', 'long', 'spiky', 'curly', 'bun', 'fringe'], PA = ['#26447a', '#40454f', '#6b5640', '#f0ece2'];
export function setup(scene) {
  const c = {
    me: new Person({ shirt: '#ff7a1a', trim: '#fff3df', pants: '#2b3f73', hair: '#5a321c', style: 'spiky', hoodie: 1, phones: '#2fd3c5', print: '#fff3df' }),
    gus: new Person({ shirt: '#2fae5b', trim: '#ffe14d', pants: '#5b5f6b', hair: '#1d1a1a', style: 'fringe', hoodie: 1, hat: '#ffe14d', skin: '#8a5a3a' }), dad: new Person({ shirt: '#3b78c9', trim: '#fff', pants: '#6b5640', style: 'fringe', hair: '#5a321c' }), dadPink: new Person({ shirt: '#3b78c9', trim: '#fff', pants: '#6b5640', style: 'curly', hair: '#ff5fc0' }),
    mom: new Person({ shirt: '#e0554b', trim: '#ffe1d6', pants: '#3a3f55', style: 'long', hair: '#7a3b1e' }), dale: new Person({ shirt: '#ffd257', trim: '#8c5a1e', pants: '#4c5a3c', style: 'bald', skin: '#ffd6b0' }), teach: new Person({ shirt: '#7b52c9', trim: '#efe2ff', pants: '#2c2c3c', style: 'bun', hair: '#8a8a92' }),
    dog: new Dog(), t: tornado(), car1: car('#e33d35'), car2: car('#3b78c9'), hs: house('#ff9ec0', '#8c2f3a', '#fff', 0), pizza: new THREE.Group(), pizza2: new THREE.Group(), smoke: burst(30, ['#33363c', '#55585f'], .4), what: emote('?'), rock: emote('ROCK', '#fff'), paper: emote('PAPER', '#ffe14d'), rock2: emote('ROCK', '#fff'), paper2: emote('PAPER', '#ffe14d'), out: emote('GET OUT!', '#ff4d3d'), sad: emote('...', '#fff'), party: burst(90), dust: burst(30, ['#c9b08a', '#8a7a5a'], .35), birds: new THREE.Group(),
  };
  for (const [g, a, b] of [[c.pizza, '#241c18', '#3a2a22'], [c.pizza2, '#e2a24a', '#ffd257']]) { const m = (r, h, q, y) => { const x = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 20), new THREE.MeshStandardMaterial({ color: q })); x.position.y = y; x.castShadow = true; g.add(x); }; m(1.4, .16, a, 0); m(1.2, .1, b, .1); if (g === c.pizza2) for (let i = 0; i < 6; i++) { const x = new THREE.Mesh(new THREE.CylinderGeometry(.22, .22, .08, 10), new THREE.MeshStandardMaterial({ color: '#d8322f' })); x.position.set(Math.cos(i * 1.05) * .75, .17, Math.sin(i * 1.05) * .75); g.add(x); } }
  for (let i = 0; i < 7; i++) { const b = new THREE.Group(); for (const s of [-1, 1]) { const w = box(1.1, .1, .45, '#fff', s * .5, 0, 0, 0); w.name = s; b.add(w); } b.add(box(.3, .28, .8, '#fff', 0, 0, 0, .1)); b.scale.setScalar(1.5); b.position.set(i * 3 - 9, Math.abs(i - 3) * -.9, i % 2 * 2); c.birds.add(b); }
  for (let i = 0; i < 16; i++) c['p' + i] = new Person({ shirt: SH[i % 10], trim: i % 3 ? '#fff' : '#2c2f36', pants: PA[i % 4], hair: HA[(i * 5) % 6], style: ST[(i * 7) % 6], skin: SK[(i * 3) % 4], size: i % 5 === 4 ? .78 : 1, hoodie: i % 4 === 1, hat: i % 7 === 3 ? '#e33d35' : 0 });
  for (const o of Object.values(c)) scene.add(o.root || o); return c;
}
const put = (o, x, y, z, rx = 0, ry = 0, rz = 0) => { o.visible = true; o.position.set(x, y, z); o.rotation.set(rx, ry, rz); };
const N = -7.4, Y = .2;  // N: the pavement on the far side
// crowd(c, how many, i => [x, z, turn], pose, face, button on?)
const crowd = (c, n, at, t, pose = 'stand', face = 'smile', on = false) => { for (let i = 0; i < n; i++) { const [x, z, r = 0, y = Y] = at(i); c['p' + i].at(x, y, z, r).pose(typeof pose === 'function' ? pose(i) : pose, t + i * .37).face(typeof face === 'function' ? face(i) : face).on(typeof on === 'function' ? on(i) : on); } };
const row = (x0, gap, z = N) => i => [x0 + i * gap, z + (i % 2) * -1.2, (i % 3 - 1) * .15];
const bunch = (x, z, r = 0, y = Y) => i => [x + (i % 5 - 2) * 2.7 + (i % 2) * .7, z - Math.floor(i / 5) * 2.6 + (i % 2) * .5, r, y];
const tint = (g, s) => { g.fillStyle = s; g.fillRect(0, 0, 1080, 1920); };
const birds = (c, x, y, z, t) => { put(c.birds, x, y, z, 0, Math.PI / 2); c.birds.children.forEach((b, i) => b.children.forEach(w => { if (w.name) w.rotation.z = +w.name * Math.sin(t * 14 + i) * .6; })); };
const rps = (c, t, x, lose) => { c.me.at(x - 2, Y, N, 1.2).pose(t < .45 ? 'pump' : 'point', t).face(t < .45 ? 'angry' : 'smug').on(true); c.gus.at(x + 2, Y, N, -1.2).pose(t < .45 ? 'pump' : lose, t).face(t < .45 ? 'angry' : 'shock').on(false); };
export const shots = [
  // In this town, everyone gets one undo button. One! For their whole life.
  [{ cam: [[-64, 30, 0], [-50, 17, 0]], look: [[-10, 0, 0], [-8, 2, 0]], fov: 58, play: (c, t) => { crowd(c, 16, i => [-38 + Math.floor(i / 2) * 5.2, (i % 2 ? 1 : -1) * 7.4, i % 2 ? Math.PI : 0], t, i => i % 3 ? 'wave' : 'stand', 'happy', i => i % 4 !== 1); birds(c, -20 + t * 6, 17, -6, t); } },
   { cam: [[-6, 5, 7], [-4.6, 4.8, 5]], look: [[0, 4.2, N]], play: (c, t) => { c.me.at(0, Y, N, -.35).pose('proud', t).face('smug').on(true, t); crowd(c, 3, i => [6 + i * 3.4, N - 1, -.2], t, 'stand', 'smile', i => i !== 1); } }],
  [{ cam: [[1.4, 6.8, -.6], [.8, 6.9, -2.2]], look: [[0, 6.1, N]], play: (c, t) => c.me.at(0, Y, N, .1).pose('stand', t).face('happy').on(true, t) }],
  // And everyone wastes it on stupid stuff. Except me.
  [{ cam: [[-3, 5, 9], [3, 5, 9]], linear: 1, look: [[-1, 4, N], [1, 4, N]], play: (c, t) => crowd(c, 7, row(-9, 3.1), t, i => i % 2 ? 'slap' : 'cheer', i => ['happy', 'shock', 'smug', 'happy'][i % 4], i => t < .35 + i * .13) }],
  [{ cam: [[2.6, 1.2, 1.4], [2, 1.4, .4]], look: [[0, 4.4, N]], play: (c, t) => c.me.at(0, Y, N, .25).pose('proud', t).face('smug').on(true) }],
  // You see, it takes back the last ten minutes.
  [{ cam: [[3, 4.4, 5], [2, 4.2, 3.4]], look: [[0, 3.6, N]], play: (c, t) => { const b = t % 1.1; c.gus.at(0, Y, N, .2).pose('shock', t).face('shock').on(true); put(c.pizza2, 0, Math.max(.3, 4 - b * b * 8), N + 2, t * 5, 0, 0); } },
   { cam: [[2, 4.2, 3.4], [3, 4.4, 5]], look: [[0, 3.6, N]], play: (c, t) => { c.gus.at(0, Y, N, .2).pose('press', 9).face('happy').on(false, t); put(c.pizza2, 0, Math.min(4, .3 + t * 5), N + 2, 5 - t * 5, 0, 0); }, over: (g, t) => rewind(g, t) }],
  // Dad: haircut
  [{ cam: [[-12, 4.6, 5], [-13, 4.4, 2.6]], look: [[-16, 4.2, N - 1]], boom: .05, play: (c, t) => { c.dadPink.at(-16, Y, N - .5, .3).pose('shock', t).face('shock').on(true); c.dog.at(-19, Y, N, .6).pose('stand', t); } },
   { cam: [[-13, 4.4, 2.6], [-12.6, 4.4, 2]], look: [[-16, 4.2, N - 1]], play: (c, t) => { c.dad.at(-16, Y, N - .5, .3).pose('proud', t).face('smug').on(false, t); c.dog.at(-19, Y, N, .6).pose('stand', t); } }],
  // Mom: burnt pizza
  [{ cam: [[602, 6, 11], [601, 5.6, 9]], look: [[600, 4.6, -2]], play: (c, t) => { c.mom.at(600, 0, -2.4).pose('shock', t).face('shock').on(true); put(c.pizza, 600, 3.45, 1.4); c.smoke.at(600, 3.6, 1.2, .1 + t * .7, 2); } },
   { cam: [[601, 5.6, 9], [600.4, 5.4, 8.2]], look: [[600, 4.6, -2]], play: (c, t) => { c.mom.at(600, 0, -2.4).pose('cheer', t).face('happy').on(false, t); put(c.pizza2, 600, 3.45, 1.4); } }],
  // Mr. Dale waved at someone who wasn't waving at him
  [{ cam: [[27, 5.4, 4.5], [27.6, 5.2, 3.4]], look: [[34, 4, -6.5]], play: (c, t) => { c.dale.at(32, Y, N, .75).pose('wave', t).face('happy').on(true); c.p1.at(36.4, .05, -5.2, -.5).pose('wave', t).face('happy').on(false); } },
   { cam: [[36, 4.2, 3], [35, 4.4, 1]], look: [[32, 3.8, N]], play: (c, t) => { c.dale.at(32, Y, N, .5).pose('wave', t).face('happy').on(true); c.p2.at(29.4, Y, N - 3, .5).pose('wave', t).face('happy').on(false); } },
   { cam: [[34, 4.6, -.5], [33.4, 4.8, -2]], look: [[32, 4.6, N]], play: (c, t) => { c.dale.at(32, Y, N, .3).pose(t < .3 ? 'stand' : 'slap', t).face(t < .3 ? 'nervous' : 'closed').on(t < .45, Math.max(0, t - .45)); c.p2.at(29.4, Y, N - 3, .5).pose('wave', t).face('happy').on(false); } }],
  // Gus: rock paper scissors. Then he lost again.
  [{ cam: [[-3, 4.6, 6], [-2, 4.6, 4.6]], look: [[0, 3.8, N]], play: (c, t) => { rps(c, .1, 0, 'pump'); c.me.pose('pump', t); c.gus.pose('pump', t).on(true); } },
   { cam: [[2.6, 5, 5], [2, 5, 4]], look: [[0, 4.2, N]], play: (c, t) => { rps(c, 1, 0, 'shock'); c.gus.on(true); c.me.pose('point', t); c.paper.at(-2.2, 8.4, N, t, 2.4); c.rock.at(2.4, 8, N, t, 2); } },
   { cam: [[3.6, 5, .6], [3.2, 5, -.6]], look: [[2, 4.6, N]], play: (c, t) => c.gus.at(2, Y, N, .2).pose('slap', t).face('angry').on(t < .3, Math.max(0, t - .3)) }],
  [{ cam: [[-2, 5, 6], [-1.4, 5, 5]], look: [[0, 4.2, N]], boom: .1, play: (c, t) => { rps(c, 1, 0, 'sad'); c.gus.face('sad'); c.me.pose('cheer', t).face('happy'); c.paper2.at(-2.2, 9, N, t, 2.4); c.rock2.at(2.4, 7.8, N, t, 2); } }],
  // I'm saving mine for something big. And that's not easy.
  [{ cam: [[405, 5, 11], [403, 4.8, 9]], look: [[400, 4.2, -2]], play: (c, t) => c.me.at(400, 0, -2, .25).pose('proud', t).face('smile').on(true) }],
  [{ cam: [[400.6, 6.4, 5], [400.3, 6.2, 3.6]], look: [[400, 5.2, -2]], play: (c, t) => c.me.at(400, 0, -2, 0).pose('stand', t).face('nervous').on(true) }],
  // At school, I called my teacher Mom.
  [{ cam: [[790, 9.5, 15], [793, 8.6, 14]], look: [[800, 3.4, -2]], play: (c, t) => { klass(c, t); c.teach.at(800, 0, -6).pose('point', t).face('smile').on(false); } },
   { cam: [[799, 5.2, -5.4], [798.4, 5.2, -4.6]], look: [[797, 4.2, 3.4]], play: (c, t) => { klass(c, t); c.me.face('happy').pose('hand', t); } }],
  [{ cam: [[798.6, 5.6, -5.4], [797.8, 5, -3]], look: [[797, 4, 4]], boom: .08, play: (c, t) => { klass(c, t, 1); c.me.face('shock').pose('sit', t); } }],
  // Gus whispered, "Press it." I didn't.
  [{ cam: [[798.4, 5.6, -4.6], [798.4, 5.3, -3.4]], look: [[798.3, 4.4, 3.4]], play: (c, t) => { klass(c, t, 1); c.me.face('nervous').pose('sit', t); c.gus.at(799.6 - ease(t * 4) * .5, 0, 2.7, -1.1).pose('sit', t).face('smug').on(false); } }],
  [{ cam: [[797, 5.4, -2.6], [797, 5.1, -1.2]], look: [[797, 4.4, 3.4]], play: (c, t) => { klass(c, t, 1); c.me.face('flat').pose('sit', t); c.sad.at(798.3, 5.9, 3, t, 1.2); } }],
  // Then one night, the sky turned green.
  [{ mood: 'night', cam: [[-60, 20, 0], [-52, 21, 0]], look: [[0, 8, 0]], play: () => {} },
   { mood: 'storm', cam: [[-52, 21, 0], [-44, 22, 0]], look: [[0, 10, 0], [0, 14, 0]], shake: .06, play: () => {} }],
  // A tornado! Heading straight for our town.
  [{ mood: 'storm', cam: [[-34, 3, 1.5], [-32, 3, 1.5]], look: [[30, 13, 0]], boom: .05, shake: .08, play: (c, t) => { c.t.at(58 - t * 9, 0, 0, t, 1); crowd(c, 6, i => [-24 + i % 3 * 3.4, (i % 2 ? 1 : -1) * (3 + i * .5), 1.57], t, 'shock', 'shock'); } },
   { mood: 'storm', cam: [[4, 4, 3], [2, 4.2, 3.4]], look: [[-8, 4.6, 0]], shake: .06, play: (c, t) => { crowd(c, 10, i => [-6 - Math.floor(i / 5) * 3.2, (i % 5 - 2) * 2.6, 1.57], t, i => i % 2 ? 'shock' : 'run', 'shock'); } }],
  // It ate the cars. It ate the houses.
  [{ mood: 'storm', cam: [[-26, 5, 3], [-24, 5, 3]], look: [[8, 13, 0]], lines: 1, shake: .14, play: (c, t) => { c.t.at(24 - t * 3, 0, 0, t); const a = t * 3.4; put(c.car1, 24 + Math.cos(a) * -19, 2 + t * 13, Math.sin(a) * 11, t * 4, a, t * 3); put(c.car2, 24 + Math.cos(a + 2.4) * -17, 5 + t * 11, Math.sin(a + 2.4) * 12, t * 3, a, t * 5); } },
   { mood: 'storm', cam: [[-34, 8, 5], [-31, 8, 5]], look: [[4, 15, -3]], shake: .14, boom: .05, play: (c, t) => { c.t.at(12 - t * 4, 0, 0, t, 1.05); put(c.hs, 16 - t * 4, 1 + t * 15, -22 + t * 8, t * .7, .6 + t * 1.6, t * .6); c.dust.at(10, .5, -12, t, 5); } }],
  // Everyone slapped their buttons. Nothing happened. They'd all used theirs.
  [{ mood: 'storm', cam: [[-2, 5, 8.6], [1.4, 5, 7]], look: [[0, 4.6, -2]], shake: .05, play: (c, t) => crowd(c, 13, bunch(0, 0), t, 'slap', i => i % 2 ? 'shock' : 'angry') }],
  [{ mood: 'storm', cam: [[0, 9, 7], [0, 8.4, 5.6]], look: [[0, 5.9, -2]], play: (c, t) => crowd(c, 13, bunch(0, 0), t, 'sad', 'shock') }],
  [{ mood: 'storm', cam: [[3.6, 5.2, 8], [2.4, 5, 6.8]], look: [[0, 4.6, -2]], play: (c, t) => { crowd(c, 15, bunch(0, 0), t, 'sad', 'sad'); } }],
  // We ran, but there was nowhere left to go.
  [{ mood: 'storm', cam: [[13, 4.4, 2], [15, 4.4, 1.6]], look: [[0, 7.5, 0]], shake: .12, play: (c, t) => { c.t.at(-34 + t * 5, 0, 0, t, 1.1); flee(c, t, 1.57); } },
   { mood: 'storm', cam: [[9, 4, 3.4], [8.4, 4.2, 2.6]], look: [[2, 5.2, 0]], boom: .05, shake: .1, play: (c, t) => { c.t.at(-25 + t * 3, 0, 0, t, 1.1); huddle(c, t, 'shock', 'shock'); } }],
  // Mom grabbed my hand, and said, "Close your eyes."
  [{ mood: 'storm', cam: [[9.4, 4.6, 1.6], [8.6, 4.6, 1.2]], look: [[2, 4.6, 0]], shake: .05, play: (c, t) => { c.t.at(-24, 0, 0, t, 1.1); huddle(c, t, 'stand', 'nervous'); c.me.face('shock'); c.mom.face('nervous'); } },
   { mood: 'storm', cam: [[7.4, 4.8, -2.2], [6.6, 4.8, -2]], look: [[2, 4.5, .5]], shake: .05, play: (c, t) => { huddle(c, t, 'stand', 'nervous'); c.me.face(t < .7 ? 'sad' : 'closed'); c.mom.face('sad'); c.t.at(-22, 0, 2, t, 1.1); } }],
  // So everyone closed their eyes, and waited for it to hit...
  [{ mood: 'storm', cam: [[7.6, 4.8, -6], [7.6, 4.8, 5]], look: [[-1, 4.3, -5], [-1, 4.3, 4]], linear: 1, shake: .06, play: (c, t) => huddle(c, t, 'stand', 'closed') },
   { mood: 'storm', cam: [[15, 3.2, 1], [13.6, 3.2, .8]], look: [[0, 9, 0]], shake: .16, play: (c, t) => { c.t.at(-22 + t * 4, 0, 0, t, 1.2); huddle(c, t, 'stand', 'closed'); } }],
  // Three. Two. One.  (the tornado is closer each time)
  [{ mood: 'storm', cam: [[13, 3.4, 1], [12.6, 3.4, 1]], look: [[0, 8, 0]], boom: .03, shake: .18, play: (c, t) => { c.t.at(-17, 0, 0, t, 1.2); huddle(c, t, 'stand', 'closed'); } },
   { mood: 'storm', cam: [[10.5, 3.8, .8], [10, 3.8, .8]], look: [[0, 6.8, 0]], boom: .03, shake: .26, play: (c, t) => { c.t.at(-13, 0, 0, t + 1, 1.2); huddle(c, t, 'stand', 'closed'); c.dust.at(-3, 1, 0, t + .1, 6); } },
   { mood: 'storm', cam: [[9, 4.2, .4], [8.6, 4.2, .4]], look: [[2, 5.6, .1]], boom: .03, shake: .36, lines: 1, play: (c, t) => { c.t.at(-9, 0, 0, t + 2, 1.2); huddle(c, t, 'stand', 'closed'); c.dust.at(-2, 1, 0, t + .15, 7); } }],
  // But just before it hit us, I opened mine.
  [{ mood: 'storm', cam: [[8.6, 4.9, -.5], [7.2, 4.9, -.7]], look: [[2, 4.9, -.7]], shake: .16, play: (c, t, k) => { c.t.at(-8, 0, 0, t, 1.2); huddle(c, t, 'stand', 'closed'); c.me.pose('stand', t).face(k < .62 ? 'closed' : 'shock'); } }],
  // My button was still red.
  [{ mood: 'storm', cam: [[8.2, 5.4, .6], [6.8, 5.8, 0]], look: [[2, 5.6, -.95]], boom: .05, shake: .1, play: (c, t) => { c.t.at(-7.5, 0, 0, t, 1.2); huddle(c, t, 'stand', 'closed'); c.me.pose('stand', t).face('flat').on(true, t); } }],
  // And I slammed it!
  [{ mood: 'storm', cam: [[10, 3.4, .4], [8.8, 3.6, 0]], look: [[2, 5.4, -.95]], boom: .42, shake: .25, lines: 1, play: (c, t) => { c.t.at(-7, 0, 0, t, 1.2); huddle(c, t, 'stand', 'closed'); c.me.pose('press', t).face('angry').on(t < .42, Math.max(0, t - .42)); } }],
  // Ten minutes earlier. Blue sky. Birds singing.
  [{ mood: 'storm', cam: [[-26, 6, 3], [-40, 12, 3]], look: [[10, 13, 0]], linear: 1, play: (c, t) => { c.t.at(6 + t * 30, 0, 0, 9 - t * 2); put(c.car1, -6 + t * 6, Math.max(.1, 12 - t * 11), 5, 3 - t * 2, 1, 2 - t * 2); }, over: (g, t) => rewind(g, t) }],
  [{ cam: [[-52, 14, 0], [-46, 16, 0]], look: [[0, 11, 0]], play: (c, t) => { birds(c, -22 + t * 8, 17, 0, t); crowd(c, 12, i => [-32 + Math.floor(i / 2) * 6, (i % 2 ? 1 : -1) * 7.4, i % 2 ? Math.PI : 0], t, i => i % 3 ? 'walk' : 'wave', 'happy'); } }],
  // And I was the only one who knew.
  [{ cam: [[-5, 5, 10], [-2.4, 4.8, 5]], look: [[0, 4.4, -2]], play: (c, t) => { c.me.at(0, .05, -2, -.1).pose('shock', t).face('shock').on(false); crowd(c, 5, i => [-7 + i * 3.6 + t, N - (i % 2), 1.4], t, 'walk', 'happy'); } }],
  // So I ran to every single house. Get out! Get out!
  [{ cam: [[-14, 4, 6], [2, 4, 6]], linear: 1, lines: 1, look: [[-13, 3.4, N], [3, 3.4, N]], play: (c, t) => { c.me.at(-13 + t * 15, Y, N, 1.45).pose('run', t).face('angry').on(false); } },
   { cam: [[-3, 4.6, -2], [-3.6, 4.6, -4]], look: [[2.4, 4, -14.6]], play: (c, t) => { c.me.at(1.4, .4, -12.4, Math.PI - .3).pose('knock', t).face('angry').on(false); } },
   { cam: [[-30, 7, 2], [-34, 7, 2]], look: [[0, 3.4, 0]], shake: .06, play: (c, t) => { c.me.at(-13 - t * 4, .05, 0, -1.57).pose('wave', t).face('shock').on(false); c.out.at(-13 - t * 4, 9, 0, t, 5.2); crowd(c, 14, i => [-6 + Math.floor(i / 5) * 4 - t * 4.5, (i % 5 - 2) * 2.5, -1.57], t, 'run', 'shock'); } }],
  // We all made it to the hill, just in time.
  [{ mood: 'storm', cam: [[-5, 19.5, 109], [-3, 20.5, 106]], look: [[2, 15, 50]], play: (c, t) => { hill(c, t, i => i % 2 ? 'run' : 'walk', 'shock', Math.PI, 4 * Math.max(0, 1 - t)); c.t.at(48 - t * 8, 0, -6, t, 1.15); } }],
  // The tornado took everything. But it didn't take anyone.
  [{ mood: 'storm', rubble: 1, cam: [[-60, 22, 46], [-54, 22, 42]], look: [[0, 11, 0]], shake: .1, play: (c, t) => { c.t.at(-8 + t * 16, 0, 0, t, 1.1); put(c.hs, -14 + t * 14, 8 + t * 7, 13, t, t * 2, t); put(c.car2, 4 + t * 5, 14, 14, t * 3, t * 2, 0); } },
   { rubble: 1, cam: [[7, 22, 112], [4, 20.5, 108]], look: [[0, 16.6, 90]], boom: .1, play: (c, t) => { hill(c, t, 'cheer', 'happy', 0, 6, 1); c.party.at(0, 15, 93, t, 7); } }],
  // Zero buttons left. Worth it.
  [{ rubble: 1, cam: [[2.6, 18.8, 106], [1.4, 18.8, 103.4]], look: [[0, 18.2, 95]], play: (c, t) => { hill(c, t, i => i % 2 ? 'cheer' : 'wave', 'happy', 0, 6, 1); c.me.pose(t < .9 ? 'stand' : 'proud', t).face(t < .9 ? 'smile' : 'smug'); } }],
  // The next morning, every button in town turned red again.
  [{ rubble: 1, cam: [[-7, 7, 15], [-3, 6.4, 13]], look: [[0, 4.6, 0]], play: (c, t) => { crowd(c, 14, bunch(0, 0), t, i => t > .9 + i * .09 ? 'cheer' : 'stand', i => t > .9 + i * .09 ? 'happy' : 'smile', i => t > .9 + i * .09); for (let i = 0; i < 14; i++) if (t > .9 + i * .09) c['p' + i].on(true, t - .9 - i * .09); } }],
  // Gus wasted his by lunch. Rock paper scissors.
  [{ rubble: 1, cam: [[3, 5.4, 6], [2, 5.4, 4.4]], look: [[0, 4.8, -4]], play: (c, t) => { c.gus.at(0, .05, -4, .15).pose('slap', t).face('angry').on(t < .7, Math.max(0, t - .7)); crowd(c, 4, i => [-7 + i * 4.6, -9, 0], t, 'stand', 'smile', true); } }],
  [{ rubble: 1, cam: [[-1.6, 5.6, 9], [0, 5.2, 7.4]], look: [[0, 4.6, N]], play: (c, t) => { rps(c, 1, 0, 'sad'); c.me.on(true).pose('cheer', t).face('happy'); c.gus.face('sad'); c.paper.at(-2.2, 9.2, N, t, 2.4); c.rock.at(2.4, 8, N, t, 2); } }],
];
function klass(c, t, stare) { // a class of 8 facing the board; me at the front, second from the left
  const seat = [[791, 3.2], [797, 3.2], [803, 3.2], [809, 3.2], [791, 9.2], [797, 9.2], [803, 9.2], [809, 9.2]]; let j = 0;
  seat.forEach(([x, z], i) => { if (i === 1) return c.me.at(x, 0, z, Math.PI * 0 + Math.PI).pose('sit', t).face('smile').on(true); const p = c['p' + j++]; p.at(x, 0, z, Math.PI + (stare ? Math.atan2(797 - x, 3.2 - z) - Math.PI : 0)).pose('sit', t + i).face(stare ? 'shock' : 'smile').on(i % 3 === 0); });
  c.me.root.rotation.y = Math.PI;
}
function hill(c, t, pose, face, turn, back = 0, front = 0) { c.me.at(0, 13.7, 90 + back, turn).pose(typeof pose === 'function' ? pose(1) : pose, t).face(face).on(false); c.gus.at(3.4, 13.75, (front ? 88.6 : 91.5) + back, turn).pose(typeof pose === 'function' ? pose(2) : pose, t + .4).face(face).on(false); crowd(c, 14, i => { const s = i % 2 ? 1 : -1, j = Math.floor(i / 2); return [s * (i % 2 ? 6 : 3.2) + s * (j % 3) * 2.8, (front ? 87 - j * .9 : 93.5 + j * .9) + back, turn, 13.7]; }, t, pose, face); }
// the town in the road facing the camera (+x), me and mom in front; the tornado comes from behind them
function town(c, t, pose, face, spread) { crowd(c, 13, i => [-2.2 - Math.floor(i / 5) * 2.8, (i % 5 - 2) * spread + (Math.floor(i / 5) % 2) * 1.1, 1.57, .05], t, pose, face); }
function huddle(c, t, pose, face) { c.me.at(2, .05, -.95, 1.57).pose(pose, t).face(face).on(true); c.mom.at(1.8, .05, 1.35, 1.57).pose(pose, t + .3).face(face).on(false); c.gus.at(.6, .05, -3.6, 1.57).pose(pose, t + .6).face(face).on(false); c.dad.at(.4, .05, 4, 1.57).pose(pose, t + .9).face(face).on(false); town(c, t, pose, face, 2.5); }
function flee(c, t, r) { const d = Math.min(0, -7 + t * 7); c.me.at(3 + d, .05, -1.2, r).pose('run', t).face('shock').on(true); c.mom.at(2 + d, .05, 1.6, r).pose('run', t + .2).face('shock').on(false); c.gus.at(1 + d, .05, -3.8, r).pose('run', t + .4).face('shock').on(false); crowd(c, 13, i => [-2 + d - Math.floor(i / 5) * 2.8, (i % 5 - 2) * 2.5, r, .05], t, 'run', 'shock'); }
