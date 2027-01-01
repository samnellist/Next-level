import { Person, box, emote, burst, put, people, crowd, bunch, tint, vignette, sign, banner, THREE, ease, lerp } from 'town';
const N = -7.4, Y = .2, b0 = { button: 0 }, SIS = { shirt: '#ffd23f', trim: '#ff8fb8', pants: '#8e5bd6', hair: '#5a321c', style: 'long', size: .74, ...b0 };
export function setup(scene) {
  const c = { ...people(15), me: new Person({ shirt: '#ff7a1a', trim: '#fff3df', pants: '#2b3f73', hair: '#5a321c', style: 'spiky', hoodie: 1, phones: '#2fd3c5', print: '#fff3df', ...b0 }), a: new Person(SIS), b: new Person(SIS), dad: new Person({ shirt: '#3b78c9', pants: '#6b5640', style: 'fringe', ...b0 }), mum: new Person({ shirt: '#e0554b', trim: '#ffe1d6', pants: '#3a3f55', style: 'long', hair: '#7a3b1e', ...b0 }), old: new Person({ shirt: '#7a6a52', trim: '#d9cdb4', pants: '#4b463f', style: 'bun', hair: '#e8e8ea', skin: '#e8c3a0', ...b0 }), x1: new Person({ shirt: '#6fa8ee', pants: '#40454f', hair: '#c4561f', style: 'curly', ...b0 }), x2: new Person({ shirt: '#6fa8ee', pants: '#40454f', hair: '#c4561f', style: 'curly', ...b0 }), mon: new Person({ shirt: '#14141d', trim: '#14141d', pants: '#101018', shoes: '#0a0a10', skin: '#23232f', hair: '#0a0a10', style: 'long', ...b0 }),
    q1: emote('?', '#ffd400'), q2: emote('?', '#ffd400'), beans: emote('BEANS', '#fff'), beans2: emote('BEANS', '#fff'), yes: emote('RIGHT', '#5ad469'), no: emote('WRONG', '#ff4d3d'), same: emote('SAME', '#ffd400'), same2: emote('SAME', '#ffd400'), knock: emote('KNOCK', '#fff'), party: burst(90), dust: burst(40, ['#14141d', '#3a3a55'], .45), rule: sign('FIND THE|MONSTER|BEFORE|SUNSET', 6.4, '#fff3df', '#5a3d28'), bear: new THREE.Group(), flowers: new THREE.Group(), pole: box(.5, 9, .5, '#4a3220', 0, 4.5, 0, .05) };
  c.old.head.add(box(1, .8, .3, '#e8e8ea', 0, -.45, .58, .14)); c.old.torso.add(box(.2, 4.4, .2, '#5a3d28', -1.7, .1, 1.5, .05)); for (const s of [1, -1]) c.mon.aL.scale.y = c.mon.aR.scale.y = 1.55;
  for (const [r, x, y, z] of [[.5, 0, .5, 0], [.4, 0, 1.3, 0], [.16, .3, 1.65, 0], [.16, -.3, 1.65, 0], [.2, .5, .7, 0], [.2, -.5, .7, 0]]) { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 16, 12), new THREE.MeshStandardMaterial({ color: '#b07a48' })); m.position.set(x, y, z); m.castShadow = true; c.bear.add(m); }
  for (let i = 0; i < 7; i++) { const a = i * .9, x = Math.cos(a) * .5, z = Math.sin(a) * .4; c.flowers.add(box(.08, 1, .08, '#3f9e63', x, .5, z, 0)); const m = new THREE.Mesh(new THREE.SphereGeometry(.24, 10, 8), new THREE.MeshStandardMaterial({ color: ['#ff8fb8', '#fff', '#ffd23f'][i % 3] })); m.position.set(x, 1.1, z); c.flowers.add(m); }
  for (const o of Object.values(c)) scene.add(o.root || o); return c;
}
const V = g => vignette(g, .7), pair = (c, x, z, t, pose = 'stand', face = 'sad', r = 0, y = Y, d = 1.5) => { c.a.at(x - d, y, z, r).pose(pose, t).face(face); c.b.at(x + d, y, z, r).pose(pose, t).face(face); };
const ring = (c, n, x, z, R, t, pose, face, a0 = Math.PI * 1.08, a1 = Math.PI * 1.92) => crowd(c, n, i => { const a = lerp(a0, a1, i / (n - 1)), r = R + (i % 2) * 2.2; return [x + Math.cos(a) * r, z + Math.sin(a) * r, Math.atan2(-Math.cos(a), -Math.sin(a)), .05]; }, t, pose, face);
const dark = (g, t) => { tint(g, 'rgba(20,10,30,.15)'); vignette(g, .7); };
export const shots = [
  // once a year, taken into the woods
  [{ mood: 'night', cam: [[0, 9, -372], [0, 6.4, -390]], look: [[0, 6, -424]], play: (c, t) => { c.x1.at(0, .05, -404 - t * 4, Math.PI).pose('walk', t).face('sad'); }, over: V },
   { mood: 'dark', cam: [[3, 4, -404], [2, 4.4, -407]], look: [[0, 5.4, -424]], play: (c, t) => { c.x1.at(0, .05, -416, 0).pose('shock', t).face('shock'); c.mon.at(0, .05, -424, 0).pose('proud', t * .3).face('glow'); c.mon.root.scale.setScalar(1.7); }, over: V }],
  // come back with an identical twin
  [{ cam: [[0, 6, -396], [0, 5, -400]], look: [[0, 4, -420]], play: (c, t) => { c.x1.at(-1.7, .05, -416 + t * 4, 0).pose('walk', t).face('smile'); c.x2.at(1.7, .05, -416 + t * 4, 0).pose('walk', t).face('smile'); } }],
  // one is a monster
  [{ mood: 'sunset', cam: [[1, 5, 1.4], [0, 5, .4]], look: [[0, 4.8, N]], boom: .85, play: (c, t) => { c.x1.at(-1.6, Y, N).pose('stand', 1).face('smile'); c.x2.at(1.6, Y, N).pose('stand', 1).face(t > .85 ? 'void' : 'smile'); }, over: V }],
  // looks, sounds, remembers
  [{ cam: [[-3, 5, 5], [3, 5, 5]], linear: 1, look: [[0, 4.3, N]], play: (c, t) => { const q = ['wave', 'proud', 'point'][Math.floor(t / .8) % 3]; for (const [p, x] of [[c.x1, -1.7], [c.x2, 1.7]]) p.at(x, Y, N).pose(q, t).face('happy'); } },
   { cam: [[0, 5, 9], [0, 5, 7.6]], look: [[0, 4.4, N]], play: (c, t) => { for (const [p, x] of [[c.x1, -1.7], [c.x2, 1.7]]) p.at(x, Y, N).pose('dance', t).face('smug'); crowd(c, 6, i => [(i < 3 ? -1 : 1) * (4.6 + i % 3 * 2.2), N - 1, 0], t, 'stand', 'nervous'); } }],
  // only one rule
  [{ mood: 'sunset', cam: [[3, 5.6, 10.6], [2, 5.8, 8.6]], look: [[.8, 5.8, -4]], play: (c, t) => { put(c.pole, 0, 0, -4.4); put(c.rule, 0, 7, -4); c.me.at(4, .05, -2.6, -.6).pose('stand', t).face('nervous'); } }],
  // before sunset or it attacks
  [{ mood: 'sunset', cam: [[0, 6.4, 7], [0, 6.6, 6]], look: [[0, 6.6, -4]], play: c => { put(c.pole, 0, 0, -4.4); put(c.rule, 0, 7, -4); } },
   { mood: 'night', cam: [[-22, 4, 1], [-20, 4, 1]], look: [[4, 7, 0]], shake: .1, play: (c, t) => { c.mon.at(6 - t * 5, .05, 0, -1.57).pose('run', t * .6).face('glow'); c.mon.root.scale.setScalar(2.4); crowd(c, 8, i => [-5 - Math.floor(i / 2) * 2.4 - t * 6, (i % 2 ? 1 : -1) * (2 + i % 3), -1.57, .05], t, 'run', 'shock'); }, over: V }],
  // took my little sister
  [{ mood: 'night', cam: [[1.5, 6, 13], [2, 5.6, 11.6]], look: [[1.6, 3.8, -1]], play: (c, t) => { c.me.at(-1.6, .05, 0, 1.3).pose('point', t).face('shock'); c.a.at(1.8 + t * 1.2, .05, -2, 1.9).pose('walk', t).face('sad'); c.old.at(3.9 + t * 1.2, .05, -3, 1.9).pose('walk', t).face('flat'); }, over: V }],
  // knock at the door
  [{ cam: [[403, 5, 8], [402, 5, 6]], look: [[400, 4.6, 0]], boom: .9, play: (c, t) => { c.me.at(400, 0, 0, t < .9 ? -.6 : .2).pose('stand', t).face(t < .9 ? 'sad' : 'shock'); }, over: (g, t) => banner(g, 'KNOCK KNOCK', t - .9) }],
  // two of her
  [{ cam: [[1.8, 4.6, -1], [1.7, 4.2, -2.4]], look: [[1.6, 3.4, -13]], boom: .12, play: (c, t) => pair(c, 1.6, -13, t, 'sad', 'sad', 0, .5, 1.5) }],
  // Beans
  [{ cam: [[2, 4.4, -3], [1.6, 4.2, -4.4]], look: [[1.6, 3.9, -13]], play: (c, t) => { pair(c, 1.6, -13, t, 'hold', 'sad', 0, .5, 1.5); c.beans.at(.1, 6.2, -13, t - .4, 2); c.beans2.at(3.1, 6.2, -13, t - .4, 2.4); } }],
  // nobody else
  [{ cam: [[1, 5, -11.2], [1.4, 5, -10.8]], look: [[1.6, 4.7, -4]], play: (c, t) => c.me.at(1.6, .05, -5, Math.PI).pose('stand', t).face('nervous') }],
  // asked everything: teddy, handshake
  [{ cam: [[404, 5.6, 9], [403, 5.2, 7.4]], look: [[400, 3.4, 0]], play: (c, t) => { pair(c, 401.6, -1, t, 'stand', 'sad', -.3, 0, 1.4); c.me.at(396.6, 0, 0, 1.2).pose('hold', t).face('angry'); put(c.bear, 397.9, 3, .7); } },
   { cam: [[400.4, 4.8, 9.6], [400.4, 4.6, 8.6]], look: [[400.4, 3.5, 0]], play: (c, t) => { c.me.at(397.6, 0, 0, 1.57).pose('pump', t).face('nervous'); c.a.at(400, 0, 0, -1.57).pose('pump', t).face('sad'); c.b.at(402.6, 0, 0, -1.57).pose('pump', t).face('sad'); } }],
  // every answer the same
  [{ cam: [[400, 4.2, 6.4], [400, 4.1, 5.4]], look: [[400, 3.9, -1]], play: (c, t) => { pair(c, 400, -1, t, 'point', 'sad', 0, 0, 1.5); }, over: (g, t) => banner(g, 'SAME', t, '#ffd400') }],
  // whispered
  [{ mood: 'dark', cam: [[401, 4.8, 8], [400.6, 4.5, 6.6]], look: [[400, 4, 0]], play: (c, t) => { c.me.at(398.2, 0, 0, 1.2).pose('stand', 0).face('nervous'); c.a.at(400.9, 0, .2, -1.1).pose('hold', t).face('sad'); c.b.at(404, 0, -4.6, -.5).pose('stand', t).face('flat'); }, over: V }],
  // oldest man
  [{ mood: 'sunset', cam: [[2, 5, 8], [1, 5, 6.4]], look: [[0, 4.3, N]], play: (c, t) => { c.old.at(1.9, Y, N, -.9).pose('stand', t).face('flat'); c.me.at(-2, Y, N, .9).pose('stand', t).face('nervous'); } }],
  // can't make new memories
  [{ mood: 'sunset', cam: [[.8, 4.8, 1], [1.2, 4.9, -.6]], look: [[1.9, 4.9, N]], play: (c, t) => c.old.at(1.9, Y, N, -.15).pose('point', t).face('flat') },
   { mood: 'sunset', cam: [[-1.4, 4.9, 1], [-1.8, 4.9, 0]], look: [[-2, 4.8, N]], play: (c, t) => c.me.at(-2, Y, N, .2).pose('stand', t).face('shock') }],
  // one question
  [{ mood: 'sunset', cam: [[-4, 5.6, 9], [-3, 5.2, 7.4]], look: [[0, 3.8, -4]], play: (c, t) => { ring(c, 9, 0, -2, 6, t, 'stand', 'nervous'); pair(c, .8, -3.4, t, 'stand', 'nervous', 0, .05, 1.5); c.me.at(-3.4, .05, -1, 2).pose('point', t).face('angry'); } }],
  // What happened the day Dad disappeared
  [{ cam: [[3, 17, 103], [2, 17.4, 101.6]], look: [[0, 17, 92]], play: (c, t) => { c.dad.at(0, 13.8, 92, 0).pose('wave', t).face('happy'); c.me.at(-2.6, 13.8, 92.4, .1).pose('cheer', t).face('happy'); c.a.at(2.5, 13.8, 92.4, -.1).pose('cheer', t).face('happy'); }, over: g => tint(g, 'rgba(255,200,120,.2)') }],
  // right
  [{ mood: 'sunset', cam: [[-.6, 4, 2], [-.7, 3.9, 1]], look: [[-.7, 4, -3.4]], play: (c, t) => { pair(c, .8, -3.4, t, 'hold', 'sad', 0, .05, 1.5); }, over: (g, t) => banner(g, 'RIGHT', t - .6, '#5ad469') }],
  // wrong
  [{ mood: 'sunset', cam: [[2.3, 4, 2], [2.3, 3.9, 1]], look: [[2.3, 4, -3.4]], boom: .6, play: (c, t) => { pair(c, .8, -3.4, t, 'hold', 'nervous', 0, .05, 1.5); }, over: (g, t) => banner(g, 'WRONG', t - .6, '#ff4d3d') }],
  // That's the monster
  [{ mood: 'sunset', cam: [[2, 5, 6], [1, 5, 4.6]], look: [[0, 4.4, -4]], boom: .1, shake: .08, play: (c, t) => crowd(c, 12, bunch(0, -3, 0, .05), t, 'point', 'angry') }],
  // closed in, sun going down
  [{ mood: 'sunset', cam: [[-1, 14, 11], [0, 11, 8]], look: [[0, 2, -2]], play: (c, t, k) => { ring(c, 14, 0, -2, 7.4 - k * 2, t, 'pump', 'angry', 0, Math.PI * 1.86); c.b.at(0, .05, -2, 0).pose('shock', t).face('sad'); } },
   { mood: 'sunset', cam: [[-40, 9, 0], [-36, 9, 0]], look: [[30, 12, 0]], play: () => {} }],
  // remembered something
  [{ mood: 'sunset', cam: [[1, 5, 4], [.5, 5, 1.6]], look: [[0, 4.9, -4]], play: (c, t) => { c.me.at(0, .05, -4, 0).pose('stand', t).face(t < .8 ? 'flat' : 'shock'); } }],
  // never disappeared
  [{ cam: [[3, 17, 103], [1.6, 17.6, 100]], look: [[0, 17.4, 92]], play: (c, t) => { c.dad.at(0, 13.8, 92, 0).pose('proud', t).face('smile'); }, over: (g, t) => { tint(g, `rgba(255,255,255,${Math.min(.75, t * .6)})`); } }],
  // died years ago
  [{ mood: 'sunset', cam: [[-7, 18.6, 108], [-5.4, 18, 105.6]], look: [[0, 15.6, 92]], play: (c, t) => { put(c.flowers, 0, 13.9, 91); c.me.at(-1.9, 13.8, 94.4, Math.PI).pose('sad', t).face('sad'); c.a.at(.6, 13.8, 94.4, Math.PI).pose('sad', t).face('sad'); c.mum.at(3, 13.8, 94.6, Math.PI).pose('sad', t).face('sad'); }, over: g => vignette(g, .4) }],
  // the wrong one starts to smile
  [{ mood: 'sunset', cam: [[2.3, 4.2, 2.4], [2.3, 3.9, -.4]], look: [[2.3, 3.9, -3.4]], play: (c, t) => c.b.at(2.3, .05, -3.4, 0).pose('stand', 0).face(t < .5 ? 'sad' : t < 1.1 ? 'flat' : 'smile'), over: V }],
  // eyes black, grows
  [{ mood: 'dark', cam: [[2.3, 4, 1.4], [2.3, 3.9, .6]], look: [[2.3, 3.9, -3.4]], boom: .25, play: (c, t) => c.b.at(2.3, .05, -3.4, 0).pose('stand', 0).face(t < .25 ? 'smile' : 'void'), over: V },
   { mood: 'dark', cam: [[1, 3, 9], [1, 3, 11]], look: [[0, 6, -3]], shake: .16, boom: .1, play: (c, t) => { c.mon.at(0, .05, -3, 0).pose('proud', t).face('glow'); c.mon.root.scale.setScalar(.74 + 1.5 * ease(t * 1.3)); c.dust.at(0, 2, -3, t, 4); crowd(c, 6, i => [(i % 2 ? 1 : -1) * (5 + Math.floor(i / 2) * 2.2), -1, 0, .05], t, 'shock', 'shock'); }, over: V }],
  // chased back into the woods
  [{ mood: 'night', cam: [[0, 9, -372], [0, 8, -378]], look: [[0, 4.6, -408]], shake: .05, play: (c, t) => { c.mon.at(0, .05, -402 - t * 9, Math.PI).pose('run', t).face('glow'); c.mon.root.scale.setScalar(2); crowd(c, 12, i => [(i % 4 - 1.5) * 2.6, -388 + Math.floor(i / 4) * 2.8 - t * 6, Math.PI, .05], t, 'run', 'angry'); } }],
  // we did it
  [{ cam: [[-3, 5.4, 10], [2, 5.2, 8.6]], look: [[0, 4.6, -3]], play: (c, t) => { crowd(c, 14, bunch(0, 0, 0, .05), t, 'cheer', 'happy'); c.party.at(0, 9, 0, t, 6); } }],
  // hugged my sister
  [{ cam: [[4, 4.8, 7], [3, 4.4, 5]], look: [[0, 3.8, -1]], play: (c, t) => { c.me.at(-.95, .05, -1, 1.57).pose('hug', t).face('happy'); c.a.at(.75, .05, -1, -1.57).pose('hug', t).face('closed'); crowd(c, 10, i => [(i - 4.5) * 2.6, -6 - (i % 2) * 2, 0, .05], t, 'cheer', 'happy'); } }],
  // whispered in my ear...
  [{ cam: [[.6, 4.8, 5.4], [.3, 4.6, 4]], look: [[0, 4.2, -1]], play: (c, t) => { c.me.at(-.95, .05, -1, 1.57).pose('hug', 0).face('happy'); c.a.at(.75, .05, -1, -1.57).pose('hug', 0).face('flat'); }, over: g => vignette(g, .55) }],
  // You got the wrong one
  [{ mood: 'sunset', cam: [[4.4, 4.8, 1.8], [3.4, 4.9, .8]], look: [[-.9, 4.7, -1]], boom: .9, play: (c, t) => { c.me.at(-.95, .05, -1, 1.3).pose('hug', 0).face(t < .9 ? 'happy' : 'shock'); c.a.at(.75, .05, -1, -1.57).pose('hug', 0).face('sad'); }, over: V }],
  // I turned around
  [{ mood: 'sunset', cam: [[1, 5, 3.4], [.4, 5, 2.4]], look: [[0, 4.9, -3]], play: (c, t) => c.me.at(0, .05, -3, Math.PI * (1 - ease(t * 2.6))).pose('stand', t).face('shock'), over: V }],
  // everyone cheering, except the old man
  [{ mood: 'sunset', cam: [[0, 6, 11], [0, 5.4, 8]], look: [[0, 4.6, -4]], play: (c, t) => { crowd(c, 12, i => [(i % 2 ? 1 : -1) * (2.9 + Math.floor(i / 2) % 3 * 2.5), -3 - Math.floor(i / 6) * 2.8, 0, .05], t, 'cheer', 'happy'); c.old.at(0, .05, -4, 0).pose('stand', 0).face('flat'); }, over: V }],
  // looking right at me...
  [{ mood: 'sunset', cam: [[0, 5, 5], [0, 5, 2.6]], look: [[0, 4.9, -4]], play: (c, t) => { crowd(c, 6, i => [(i % 2 ? 1 : -1) * (3 + Math.floor(i / 2) * 2.4), -5, 0, .05], t, 'cheer', 'happy'); c.old.at(0, .05, -4, 0).pose('stand', 0).face('flat'); }, over: V }],
  // smiling
  [{ mood: 'dark', cam: [[0, 5, 1.6], [0, 4.95, -.6]], look: [[0, 4.9, -4]], play: (c, t) => c.old.at(0, .05, -4, 0).pose('stand', 0).face(t < .35 ? 'smile' : 'void'), over: V }],
];
