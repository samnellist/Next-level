import { Person, box, emote, burst, put, people, crowd, bunch, tint, vignette, sign, THREE, ease, lerp } from 'town';
const N = -7.4, Y = .2, b0 = { button: 0 };
export function setup(scene) {
  const c = { ...people(15), me: new Person({ shirt: '#ff7a1a', trim: '#fff3df', pants: '#2b3f73', hair: '#5a321c', style: 'spiky', hoodie: 1, phones: '#2fd3c5', print: '#fff3df', ...b0 }), dad: new Person({ shirt: '#3b78c9', pants: '#6b5640', style: 'fringe', ...b0 }), mum: new Person({ shirt: '#e0554b', trim: '#ffe1d6', pants: '#3a3f55', style: 'long', hair: '#7a3b1e', ...b0 }), nb: new Person({ shirt: '#ffd257', trim: '#8c5a1e', pants: '#4c5a3c', style: 'bald', skin: '#ffd6b0', ...b0 }), teach: new Person({ shirt: '#7b52c9', trim: '#efe2ff', pants: '#2c2c3c', style: 'bun', hair: '#8a8a92', ...b0 }), mayor: new Person({ shirt: '#1d2233', trim: '#f4f4f0', pants: '#1d2233', shoes: '#111', style: 'fringe', hair: '#c9ccd2', size: 1.12, ...b0 }), old: new Person({ shirt: '#6b7a5a', pants: '#40454f', style: 'curly', hair: '#2b1a12', ...b0 }), shade: new Person({ shirt: '#0a0a12', trim: '#0a0a12', pants: '#0a0a12', shoes: '#0a0a12', skin: '#12121c', style: 'bald', size: 1.5, ...b0 }),
    lie: emote('LIE', '#ff4d3d'), no: emote('...', '#fff'), q15: emote('15', '#5ad469'), q18: emote('18', '#ff4d3d'), ok: emote('?', '#ffd400'), dust: burst(40, ['#2a2a3a', '#55557a'], .4), party: burst(90), van: new THREE.Group(), msg: sign('THE CURSE|DOESN\'T|TAKE LIARS.|IT REPLACES|THEM.', 8), bowl: new THREE.Group(), box1: box(2, 2, 2, '#c69a63', 0, 1, 0, .05), box2: box(1.7, 1.5, 1.7, '#d3a871', 0, .75, 0, .05) };
  c.mayor.head.add(box(1.5, .16, 1.5, '#15171f', 0, 1.42, 0, .05), box(1.05, 1.1, 1.05, '#15171f', 0, 1.95, 0, .08), box(1.09, .2, 1.09, '#b3202a', 0, 1.6, 0, .03)); const s = box(.34, 2.3, 1.06, '#b3202a', 0, 1, 0, .03); s.rotation.z = .6; c.mayor.torso.add(s);
  c.van.add(box(8, 4.6, 3.4, '#f4f4f0', -1, 3.2, 0, .2), box(2.6, 3, 3.3, '#e33d35', 4.2, 2.3, 0, .3), box(.2, 1.2, 2.8, '#233044', 5.45, 2.9, 0, .05)); for (const x of [-3.4, 3.8]) for (const z of [-1.6, 1.6]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(.85, .85, .5, 16), new THREE.MeshStandardMaterial({ color: '#1d1f24' })); w.rotation.x = Math.PI / 2; w.position.set(x, .85, z); c.van.add(w); }
  const bw = new THREE.Mesh(new THREE.CylinderGeometry(.75, .45, .55, 20), new THREE.MeshStandardMaterial({ color: '#fff' })); bw.position.y = .28; c.bowl.add(bw); const m = new THREE.Mesh(new THREE.CylinderGeometry(.66, .66, .06, 20), new THREE.MeshStandardMaterial({ color: '#ffcf70' })); m.position.y = .55; c.bowl.add(m);
  for (const o of Object.values(c)) scene.add(o.root || o); return c;
}
const V = (g) => vignette(g, .75), bed = p => p.at(392, 2.95, -2.4), lieAt = (c, x, z, t, d = .5) => { if (t > d) c.lie.at(x, 7.4, z, t - d, 2.2); };
const klass = (c, t) => { const seat = [[791, 3.2], [797, 3.2], [803, 3.2], [809, 3.2], [791, 9.2], [797, 9.2], [803, 9.2], [809, 9.2]]; seat.forEach(([x, z], i) => { if (i === 1) return c.me.at(x, 0, z, Math.PI).pose('sit', t); c['p' + i].at(x, 0, z, Math.PI).pose('sit', t + i).face('smile'); }); };
export const shots = [
  // one lie, you disappear in your sleep
  [{ cam: [[2, 5, 9], [1, 4.8, 7]], look: [[0, 4.4, N]], play: (c, t) => { c.old.at(-2, Y, N, .6).pose('point', t).face('smug'); c.p1.at(2, Y, N, -.6).pose('stand', t).face('shock'); lieAt(c, -2, N, t, .25); } },
   { mood: 'dark', cam: [[399, 7, 4], [397.4, 6.4, 1.6]], look: [[392, 3.4, -4.6]], boom: .75, play: (c, t) => { if (t < .75) bed(c.old).pose('lie', t).face('closed'); else c.dust.at(392, 4, -4.6, t - .75, 3); }, over: V }],
  // twenty years ago... nobody dared
  [{ mood: 'dark', cam: [[396.6, 8, 1], [395, 7, -.6]], look: [[392, 3, -5]], play: (c, t) => c.no.at(392, 5.6, -5, t, 1.6), over: g => { tint(g, 'rgba(120,90,40,.22)'); vignette(g, .8); } },
   { cam: [[-5, 5, 9], [4, 5, 9]], linear: 1, look: [[-2, 4.2, N], [2, 4.2, N]], play: (c, t) => crowd(c, 8, i => [-9.5 + i * 2.7, N - (i % 2) * 1.2, 0], t, 'stand', i => i % 2 ? 'nervous' : 'flat') }],
  // Then I moved in
  [{ cam: [[6, 6, 11], [4, 5.4, 9]], look: [[0, 4, -3]], play: (c, t) => { put(c.van, -6 - Math.max(0, .5 - t) * 8, .05, -3.4); put(c.box1, 1.2, .05, -4); put(c.box2, 1.3, 2.05, -4); c.me.at(3.4, .05, -2.4, .1).pose('proud', t).face('smug'); } }],
  // neighbour asked how old
  [{ cam: [[1, 5, 8], [.6, 4.9, 6.4]], look: [[0, 4.3, N]], play: (c, t) => { c.nb.at(-2, Y, N, .8).pose('hold', t).face('smile'); c.me.at(2, Y, N, -.8).pose('stand', t).face('smile'); c.ok.at(-2, 7.4, N, t, 1.8); } }],
  // I'm fifteen
  [{ cam: [[1.4, 5, .6], [1.2, 5, -.2]], look: [[2, 4.9, N]], play: (c, t) => { c.me.at(2, Y, N, -.1).pose('stand', t).face('smile'); c.q15.at(2, 7.5, N, t, 1.9); } }],
  // Eighteen, I said
  [{ cam: [[2.6, 4.8, 1], [2.2, 4.9, -.4]], look: [[2, 4.9, N]], boom: .1, play: (c, t) => { c.me.at(2, Y, N, 0).pose('proud', t).face('smug'); c.q18.at(2, 7.7, N, t, 2.2); } }],
  // got into bed, and waited...
  [{ mood: 'dark', cam: [[400, 7, 4], [397, 6, 1]], look: [[392, 3.6, -5]], play: (c, t) => bed(c.me).pose('lie', t).face('shock'), over: V },
   { mood: 'dark', cam: [[394.5, 8, -3.4], [393.6, 7, -4.6]], look: [[392, 3.6, -6.4]], play: (c, t) => bed(c.me).pose('lie', t).face(Math.floor(t * 3) % 3 ? 'shock' : 'nervous'), over: V }],
  // woke up
  [{ cam: [[399, 6, 4], [397.6, 5.8, 2]], look: [[392, 4.4, -4.6]], play: (c, t) => c.me.at(392, 1.35, -5.4, .5).pose(t > .9 ? 'proud' : 'hand', t).face(t < .6 ? 'shock' : 'happy') }, ],
  // teacher
  [{ cam: [[790, 9, 14], [792, 8, 12.6]], look: [[800, 3.6, -3]], play: (c, t) => { klass(c, t); c.me.pose('hand', t); c.teach.at(799, 0, -6).pose('stand', t).face('smile'); } },
   { cam: [[798.8, 5.4, -4], [798.4, 5.3, -3]], look: [[797, 4.6, 3.2]], play: (c, t) => { klass(c, t); c.me.face('smug'); c.lie.at(797, 6.7, 3, t, 1.9); } }],
  // mum and dad
  [{ cam: [[601.4, 6, 10], [600.8, 5.6, 8.6]], look: [[600, 4.6, -2]], play: (c, t) => { c.mum.at(596.8, 0, -2.4, .4).pose('stand', t).face('smile'); c.dad.at(603.2, 0, -2.4, -.4).pose('stand', t).face('smile'); c.me.at(600, 0, -2.2).pose('proud', t).face('smug'); c.lie.at(600, 7.4, -2.2, t - .3, 2.1); } }],
  // the mayor, to his face
  [{ cam: [[-1, 5, 8], [-.4, 5, 6.4]], look: [[0, 4.5, N]], play: (c, t) => { c.mayor.at(2.1, Y, N, -.9).pose('hold', t).face('flat'); c.me.at(-2, Y, N, .9).pose('point', t).face('smug'); lieAt(c, -2, N, t, .5); } }],
  // every morning still there
  [{ cam: [[398, 6, 2], [397.4, 5.9, 1]], look: [[392, 4.6, -4.8]], play: (c, t) => c.me.at(392, 1.35, -5.4, .5).pose('proud', t).face('happy') }],
  // curse didn't work on me
  [{ cam: [[3, 1.6, 1.6], [2, 2, .2]], look: [[0, 4.6, N]], play: (c, t) => c.me.at(0, Y, N, .2).pose('proud', t).face('smug') }],
  // whole town believed every word
  [{ cam: [[-4, 12, 9], [-3, 10.5, 7.4]], look: [[0, 3.6, -5]], play: (c, t) => { c.me.at(0, .05, -6, 0).pose('wave', t).face('smug'); crowd(c, 12, i => { const a = .5 + i / 11 * 2.1, r = 5.4 + (i % 2) * 2; return [Math.cos(a) * r, -6 + Math.sin(a) * r, Math.atan2(-Math.cos(a), -Math.sin(a)), .05]; }, t, 'stand', 'smile'); } }],
  // biggest lie of all
  [{ mood: 'sunset', cam: [[1.8, 4.8, 1.4], [1, 4.9, -.8]], look: [[0, 4.9, N]], play: (c, t) => c.me.at(0, Y, N, .1).pose('stand', t).face('smug') }],
  // It's the mayor
  [{ mood: 'sunset', cam: [[-3, 5, 9], [-2, 5, 7]], look: [[1, 4.6, N]], boom: .12, play: (c, t) => { c.me.at(-2.4, Y, N, .9).pose('point', t).face('angry'); c.mayor.at(3.4, Y, N, -.5).pose('shock', t).face('shock'); lieAt(c, -2.4, N, t, .6); } },
   { mood: 'sunset', cam: [[-2, 5, 8], [2, 5, 7]], look: [[0, 4.4, -3]], play: (c, t) => crowd(c, 12, bunch(0, -2, 0, .05), t, 'shock', 'shock') }],
  // outside his house
  [{ mood: 'sunset', cam: [[-2, 11, 13], [0, 9, 9]], look: [[0, 3.6, -9]], play: (c, t) => { crowd(c, 15, bunch(0, 2, Math.PI, .05), t, i => i % 2 ? 'pump' : 'point', 'angry'); c.mayor.at(1.6, .5, -13, 0).pose('shock', t).face('shock'); } },
   { mood: 'sunset', cam: [[2, 4.6, -11], [1, 4.6, -10.4]], look: [[0, 4.2, 0]], play: (c, t) => crowd(c, 15, i => [(i % 5 - 2) * 2.7, -3 + Math.floor(i / 5) * 2.6, Math.PI, .05], t, 'pump', 'angry') }],
  // threw him out, cheered me
  [{ mood: 'sunset', cam: [[41, 5, 9], [45, 5, 9]], look: [[40, 4, -1], [45, 4, -1]], play: (c, t) => { c.mayor.at(40 + t * 7, .05, -1, 1.57).pose('run', t).face('sad'); crowd(c, 9, i => [35 - (i % 3) * 2.6 + t * 6, -3 + Math.floor(i / 3) * 2.4, 1.57, .05], t, 'pump', 'angry'); } },
   { mood: 'sunset', cam: [[1, 4.6, 8], [.4, 5, 6.6]], look: [[0, 4.8, -2]], play: (c, t) => { c.me.at(0, .05, -1, 0).pose('proud', t).face('smug'); crowd(c, 12, i => [(i % 2 ? 1 : -1) * (2.8 + Math.floor(i / 2) % 3 * 2.3), -3.4 - Math.floor(i / 6) * 2.4, 0, .05], t, 'cheer', 'happy'); c.party.at(0, 8, -1, t, 6); } }],
  // sleep smiling
  [{ mood: 'night', cam: [[399, 7, 3], [396, 7, -1]], look: [[392, 3.6, -5.4]], play: (c, t) => bed(c.me).pose('lie', t).face('closed'), over: g => vignette(g, .5) }],
  // midnight woke up...
  [{ mood: 'dark', cam: [[393.4, 8.2, -4.4], [393, 7.4, -5]], look: [[392, 3.6, -6.5]], boom: .7, play: (c, t) => bed(c.me).pose('lie', t).face(t < .7 ? 'closed' : 'shock'), over: V }],
  // mayor next to my bed
  [{ mood: 'dark', cam: [[402, 5.6, 5.6], [400, 5.6, 3.6]], look: [[394.6, 4.4, -5]], boom: .15, play: (c, t) => { bed(c.me).pose('lie', t).face('shock'); c.mayor.at(396.6, .05, -5.6, -.7).pose('stand', 0).face('flat'); }, over: V }],
  // whisper: the first person who could lie?
  [{ mood: 'dark', cam: [[394, 4.6, 1], [394.6, 4.8, -.6]], look: [[396.6, 5.6, -5.6]], play: (c, t) => c.mayor.at(396.6, .05, -5.6, -.5).pose('stand', t * .3).face('flat'), over: V },
   { mood: 'dark', cam: [[398.6, 7.4, 0], [398, 7, -1]], look: [[392, 4.6, -5.4]], play: (c, t) => { c.me.at(392, 1.35, -5.4, .9).pose('sit', t).face('nervous'); c.mayor.at(396.6, .05, -5.6, -1.3).pose('stand', t * .3).face('smug'); }, over: V }],
  // the one who lied was never taken
  [{ mood: 'dark', cam: [[399, 7, 4], [397.4, 6.4, 1.6]], look: [[392, 3.4, -4.6]], play: (c, t) => bed(c.old).pose('lie', t).face('closed'), over: g => { tint(g, 'rgba(120,90,40,.22)'); vignette(g, .8); } },
   { mood: 'dark', cam: [[399, 6, 2], [398, 5.8, 1]], look: [[392, 4.6, -4.8]], boom: .1, play: (c, t) => c.old.at(392, 1.35, -5.4, .7).pose('sit', 0).face('void'), over: g => { tint(g, 'rgba(120,90,40,.22)'); vignette(g, .8); } }],
  // became the one who made the curse
  [{ mood: 'dark', cam: [[0, 3, -404], [0, 3, -408]], look: [[0, 6, -424]], play: (c, t) => { c.old.at(0, .05, -420, 0).pose('stand', 0).face('void'); c.shade.at(0, .05, -424, 0).pose('proud', t * .3).face('glow'); }, over: V }],
  // something was listening
  [{ mood: 'sunset', cam: [[1, 5, 8], [1.6, 5.4, 6]], look: [[0, 5, N]], play: (c, t) => { c.nb.at(-2, Y, N, .8).pose('stand', t).face('smile'); c.me.at(2, Y, N, -.8).pose('stand', t).face('smug'); c.shade.at(5, Y, N - 4.4, -.3).pose('stand', 0).face('glow'); }, over: V },
   { cam: [[801, 6, -5.4], [800, 6, -4]], look: [[799, 4.8, 5]], play: (c, t) => { klass(c, t); c.me.face('smug'); c.shade.at(800, 0, 13.6, Math.PI).pose('stand', 0).face('glow'); }, over: V }],
  // mayor was gone
  [{ mood: 'dark', cam: [[402, 5.4, 4.6], [400.6, 5.4, 3]], look: [[394, 4.6, -4.6]], boom: .3, play: (c, t) => { c.me.at(392, 1.35, -5.4, .9).pose('sit', t).face('shock'); if (t < .3) c.mayor.at(396.6, .05, -5.6, -.7).pose('stand', 0).face('smug'); else c.dust.at(396.6, 3, -5.6, t - .3, 3); }, over: V }],
  // lights out
  [{ mood: 'dark', cam: [[397.6, 5.6, 0], [397, 5.6, -.8]], look: [[392, 4.8, -5]], play: (c, t) => c.me.at(392, 1.35, -5.4, .9).pose('sit', t).face('shock'), over: (g, t) => { vignette(g, .8); tint(g, `rgba(0,0,0,${t > .35 && t < .5 || t > .62 ? .86 : .1})`); } }],
  // words appeared on my wall...
  [{ mood: 'dark', cam: [[402, 5.6, 9], [401.6, 6, 6]], look: [[401.5, 6, -8]], play: (c, t) => { put(c.msg, 401.5, 8.3, -8.1); c.msg.material.opacity = Math.min(1, t * .9); c.me.at(399, 0, 1.6, Math.PI - .2).pose('stand', t).face('shock'); }, over: V }],
  // The curse doesn't take liars. It replaces them.
  [{ mood: 'dark', cam: [[401.5, 6.4, 7], [401.5, 6.6, 4.4]], look: [[401.5, 6, -8]], play: c => { put(c.msg, 401.5, 8.3, -8.1); c.msg.material.opacity = 1; }, over: g => vignette(g, .6) },
   { mood: 'dark', cam: [[400, 5, -4], [400, 5, -2.6]], look: [[400, 4.6, 3]], boom: .2, play: (c, t) => { c.me.at(400, 0, 3, Math.PI).pose('shock', t).face('shock'); c.shade.at(400, 0, 7, Math.PI).pose('hug', t * .4).face('glow'); }, over: V }],
  // breakfast
  [{ cam: [[603, 6.2, 12], [601.4, 5.8, 10]], look: [[600, 4.6, -1]], play: (c, t) => { c.me.at(600, 0, -2.4).pose('stand', 0).face('smile'); c.mum.at(604, 0, -2.6, -.4).pose('stand', t).face('smile'); c.dad.at(596, 0, -3, .3).pose('hold', t).face('smile'); put(c.bowl, 600, 3.28, 1.4); } }],
  // mum asked if okay
  [{ cam: [[601.6, 5.6, 8.6], [601.8, 5.5, 7.4]], look: [[602, 4.8, -2]], play: (c, t) => { c.me.at(600, 0, -2.4).pose('sad', 0).face('flat'); c.mum.at(603.2, 0, -2.4, -.9).pose('hold', t).face('nervous'); put(c.bowl, 600, 3.28, 1.4); } }],
  // looked up, smiled...
  [{ cam: [[600.4, 5.2, 6], [600.2, 5.1, 4.4]], look: [[600, 4.9, -2.4]], play: (c, t) => { c.me.at(600, 0, -2.4).pose(t < .5 ? 'sad' : 'stand', 0).face(t < .5 ? 'flat' : 'smile'); } }],
  // never been better
  [{ cam: [[600, 5, 4.4], [600, 4.9, 1.5]], look: [[600, 4.9, -2.4]], play: (c, t) => c.me.at(600, 0, -2.4).pose('stand', 0).face(t > 1 && t < 1.75 ? 'void' : 'smile'), over: (g, t) => vignette(g, Math.min(.85, t * .5)) }],
];
