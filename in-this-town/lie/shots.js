import { Person, Monster, box, emote, burst, smoke, put, people, crowd, bunch, tint, vignette, sign, banner, followCard, THREE, ease, lerp } from 'town';
const N = -7.4, Y = .2, b0 = { button: 0 };
const regalia = () => { const h = new THREE.Group(); h.add(box(1.75, .16, 1.75, '#15171f', 0, 1.5, 0, .05), box(1.2, 1.1, 1.2, '#15171f', 0, 2.05, 0, .08), box(1.24, .2, 1.24, '#b3202a', 0, 1.7, 0, .03)); const s = box(.34, 2.3, 1.08, '#b3202a', 0, 1, 0, .03); s.rotation.z = .6; return [h, s]; };
export function setup(scene) {
  const c = { ...people(15), me: new Person({ shirt: '#ff7a1a', trim: '#fff3df', pants: '#2b3f73', hair: '#5a321c', style: 'spiky', hoodie: 1, phones: '#2fd3c5', print: '#fff3df', ...b0 }), dad: new Person({ shirt: '#3b78c9', pants: '#6b5640', style: 'fringe', ...b0 }), mum: new Person({ shirt: '#e0554b', trim: '#ffe1d6', pants: '#3a3f55', style: 'long', hair: '#7a3b1e', ...b0 }), nb: new Person({ shirt: '#ffd257', trim: '#8c5a1e', pants: '#4c5a3c', style: 'bald', skin: '#ffd6b0', ...b0 }), teach: new Person({ shirt: '#7b52c9', trim: '#efe2ff', pants: '#2c2c3c', style: 'bun', hair: '#8a8a92', ...b0 }), mayor: new Person({ shirt: '#1d2233', trim: '#f4f4f0', pants: '#1d2233', shoes: '#111', style: 'fringe', hair: '#c9ccd2', size: 1.12, ...b0 }), old: new Person({ shirt: '#6b7a5a', pants: '#40454f', style: 'curly', hair: '#2b1a12', ...b0 }), mon: new Monster(),
    lie: emote('LIE', '#ff4d3d'), q: emote('?', '#ffd400'), party: burst(90), dust: smoke(20, '#4a3178'), van: new THREE.Group(), miss: sign('MISSING|HE TOLD|A LIE', 7, '#3a2a1a', '#f3e2c0'), pole: box(.5, 9, .5, '#4a3220', 0, 4.5, 0, .05), box1: box(2, 2, 2, '#c69a63', 0, 1, 0, .05), box2: box(1.7, 1.5, 1.7, '#d3a871', 0, .75, 0, .05), bed: new THREE.Group() };
  for (const p of [c.mayor, c.me]) { const [h, s] = regalia(); p.head.add(h); p.torso.add(s); p.reg = [h, s]; } c.me.reg[0].position.y = -.5; c.me.reg[0].scale.setScalar(1.3);
  c.van.add(box(8, 4.6, 3.4, '#f4f4f0', -1, 3.2, 0, .2), box(2.6, 3, 3.3, '#e33d35', 4.2, 2.3, 0, .3), box(.2, 1.2, 2.8, '#233044', 5.45, 2.9, 0, .05)); for (const x of [-3.4, 3.8]) for (const z of [-1.6, 1.6]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(.85, .85, .5, 16), new THREE.MeshStandardMaterial({ color: '#1d1f24' })); w.rotation.x = Math.PI / 2; w.position.set(x, .85, z); c.van.add(w); }
  // a bed with a gap under it, for the last two lines
  c.bed.add(box(13, 1.1, 7, '#8c5a34', 0, 5, 0, .1), box(12.8, 1.3, 6.8, '#fff', 0, 6, 0, .3), box(13.1, 1.5, 7.1, '#e0554b', 1.6, 6.2, 0, .2), box(13, 4.6, .3, '#0c0916', 0, 2.3, -3.2, 0)); for (const x of [-6.1, 6.1]) c.bed.add(box(.8, 4.6, .8, '#7a4b29', x, 2.3, 3, .1));
  for (const o of Object.values(c)) scene.add(o.root || o); return c;
}
const V = g => vignette(g, .7), old = (g) => { tint(g, 'rgba(150,105,40,.28)'); vignette(g, .75); }, bed = p => p.at(392, 2.95, -2.4);
const klass = (c, t) => { const seat = [[791, 3.2], [797, 3.2], [803, 3.2], [809, 3.2], [791, 9.2], [797, 9.2], [803, 9.2], [809, 9.2]]; seat.forEach(([x, z], i) => { if (i === 1) return c.me.at(x, 0, z, Math.PI).pose('sit', t); c['p' + i].at(x, 0, z, Math.PI).pose('sit', t + i).face('smile'); }); };
const mayorMe = c => c.me.reg.forEach(o => { o.visible = true; });
export const shots = [
  // tell a lie, disappear in your sleep
  [{ cam: [[2, 5, 9], [1, 4.8, 7]], look: [[0, 4.4, N]], play: (c, t) => { c.p2.at(-2, Y, N, .6).pose('point', t).face('smug'); c.p1.at(2, Y, N, -.6).pose('stand', t).face('shock'); if (t > .25) c.lie.at(-2, 7.4, N, t - .25, 2.2); } },
   { mood: 'dark', cam: [[399, 7, 4], [397.4, 6.4, 1.6]], look: [[392, 3.4, -4.6]], boom: .75, play: (c, t) => { if (t < .75) bed(c.p2).pose('lie', t).face('closed'); else c.dust.at(392, 2.6, -4.6, t - .45, Math.max(.01, .55 - (t - .75) * .6)); }, over: V }],
  // twenty years ago
  [{ cam: [[-3, 5, 8.4], [-2, 5, 7]], look: [[0, 4.5, N]], play: (c, t) => { c.old.at(-1.9, Y, N, .8).pose('shrug', t).face('smug'); c.p4.at(2, Y, N, -.8).pose('stand', t).face('smile'); c.lie.at(-1.9, 7.4, N, t - .5, 2.2); }, over: old }],
  // bed empty
  [{ cam: [[398.6, 7, 3.4], [396.6, 6.6, .6]], look: [[392, 3.2, -5]], play: () => {}, over: old }],
  // nobody saw him again
  [{ cam: [[2.4, 6.2, 8], [1.4, 6.2, 6]], look: [[.4, 6, -4]], play: (c, t) => { put(c.pole, 0, 0, -4.4); put(c.miss, 0, 7, -4); c.p4.at(4.3, .05, -2.6, -.8).pose('sad', t).face('sad'); }, over: old }],
  // nobody dares to lie
  [{ cam: [[-4, 5, 9], [3, 5, 9]], linear: 1, look: [[-1.6, 4.3, N], [1.6, 4.3, N]], play: (c, t) => crowd(c, 9, i => [-10.8 + i * 2.7, N - (i % 2) * 1.2, 0], t, 'stand', 'nervous') }],
  // I moved in
  [{ cam: [[6, 6, 11], [4, 5.4, 9]], look: [[0, 4, -3]], play: (c, t) => { put(c.van, -6 - Math.max(0, .4 - t) * 8, .05, -3.4); put(c.box1, 1.2, .05, -4); put(c.box2, 1.3, 2.05, -4); c.me.at(3.4, .05, -2.4, .1).pose('proud', t).face('smug'); } }],
  // how old? fifteen
  [{ cam: [[1, 5, 8], [.6, 4.9, 6.4]], look: [[0, 4.3, N]], play: (c, t) => { c.nb.at(-2, Y, N, .8).pose('hold', t).face('smile'); c.me.at(2, Y, N, -.8).pose('stand', t).face('smile'); c.q.at(-2, 7.4, N, t, 1.8); } },
   { cam: [[1.4, 5, 1], [1.2, 5, .2]], look: [[2, 4.5, N]], play: (c, t) => c.me.at(2, Y, N, -.1).pose('stand', t).face('smile'), over: (g, t) => banner(g, '15', t - .2, '#5ad469', 330) }],
  // Eighteen
  [{ cam: [[2.6, 4.8, .8], [2.2, 4.9, -.4]], look: [[2, 4.5, N]], boom: .1, play: (c, t) => c.me.at(2, Y, N, 0).pose('proud', t).face('smug'), over: (g, t) => banner(g, '18', t, '#ff4d3d', 330) }],
  // waited
  [{ mood: 'dark', cam: [[394.8, 8.2, -2.4], [393.8, 7.4, -3.6]], look: [[392, 3.4, -6]], play: (c, t) => bed(c.me).pose('lie', t).face(Math.floor(t * 3) % 3 ? 'shock' : 'nervous'), over: V }],
  // nothing happened
  [{ cam: [[399, 6, 4], [397.6, 5.8, 2]], look: [[392, 4.2, -4.6]], play: (c, t) => c.me.at(392, 1.35, -5.4, .5).pose('shrug', t).face('happy') }],
  // teacher, mum, nothing
  [{ cam: [[798.8, 5.6, -5], [798.4, 5.4, -4]], look: [[797, 4.4, 3.2]], play: (c, t) => { klass(c, t); c.me.face('smug'); c.lie.at(797, 6.9, 3, t - .4, 1.9); } },
   { cam: [[601.4, 6, 10], [600.8, 5.6, 8.6]], look: [[600, 4.4, -2]], play: (c, t) => { c.mum.at(602.4, 0, -2.4, -.4).pose('stand', t).face('smile'); c.me.at(599, 0, -2.2).pose('shrug', t).face('smug'); c.lie.at(599, 7.4, -2.2, t - .3, 2.1); } },
   { cam: [[3, 1.8, 1.6], [2, 2, .2]], look: [[0, 4.4, N]], play: (c, t) => c.me.at(0, Y, N, .2).pose('proud', t).face('smug') }],
  // biggest lie
  [{ mood: 'sunset', cam: [[1.8, 4.8, 1.8], [1, 4.9, -.4]], look: [[0, 4.5, N]], play: (c, t) => c.me.at(0, Y, N, .1).pose('stand', t).face('smug') }],
  // the mayor is making people disappear
  [{ mood: 'sunset', cam: [[-3, 5, 9], [-2, 5, 7]], look: [[1, 4.6, N]], boom: .12, play: (c, t) => { c.me.at(-2.4, Y, N, .9).pose('point', t).face('angry'); c.mayor.at(3.4, Y, N, -.5).pose('shock', t).face('shock'); c.lie.at(-2.4, 7.4, N, t - .7, 2.2); } },
   { mood: 'sunset', cam: [[-2, 5, 8], [2, 5, 7]], look: [[0, 4.4, -3]], play: (c, t) => crowd(c, 12, bunch(0, -2, 0, .05), t, 'shock', 'shock') }],
  // everyone believed me
  [{ mood: 'sunset', cam: [[2, 4.8, 5.4], [1.4, 4.8, 4.4]], look: [[0, 4.2, -4]], play: (c, t) => crowd(c, 13, bunch(0, -3, 0, .05), t, 'pump', 'angry') }],
  // kicked him out
  [{ mood: 'sunset', cam: [[51.5, 5.4, -1], [57, 5.4, -1]], look: [[40, 4.2, -1], [46, 4.2, -1]], play: (c, t) => { c.mayor.at(40 + t * 6, .05, -1, 1.57).pose('run', t).face('sad'); crowd(c, 9, i => [35 - (i % 3) * 2.6 + t * 6, -3 + Math.floor(i / 3) * 2.4, 1.57, .05], t, 'pump', 'angry'); } }],
  // new mayor
  [{ cam: [[2, 4.6, 10], [.6, 5, 8]], look: [[0, 5, -1.4]], boom: .1, play: (c, t) => { mayorMe(c); c.me.at(0, .05, -1, 0).pose('proud', t).face('smug'); crowd(c, 12, i => [(i % 2 ? 1 : -1) * (2.8 + (i >> 1) % 3 * 2.3), -3.4 - Math.floor(i / 6) * 2.4, 0, .05], t, 'cheer', 'happy'); c.party.at(0, 8, -1, t, 6); } }],
  // bed smiling
  [{ mood: 'night', cam: [[394.6, 8.4, -2], [393.8, 7.6, -3.2]], look: [[392, 3.3, -6]], play: (c, t) => bed(c.me).pose('lie', t).face('smug'), over: g => vignette(g, .5) }],
  // midnight
  [{ mood: 'dark', cam: [[393.4, 8.2, -4], [393, 7.4, -4.6]], look: [[392, 3.2, -6.5]], boom: .7, play: (c, t) => bed(c.me).pose('lie', t).face(t < .7 ? 'closed' : 'shock'), over: V }],
  // old mayor by my bed
  [{ mood: 'dark', cam: [[402, 5.6, 5.6], [400, 5.6, 3.6]], look: [[394.6, 4.4, -5]], boom: .1, play: (c, t) => { bed(c.me).pose('lie', t).face('shock'); c.mayor.at(396.6, .05, -5.6, -.7).pose('stand', 0).face('flat'); }, over: V }],
  // not the only one who can lie
  [{ mood: 'dark', cam: [[394, 4.8, 1.4], [394.6, 5, -.4]], look: [[396.6, 5, -5.6]], play: (c, t) => c.mayor.at(396.6, .05, -5.6, -.45).pose('stand', t * .3).face(t < 1 ? 'flat' : 'smug'), over: V }],
  // there is no curse, I made it up
  [{ cam: [[-2, 5, 8], [-1, 5, 6]], look: [[0, 5, N]], play: (c, t) => { c.mayor.at(0, Y, N, 0).pose('shrug', t).face('smug'); crowd(c, 6, i => [(i < 3 ? -1 : 1) * (3.2 + i % 3 * 2.4), N - 1, 0], t, 'stand', 'nervous'); c.lie.at(0, 9, N, t - .5, 2.4); }, over: old }],
  // it was always my monster
  [{ mood: 'night', fov: 66, cam: [[1, 4.4, 10.6], [.2, 4.8, 9.4]], look: [[-.3, 5.4, -4]], boom: .2, play: (c, t) => { c.mon.at(1.5, .05, -5, -.1, .92).pose('roar', t); c.mayor.at(-2.7, .05, -2.6, .25).pose('proud', t).face('smug'); }, over: V }],
  // my lie was true
  [{ mood: 'dark', cam: [[397.6, 5.6, 1], [396.4, 5.6, -.6]], look: [[392, 4.3, -5]], play: (c, t) => c.me.at(392, 1.35, -5.4, .8).pose('sit', 0).face('shock'), over: (g, t) => { V(g); banner(g, 'TRUE', t - .5, '#ff4d3d', 330); } }],
  // something growled
  [{ mood: 'dark', cam: [[396.4, 5.4, -.4], [395.8, 5.3, -1.2]], look: [[392, 4.2, -5]], shake: .09, play: (c, t) => { c.me.at(392, 1.35, -5.4, .8).pose('sit', 0).face('nervous'); c.me.head.rotation.x = ease((t - .5) * 3) * .5; }, over: g => vignette(g, .9) }],
  // under my bed
  [{ mood: 'dark', cam: [[402, 3.4, 11], [402, 2.6, 7.4]], look: [[402, 3, -2]], play: (c, t) => { put(c.bed, 402, 0, -2); c.mon.at(402, -4.4 + ease(t * 1.5) * .5, -3.6, 0, .78).pose('sneak', t); }, over: V }],
  // follow for part two
  [{ mood: 'dark', cam: [[402, 2.8, 6], [402, 2.6, 4.2]], look: [[402, 3.5, -2]], shake: .06, boom: .5, play: (c, t) => { put(c.bed, 402, 0, -2); c.mon.at(402, -4 + ease(t * 2) * .2, -3 + ease((t - .4) * 3) * 1.6, 0, .78).pose('reach', t); }, over: (g, t) => { V(g); followCard(g, t); } }],
];
shots.forEach((l, i) => l.forEach(s => { const p = s.play; s.play = (c, t, k) => { c.me.reg.forEach(o => { o.visible = false; }); p(c, t, k); }; }));
