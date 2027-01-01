// The town: places, characters, poses, camera and captions. Everything is original geometry (no Roblox assets).
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export const W = 1080, H = 1920;
const mats = {};
export const mat = (c, o = {}) => mats[c + JSON.stringify(o)] ??= new THREE.MeshStandardMaterial({ color: c, roughness: 0.75, ...o });
export function box(w, h, d, c, x = 0, y = 0, z = 0, r = 0.08) {
  const m = new THREE.Mesh(r ? new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.1, h / 2.1, d / 2.1)) : new THREE.BoxGeometry(w, h, d), typeof c === 'object' ? c : mat(c));
  m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; return m;
}
const add = (g, ...m) => { g.add(...m); return g; };
const sm = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
export const ease = sm, lerp = (a, b, k) => a + (b - a) * k;

// ---------- faces ----------
const faces = {};
function face(name, blink) {
  const id = name + (blink ? '_' : ''); if (faces[id]) return faces[id];
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  g.lineCap = 'round'; g.lineWidth = 11; g.strokeStyle = g.fillStyle = '#16110f';
  const eye = (x, y, w, h) => { if (blink) return line(x - 17, y + 4, x + 17, y + 4); g.beginPath(); g.ellipse(x, y, w, h, 0, 0, 7); g.fill(); g.save(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 4, y - h * .4, w * .35, 0, 7); g.fill(); g.restore(); };
  const line = (...p) => { g.beginPath(); g.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) g.lineTo(p[i], p[i + 1]); g.stroke(); };
  const arc = (x, y, r, a, b) => { g.beginPath(); g.arc(x, y, r, a, b); g.stroke(); };
  const mouth = (y, w, h) => { g.beginPath(); g.moveTo(128 - w, y); g.quadraticCurveTo(128, y + h * 2, 128 + w, y); g.closePath(); g.fill(); g.save(); g.clip(); g.fillStyle = '#e8505b'; g.beginPath(); g.arc(128, y + h * 1.25, w * .5, 0, 7); g.fill(); g.restore(); };
  if (name === 'smile') { eye(84, 100, 13, 21); eye(172, 100, 13, 21); arc(128, 140, 38, .35, Math.PI - .35); }
  if (name === 'happy') { arc(84, 112, 19, Math.PI + .2, -.2); arc(172, 112, 19, Math.PI + .2, -.2); mouth(146, 46, 32); }
  if (name === 'sad') { eye(84, 108, 13, 19); eye(172, 108, 13, 19); arc(128, 204, 34, Math.PI + .5, -.5); line(62, 76, 98, 62); line(194, 76, 158, 62); g.fillStyle = '#58b7f0'; g.beginPath(); g.ellipse(68, 146, 9, 15, 0, 0, 7); g.fill(); }
  if (name === 'void' || name === 'glow') blink = 0; if (name === 'shock') { if (blink) return faces[id] = face(name); for (const x of [82, 174]) { g.fillStyle = '#fff'; g.beginPath(); g.arc(x, 98, 29, 0, 7); g.fill(); g.lineWidth = 7; g.stroke(); g.fillStyle = '#16110f'; g.beginPath(); g.arc(x, 98, 9, 0, 7); g.fill(); } g.beginPath(); g.ellipse(128, 184, 20, 28, 0, 0, 7); g.fill(); }
  if (name === 'flat') { eye(84, 104, 13, 17); eye(172, 104, 13, 17); line(96, 172, 160, 172); line(64, 80, 100, 80); line(156, 80, 192, 80); }
  if (name === 'closed') { line(66, 104, 102, 104); line(154, 104, 190, 104); line(104, 170, 152, 170); }
  if (name === 'nervous') { eye(90, 100, 11, 17); eye(166, 100, 11, 17); line(92, 168, 108, 160, 122, 172, 138, 160, 154, 172, 166, 164); g.fillStyle = '#58b7f0'; g.beginPath(); g.ellipse(214, 74, 10, 17, 0, 0, 7); g.fill(); }
  if (name === 'angry') { eye(84, 112, 13, 16); eye(172, 112, 13, 16); line(58, 72, 102, 92); line(198, 72, 154, 92); arc(128, 206, 34, Math.PI + .5, -.5); }
  if (name === 'smug') { line(66, 102, 102, 102); line(154, 102, 190, 102); eye(86, 112, 10, 10); eye(174, 112, 10, 10); line(102, 170, 146, 172, 168, 156); }
  if (name === 'void') { for (const x of [84, 172]) { g.beginPath(); g.ellipse(x, 102, 25, 31, 0, 0, 7); g.fill(); } arc(128, 136, 44, .3, Math.PI - .3); }
  if (name === 'glow') { g.fillStyle = '#fff'; for (const x of [80, 176]) { g.beginPath(); g.ellipse(x, 98, 27, 20, x < 128 ? .35 : -.35, 0, 7); g.fill(); } g.beginPath(); g.moveTo(58, 150); for (let i = 0; i <= 10; i++) g.lineTo(58 + i * 14, 152 + (i % 2) * 18); for (let i = 10; i >= 0; i--) g.lineTo(58 + i * 14, 190 - Math.abs(i - 5) * 4 - (i % 2) * 14); g.fill(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return faces[id] = new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: .8, polygonOffset: true, polygonOffsetFactor: -2 });
}

