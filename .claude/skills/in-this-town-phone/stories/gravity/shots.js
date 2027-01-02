import { Person, box, cyl, ball, bake, house, car, emote, burst, motes, mat, smoke, put, people, crowd, bunch, tint, vignette, sign, banner, THREE, ease, lerp } from 'town';
// The secret: the floating town is in the sky in the very first shot, and behind Grandma too.
export const look = 2;
const S = 1800, b0 = { button: 0 }, GOLD = new THREE.MeshStandardMaterial({ color: '#ffc62b', metalness: .85, roughness: .2, emissive: '#a86a00', emissiveIntensity: .35 });
let world; const V = (g, a = .45) => vignette(g, a);
const island = (r, dep = 1) => { const g = new THREE.Group(); g.add(cyl(r, r * .96, .9, '#62c24e', 0, -.45, 0, 26), cyl(r * .96, r * .7, r * .3 * dep, '#a5713f', 0, -.9 - r * .15 * dep, 0, 18)); for (let i = 0; i < 9; i++) { const a = i * 2.4, q = r * .5 * Math.sqrt(i / 9), h = r * (.55 - q / r * .5) * dep; const c = new THREE.Mesh(new THREE.ConeGeometry(r * .27, h + 2, 7), mat(['#8a5a30', '#9a673a', '#7a4d28'][i % 3])); c.rotation.x = Math.PI; c.position.set(Math.cos(a) * q, -r * .3 * dep - h / 2, Math.sin(a) * q); c.castShadow = true; g.add(c); } return g; };
const cols = [['#7fc27a', '#7a3a2e', '#ffb02e'], ['#ff9ec0', '#8c2f3a', '#fff'], ['#ffd257', '#4d4f5c', '#3b78c9'], ['#6fa8ee', '#6a4333', '#fff'], ['#b79af0', '#4a4a66', '#e0554b'], ['#ff9d5c', '#3f4a5e', '#a8323a'], ['#fff3df', '#a33a35', '#2d8a78']];
export function setup(scene, w) {
  world = w; const P = o => new Person({ ...b0, ...o });
  const c = { ...people(16), me: P({ shirt: '#ff7a1a', trim: '#fff3df', pants: '#2b3f73', hair: '#5a321c', style: 'spiky', hoodie: 1, phones: '#2fd3c5', print: '#fff3df', size: .9 }), mum: P({ shirt: '#e0554b', trim: '#ffe1d6', pants: '#3a3f55', style: 'long', hair: '#7a3b1e' }), dad: P({ shirt: '#3f7fd0', trim: '#fff', pants: '#40454f', style: 'fringe', hair: '#3a2417' }), nan: P({ shirt: '#b065d8', trim: '#fff', pants: '#7c3fa6', hair: '#f1f1f4', style: 'bun' }), dale: P({ shirt: '#ffd257', trim: '#fff', pants: '#3f9e63', style: 'bald' }), gus: P({ shirt: '#3fae5a', trim: '#ffe14d', pants: '#40454f', hair: '#1d1a1a', style: 'curly', skin: '#8a5a3a', hoodie: 1, hat: '#ffd21f' }), rich: P({ shirt: '#ffffff', trim: '#ffc62b', pants: '#ffffff', hair: '#f2c14e', style: 'fringe' }), boss: P({ shirt: '#2c2f36', trim: '#fff', pants: '#2c2f36', hair: '#8a8a92', style: 'fringe' }) };
  for (const s of [-1, 1]) { const q = box(1.16, .62, 1.35, GOLD, 0, -1.78, .06, .12); (s > 0 ? c.rich.lL : c.rich.lR).add(q); } c.rich.head.add(cyl(.62, .62, 1, GOLD, 0, 1.95, 0, 20), cyl(1.05, 1.05, .12, GOLD, 0, 1.45, 0, 20)); c.rich.torso.add(new THREE.Mesh(new THREE.TorusGeometry(.55, .1, 8, 24), GOLD)); c.rich.torso.children.at(-1).position.set(0, 1.5, .55);
  for (const s of [-1, 1]) { const q = new THREE.Mesh(new THREE.TorusGeometry(.2, .045, 8, 18), mat('#8a6a2a')); q.position.set(s * .25, .7, .68); c.nan.head.add(q); }
  const shades = new THREE.Group(); shades.add(box(.5, .3, .1, '#111', -.3, .78, .7, .06), box(.5, .3, .1, '#111', .3, .78, .7, .06), box(1.3, .08, .08, '#111', 0, .86, .68, .02)); c.dale.head.add(shades); c.dale.sh = shades; const nest = new THREE.Group(); nest.add(cyl(.7, .5, .35, '#9a7240', 0, 1.45, 0, 10), ball(.16, '#fff', .15, 1.7, 0), ball(.16, '#fff', -.15, 1.7, .1)); c.dale.head.add(nest); c.dale.nest = nest;
  c.poor = P({ shirt: '#8fa37a', trim: '#6b6f5a', pants: '#6b5640', hair: '#5a321c', style: 'fringe' }); const rk = ['#8b8f98', '#a3a7ae', '#747882']; for (let i = 0; i < 16; i++) { const a = i * 1.7; const m = ball(.34 + i % 3 * .12, rk[i % 3], Math.cos(a) * 1.05, .25 + (i % 5) * .3, Math.sin(a) * .7); c.poor.torso.add(m); } for (const l of [c.poor.lL, c.poor.lR]) for (let i = 0; i < 4; i++) l.add(ball(.3, rk[i % 3], (i % 2 ? .5 : -.5), -.4 - i * .25, .3));
  // things
  c.box = new THREE.Group(); c.box.add(cyl(1.05, 1.05, 4.6, '#e3241e', 0, 2.5, 0, 24), cyl(1.2, 1.2, .5, '#161616', 0, .25, 0, 24), cyl(1.25, 1.25, .3, '#e3241e', 0, 4.9, 0, 24), cyl(.3, 1.15, .45, '#e3241e', 0, 5.25, 0, 24), box(1, .18, .2, '#111', 0, 4.1, .98, .03), box(.9, 1.1, .1, '#fff', 0, 3, 1.02, .04));
  c.rope = cyl(.07, .07, 1, '#f3e2b8', 0, 0, 0, 6); c.ropeAt = null; delete c.ropeAt; c.rope2 = cyl(.07, .07, 1, '#f3e2b8', 0, 0, 0, 6);
  c.meter = new THREE.Group(); c.meter.add(cyl(.18, .24, 3.4, '#4a4f5a', 0, 1.7, 0), box(1.9, 2.3, 1, '#ffc62b', 0, 4.3, 0, .3), box(.6, .14, .1, '#111', 0, 3.6, .5, .02)); { const q = sign('GRAVITY|PAY HERE', 1.6, '#fff', '#d3261f'); q.position.set(0, 4.6, .53); c.meter.add(q); } c.meter2 = c.meter.clone(); c.meter3 = c.meter.clone();
  c.coin = cyl(.45, .45, .1, GOLD, 0, 0, 0, 22);
  c.letter = new THREE.Group(); c.letter.add(box(5.4, 5.4, .12, '#e3241e', 0, 0, 0, .05)); { const q = sign('FINAL|WARNING|PAY BY|MIDNIGHT', 4.9, '#d3261f', '#fffaf0'); q.position.z = .08; c.letter.add(q); }
  c.cracks = new THREE.Group(); for (let i = 0; i < 11; i++) { const a = i * .571, L = 2.2 + i % 3 * 1.3; for (let j = 0; j < 3; j++) { const m = box(L / 3, .03, .2 - j * .05, '#24262b', Math.cos(a) * (1 + (j + .5) * L / 3), 0, Math.sin(a) * (1 + (j + .5) * L / 3), 0); m.rotation.y = -a + (j % 2 ? .5 : -.35); c.cracks.add(m); } }
  c.fridge = new THREE.Group(); c.fridge.add(box(3.4, 7, 3, '#eef2f6', 0, 3.5, 0, .25), box(3.45, .12, 3.05, '#b9c2cc', 0, 4.8, 0, 0), box(.16, 1.5, .2, '#8d97a3', -1.3, 5.8, 1.6, .05), box(.16, 2.2, .2, '#8d97a3', -1.3, 3.2, 1.6, .05));
  c.sofa = new THREE.Group(); c.sofa.add(box(8.4, 1.5, 3.4, '#2aa198', 0, 1.1, 0, .35), box(8.4, 3, 1.1, '#2aa198', 0, 2.6, -1.4, .4), box(1.1, 2.2, 3.4, '#238b83', -4, 1.7, 0, .4), box(1.1, 2.2, 3.4, '#238b83', 4, 1.7, 0, .4), box(3.3, .6, 2.6, '#37bdb2', -1.7, 1.95, .3, .25), box(3.3, .6, 2.6, '#37bdb2', 1.7, 1.95, .3, .25));
  c.co = new THREE.Group(); { const t = new THREE.Group(); t.add(box(20, 26, 12, '#c9d3e0', 0, 13, 0, .2)); for (let y = 0; y < 4; y++) for (let x = 0; x < 5; x++) t.add(box(2.6, 3, .2, '#3f6fb0', -7.2 + x * 3.6, 9 + y * 4.4, 6.05, .05)); t.add(box(5, 6, .3, '#26406b', 0, 3, 6.1, .05), box(21, 1, 13, '#8fa0b8', 0, 26.3, 0, .1)); const u = island(15, .8); u.position.y = 0; t.add(u); c.co.add(bake(t)); const q = sign('GRAVITY CO.', 15, '#fff', '#d3261f'); q.scale.y = .28; q.position.set(0, 29.2, 5); const n = sign('FINAL|WARNING', 3.6, '#d3261f', '#fffaf0'); n.position.set(0, 3.4, 6.35); n.rotation.z = -.08; c.co.add(q, n); }
  // houses that come loose, with a lump of ground under each one
  for (let i = 0; i < 9; i++) { const t = new THREE.Group(), h = house(...cols[i % 7], i); t.add(h); const u = island(9.6, .75); u.position.z = 1; t.add(u); c['h' + i] = bake(t); }
  c.birds = new THREE.Group(); for (let i = 0; i < 9; i++) { const q = new THREE.Group(); q.add(box(.5, .4, 1.3, '#fff', 0, 0, 0, .15), box(.24, .2, .4, '#ffae1f', 0, 0, .8, .04)); for (const s of [-1, 1]) { const w = new THREE.Group(); w.add(box(1.6, .1, .7, '#e9eef5', s * .8, 0, 0, .04)); q.add(w); } q.position.set(-7 + i * 2 + i % 2, (i * 5 % 7) - 3, (i * 3 % 5) - 2); c.birds.add(q); }
  c.birds.fly = t => c.birds.children.forEach((q, i) => { const k = Math.sin(t * 15 + i) * .7; q.children[2].rotation.z = -k; q.children[3].rotation.z = k; });
  // the town in the sky
  const t = new THREE.Group(), isl = [[0, 0, 0, 15], [-30, 7, -24, 13], [29, 4, -22, 13], [-13, 15, -52, 14], [20, 20, -58, 13], [52, 13, -52, 12], [-52, 16, -58, 12]]; isl.forEach(([x, y, z, r], i) => { const g = new THREE.Group(); g.add(island(r)); if (i) { const h = house(...cols[(i * 2) % 7], i); h.position.set(-1, 0, -2); g.add(h); } for (const a of [.6, 2.6, 4.4]) { const px = Math.cos(a) * r * .8, pz = Math.sin(a) * r * .8; if (i || a > 2 && a < 3) { g.add(cyl(.3, .45, 3, '#8a5a38', px, 1.5, pz, 8)); for (let j = 0; j < 4; j++) g.add(ball(1.4, ['#35963f', '#47a848', '#5dbd52'][j % 3], px + Math.cos(j * 2.4) * .8, 3.6 + j * .5, pz + Math.sin(j * 2.4) * .8, 2)); } } g.position.set(x, y, z); t.add(g); });
  for (const [a, b] of [[0, 1], [0, 2], [1, 3], [2, 4], [4, 5], [3, 6]]) { const A = new THREE.Vector3(...isl[a]), B = new THREE.Vector3(...isl[b]), d = B.clone().sub(A).normalize(); A.addScaledVector(d, isl[a][3] * .9); B.addScaledVector(d, -isl[b][3] * .9); const n = Math.round(A.distanceTo(B) / 1.1); for (let i = 0; i <= n; i++) { const p = A.clone().lerp(B, i / n); p.y -= Math.sin(i / n * Math.PI) * 1.4; const m = box(3, .22, .8, '#b98a55', p.x, p.y, p.z, .04); m.lookAt(p.clone().add(new THREE.Vector3(d.x, 0, d.z))); t.add(m); } }
  const T = bake(t); c.sky = new THREE.Group(); c.sky.add(T); c.far = T.clone(); c.far.traverse(m => { m.castShadow = false; });
  const cl = new THREE.Group(), cm = new THREE.MeshStandardMaterial({ color: '#fff', roughness: 1, emissive: '#dfeaff', emissiveIntensity: .3 }); for (let i = 0; i < 150; i++) { const a = i * 2.4, q = 14 + Math.sqrt(i) * 13, m = new THREE.Mesh(new THREE.IcosahedronGeometry(6 + i % 5 * 2.2, 2), cm); m.scale.y = .55; m.position.set(Math.cos(a) * q, -22 - i % 4 * 1.5, Math.sin(a) * q - 25); cl.add(m); } c.cl = bake(cl);
  c.tub = new THREE.Group(); { const W = new THREE.MeshStandardMaterial({ color: '#35d6f2', roughness: .08, emissive: '#17b4de', emissiveIntensity: .5 }); c.tub.add(cyl(3.6, 3.3, 2.5, '#a86b38', 0, 1.25, 0, 28), cyl(3.75, 3.75, .25, '#c98a4e', 0, 2.5, 0, 28), cyl(3.3, 3.3, .1, W, 0, 2.62, 0, 28)); for (let i = 0; i < 20; i++) c.tub.add(box(.08, 2.3, .1, '#6d4220', Math.cos(i * .314) * 3.52, 1.2, Math.sin(i * .314) * 3.52, 0)); c.tub.add(ball(.55, '#ffd81f', 1.9, 3, 1.5, 3), ball(.36, '#ffd81f', 1.9, 3.65, 1.7, 3), box(.3, .12, .3, '#ff8a1f', 1.9, 3.6, 2.1, .05)); }
  c.steam = smoke(16, '#ffffff'); c.dust = smoke(18, '#d8cdbb'); c.fog = smoke(26, '#ffffff'); c.mo = motes(70); c.cheerb = burst(90); c.q = emote('!', '#ff3b30');
  c.chair = new THREE.Group(); { const a = box(2.6, .25, 3, '#ff5a7a', 0, 1.3, 0, .08), b = box(2.6, 3, .25, '#ff5a7a', 0, 2.7, -1.6, .08); b.rotation.x = -.35; c.chair.add(a, b, box(.2, 1.4, .2, '#fff', 1.1, .7, 1.2), box(.2, 1.4, .2, '#fff', -1.1, .7, 1.2), box(.2, 1.4, .2, '#fff', 1.1, .7, -1.2), box(.2, 1.4, .2, '#fff', -1.1, .7, -1.2)); }
  for (const o of Object.values(c)) scene.add(o.root || o); c.nanRope = 1; delete c.nanRope; return c;
}
const ropeTo = (r, a, b) => { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b); r.visible = true; r.position.copy(A).lerp(B, .5); r.scale.set(1, A.distanceTo(B), 1); r.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.sub(A).normalize()); };
const far = (c, x = 20, y = 74, z = -105, s = .62) => { put(c.far, x, y, z, 0, .2); c.far.scale.setScalar(s); };
const bob = (t, k = 0) => Math.sin(t * 1.6 + k) * .25;
const fam = (c, x, y, z, t, pose, face) => { c.me.at(x, y, z, 0).pose(pose, t).face(face); c.mum.at(x - 2.6, y, z - .4, .15).pose(pose, t + .3).face(face); c.dad.at(x + 2.6, y, z - .4, -.15).pose(pose, t + .6).face(face); };
const nanUp = (c, x, y, z, t, face = 'happy') => { c.nan.at(x, y + bob(t), z, 0).pose('float', t).face(face); };
const skyT = (c, t) => { put(c.sky, S, 0, 0); put(c.cl, S, 0, 0); };
const fly = (c, t, list, sp = 2) => list.forEach(([x, y, z, r], i) => put(c['h' + i], x, y + t * sp * (1 + i % 3 * .2), z, Math.sin(t * .8 + i) * .05, r, Math.sin(t * .7 + i * 2) * .07));
const room = (c, t, mood) => { put(c.fridge, 393.6, 0, 3.4, 0, .7); put(c.sofa, 400, 0, -2); };
const W = { fov: 72 };
const hookShot = (c, t) => { far(c); crowd(c, 7, i => [[-3.4, -2, .4], [5.4, -3, -.4], [-6, -7.6, .2], [8.6, -7.6, -.3], [-8.5, 1, .8], [1, -8.2, 0], [11, -2, -.8]][i].concat(.05), t, i => i < 2 ? 'up' : 'stand', i => i < 2 ? 'flat' : 'smile'); };
export const shots = [
  // 0 gravity isn't free
  [{ ...W, fov: 78, cam: [[-1.6, 1.8, 11], [-.9, 2.4, 8.6]], look: [[1.4, 6, -8], [1.6, 11, -12]], play: (c, t) => { hookShot(c, t); const k = t * 1.5 + t * t * 2.9; c.p9.at(.6, .05 + k, -1.5, t * .8).pose('flail', t).face('shock'); c.mo.at(0, 5, 0, t); } }],
  // 1 pay every month / like the wifi
  [{ ...W, cam: [[5.4, 4.2, 3.2], [4, 4.4, 1.6]], look: [[.6, 3.9, -6.6]], play: (c, t) => { put(c.meter, 1.8, .2, -7); c.p5.at(-.6, .2, -6.6, 1.2).pose('pump', t).face('flat'); put(c.coin, .9, 4 + Math.abs(Math.sin(t * 7)) * .7, -6, Math.PI / 2, 0, t * 9); } },
   { ...W, on: 6, cam: [[-7, 3, 1], [-5, 3.4, 0]], look: [[4, 3.4, -6]], play: (c, t) => { put(c.meter, 9, .2, -7, 0, -.9); crowd(c, 6, i => [6.6 - i * 2.6, -6.7, 1.57], t, 'stand', i => ['flat', 'sad', 'flat', 'angry'][i % 4]); } }],
  // 2 miss one... up you go
  [{ ...W, cam: [[2.4, 4, 2], [1.8, 4, .6]], look: [[.2, 3.6, -6.6]], play: (c, t) => { put(c.meter, 2.8, .2, -7.4, 0, -.3); c.p7.at(0, .2, -6.6, .2).pose('shrug', t).face('nervous'); } },
   { ...W, fov: 80, on: 3, cam: [[2, 1.4, .8], [1.6, 1.2, .6]], look: [[.2, 4, -6.6], [.2, 26, -8]], play: (c, t) => { put(c.meter, 2.8, .2, -7.4, 0, -.3); const u = Math.max(0, t - .18); c.p7.at(0, .2 + u * u * 20, -6.6, t * 2.4).pose('flail', t).face('shock'); c.dust.at(0, .1, -6.6, t, .2); } }],
  // 3 see that dot?
  [{ ...W, cam: [[-2, 4.6, 8], [-2, 5, 7]], look: [[-1, 24, -30], [-.6, 34, -36]], play: (c, t) => { c.dale.sh.visible = c.dale.nest.visible = false; c.dale.at(0, 46, -44, 0).pose('float', t).face('sad'); c.me.at(-4, .05, 1, Math.PI - .3).pose('up', t).face('flat'); } },
   { ...W, on: 3, cam: [[1, 45, -26], [.5, 47, -35]], look: [[0, 49.5, -44]], play: (c, t) => { c.dale.sh.visible = c.dale.nest.visible = false; c.dale.at(0, 46 + bob(t), -44, 0).pose('wave', t).face('smile'); } }],
  // 4 since March
  [{ ...W, cam: [[3, 50, -35], [2, 50, -37]], look: [[0, 49.6, -44]], play: (c, t) => { c.dale.sh.visible = false; c.dale.nest.visible = true; c.dale.at(0, 46 + bob(t), -44, .2).pose('sit', t).face('flat'); put(c.birds, 1, 52, -49); c.birds.fly(t); } }],
  // 5 extra gravity
  [{ ...W, cam: [[-2.6, 1.3, 2.6], [-2, 1.2, 1.4]], look: [[0, 3.6, -3]], boom: .5, shake: .03, play: (c, t) => { const u = t % .8, y = u < .35 ? Math.sin(u / .35 * Math.PI) * .7 : 0; c.rich.at(0, y - .1, -3, t * .1).pose('proud', t).face('smug'); put(c.cracks, 0, .07, -3); if (t > .45) c.dust.at(0, -.1, -3.6, t - .45, .22); } }],
  // 6 can't jump / telling people
  [{ ...W, cam: [[0, 2.2, 4.4], [0, 2.2, 3.4]], look: [[0, 3.6, -3]], play: (c, t) => { const u = (t * 2.2) % 1; c.rich.at(0, u < .2 ? .12 : 0, -3, 0).pose(u < .5 ? 'crouch' : 'cheer', .05).face('angry'); put(c.cracks, 0, .07, -3); } },
   { ...W, on: 4, cam: [[7, 4.6, 5], [6, 4.6, 3.6]], look: [[0, 3.6, -3]], play: (c, t) => { c.rich.at(-1.6, .05, -3, 1.3).pose('point', t).face('smug'); crowd(c, 4, i => [2 + (i % 2) * 2.4, -4.6 + Math.floor(i / 2) * 2.8, -1.4, .05], t, 'stand', i => i % 2 ? 'closed' : 'flat'); } }],
  // 7 rocks
  [{ ...W, cam: [[3, 2.4, 3.4], [1.6, 2.6, 2.4]], look: [[-.4, 3, -4]], play: (c, t) => { c.poor.at(-2.6 + t * .9, .05, -4, .7).pose('walk', t * .55).face('nervous'); c.p2.at(4, .2, -7.5, -.4).pose('stand', t).face('flat'); } }],
  // 8 Beans and the family
  [{ ...W, cam: [[0, 4, 1.6], [0, 4, .2]], look: [[0, 4, -7]], play: (c, t) => c.me.at(0, .2, -7, 0).pose('wave', t).face('happy') },
   { ...W, fov: 76, on: 2, cam: [[0, 2.6, 5.4], [0, 3, 6.6]], look: [[0, 4, -7], [0, 6.6, -7]], play: (c, t) => { fam(c, 0, .2, -7, t, 'stand', 'smile'); const u = Math.max(0, t - .5); nanUp(c, 0, 2.4 + 4.6 * ease(u * 1.1), -8.6, t); } }],
  // 9 tie Grandma to the letterbox
  [{ ...W, fov: 78, cam: [[-5, 1.6, 6], [-3.6, 2, 5]], look: [[1, 4, -7], [1, 8, -7]], play: (c, t) => { far(c, 22, 64, -96, .55); put(c.box, 1.5, .2, -7.4); const x = 2.6 + Math.sin(t) * .6, y = 11 + bob(t); nanUp(c, x, 11, -7.6, t); ropeTo(c.rope, [1.5, 5.3, -7.4], [x, y + 2.3, -7.6]); c.me.at(-1.6, .2, -6.8, .9).pose('hold', t).face('smile'); } }],
  // 10 great view
  [{ ...W, cam: [[.4, 12, 1.2], [.6, 12.4, -.6]], look: [[1, 14.4, -7.6]], play: (c, t) => { far(c, -14, 66, -110, .55); nanUp(c, 1, 11, -7.6, t, 'happy'); ropeTo(c.rope, [1.4, 0, -7.4], [1, 13.2 + bob(t), -7.6]); } },
   { ...W, on: 4, cam: [[1.4, 4.6, -2], [1.2, 4.6, -3]], look: [[0, 4.3, -8]], play: (c, t) => { put(c.box, 3, .2, -9); ropeTo(c.rope, [3, 5.3, -9], [2.4, 16, -9]); c.me.at(0, .2, -8, .1).pose('stand', t).face('flat'); } }],
  // 11 a red letter
  [{ ...W, cam: [[-1, 5, 0], [-.4, 4.6, -2]], look: [[0, 4, -9]], boom: .95, play: (c, t) => { c.dad.at(-2.6, .2, -8.6, .5).pose('hold', t).face(t > .95 ? 'shock' : 'smile'); const u = Math.min(1, t / .95); put(c.letter, 1.2, lerp(13, 3, u * u), -7.6, 0, (1 - u) * 5, .06); c.letter.scale.setScalar(.72); } }],
  // 12 final warning
  [{ cam: [[0, 4, 1.6], [0, 4, -.4]], look: [[0, 4, -7]], boom: .05, shake: .03, play: (c, t) => { put(c.letter, 0, 4, -7, 0, 0, Math.sin(t * 2) * .03); c.letter.scale.setScalar(1.05); }, over: V }],
  // 13 everything heavy
  [{ ...W, fov: 76, mood: 'sunset', cam: [[406, 3.4, 11], [404, 3.4, 10]], look: [[400, 3.6, -1]], play: (c, t) => { room(c, t); c.me.at(395 + t * 4, 0, 4, 1.57).pose('run', t).face('nervous'); c.mum.at(406 - t * 4, 0, 1.6, -1.57).pose('run', t).face('shock'); c.dad.at(399 + t * 2, 0, 6, 1.3).pose('run', t + .2).face('shock'); } }],
  // 14 fridge, sofa, Gus
  [{ ...W, mood: 'sunset', cam: [[401, 3, 9], [400.6, 3, 8]], look: [[400, 3.8, 0]], boom: .22, play: (c, t) => { const u = Math.min(1, t / .22); put(c.fridge, 400, 8 * (1 - u * u), 0); if (t > .22) c.dust.at(400, 0, -.5, t - .22, .28); } },
   { ...W, mood: 'sunset', on: 2, cam: [[399, 3, 9], [399.4, 3, 8]], look: [[400, 2.8, 0]], boom: .22, play: (c, t) => { const u = Math.min(1, t / .22); put(c.sofa, 400, 8 * (1 - u * u), 0); if (t > .22) c.dust.at(400, 0, -.5, t - .22, .28); } },
   { ...W, mood: 'sunset', on: 4, cam: [[400, 3.2, 7.4], [400, 3.4, 6]], look: [[400, 3.3, 0]], boom: .22, play: (c, t) => { const u = Math.min(1, t / .22); c.gus.at(400.7, 6 * (1 - u * u), 0, -.1).pose('stand', t).face(t > .22 ? 'flat' : 'shock'); c.me.at(398.9, 0, .5, .9).pose('hug', t).face('happy'); } }],
  // 15 midnight
  [{ ...W, mood: 'dark', cam: [[400, 4.4, 9.4], [400, 4.2, 6]], look: [[400, 3.4, -1.4]], linear: 1, play: (c, t) => { put(c.sofa, 400, 0, -3); for (const [p, x] of [[c.mum, 397.6], [c.me, 399.2], [c.gus, 400.9], [c.dad, 402.6]]) p.at(x, .75, -1.9, 0).pose('sit', t).face('closed'); put(c.fridge, 406.4, 0, -4, 0, -.4); }, over: (g, t, k, w) => { V(g, .7); const n = t < w[1] ? 0 : t < w[2] ? 1 : t < w[3] ? 2 : 3; banner(g, ['12:00', '3', '2', '1'][n], n ? t - w[n] : t, '#ffd400', 380); } }],
  // 16 nothing
  [{ ...W, mood: 'dark', cam: [[400, 4, 4.6], [400, 4, 4]], look: [[400, 3.7, -1.9]], play: (c, t) => { put(c.sofa, 400, 0, -3); for (const [p, x, i] of [[c.mum, 397.6, 0], [c.me, 399.2, 1], [c.gus, 400.9, 2], [c.dad, 402.6, 3]]) p.at(x, .75, -1.9, 0).pose('sit', t).face(t > .25 + i * .07 ? 'nervous' : 'closed'); }, over: g => V(g, .5) }],
  // 17 still on the floor
  [{ ...W, fov: 76, cam: [[402, 3, 9], [401, 3, 7.6]], look: [[400, 4, -1]], play: (c, t) => { put(c.sofa, 400, 0, -5); fam(c, 400, 0, 0, t, 'cheer', 'happy'); c.gus.at(405, 0, -.6, -.3).pose('cheer', t + .2).face('happy'); c.cheerb.at(400, 3, 0, t); } }],
  // 18 the window
  [{ ...W, mood: 'dark', cam: [[402.4, 5.6, 4], [402.8, 6, .6]], look: [[403, 6.6, -9]], play: (c, t) => c.me.at(402.6, 0, -4.4 - Math.min(.8, t), Math.PI).pose('stand', t).face('smile') },
   { ...W, mood: 'dark', cam: [[402.4, 4.6, -6], [402.5, 4.6, -4.4]], look: [[402.4, 4.2, 0]], boom: .25, play: (c, t) => c.me.at(402.4, 0, -.4, Math.PI).pose('stand', t).face(t > .25 ? 'shock' : 'smile') }],
  // 19 the whole house was in the sky
  [{ ...W, fov: 66, mood: 'night', glow: .45, cam: [[-3.4, 64, -2], [9, 66, 34]], look: [[0, 64, -12], [0, 58, -14]], play: (c, t) => { world.houses.visible = false; put(c.h0, 0, 58 + t, -16, Math.sin(t) * .03, 0, Math.sin(t * .8) * .05); nanUp(c, 7.6, 65 + t, -7, t); put(c.box, 5, 58.2 + t, -8.5); ropeTo(c.rope, [5, 63.2 + t, -8.5], [7.6, 67.2 + t + bob(t), -7]); c.me.at(-3, 58.4 + t, -8.2, 0).pose('shock', t).face('shock'); } }],
  // 20 everyone else's
  [{ ...W, fov: 76, mood: 'night', glow: .45, cam: [[-40, 7, 0], [-36, 13, 0]], look: [[0, 19, 0], [0, 27, 0]], play: (c, t) => { world.houses.visible = false; fly(c, t, [[-6, 12, -17, -.5], [-2, 7, 17, 3.6], [14, 25, -16, -.5], [18, 18, 17, 3.6], [34, 36, -12, -.6], [38, 31, 15, 3.7], [56, 50, -7, -.6], [60, 44, 16, 3.8], [80, 62, 2, -1]], 3); crowd(c, 8, i => [-14 + i * 6, (i % 2 ? 1 : -1) * (4 + i % 3 * 2), i, 9 + i * 3 + t * 4], t, 'flail', 'shock'); } }],
  // 21 the gravity company
  [{ ...W, mood: 'night', glow: .45, cam: [[-9, 32, 33], [-7, 33, 29]], look: [[0, 46, -6], [0, 47.5, -6]], play: (c, t) => { world.houses.visible = false; put(c.co, 0, 30 + t * 2, -10, 0, 0, Math.sin(t) * .05); } },
   { ...W, mood: 'night', on: 5, cam: [[1, 34.6, 10], [.2, 34.6, 8]], look: [[-1.6, 34.2, -3]], play: (c, t) => { world.houses.visible = false; put(c.co, 0, 30, -10, 0, 0, Math.sin(t) * .02); c.boss.at(-4.9, 30, -2.4, .35).pose('shrug', t).face('nervous'); } }],
  // 22 past the birds, past the clouds
  [{ ...W, mood: 'sunset', cam: [[-6, 52, 26], [-4, 62, 22]], look: [[0, 60, -14], [0, 68, -14]], play: (c, t) => { world.houses.visible = false; put(c.h0, 0, 54 + t * 6, -16, 0, .1, Math.sin(t) * .05); put(c.birds, -12 + t * 7, 73 + t * 4, -22, 0, 1.3); c.birds.fly(t); c.me.at(-3, 54.4 + t * 6, -8.2, 0).pose('wave', t).face('happy'); } },
   { ...W, on: 5, cam: [[S - 8, 6, 32], [S - 6, 8, 28]], look: [[S, 0, -8], [S, 8, -8]], play: (c, t) => { put(c.cl, S, 0, 20); const y = -34 + 36 * ease(t * 1.1); put(c.h0, S, y, -12, 0, .1, Math.sin(t) * .05); c.me.at(S - 3, y + .4, -4.2, 0).pose('cheer', t).face('happy'); if (t > .35) c.fog.at(S, -12, -12, t - .35, 1.5); } }],
  // 23 Mr Dale in a hot tub
  [{ ...W, cam: [[S + 5, 7, 13], [S + 3.4, 6.4, 10.6]], look: [[S, 4, 1]], play: (c, t) => { skyT(c, t); c.sky.visible = true; put(c.tub, S, 0, 1); c.dale.sh.visible = true; c.dale.nest.visible = false; c.dale.at(S - .6, 1, .6, .25).pose('proud', t).face('smile'); c.steam.at(S, 2.6, -1, t + 2, .4); c.mo.at(S, 6, 3, t); } }],
  // 24 a whole other town
  [{ ...W, fov: 74, glow: .34, cam: [[S + 2, 6, 15], [S - 4, 17, 42]], look: [[S, 5, -6], [S, 9, -30]], play: (c, t) => { skyT(c, t); put(c.tub, S, 0, 1); c.dale.sh.visible = true; c.dale.nest.visible = false; c.dale.at(S - .6, 1, .6, .25).pose('wave', t).face('smile'); crowd(c, 10, i => [[S - 30, 1.5 - 13, 0, 7], [S - 34, -11.5, .3, 7], [S + 28, -10, 0, 4], [S + 33, -11, -.2, 4], [S - 9, 5, .2, 0], [S + 8, 5, -.2, 0], [S - 11, 1, .5, 0], [S - 10, -39, 0, 15], [S + 20, -46, 0, 20], [S + 11, 0, -.5, 0]][i], t, i => i % 2 ? 'wave' : 'cheer', 'happy'); put(c.birds, S + 14, 24, -14); c.birds.fly(t); } }],
  // 25 everyone who ever missed a payment
  [{ ...W, cam: [[S + 4, 5, 17], [S + 1, 5, 14]], look: [[S, 5, -2]], play: (c, t) => { skyT(c, t); crowd(c, 12, bunch(S, 2, 0, 0, 5), t, i => i % 3 ? 'wave' : 'cheer', i => i % 4 ? 'happy' : 'smile'); c.cheerb.at(S, 3, 0, t); } }],
  // 26 what took you so long
  [{ ...W, fov: 64, cam: [[S + .6, 5.4, 9], [S + .2, 5.2, 7.4]], look: [[S - .5, 4.3, .6]], play: (c, t) => { skyT(c, t); put(c.tub, S, 0, 1); c.dale.sh.visible = true; c.dale.nest.visible = false; c.dale.at(S - .6, 1, .6, .1).pose('shrug', t).face('smug'); c.steam.at(S, 2.6, -2, t + 2, .4); } }],
  // 27 I told you
  [{ ...W, cam: [[S + 4, 4.4, 11.4], [S + 2.6, 4.2, 9.4]], look: [[S + .4, 3.4, 1]], play: (c, t) => { skyT(c, t); put(c.chair, S - .6, 0, 1, 0, .25); c.nan.at(S - .6, .95, 1.2, .25).pose('sit', t).face('happy'); put(c.box, S + 4, .9, -1, 0, 0, 1.35); ropeTo(c.rope, [S - .2, 2.6, 1.4], [S + 2, 1.4, -1]); } }],
  // 28 above us the whole time
  [{ ...W, fov: 74, cam: [[S - 2, 5, 16], [S - 1, 30, 40]], look: [[S, 4, 0], [S, -16, -10]], play: (c, t) => { skyT(c, t); fam(c, S, 0, 6, t, 'stand', 'smile'); c.gus.at(S + 5.4, 0, 5, -.2).pose('wave', t).face('happy'); crowd(c, 8, bunch(S, -2, 0, 0, 5), t, 'wave', 'happy'); } }],
  // 29 go back to the start, and look up
  [{ ...W, cam: [[0, 4.4, 2.2], [0, 4.2, .6]], look: [[0, 4.4, -6]], play: (c, t) => c.me.at(0, .05, -6, 0).pose('up', t).face('smug') },
   { ...W, fov: 78, on: 6, cam: [[-1.6, 1.8, 11.4], [-1.4, 1.8, 11]], look: [[1.4, 5.4, -8], [1.4, 6, -8]], play: hookShot }],
];
