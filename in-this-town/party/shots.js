import { Person, box, emote, burst, car, put, people, crowd, bunch, disco, rain, tint, vignette, sign, banner, THREE, ease, lerp } from 'town';
const N = -7.4, Y = .2, kid = { button: 0 };
export function setup(scene) {
  const c = { ...people(15), me: new Person({ shirt: '#ff7a1a', trim: '#fff3df', pants: '#2b3f73', hair: '#5a321c', style: 'spiky', hoodie: 1, phones: '#2fd3c5', print: '#fff3df', ...kid }), gus: new Person({ shirt: '#2fae5b', trim: '#ffe14d', pants: '#5b5f6b', hair: '#1d1a1a', style: 'fringe', hoodie: 1, hat: '#ffe14d', skin: '#8a5a3a', ...kid }), dad: new Person({ shirt: '#3b78c9', pants: '#6b5640', style: 'fringe', ...kid }), mum: new Person({ shirt: '#e0554b', trim: '#ffe1d6', pants: '#3a3f55', style: 'long', hair: '#7a3b1e', ...kid }), dale: new Person({ shirt: '#ffd257', trim: '#8c5a1e', pants: '#4c5a3c', style: 'bald', skin: '#ffd6b0', ...kid }), coach: new Person({ shirt: '#f4f4f0', trim: '#e33d35', pants: '#1d2f55', hair: '#8a8a92', style: 'fringe', hat: '#e33d35', ...kid }), big: new Person({ shirt: '#5a2fb0', trim: '#ffd400', pants: '#1d1a24', hair: '#1d1a1a', style: 'fringe', size: 1.55, ...kid }),
    h1: emote('HUSS', '#fff'), h2: emote('HUSS', '#ffd400'), h3: emote('HUSS', '#ff7a1a'), n3: emote('3'), n2: emote('2'), n1: emote('1'), go: emote('GO!', '#5ad469'), z: emote('ZZZ', '#9fd0ff'), no: emote('NOPE', '#ff4d3d'), party: burst(90), party2: burst(70), sweat: burst(14, ['#8fd8ff'], .14), ball: new THREE.Group(), lamp: new THREE.Group(), pizza: new THREE.Group(), tape: new THREE.Group(), line: new THREE.Group(), car: car('#e33d35'), ban: sign('PARTY', 9, '#ff3fa0') };
  const m = new THREE.Mesh(new THREE.SphereGeometry(.75, 20, 14), new THREE.MeshStandardMaterial({ color: '#ff8a2a', roughness: .7 })); m.castShadow = true; c.ball.add(m);
  for (let i = 0; i < 90; i++) { const a = i * 2.4, u = 1 - 2 * (i + .5) / 90, r = Math.sqrt(1 - u * u); const b = box(.34, .34, .1, new THREE.MeshStandardMaterial({ color: '#fff', emissive: ['#ff5fc0', '#58b7ff', '#ffe14d', '#fff'][i % 4], emissiveIntensity: .9 }), Math.cos(a) * r * 1.6, u * 1.6, Math.sin(a) * r * 1.6, 0); b.lookAt(0, 0, 0); b.castShadow = false; c.lamp.add(b); } c.lamp.add(box(.06, 9, .06, '#ccc', 0, 5.6, 0, 0));
  for (const [r, h, q, y] of [[1.4, .16, '#e2a24a', 0], [1.2, .1, '#ffd257', .1]]) { const x = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 20), new THREE.MeshStandardMaterial({ color: q })); x.position.y = y; c.pizza.add(x); } for (let i = 0; i < 6; i++) c.pizza.add(box(.36, .08, .36, '#d8322f', Math.cos(i * 1.05) * .75, .17, Math.sin(i * 1.05) * .75, .04));
  for (let i = 0; i < 16; i++) for (let j = 0; j < 2; j++) c.line.add(box(.7, .04, .75, (i + j) % 2 ? '#111' : '#fff', j * .7, .1, i * .75 - 5.6, 0)); for (const z of [-6.4, 6.4]) c.tape.add(box(.3, 9, .3, '#fff', 0, 4.5, z, 0)); c.tape.add(box(.4, 1.8, 13, '#e33d35', 0, 8.6, 0, .1)); const f = sign('FINISH', 10, '#fff'); f.rotation.y = Math.PI / 2; f.position.set(.25, 8.6, 0); c.tape.add(f);
  for (const o of Object.values(c)) scene.add(o.root || o); return c;
}
let DX = 0; const far = (dx, a) => a.map(q => ({ ...q, cam: q.cam.map(p => [p[0] + dx, p[1], p[2]]), look: q.look.map(p => [p[0] + dx, p[1], p[2]]), play: (c, t, k) => { DX = dx; q.play(c, t, k); DX = 0; } }));
const street = (c, t) => { crowd(c, 15, i => [-4 + Math.floor(i / 5) * 3.4, (i % 5 - 2) * 2.5, -1.57, .05], t, 'dance', i => i % 3 ? 'happy' : 'smug'); put(c.lamp, 1, 13 + Math.sin(t) * .2, 0, 0, t * 2, 0); };
const dance = (c, t, n = 15, x = 0, z = -4) => { crowd(c, n, bunch(x, z, 0, .05, 5, 3), t, 'dance', i => i % 3 ? 'happy' : 'smug'); put(c.lamp, x, 11 + Math.sin(t) * .2, z - 3, 0, t * 2, 0); };
const dribble = (c, x, y, z, t, r = .3) => { c.me.at(x, y, z, r).pose('pump', t).face('angry'); put(c.ball, x - 1.5 + Math.sin(r) * 1.6, y + .75 + Math.abs(Math.cos(t * 6.5)) * 2, z + 1.5, t * 6); };
const push = (c, x, y, z, t, r = 1.57) => { c.me.at(x, y, z, r).pose('pushup', t).face('angry'); };
const race = (c, t, a, b) => { c.big.at(a + DX, .05, -2.4, 1.57).pose('run', t).face('smug'); c.me.at(b + DX, .05, 2, 1.57).pose('run', t + .1).face('angry'); };
const side = (c, t, far = 0) => { crowd(c, 14, i => far ? [DX - 22 + i * 3.5, -8.4, 0] : [DX - 22 + Math.floor(i / 2) * 7, (i % 2 ? 1 : -1) * 8.4, i % 2 ? Math.PI : 0], t, 'cheer', 'happy'); };
const D = (g, t) => disco(g, t), R_ = (g, t) => { rain(g, t); vignette(g, .45); };
export const shots = [
  // In this town, everyone is out partying.
  [{ mood: 'night', cam: [[-34, 13, 0], [-22, 8.4, 0]], look: [[2, 7, 0], [2, 6.4, 0]], play: (c, t) => { street(c, t); c.party.at(-2, 11, 0, t, 5); }, over: D },
   { mood: 'night', cam: [[-5, 4.4, 8], [4, 4.4, 8]], linear: 1, look: [[-2, 4.4, -4], [2, 4.4, -4]], play: (c, t) => dance(c, t + 3), over: D }],
  // Everyone except me.
  [{ mood: 'night', cam: [[4, 5, 11], [2.4, 4.8, 7]], look: [[0, 4, 0]], play: (c, t) => dribble(c, 0, .05, 0, t) }],
  // Huss x3
  [{ mood: 'night', cam: [[2.4, 4.6, 6.4], [2, 4.6, 5.8]], look: [[0, 4.7, 0]], boom: .03, play: (c, t) => { dribble(c, 0, .05, 0, t + 1); }, over: (g, t) => banner(g, 'HUSS', t, '#fff') },
   { mood: 'night', cam: [[4.4, 3, 9], [3.6, 2.8, 8]], look: [[2.4, 2.4, 0]], boom: .03, play: (c, t) => { push(c, 0, .05, 0, t); }, over: (g, t) => banner(g, 'HUSS', t, '#ffd400') },
   { mood: 'night', cam: [[9, 4, 2], [8.4, 4, 1.6]], look: [[0, 4.4, 0]], boom: .03, play: (c, t) => { c.me.at(-2 + t * 3, .05, 0, 1.57).pose('run', t).face('angry'); }, over: (g, t) => banner(g, 'HUSS', t, '#ff7a1a') }],
  // On Friday, they danced till midnight.
  [{ mood: 'night', cam: [[3, 5, 12], [-1, 4.8, 10]], look: [[0, 4.6, -5]], play: (c, t) => { dance(c, t + 5); c.party2.at(-3, 9, -2, t, 5); }, over: D }],
  // I ran up the hill till midnight.
  [{ mood: 'night', cam: [[6, 15.5, 90], [5, 17, 90]], look: [[0, 13, 76], [0, 15.6, 79]], play: (c, t) => { const z = 68 + t * 5; c.me.at(1, 14 * Math.sqrt(Math.max(0, 1 - ((95 - z) / 42) ** 2)) - .2, z, .25).pose('run', t).face('angry'); } }],
  // Huss
  [{ mood: 'night', cam: [[3, 17.4, 101], [2.4, 17.4, 100.4]], look: [[0, 18, 94]], boom: .03, play: (c, t) => { dribble(c, 0, 13.8, 94, t); }, over: (g, t) => banner(g, 'HUSS', t, '#ffd400') },
   { mood: 'night', cam: [[4.4, 17, 103], [3.8, 17, 102]], look: [[2.4, 16.2, 94]], boom: .03, play: (c, t) => { push(c, 0, 13.85, 94, t); }, over: (g, t) => banner(g, 'HUSS', t, '#ff7a1a') },
   { mood: 'night', cam: [[0, 18, 102], [0, 18, 101]], look: [[0, 18, 94]], boom: .03, play: (c, t) => { c.me.at(0, 13.8, 94, 0).pose('run', t).face('angry'); }, over: (g, t) => banner(g, 'HUSS', t, '#fff') }],
  // On Saturday, they had pizza.
  [{ cam: [[602, 6, 12], [601, 5.6, 10]], look: [[600, 4.6, -1]], play: (c, t) => { crowd(c, 5, i => [594 + i * 3, -2.4, 0, 0], t, i => i % 2 ? 'cheer' : 'wave', 'happy'); put(c.pizza, 600, 3.45, 1.4, 0, t); } }],
  // I had push ups.
  [{ cam: [[4.6, 3, 9.4], [3.6, 2.8, 8.2]], look: [[2.4, 2.2, 0]], play: (c, t) => { push(c, 0, .05, 0, t); c.sweat.at(3, 2, 0, t % .7, 9); } }],
  // Gus: come on, it's one party
  [{ mood: 'sunset', cam: [[2, 5, 9], [1, 4.9, 7.4]], look: [[0, 4.3, N]], play: (c, t) => { c.gus.at(1.8, Y, N, -.7).pose(t < .8 ? 'wave' : 'hold', t).face('happy'); dribble(c, -2, Y, N, t, .5); } }],
  // it's one more lap
  [{ mood: 'sunset', cam: [[-4, 4.6, 5], [-3, 4.6, 3.4]], look: [[-1, 4.2, N], [3, 4.2, N]], play: (c, t) => { c.me.at(-2 + t * 5, Y, N, 1.3).pose('run', t).face('smug'); c.gus.at(-4.6, Y, N, .6).pose('sad', t).face('flat'); } }],
  // Even my mum and dad went.
  [{ mood: 'night', cam: [[-2, 4.8, 7], [1, 4.8, 6]], look: [[0, 4.4, -2]], play: (c, t) => { crowd(c, 10, bunch(0, -5, 0, .05, 5, 3), t, 'dance', 'happy'); c.dad.at(-1.9, .05, -1.4, .1).pose('dance', t).face('happy'); c.mum.at(1.9, .05, -1.4, -.1).pose('dance', t + .4).face('happy'); put(c.lamp, 0, 11, -5, 0, t * 2); }, over: D }],
  // Mr. Dale is seventy four. He was dancing on a car.
  [{ mood: 'night', cam: [[3, 4, 11], [1.4, 4.6, 9]], look: [[0, 5.4, -2]], play: (c, t) => { put(c.car, 0, .05, -2); c.dale.at(-.3, 2.95, -2, 0).pose('dance', t).face('happy'); crowd(c, 8, i => [(i % 2 ? 1 : -1) * (4.6 + Math.floor(i / 2) * 1.8), -3 - Math.floor(i / 2) * 1.6, 0, .05], t, 'cheer', 'happy'); c.party.at(0, 7, -2, t, 5); }, over: D }],
  // They all waved at me from the window.
  [{ cam: [[603.4, 5, 7], [602.6, 5, 5.6]], look: [[600, 4.6, -3]], play: (c, t) => crowd(c, 8, bunch(600, -3, 0, 0, 4, 2.7, 1.9), t, 'wave', 'happy'), over: D }],
  // I didn't wave back. I was busy.
  [{ mood: 'night', cam: [[3, 4.8, 3], [2.2, 4.8, 1.2]], look: [[0, 4.4, N]], play: (c, t) => dribble(c, 0, Y, N, t, .2) }],
  // I ran in the dark. I ran in the rain.
  [{ mood: 'night', cam: [[14, 4, 2], [18, 4, 2]], linear: 1, look: [[0, 4, 0], [5, 4, 0]], play: (c, t) => c.me.at(2 + t * 5, .05, 0, 1.57).pose('run', t).face('angry') },
   { mood: 'storm', cam: [[-8, 4.4, 9], [2, 4.4, 9]], linear: 1, look: [[-5, 3.6, 0], [5, 3.6, 0]], play: (c, t) => { c.me.at(-6 + t * 9, .05, 0, 1.57).pose('run', t).face('angry'); }, over: R_ }],
  // holes in shoes
  [{ mood: 'sunset', cam: [[4, 1.1, 5], [3.4, 1.1, 4]], look: [[0, 1.4, 0]], play: (c, t) => { c.me.at(0, .05, 0, 1.1).pose('run', t).face('angry'); c.sweat.at(0, 3, 0, t % .6, 9); } },
   { mood: 'sunset', cam: [[7, 4.4, 5], [6, 4.4, 4]], look: [[0, 4, 0]], play: (c, t) => c.me.at(0, .05, 0, 1).pose('run', t).face('closed') }],
  // every year, our town races the next town
  [{ cam: [[-26, 9, 0], [-20, 8, 0]], look: [[6, 3, 0]], play: (c, t) => { side(c, t); put(c.line, -8, 0, 0); put(c.tape, 26, 0, 0, 0, Math.PI); c.big.at(-9, .05, -2.4, 1.57).pose('stand', t); c.gus.at(-9, .05, 2, 1.57).pose('stand', t); } }],
  // every year, we lose
  [{ cam: [[14, 5.6, 2], [12.6, 5.6, 2]], look: [[-4, 4.6, -.6]], play: (c, t) => { c.big.at(0, .05, -2.4, 1.57).pose('cheer', t).face('happy'); c.gus.at(-7, .05, 2, 1.57).pose('sad', t).face('sad'); c.party.at(0, 8, -2, t, 6); } }],
  // race day, everyone too tired to stand
  [{ cam: [[-3, 5.6, 11], [2, 5.4, 9.4]], look: [[0, 2.6, -3]], play: (c, t) => { crowd(c, 13, bunch(0, 0, 0, .05), t, i => i % 3 === 0 ? 'sad' : 'sit', i => i % 2 ? 'closed' : 'sad'); c.z.at(-2, 6.6, 0, t, 2.4); } }],
  // Gus fell asleep on the start line
  [{ cam: [[3, 6.4, 9], [2.4, 5.8, 7.6]], look: [[1.2, 1.6, 0]], play: (c, t) => { put(c.line, 1.5, 0, 0); c.gus.at(3.4, .55, 0, 1.57).pose('lie', t).face('closed'); c.z.at(-.4, 4, 0, t, 2); } }],
  // So the coach pointed at me
  [{ cam: [[-1.4, 5, 8.6], [-.6, 5, 7.4]], look: [[.6, 4.3, -2]], play: (c, t) => { c.coach.at(-2, .05, -2, .9).pose('point', t).face('angry'); dribble(c, 2.6, .05, -2.4, t, -.3); c.me.face(t < .7 ? 'angry' : 'shock'); } }],
  // twice my size
  [{ cam: [[11, 4, 0], [10, 4.2, 0]], look: [[-1, 4.8, 0]], play: (c, t) => { put(c.line, 0, 0, 0); c.big.at(-1.5, .05, -2.3, 1.57).pose('proud', t).face('smug'); c.me.at(-1.5, .05, 2, 1.57 + .5).pose('stand', t).face('nervous'); } }],
  // 3 2 1 Go
  [['n3', [10, 4, 0], 'angry'], ['n2', [8, 5.4, -2.4], 'smug'], ['n1', [4.6, 4.4, 2], 'angry'], ['go', [13, 4.4, 0], 'angry']].map(([e, p, f], i) => ({ cam: [p, [p[0] - .5, p[1], p[2]]], look: [[-1.5, i === 1 ? 5 : 4.4, i === 1 ? -2.4 : i === 2 ? 2 : 0]], boom: .03, lines: i === 3, play: (c, t) => { put(c.line, 0, 0, 0); if (i < 3) { c.big.at(-1.5, .05, -2.4, 1.57).pose('crouch', t).face('smug'); c.me.at(-1.5, .05, 2, 1.57).pose('crouch', t).face('angry'); } else race(c, t, -1 + t * 10, -2 + t * 8); }, over: (g, t) => banner(g, ['3', '2', '1', 'GO!'][i], t, i < 3 ? '#ffd400' : '#5ad469', 420) })),
  // He was fast. He was really fast.
  ...[far(36, [{ cam: [[9, 4.6, 6.4], [18, 4.6, 6.4]], linear: 1, lines: 1, look: [[-4, 4.4, -.6], [6, 4.4, -.6]], play: (c, t) => { side(c, t, 1); race(c, t, -2 + t * 11, -6 + t * 10); } },
   { cam: [[14, 4, -1], [24, 4, -1]], linear: 1, look: [[0, 4.4, 0], [10, 4.4, 0]], play: (c, t) => race(c, t, 5 + t * 11, -4 + t * 10) }])],
  // legs burning
  ...[far(36, [{ cam: [[7, 4.6, 3.4], [6, 4.6, 3]], look: [[0, 4.3, 2]], shake: .08, play: (c, t) => { c.me.at(DX, .05, 2, 1.57).pose('run', t).face('sad'); c.sweat.at(DX, 5.4, 2, t % .5, 9); } },
   { cam: [[-5, 4, 6], [-5, 3.6, 5]], look: [[6, 4, -1]], play: (c, t) => race(c, t, 15 + t, 0) }])],
  // And then I heard it
  ...[far(36, [{ cam: [[5.6, 4.9, 2], [4.4, 4.9, 2]], look: [[0, 4.9, 2]], play: (c, t) => c.me.at(DX, .05, 2, 1.57).pose('run', t * .5).face(t < .6 ? 'closed' : 'shock') }])],
  // Huss x3 quiet, from the crowd
  [0, 1, 2].map(i => ({ cam: [[i * 6 - 6, 4.8, .6], [i * 6 - 6, 4.8, -.2]], look: [[i * 6 - 6, 4.6, -9]], play: (c, t) => { crowd(c, 12, j => [-8.4 + j * 1.5 + (j % 2) * .4, N - (j % 2) * 2, 0], t, 'pump', 'angry'); }, over: (g, t) => banner(g, 'HUSS', t, ['#fff', '#ffd400', '#ff7a1a'][i]) })),
  // the whole town, all doing it
  [{ cam: [[-24, 7, 0], [-16, 6, 0]], look: [[10, 3.4, 0]], play: (c, t) => { crowd(c, 14, i => [-12 + Math.floor(i / 2) * 4.6, (i % 2 ? 1 : -1) * 7.4, i % 2 ? Math.PI - .5 : .5], t, 'pump', 'angry'); c.me.at(-8 + t * 6, .05, 0, 1.57).pose('run', t).face('angry'); } }],
  // Huss! louder
  [{ cam: [[-3, 4.6, 2.4], [-2.4, 4.6, 1.6]], look: [[0, 4.6, N]], boom: .03, shake: .1, play: (c, t) => { c.gus.at(-2, Y, N, 0).pose('pump', t).face('angry'); c.mum.at(.9, Y, N - .6, 0).pose('pump', t + .2).face('angry'); c.dad.at(3.6, Y, N, 0).pose('pump', t + .4).face('angry'); }, over: (g, t) => banner(g, 'HUSS', t, '#fff') },
   { cam: [[6.6, 4.4, 2.6], [5.8, 4.4, 2.4]], look: [[0, 4.6, 2]], boom: .03, shake: .14, lines: 1, play: (c, t) => { c.me.at(0, .05, 2, 1.57).pose('run', t).face('angry'); }, over: (g, t) => banner(g, 'HUSS', t, '#ffd400') },
   { cam: [[9, 5, 0], [8, 5, 0]], look: [[-4, 4.4, 0]], boom: .03, shake: .18, lines: 1, play: (c, t) => { crowd(c, 12, i => [-6 - Math.floor(i / 2) * 3.4, (i % 2 ? 1 : -1) * 6.8, 1.57 - (i % 2 ? -.4 : .4)], t, 'cheer', 'happy'); c.me.at(0, .05, 1, 1.57).pose('run', t).face('angry'); }, over: (g, t) => banner(g, 'HUSS', t, '#ff7a1a') }],
  // I caught him. And I passed him, right on the line.
  ...[far(28, [{ cam: [[6, 4.4, 11], [14, 4.4, 11]], linear: 1, lines: 1, look: [[4, 4.2, 0], [12, 4.2, 0]], play: (c, t) => race(c, t, 4 + t * 8, 1 + t * 11) },
   { cam: [[41, 5, 2], [40, 5, 2]], look: [[22, 5.4, 0]], lines: 1, boom: .62, shake: .08, play: (c, t) => { put(c.tape, 26 + DX, 0, 0); put(c.line, 26 + DX, 0, 0); race(c, t, 18.5 + t * 8, 17.5 + t * 14.5); c.big.face('shock'); } }])],
  // We won!
  [{ cam: [[3, 4.4, 10], [2, 5, 8]], look: [[0, 5, -1]], boom: .05, play: (c, t) => { c.me.at(0, .05, 0, 0).pose('cheer', t).face('happy'); crowd(c, 12, i => [(i % 2 ? 1 : -1) * (2.8 + Math.floor(i / 2) % 3 * 2.3), -2.6 - Math.floor(i / 6) * 2.4, 0, .05], t, 'cheer', 'happy'); c.party.at(0, 7, 0, t, 7); } }],
  // That night, the biggest party
  [{ mood: 'night', cam: [[-20, 7, 0], [-30, 12, 0]], look: [[2, 6.4, 0]], play: (c, t) => { street(c, t); c.party.at(-2, 11, -3, t, 5); c.party2.at(-2, 11, 3, Math.max(0, t - .5), 5); c.dale.at(-8, .05, -3, -1.57).pose('dance', t).face('happy'); c.gus.at(-8, .05, 3, -1.57).pose('dance', t).face('happy'); }, over: D }],
  // It was for me.
  [{ mood: 'night', cam: [[2, 5, 7], [1, 5, 5.6]], look: [[0, 4.6, -3]], play: (c, t) => { crowd(c, 10, bunch(0, -5, 0, .05, 5, 3), t, 'cheer', 'happy'); c.gus.at(-1.9, .05, -2, .1).pose('wave', t).face('happy'); c.mum.at(1.9, .05, -2, -.1).pose('wave', t).face('happy'); }, over: D }],
  // I didn't go...
  [{ mood: 'night', cam: [[-7, 20, 108], [-5, 19, 105]], look: [[0, 15, 88]], play: (c, t) => c.me.at(0, 13.8, 95, Math.PI).pose('stand', t).face('flat') }],
  // Huss x3
  [{ mood: 'night', cam: [[3, 17.4, 101.4], [2.4, 17.4, 100.6]], look: [[0, 18, 95]], boom: .03, play: (c, t) => { dribble(c, 0, 13.8, 95, t); }, over: (g, t) => banner(g, 'HUSS', t, '#fff') },
   { mood: 'night', cam: [[4.4, 17, 104], [3.8, 17, 103]], look: [[2.4, 16.2, 95]], boom: .03, play: (c, t) => { push(c, 0, 13.85, 95, t); }, over: (g, t) => banner(g, 'HUSS', t, '#ffd400') },
   { mood: 'night', cam: [[0, 17.4, 103], [0, 17.6, 101]], look: [[0, 18, 95]], boom: .03, play: (c, t) => { dribble(c, 0, 13.8, 95, t, 0); c.me.face('smug'); }, over: (g, t) => banner(g, 'HUSS', t, '#ff7a1a') }],
];