// ---------- people (about 5 units tall, facing +z) ----------
const RED = new THREE.MeshStandardMaterial({ color: '#ff2222', emissive: '#ff1010', emissiveIntensity: .7, roughness: .35 }), GREY = new THREE.MeshStandardMaterial({ color: '#6b6f78', roughness: .8 });
export class Person {
  constructor(o = {}) {
    const { skin = '#f0b98a', shirt = '#d8322f', trim = '#fff', pants = '#26447a', shoes = '#f2f2f2', hair = '#5a321c', style = 'spiky', size = 1, hoodie = 0, hat = 0, phones = 0, print = 0, button = 1 } = o;
    this.root = new THREE.Group(); this.body = new THREE.Group(); this.root.add(this.body); this.size = size; this.seed = size * 7 + shirt.charCodeAt(2) * .37; this.root.scale.setScalar(size);
    this.torso = new THREE.Group(); this.torso.position.y = 2; this.body.add(this.torso);
    this.torso.add(box(2, 2, 1, shirt, 0, 1, 0, .1), box(2.05, .2, 1.05, trim, 0, .1, 0, .05));
    if (hoodie) { this.torso.add(box(1.5, .5, .7, shirt, 0, 2.08, -.32, .2), box(1.2, .55, .08, new THREE.Color(shirt).multiplyScalar(.86).getStyle(), 0, .55, .5, .04)); for (const x of [-.25, .25]) this.torso.add(box(.08, .5, .08, trim, x, 1.65, .53, .03)); } else this.torso.add(box(.9, .14, 1.04, trim, 0, 1.95, 0, .04));
    if (print) { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.fillStyle = print; g.beginPath(); [[74, 8], [28, 72], [60, 72], [48, 120], [100, 50], [66, 50]].forEach(q => g.lineTo(...q)); g.fill(); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(.85, .85), new THREE.MeshStandardMaterial({ map: t, transparent: true })); m.position.set(0, 1.15, .52); this.torso.add(m); }
    const limb = (x, y, parent, parts) => { const p = new THREE.Group(); p.position.set(x, y, 0); parts.forEach(m => p.add(m)); parent.add(p); return p; };
    const arm = () => [box(.96, .95, .96, shirt, 0, -.27, 0, .1), box(.92, 1.15, .92, skin, 0, -1.2, 0, .1)];
    this.aL = limb(1.5, 1.8, this.torso, arm()); this.aR = limb(-1.5, 1.8, this.torso, arm());
    const leg = () => [box(.97, 1.65, .97, pants, 0, -.82, 0, .08), box(1, .42, 1.12, shoes, 0, -1.79, .05, .1)];
    this.lL = limb(.5, 2, this.body, leg()); this.lR = limb(-.5, 2, this.body, leg());
    this.head = new THREE.Group(); this.head.position.y = 2; this.torso.add(this.head);
    this.head.add(box(1.32, 1.25, 1.25, skin, 0, .64, 0, .36));
    this.f = new THREE.Mesh(new THREE.PlaneGeometry(1.12, 1.12), face('smile')); this.f.position.set(0, .6, .64); this.head.add(this.f);
    const h = (w, hh, d, x, y, z, rz = 0, r = .14) => { const m = box(w, hh, d, hair, x, y, z, r); m.rotation.z = rz; this.head.add(m); };
    if (style !== 'bald') { h(1.5, .42, 1.46, 0, 1.24, -.02); h(1.5, .95, .4, 0, .85, -.58); h(.24, .55, .95, .7, .95, -.2); h(.24, .55, .95, -.7, .95, -.2); }
    if (style === 'spiky') for (let i = 0; i < 9; i++) { const s = new THREE.Mesh(new THREE.ConeGeometry(.26, .75, 6), mat(hair)); s.position.set(-.56 + (i % 3) * .56, 1.58, .42 - Math.floor(i / 3) * .45); s.rotation.set(.35 - Math.floor(i / 3) * .3, 0, .4 - (i % 3) * .4); s.castShadow = true; this.head.add(s); }
    if (style === 'spiky' || style === 'fringe') for (let i = 0; i < 4; i++) h(.4, .36, .2, -.5 + i * .33, 1.2 - (i % 2) * .06, .64, .25 - i * .15, .08);
    if (style === 'long') { h(1.56, 1.9, .42, 0, .35, -.62); h(.28, 1.5, .7, .74, .45, -.2); h(.28, 1.5, .7, -.74, .45, -.2); h(1.46, .28, .2, 0, 1.12, .64); }
    if (style === 'bun') { const b = new THREE.Mesh(new THREE.SphereGeometry(.48, 16, 12), mat(hair)); b.position.set(0, 1.75, -.2); b.castShadow = true; this.head.add(b); h(1.46, .26, .2, 0, 1.14, .64); }
    if (style === 'curly') for (let i = 0; i < 26; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(.27, 10, 8), mat(hair)); const a = i * 2.4, q = Math.sqrt(i / 26) * .72; s.position.set(Math.cos(a) * q, 1.55 - q * .4, Math.sin(a) * q); s.castShadow = true; this.head.add(s); }
    if (hat) { const c = new THREE.Mesh(new THREE.SphereGeometry(.86, 20, 12, 0, 7, 0, 1.6), mat(hat)); c.scale.set(1, .85, 1); c.position.set(0, 1.12, 0); c.castShadow = true; this.head.add(c, box(1.1, .1, .75, hat, 0, 1.17, .95, .05)); }
    if (phones) { const a = new THREE.Mesh(new THREE.TorusGeometry(.86, .1, 8, 20, Math.PI), mat('#22252c')); a.position.y = .85; this.head.add(a); for (const x of [-1, 1]) { const m = new THREE.Mesh(new THREE.CylinderGeometry(.36, .36, .26, 18), mat(phones)); m.rotation.z = Math.PI / 2; m.position.set(x * .8, .68, 0); m.castShadow = true; this.head.add(m); } }
    this.bt = undoButton(.62); this.bt.position.set(0, 6.35, 0); this.bt.rotation.x = .42; this.root.add(this.bt); this.on(true); this.bt.visible = !!button; this.root.rotation.order = 'YXZ';
  }
  at(x, y, z, turn = 0) { this.root.visible = true; this.root.position.set(x, y, z); this.root.rotation.set(0, turn, 0); return this; }
  // the button over the head: on(true) red, on(false) grey; pop = seconds since it changed (small bounce)
  on(v, pop = 9) { this.bt.cap.material = v ? RED : GREY; this.bt.scale.setScalar(.62 * (1 + .9 * Math.exp(-pop * 9))); return this; }
  face(n) { this.f.material = face(n, ((this.t || 0) + this.seed) % 1.7 < .11); return this; }
  // poses: slap sit pump knock and: stand walk run cheer sad shock point press hold crouch wave
  pose(n, t = 0) {
    this.t = t; this.bt.position.y = 6.35 + Math.sin(t * 3 + this.seed) * .08; this.bt.rotation.y = Math.sin(t * 1.3 + this.seed) * .3; const { aL, aR, lL, lR, torso, head, body } = this; const s = Math.sin, b = s(t * 3) * .04;
    for (const p of [aL, aR, lL, lR, torso, head, body]) p.rotation.set(0, 0, 0); body.position.y = 0; torso.scale.y = 1 + b * .25;
    aL.rotation.z = .07 + b; aR.rotation.z = -.07 - b; head.rotation.z = s(t * 1.7) * .035; head.rotation.y = s(t * 1.1) * .08;
    const go = (sp, am, arm) => { const w = s(t * sp) * am; lL.rotation.x = w; lR.rotation.x = -w; aL.rotation.x = -w * arm; aR.rotation.x = w * arm; body.position.y = Math.abs(Math.cos(t * sp)) * .16; };
    if (n === 'walk') go(8, .65, .8);
    if (n === 'run') { go(15, 1.05, 1.15); torso.rotation.x = .22; }
    if (n === 'cheer') { const j = Math.abs(s(t * 7)); body.position.y = j * .8; aL.rotation.z = 2.75 + s(t * 14) * .2; aR.rotation.z = -2.75 + s(t * 14) * .2; lL.rotation.x = -j * .4; lR.rotation.x = j * .3; }
    if (n === 'sad') { torso.rotation.x = .16; head.rotation.x = .38; aL.rotation.x = aR.rotation.x = -.1; }
    if (n === 'shock') { const k = s(t * 34) * .05; aL.rotation.set(-2.7, 0, -.42 + k); aR.rotation.set(-2.7, 0, .42 - k); torso.rotation.x = -.09; }
    if (n === 'point') { aR.rotation.x = -1.5 + s(t * 5) * .06; head.rotation.y = 0; }
    if (n === 'press') { const k = sm(t * 3.2); aR.rotation.set(-2.9 - .3 * k, 0, .35); this.bt.press(k); }
    if (n === 'hold') { aL.rotation.set(-1.25, 0, -.22); aR.rotation.set(-1.25, 0, .22); head.rotation.x = .22; }
    if (n === 'crouch') { body.position.y = -.85; lL.rotation.x = -1.2; lR.rotation.x = .7; torso.rotation.x = .3; aL.rotation.x = aR.rotation.x = -1.1; }
    if (n === 'slap') { const k = Math.abs(s(t * 9)); aR.rotation.set(-2.9 - k * .25, 0, .35); this.bt.press(1 - k); body.position.y = k * .12; } else this.bt.press(0);
    if (n === 'sit') { lL.rotation.x = lR.rotation.x = -1.5; body.position.y = -.55; aL.rotation.x = aR.rotation.x = -.75; }
    if (n === 'hand') { lL.rotation.x = lR.rotation.x = -1.5; body.position.y = -.55; aL.rotation.x = -.75; aR.rotation.z = -2.95 + s(t * 9) * .08; }
    if (n === 'pump') { aR.rotation.x = -1.25 + s(t * 13) * .45; aL.rotation.x = -.5; }
    if (n === 'knock') { aR.rotation.x = -1.9 + s(t * 26) * .3; torso.rotation.x = .12; }
    if (n === 'proud') { aL.rotation.set(-.35, 0, .55); aR.rotation.set(-.35, 0, -.55); head.rotation.x = -.12; }
    if (n === 'pushup') { const k = .5 + .5 * s(t * 9); this.root.rotation.x = 1.24 + .2 * k; aL.rotation.x = aR.rotation.x = -1.45 + .1 * k; head.rotation.x = -.5; }
    if (n === 'lie') { this.root.rotation.x = -Math.PI / 2; aL.rotation.z = .1; aR.rotation.z = -.1; }
    if (n === 'hug') { aL.rotation.set(-1.45, 0, -.5); aR.rotation.set(-1.45, 0, .5); head.rotation.x = .2; }
    if (n === 'dance') { const k = s(t * 8 + this.seed); aL.rotation.z = 1.9 + k * .8; aR.rotation.z = -1.9 + k * .8; body.position.y = Math.abs(s(t * 8)) * .35; torso.rotation.z = k * .14; lL.rotation.x = k * .4; lR.rotation.x = -k * .4; }
    if (n === 'wave') { aR.rotation.z = -2.7 + s(t * 11) * .3; }
    return this;
  }
}
export class Dog {
  constructor(c = '#c98a4b', ear = '#7c4a22') {
    this.root = new THREE.Group(); const g = this.b = new THREE.Group(); this.root.add(g);
    g.add(box(.95, .9, 1.9, c, 0, 1.05, 0, .2)); this.legs = [[.3, .65], [-.3, .65], [.3, -.65], [-.3, -.65]].map(([x, z]) => { const p = new THREE.Group(); p.position.set(x, .75, z); p.add(box(.32, .8, .34, c, 0, -.35, 0, .08)); g.add(p); return p; });
    const h = this.h = new THREE.Group(); h.position.set(0, 1.55, .95); g.add(h);
    h.add(box(.95, .85, .8, c, 0, .3, .1, .2), box(.5, .38, .5, '#f3e2c8', 0, .12, .62, .14), box(.22, .16, .12, '#181210', 0, .26, .88, .05), box(.2, .62, .4, ear, .55, .3, .05, .08), box(.2, .62, .4, ear, -.55, .3, .05, .08));
    for (const x of [.24, -.24]) h.add(box(.13, .19, .06, '#181210', x, .46, .5, .03)); h.add(box(.2, .06, .3, '#e8505b', 0, -.07, .72, .02));
    g.add(box(1, .16, .86, '#d8322f', 0, 1.52, .72, .05)); this.t = new THREE.Group(); this.t.position.set(0, 1.4, -.9); this.t.add(box(.22, .8, .22, c, 0, .35, 0, .08)); g.add(this.t);
  }
  at(x, y, z, r = 0) { this.root.visible = true; this.root.position.set(x, y, z); this.root.rotation.y = r; return this; }
  pose(n, t = 0) { const w = n === 'run' ? 1 : 0; this.legs.forEach((l, i) => l.rotation.x = w * Math.sin(t * 18 + (i % 3 ? 0 : Math.PI)) * .9); this.t.rotation.set(-.5, 0, Math.sin(t * 20) * .6); this.b.position.y = w ? Math.abs(Math.sin(t * 9)) * .25 : 0; this.h.rotation.z = Math.sin(t * 2.5) * .12; return this; }
}

// ---------- the world ----------
// street: along x (-130..130), pavements at z=+-7.5 (y .2), house fronts at z=+-15. hill: top at (0, 14, 95), looks down on the town.
// rooms: bedroom x=400, kitchen x=600, classroom x=800 (back wall at z=-9, camera on the +z side).
const glass = new THREE.MeshStandardMaterial({ color: '#8fd0f5', roughness: .2, emissive: '#ffe36b', emissiveIntensity: 0 }), bulb = new THREE.MeshStandardMaterial({ color: '#fff7dc', emissive: '#ffedb0', emissiveIntensity: 0 }), cloudM = new THREE.MeshStandardMaterial({ color: '#fff', flatShading: true, emissive: '#fff', emissiveIntensity: .25, fog: false });
function bake(g) { // one mesh per material: keeps drawing quick
  g.updateMatrixWorld(true); const by = new Map(); g.traverse(m => { if (!m.isMesh) return; const k = m.material.uuid + m.castShadow; if (!by.has(k)) by.set(k, { m, l: [] }); const q = (m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone()).applyMatrix4(m.matrixWorld); for (const n of Object.keys(q.attributes)) if (!['position', 'normal', 'uv'].includes(n)) q.deleteAttribute(n); by.get(k).l.push(q); });
  const o = new THREE.Group(); for (const { m, l } of by.values()) { const x = new THREE.Mesh(mergeGeometries(l), m.material); x.castShadow = m.castShadow; x.receiveShadow = true; o.add(x); } return o;
}
const B = (g, ...a) => { const m = box(...a); g.add(m); return m; };
const cyl = (r1, r2, h, c, x, y, z, n = 12) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, n), typeof c === 'object' ? c : mat(c)); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; return m; };
const ball = (r, c, x, y, z, d = 1) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(r, d), typeof c === 'object' ? c : mat(c, { flatShading: true })); m.position.set(x, y, z); m.castShadow = true; return m; };
export function house(wall, rf, door, v = 0) {
  const g = new THREE.Group(), w = 13, d = 10, h = 9.4, W1 = '#fdfaf2', dark = '#' + new THREE.Color(wall).multiplyScalar(.8).getHexString(), sh = '#' + new THREE.Color(rf).multiplyScalar(.55).getHexString();
  B(g, w, h, d, wall, 0, h / 2, 0, 0); for (let y = .6; y < h; y += .62) B(g, w + .06, .06, d + .06, dark, 0, y, 0, 0);
  for (const x of [-1, 1]) for (const z of [-1, 1]) B(g, .45, h, .45, W1, x * w / 2, h / 2, z * d / 2, 0);
  const slab = (len, run, rise, x, y, z, ry) => { const L = Math.hypot(run, rise), q = new THREE.Group(); for (const s of [-1, 1]) { const m = box(L, .35, len, rf, s * run / 2, y + rise / 2, 0, 0); m.rotation.z = -s * Math.atan2(rise, run); q.add(m); const e = box(L, .5, .3, W1, s * run / 2, y + rise / 2 - .12, len / 2, 0); e.rotation.z = m.rotation.z; q.add(e); for (let i = 1; i < 6; i++) { const r = box(.07, .4, len, sh, s * run * i / 6, y + rise * (1 - i / 6) + .02, 0, 0); r.rotation.z = m.rotation.z; q.add(r); } } q.position.set(x, 0, z); q.rotation.y = ry; g.add(q); };
  const tri = (hw, rise, dep, z, ry) => { const s = new THREE.Shape(); s.moveTo(-hw, 0); s.lineTo(0, rise); s.lineTo(hw, 0); const m = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: dep, bevelEnabled: false }), mat(wall)); m.position.set(ry ? -dep / 2 : 0, h, ry ? 0 : -dep / 2); m.rotation.y = ry; m.castShadow = true; g.add(m); };
  if (v % 2) { tri(d / 2, 4.2, w, 0, Math.PI / 2); slab(w + 1.4, d / 2 + .9, 4.8, 0, h - .4, 0, Math.PI / 2); B(g, 1.6, 4, 1.6, '#b5503c', 4, h + 4, -1, 0); B(g, 1.9, .4, 1.9, '#3c3f46', 4, h + 6, -1, 0); }
  else { tri(w / 2, 5, d, 0, 0); slab(d + 1.4, w / 2 + .9, 5.7, 0, h - .5, 0, 0); const o = cyl(.95, .95, .2, W1, 0, h + 2, d / 2 + .02, 20); o.rotation.x = Math.PI / 2; const i = cyl(.7, .7, .24, glass, 0, h + 2, d / 2 + .04, 20); i.rotation.x = Math.PI / 2; g.add(o, i); }
  const win = (x, y) => { B(g, 2.5, 2.9, .2, W1, x, y, d / 2 + .05, 0); B(g, 2, 2.4, .2, glass, x, y, d / 2 + .1, 0); B(g, .13, 2.4, .26, W1, x, y, d / 2 + .1, 0); B(g, 2, .13, .26, W1, x, y, d / 2 + .1, 0); for (const s of [-1, 1]) B(g, .7, 2.8, .16, sh, x + s * 1.68, y, d / 2 + .05, 0); };
  win(-3.7, 7.2); win(3.7, 7.2); win(-3.7, 2.9); B(g, 2.7, 4.6, .2, W1, 2.6, 2.5, d / 2 + .05, 0); B(g, 2.1, 4.2, .24, door, 2.6, 2.3, d / 2 + .1, 0); g.add(ball(.14, '#ffd75e', 3.3, 2.3, d / 2 + .3));
  // porch
  B(g, w, .4, 3.4, '#a9835c', 0, .2, d / 2 + 1.7, 0); B(g, 3.4, .22, 1, '#c9c2b4', 2.6, .11, d / 2 + 3.9, 0); const pr = box(w + .8, .3, 4, rf, 0, 5.15, d / 2 + 1.8, 0); pr.rotation.x = .14; g.add(pr); B(g, w + .6, .4, .3, W1, 0, 4.75, d / 2 + 3.5, 0);
  for (const x of [-6.2, -2, .7, 4.5, 6.2]) B(g, .32, 4.4, .32, W1, x, 2.6, d / 2 + 3.2, 0); for (let x = -5.9; x < .6; x += .55) B(g, .12, 1.1, .12, W1, x, .95, d / 2 + 3.2, 0); B(g, 6.8, .16, .24, W1, -2.8, 1.55, d / 2 + 3.2, 0);
  for (let i = 0; i < 3; i++) g.add(ball(.8, '#2f8a3c', -5.2 + i * 1.7, .6, d / 2 + 4.4)); return g;
}
export function car(c = '#e33d35') { const g = new THREE.Group(); B(g, 6.2, 1.25, 2.8, c, 0, 1.25, 0, .3); B(g, 3.4, 1.2, 2.45, c, -.3, 2.35, 0, .35); B(g, 3.46, .75, 2.1, '#233044', -.3, 2.4, 0, .1); B(g, 2.7, .75, 2.5, '#233044', -.3, 2.4, 0, .1); for (const x of [-1.9, 1.9]) for (const z of [-1.3, 1.3]) { const w = cyl(.68, .68, .5, '#1d1f24', x, .68, z, 16), q = cyl(.32, .32, .54, '#d5d8de', x, .68, z, 10); w.rotation.x = q.rotation.x = Math.PI / 2; g.add(w, q); } for (const z of [-.95, .95]) { B(g, .15, .35, .5, '#fff6c8', 3.08, 1.35, z, .04); B(g, .15, .3, .5, '#7d1010', -3.08, 1.35, z, .04); } B(g, .3, .3, 2.7, '#c9ccd2', 3, .8, 0, .05); return g; }
export function tornado() {
  const g = new THREE.Group(), R = [], D = []; for (let i = 0; i < 26; i++) { const k = i / 25, r = 1.4 + 13 * k ** 1.7, m = new THREE.Mesh(new THREE.TorusGeometry(r, .95 + 1.9 * k, 6, 22), mat(['#8a938d', '#737d78', '#9ea69f', '#606a66'][i % 4], { flatShading: true })); m.rotation.x = Math.PI / 2; m.castShadow = i < 14; const p = new THREE.Group(); p.add(m); p.position.y = .8 + k * 36; g.add(p); R.push(p); }
  for (let i = 0; i < 46; i++) { const m = box(.4 + i % 4 * .5, .3 + i % 3 * .3, .25 + i % 5 * .3, ['#a9835c', '#e33d35', '#fdfaf2', '#4c7fd0', '#5a4636', '#4fa84a'][i % 6], 0, 0, 0, 0); g.add(m); D.push(m); }
  g.at = (x, y, z, t, s = 1) => { g.visible = true; g.position.set(x, y, z); g.scale.setScalar(s); R.forEach((p, i) => { p.position.x = Math.sin(t * 2.6 + i * .27) * i * .13; p.position.z = Math.cos(t * 2.1 + i * .3) * i * .1; p.rotation.set(Math.sin(t * 5 + i) * .1, t * (9 - i * .2), Math.cos(t * 4 + i) * .1); }); D.forEach((m, i) => { const k = (i * .137 + t * .12) % 1, r = 4 + 13 * k + i % 4, a = t * (5.5 - 2 * k) + i * 2.4; m.position.set(Math.cos(a) * r, 1 + k * 30, Math.sin(a) * r); m.rotation.set(t * 6 + i, t * 4, i); }); return g; }; return g;
}
export function buildWorld(scene) {
  let seed = 7; const rnd = (a, b) => { seed = (seed * 16807) % 2147483647; return a + (b - a) * seed / 2147483647; }; const W_ = {};
  const flat = (g, w, d, c, x, y, z) => { const m = box(w, .1, d, c, x, y - .05, z, 0); m.castShadow = false; g.add(m); };
  const G = new THREE.Group(); flat(G, 420, 420, '#58b947', 0, 0, 0); flat(G, 300, 12, '#4a4d55', 0, .05, 0); for (const s of [-1, 1]) { flat(G, 300, 3.4, '#cfccc4', 0, .2, s * 7.7); flat(G, 300, .22, '#f7f7f2', 0, .08, s * 5.5); } for (let x = -146; x < 146; x += 7) { flat(G, 3.4, .32, '#f7f7f2', x, .08, 0); } for (let x = -146; x < 146; x += 4) for (const s of [-1, 1]) flat(G, .07, 3.4, '#a9a69e', x, .215, s * 7.7);
  for (let i = 0; i < 9; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12), mat(i % 2 ? '#4aa63e' : '#6cc653')); m.scale.set(rnd(50, 80), rnd(12, 22), 34); m.position.set(-190 + i * 48, -2, -120); G.add(m); const n = m.clone(); n.scale.set(34, rnd(12, 20), 60); n.position.set(i % 2 ? 205 : -205, -2, -110 + i * 28); G.add(n); }
  const hill = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 20), mat('#5fbf4a')); hill.scale.set(60, 14, 42); hill.position.set(0, 0, 95); hill.receiveShadow = true; G.add(hill); scene.add(W_.ground = bake(G));
  const cols = [['#ff9ec0', '#8c2f3a', '#fff'], ['#ffd257', '#4d4f5c', '#3b78c9'], ['#7fc27a', '#7a3a2e', '#ffb02e'], ['#b79af0', '#4a4a66', '#e0554b'], ['#ff9d5c', '#3f4a5e', '#a8323a'], ['#6fa8ee', '#6a4333', '#fff'], ['#fff3df', '#a33a35', '#2d8a78']];
  const H = new THREE.Group(); for (let i = 0; i < 17; i++) for (const s of [-1, 1]) { const g = house(...cols[(i * 2 + (s > 0 ? 3 : 0)) % 7], i + (s > 0 ? 1 : 0)); g.position.set(-128 + i * 16, 0, s * 20.5); g.rotation.y = s > 0 ? Math.PI : 0; H.add(g); }
  for (let i = 0; i < 16; i++) for (const s of [-1, 1]) for (let j = 0; j < 5; j++) B(H, .75, 2.6, .16, '#a9835c', -121.6 + i * 16 + j * .8, 1.3, s * 22, 0); scene.add(W_.houses = bake(H));
  const P = new THREE.Group(); for (let i = 0; i < 12; i++) for (const s of [-1, 1]) { const x = -112 + i * 20 + (s > 0 ? 9 : 0); const l = new THREE.Group(); l.add(cyl(.14, .2, 8.4, '#2c2f36', 0, 4.2, 0), cyl(.1, .1, 2.2, '#2c2f36', 0, 8.1, 1), cyl(.3, .75, .55, '#2c2f36', 0, 7.75, 2), cyl(.55, .55, .12, bulb, 0, 7.45, 2)); l.children[1].rotation.x = Math.PI / 2; l.position.set(x, .2, s * 9); l.rotation.y = s > 0 ? Math.PI : 0; P.add(l);
    const t = new THREE.Group(); t.add(cyl(.4, .6, 4.6, '#8a5a38', 0, 2.3, 0, 8)); for (let j = 0; j < 6; j++) t.add(ball(rnd(1.5, 2.2), ['#35963f', '#47a848', '#5dbd52'][j % 3], rnd(-1.4, 1.4), rnd(5, 7.4), rnd(-1.4, 1.4))); t.position.set(x + 9.2, 0, s * 11.4); t.scale.setScalar(rnd(.8, 1)); P.add(t);
    const h = new THREE.Group(); h.add(cyl(.3, .34, 1.1, '#e0332c', 0, .55, 0), ball(.32, '#e0332c', 0, 1.15, 0), cyl(.13, .13, .95, '#e0332c', 0, .75, 0)); h.children[2].rotation.z = Math.PI / 2; h.position.set(x + 4, .2, s * 6.7); if (i % 2) P.add(h);
    if ((i + (s > 0 ? 1 : 0)) % 3 === 0) { const k = car(['#e33d35', '#3b78c9', '#f2b632', '#f4f4f0', '#3f9e63'][(i + (s > 0 ? 2 : 0)) % 5]); k.position.set(x + 12, .05, s * 4); k.rotation.y = s > 0 ? Math.PI : 0; P.add(k); } } scene.add(W_.props = bake(P));
  const U = new THREE.Group(); for (let i = 0; i < 420; i++) { const m = box(rnd(1, 5), rnd(.2, .5), rnd(.3, 1.2), ['#a9835c', '#8a6a4a', '#fdfaf2', '#ff9ec0', '#6fa8ee', '#ffd257', '#7a3a2e'][i % 7], rnd(-110, 110), rnd(.1, 1.2), rnd(10, 27) * (i % 2 ? 1 : -1), 0); m.rotation.set(rnd(-.4, .4), rnd(0, 6), rnd(-.5, .5)); U.add(m); } scene.add(W_.rubble = bake(U));
  const C = new THREE.Group(); for (let i = 0; i < 34; i++) { const x = rnd(-190, 190), y = rnd(38, 62), z = rnd(70, 170) * (i % 2 ? 1 : -1); for (let j = 0; j < 5; j++) { const m = ball(rnd(4, 8), cloudM, x + j * 6 - 12, y + rnd(-1, 3), z + rnd(-3, 3)); m.castShadow = false; C.add(m); } } for (let i = 0; i < 10; i++) for (let j = 0; j < 4; j++) { const m = ball(rnd(4, 7), cloudM, (i % 2 ? 1 : -1) * (150 + i * 4) + j * 5, rnd(34, 50), -60 + i * 13 + j * 3); m.castShadow = false; C.add(m); } scene.add(W_.clouds = bake(C));
  // rooms
  const room = (x, wall, floor, ceil = '#e9e2d2', w = 26, z1 = 14) => { const g = new THREE.Group(); flat(g, w, z1 + 9, floor, x, 0, (z1 - 9) / 2); B(g, w, 13, .4, wall, x, 6.5, -9, 0); for (const s of [-1, 1]) B(g, .4, 13, z1 + 9, wall, x + s * w / 2, 6.5, (z1 - 9) / 2, 0); B(g, w, 13, .4, wall, x, 6.5, z1, 0); const c = box(w, .3, z1 + 9, ceil, x, 13, (z1 - 9) / 2, 0); c.castShadow = false; g.add(c); B(g, w, .7, .5, '#fff', x, .35, -8.8, 0); g.children.forEach(m => m.castShadow = false); return g; };
  const wn = (g, x, y, z) => { B(g, 5.6, 4.8, .25, '#fff', x, y, z, 0); B(g, 5, 4.2, .25, mat('#bfe8ff', { emissive: '#8fd0ff', emissiveIntensity: .55 }), x, y, z + .06, 0); B(g, .16, 4.2, .3, '#fff', x, y, z + .08, 0); B(g, 5, .16, .3, '#fff', x, y, z + .08, 0); };
  const b = room(400, '#8cc4f2', '#c98f5b'); wn(b, 403, 7.5, -8.75); flat(b, 9, 7, '#ffd257', 401, .06, 1); B(b, 6, 1.3, 9, '#8c5a34', 392, .9, -4); B(b, 5.7, .9, 8.7, '#fff', 392, 1.8, -4, .3); B(b, 5.9, .5, 5.8, '#e0554b', 392, 2.2, -2.5, .2); B(b, 4, .7, 1.8, '#fff', 392, 2.5, -7.1, .3); B(b, 6.2, 4.2, .5, '#7a4b29', 392, 2.1, -8.6); B(b, 4, 3, 2.4, '#a9703f', 409, 1.5, -7.4); B(b, 3, 4, .12, '#7b52c9', 397, 8.4, -8.75, 0); B(b, 1.4, 1.4, .1, '#ffd257', 397, 8.8, -8.65, .3); B(b, .4, 7, 3, '#7a4b29', 387.4, 3.5, 5, 0); b.add(cyl(.9, .7, 1.4, '#fff3c4', 409, 4.6, -7.4), ball(.9, '#ff7a1a', 407, .9, 3, 2)); scene.add(bake(b));
  const k = room(600, '#fff0d8', '#f1ece0'); for (const s of [-1, 0, 1]) { B(k, 5.6, 3.6, 2, '#4aa77a', 600 + s * 5.8, 10, -7.8); B(k, 5.6, 3, 2.6, '#4aa77a', 600 + s * 5.8, 1.5, -7.5); for (const q of [-1.3, 1.3]) { B(k, 2.4, 3.1, .1, '#5dbd8d', 600 + s * 5.8 + q, 10, -6.76, .04); B(k, 2.4, 2.5, .1, '#5dbd8d', 600 + s * 5.8 + q, 1.5, -6.16, .04); } } B(k, 18, .35, 3, '#fff', 600, 3.2, -7.4); wn(k, 600, 6, -8.75); B(k, 4, 9.5, 3, '#e7ebf0', 610.5, 4.75, -7.2, .2); B(k, .2, 3, .2, '#9aa2ad', 609, 6, -5.6); B(k, 13, 2.9, 3.4, '#ff9d5c', 600, 1.45, 1, .1); B(k, 13.6, .35, 4, '#fff', 600, 3.1, 1); k.add(cyl(.5, .5, .9, '#e33d35', 595, 3.7, 1), cyl(.4, .4, 1.1, '#ffd257', 596.1, 3.8, .6)); scene.add(bake(k));
  const c = room(800, '#f4e6c3', '#c98f5b', '#efe9dc', 30, 18); B(c, 13, 5.6, .3, '#8a5a38', 800, 7.6, -8.75, 0); B(c, 12.2, 4.8, .3, '#2f6b4f', 800, 7.6, -8.65, 0); for (let i = 0; i < 4; i++) B(c, rnd(2, 4), .16, .05, '#e9f5ec', 796 + i * 2.2, 8.7 - i * .8, -8.46, 0); for (const z of [-3, 5, 12]) for (const s of [-6, 6]) B(c, 4.5, .15, 2, mat('#fff', { emissive: '#fff', emissiveIntensity: .8 }), 800 + s, 12.8, z, 0); const ck = cyl(1, 1, .2, '#fff', 810, 9, -8.7, 24); ck.rotation.x = Math.PI / 2; c.add(ck); B(c, .1, .7, .1, '#111', 810, 9.3, -8.55, 0); B(c, .5, .1, .1, '#111', 810.2, 9, -8.55, 0); ['#e0554b', '#ffd257', '#6fa8ee'].forEach((q, i) => B(c, 1.8, 2.3, .08, q, 787.5 + i * 2.2, 8.6 - i % 2 * .4, -8.75, 0));
  for (const z of [1, 7]) for (const x of [-9, -3, 3, 9]) { B(c, 3.6, .22, 2.2, '#f3cf8f', 800 + x, 2.6, z, .05); for (const s of [-1, 1]) for (const q of [-1, 1]) B(c, .16, 2.5, .16, '#7f8794', 800 + x + s * 1.6, 1.25, z + q * .9, 0); B(c, 1.3, .05, .9, '#fff', 800 + x - .3, 2.74, z, 0); B(c, 1.9, .2, 1.7, '#3b78c9', 800 + x, 1.35, z + 2, .05); B(c, 1.9, 1.5, .2, '#3b78c9', 800 + x, 2.6, z + 2.9, .05); } scene.add(bake(c));
  // the woods: a dark clearing round (0, 0, -420)
  const F = new THREE.Group(); flat(F, 260, 260, '#3f7a3a', 0, 0, -420); flat(F, 5, 130, '#8a6a4a', 0, .04, -355); for (let i = 0; i < 130; i++) { const a = i * 2.4, q = 11 + Math.sqrt(i) * 6.6, x = Math.cos(a) * q, z = Math.sin(a) * q; if (Math.abs(x) < 6 && z > 0) continue; const u = rnd(.9, 1.5); F.add(cyl(.5 * u, .8 * u, 7 * u, '#5a3d28', x, 3.5 * u, z - 420, 7)); for (let j = 0; j < 4; j++) { const n = new THREE.Mesh(new THREE.ConeGeometry((4.4 - j * .9) * u, 5 * u, 8), mat(['#1f5a35', '#27693d'][j % 2], { flatShading: true })); n.position.set(x, (7 + j * 3) * u, z - 420); n.castShadow = true; F.add(n); } } scene.add(bake(F));
  // moods: day, storm, night, sunset, dark (a room or the woods with the lights off)
  const hemi = new THREE.HemisphereLight(), sun = new THREE.DirectionalLight(); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0007; sun.shadow.normalBias = .05; scene.add(hemi, sun, sun.target); W_.sun = sun;
  const sky = st => { const q = document.createElement('canvas'); q.width = 4; q.height = 512; const g = q.getContext('2d'), l = g.createLinearGradient(0, 0, 0, 512); st.forEach((s, i) => l.addColorStop(i / (st.length - 1), s)); g.fillStyle = l; g.fillRect(0, 0, 4, 512); const t = new THREE.CanvasTexture(q); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const moods = { day: [sky(['#1f7cf0', '#58b1fb', '#bfe6ff']), '#c4e6fb', ['#f2f9ff', '#a9c88a', 2.1], ['#fff3d6', 2.9], '#fff', .25, 0], storm: [sky(['#1d3a2e', '#4d7a3f', '#c3d95a']), '#8fa64a', ['#dcefc0', '#6d7f55', 2], ['#efffa0', 1.9], '#5c6b5a', .1, .9], sunset: [sky(['#4a2a78', '#e0567a', '#ffb257']), '#e88a6a', ['#ffd9c4', '#7a5a50', 1.7], ['#ffd0a8', 2.5], '#ff9f8a', .2, .7], dark: [sky(['#03050f', '#0a1030', '#182250']), '#0a1030', ['#9fb0f5', '#2c3260', 1.5], ['#a9baff', 1.15], '#2a3050', 0, .9], night: [sky(['#0b1136', '#1d2a66', '#3d4a94']), '#2a3570', ['#a9b8ff', '#3a4170', 1.8], ['#c9d3ff', 1.5], '#4a5590', 0, .95] };
  W_.mood = (n, flash = 0) => { const [s, f, h, d, cl, ce, gl] = moods[n]; scene.background = s; scene.fog = new THREE.Fog(f, n === 'day' ? 90 : 45, n === 'day' ? 330 : 230); hemi.color.set(h[0]); hemi.groundColor.set(h[1]); hemi.intensity = h[2] + flash * 3; sun.color.set(d[0]); sun.intensity = d[1] + flash * 2; cloudM.color.set(cl); cloudM.emissiveIntensity = ce; glass.emissiveIntensity = gl; bulb.emissiveIntensity = gl * 1.4; };
  return W_;
}
// ---------- excitement: emotes over heads, confetti, dust, speed lines, flash ----------
export function emote(txt, col = '#ffd400') { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.font = `700 ${txt.length > 2 ? 420 / txt.length : 210}px Fredoka`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 30; g.strokeStyle = '#000'; g.strokeText(txt, 128, 136); g.fillStyle = col; g.fillText(txt, 128, 136); const m = new THREE.CanvasTexture(c); m.colorSpace = THREE.SRGBColorSpace; const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: m, depthTest: false })); s.renderOrder = 9; s.at = (x, y, z, t = 9, size = 1.5) => { const k = t < .1 ? t * 13 : 1 + .3 * Math.exp(-(t - .1) * 12); s.visible = true; s.position.set(x, y + Math.sin(t * 9) * .07, z); s.scale.setScalar(size * Math.max(.01, k)); return s; }; return s; }
export function burst(n = 70, cols = ['#ff4d4d', '#ffd400', '#36c5f0', '#5ad469', '#ff8ae2'], size = .2) { const g = new THREE.Group(), P = []; for (let i = 0; i < n; i++) { const a = i * 2.399, u = ((i * 73) % 97) / 97; const m = box(size, size, size * .3, mat(cols[i % cols.length], { emissive: cols[i % cols.length], emissiveIntensity: .3 }), 0, 0, 0, 0); m.castShadow = false; g.add(m); P.push([Math.cos(a) * (1 + u * 4), 5 + u * 7, Math.sin(a) * (1 + u * 4)]); } g.at = (x, y, z, t, grav = 9) => { g.visible = true; g.position.set(x, y, z); g.children.forEach((m, i) => { const p = P[i], d = 1 - Math.exp(-t * 2); m.position.set(p[0] * d, Math.max(-y + .1, p[1] * t - grav * t * t / 2), p[2] * d); m.rotation.set(t * 7 + i, t * 5 + i, 0); }); return g; }; return g; }
export function speedlines(g, t, a = .55) { g.save(); g.translate(W / 2, H * .42); g.fillStyle = `rgba(255,255,255,${a})`; const s = Math.floor(t * 15); for (let i = 0; i < 44; i++) { const q = i / 44 * Math.PI * 2 + ((i * 37 + s * 13) % 10) * .012, r = 560 + ((i * 53 + s * 29) % 9) * 42, w = .008 + ((i * 17 + s * 7) % 5) * .004; g.beginPath(); g.moveTo(Math.cos(q) * r, Math.sin(q) * r); g.lineTo(Math.cos(q - w) * 1700, Math.sin(q - w) * 1700); g.lineTo(Math.cos(q + w) * 1700, Math.sin(q + w) * 1700); g.fill(); } g.restore(); }
const pill = (g, txt, y, size, bg, fg, k = 1) => { g.save(); g.translate(W / 2, y); g.scale(k, k); g.font = '700 ' + size + 'px Fredoka'; const w = Math.min(980, g.measureText(txt).width + 90); g.fillStyle = 'rgba(0,0,0,.35)'; g.beginPath(); g.roundRect(-w / 2, -size * .78 + 10, w, size * 1.56, 40); g.fill(); g.fillStyle = bg; g.beginPath(); g.roundRect(-w / 2, -size * .78, w, size * 1.56, 40); g.fill(); g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, size * .04, w - 60); g.restore(); };
export function hook(g, txt, t) { if (t < 2.4) pill(g, txt, 230, 92, '#ffd400', '#111', t < .12 ? .6 + t * 4 : 1 + Math.sin(t * 9) * .015); }
export function endcard(g, txt, t) { const k = Math.min(1, t * 7); g.fillStyle = `rgba(0,0,0,${.3 * k})`; g.fillRect(0, 0, W, H); pill(g, txt, 300, 108, '#ffd400', '#111', k); if (t > .35) pill(g, 'COMMENT BELOW', 490, 66, '#fff', '#111', Math.min(1, (t - .35) * 7) + Math.sin(t * 8) * .03); }
export function undoButton(s = 1) { const g = new THREE.Group(); const cap = new THREE.Mesh(new THREE.CylinderGeometry(.62, .68, .5, 28), mat('#ef2020', { roughness: .3, emissive: '#a00', emissiveIntensity: .35 })); cap.position.y = .72; cap.castShadow = true; g.add(box(1.9, .6, 1.9, '#30343c', 0, .3, 0, .14), box(1.6, .1, 1.6, '#f3c63a', 0, .6, 0, .04), cap); g.scale.setScalar(s); g.cap = cap; g.press = k => { cap.position.y = .72 - .22 * k; }; g.at = (x, y, z, r = 0) => { g.visible = true; g.position.set(x, y, z); g.rotation.y = r; return g; }; return g; }

// ---------- captions and overlays ----------
export function caption(g, timing, t) {
  for (const l of timing.lines) for (const [w, a, b] of l.words) if (t >= a && t < b + .05) {
    const txt = w.replace(/[".,]/g, '').toLowerCase().replace(/^i(?='|$)/, 'I'), k = 1 + .1 * (1 - ease((t - a) / .07)); g.save(); g.translate(W / 2, H * .585); g.scale(k, k); g.font = '700 88px Fredoka'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 17; g.strokeStyle = '#111'; g.strokeText(txt, 0, 4); g.strokeText(txt, 0, 0); g.fillStyle = '#fff'; g.fillText(txt, 0, 0); g.restore(); return;
  }
}
export function rewind(g, t) { g.save(); g.fillStyle = 'rgba(40,90,190,.16)'; g.fillRect(0, 0, W, H); g.fillStyle = 'rgba(255,255,255,.10)'; for (let y = (t * 900) % 24; y < H; y += 24) g.fillRect(0, y, W, 5); g.fillStyle = 'rgba(255,255,255,.4)'; for (let i = 0; i < 4; i++) g.fillRect(0, H - ((t * 2300 + i * 517) % H), W, 16); g.fillStyle = '#fff'; g.globalAlpha = .65 + .35 * Math.sin(t * 20); for (const x of [420, 560]) { g.beginPath(); g.moveTo(x + 120, 330); g.lineTo(x, 410); g.lineTo(x + 120, 490); g.fill(); } g.restore(); }
// ---------- story helpers ----------
export const put = (o, x, y, z, rx = 0, ry = 0, rz = 0) => { o.visible = true; o.position.set(x, y, z); o.rotation.set(rx, ry, rz); return o; };
// a big word at the top of the picture (never cut off)
export const banner = (g, txt, t, col = '#fff', y = 400) => { const k = t < .1 ? t * 11 : 1 + .25 * Math.exp(-(t - .1) * 12), z = Math.min(270, 1080 / txt.length); if (t < 0) return; g.save(); g.translate(W / 2, y); g.scale(k, k); g.rotate(Math.sin(t * 9) * .02); g.font = `700 ${z}px Fredoka`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = z * .2; g.strokeStyle = '#000'; g.strokeText(txt, 0, 0); g.fillStyle = col; g.fillText(txt, 0, 0); g.restore(); };
export const tint = (g, c) => { g.fillStyle = c; g.fillRect(0, 0, W, H); };
export const disco = (g, t) => { for (let i = 0; i < 4; i++) { const x = W * (.5 + .55 * Math.sin(t * 2.3 + i * 1.7)), y = H * (.45 + .3 * Math.cos(t * 1.9 + i * 2.1)), r = g.createRadialGradient(x, y, 0, x, y, 620); const c = ['255,60,160', '60,160,255', '255,200,40', '120,255,120'][(i + Math.floor(t * 4)) % 4]; r.addColorStop(0, `rgba(${c},.34)`); r.addColorStop(1, `rgba(${c},0)`); g.fillStyle = r; g.fillRect(0, 0, W, H); } };
export const rain = (g, t) => { g.strokeStyle = 'rgba(200,225,255,.45)'; g.lineWidth = 4; g.beginPath(); for (let i = 0; i < 90; i++) { const x = (i * 197) % 1180, y = ((i * 331) + t * 3400) % 2100 - 100; g.moveTo(x, y); g.lineTo(x - 16, y + 90); } g.stroke(); };
export const vignette = (g, a = .7) => { const r = g.createRadialGradient(W / 2, H * .45, 420, W / 2, H * .45, 1250); r.addColorStop(0, 'rgba(0,0,0,0)'); r.addColorStop(1, `rgba(0,0,0,${a})`); g.fillStyle = r; g.fillRect(0, 0, W, H); };
export function people(n, o = {}) { const q = {}, SH = ['#ff9ec0', '#3f9e63', '#e33d35', '#6fa8ee', '#ffd257', '#b79af0', '#ff9d5c', '#2f6fd8', '#f4f4f0', '#1fa8a0'], HA = ['#5a321c', '#1d1a1a', '#f2c14e', '#c4561f', '#8a8a92', '#2b1a12'], SK = ['#f3bd8e', '#8a5a3a', '#ffd6b0', '#c98d5e'], ST = ['fringe', 'long', 'spiky', 'curly', 'bun', 'fringe'], PA = ['#26447a', '#40454f', '#6b5640', '#f0ece2']; for (let i = 0; i < n; i++) q['p' + i] = new Person({ shirt: SH[i % 10], trim: i % 3 ? '#fff' : '#2c2f36', pants: PA[i % 4], hair: HA[(i * 5) % 6], style: ST[(i * 7) % 6], skin: SK[(i * 3) % 4], size: i % 5 === 4 ? .78 : 1, hoodie: i % 4 === 1, hat: i % 7 === 3 ? '#e33d35' : 0, button: 0, ...o }); return q; }
// crowd(c, how many, i => [x, z, turn, y], pose, face): c.p0, c.p1, ... from people()
export const crowd = (c, n, at, t, pose = 'stand', face = 'smile') => { for (let i = 0; i < n; i++) { const [x, z, r = 0, y = .2] = at(i); c['p' + i].at(x, y, z, r).pose(typeof pose === 'function' ? pose(i) : pose, t + i * .37).face(typeof face === 'function' ? face(i) : face); } };
export const bunch = (x, z, r = 0, y = .2, w = 5, dx = 2.7, dz = 2.6) => i => [x + (i % w - (w - 1) / 2) * dx + (Math.floor(i / w) % 2) * .9, z - Math.floor(i / w) * dz + (i % 2) * .4, r, y];
export function sign(txt, w = 9, col = '#d01818', bg = 0) { const c = document.createElement('canvas'); c.width = 1024; c.height = 1024; const g = c.getContext('2d'), L = txt.split('|'); if (bg) { g.fillStyle = bg; g.fillRect(0, 0, 1024, 1024); } g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; const z = Math.min(1500 / Math.max(...L.map(l => l.length)), 860 / L.length); g.font = `700 ${z}px Fredoka`; L.forEach((l, i) => { const y = 512 + (i - (L.length - 1) / 2) * z * 1.12; g.fillText(l, 512, y, 980); if (!bg) for (let k = 0; k < l.length; k += 2) g.fillRect(512 + (k - l.length / 2) * z * .55, y, 7, z * (.5 + (k * 37 % 10) / 14)); }); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, w), new THREE.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: '#fff', emissiveIntensity: bg ? .25 : 1, transparent: true })); return m; }
export { THREE };
