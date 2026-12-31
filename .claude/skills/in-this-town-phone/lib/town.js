// The town: places, characters, poses, camera and captions. Everything is original geometry (no Roblox assets).
import * as THREE from 'three';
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
  if (name === 'shock') { if (blink) return faces[id] = face(name); for (const x of [82, 174]) { g.fillStyle = '#fff'; g.beginPath(); g.arc(x, 98, 29, 0, 7); g.fill(); g.lineWidth = 7; g.stroke(); g.fillStyle = '#16110f'; g.beginPath(); g.arc(x, 98, 9, 0, 7); g.fill(); } g.beginPath(); g.ellipse(128, 184, 20, 28, 0, 0, 7); g.fill(); }
  if (name === 'flat') { eye(84, 104, 13, 17); eye(172, 104, 13, 17); line(96, 172, 160, 172); line(64, 80, 100, 80); line(156, 80, 192, 80); }
  if (name === 'angry') { eye(84, 112, 13, 16); eye(172, 112, 13, 16); line(58, 72, 102, 92); line(198, 72, 154, 92); arc(128, 206, 34, Math.PI + .5, -.5); }
  if (name === 'smug') { line(66, 102, 102, 102); line(154, 102, 190, 102); eye(86, 112, 10, 10); eye(174, 112, 10, 10); line(102, 170, 146, 172, 168, 156); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return faces[id] = new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: .8, polygonOffset: true, polygonOffsetFactor: -2 });
}

// ---------- people (about 5 units tall, facing +z) ----------
export class Person {
  constructor(o = {}) {
    const { skin = '#f0b98a', shirt = '#d8322f', trim = '#fff', pants = '#26447a', shoes = '#f2f2f2', hair = '#5a321c', style = 'spiky', size = 1 } = o;
    this.root = new THREE.Group(); this.body = new THREE.Group(); this.root.add(this.body); this.size = size; this.seed = size * 7 + shirt.charCodeAt(2) * .37; this.root.scale.setScalar(size);
    this.torso = new THREE.Group(); this.torso.position.y = 2; this.body.add(this.torso);
    this.torso.add(box(2, 2, 1, shirt, 0, 1, 0, .1), box(2.03, .28, 1.03, trim, 0, 1.15, 0, .05));
    const limb = (x, y, parent, parts) => { const p = new THREE.Group(); p.position.set(x, y, 0); parts.forEach(m => p.add(m)); parent.add(p); return p; };
    const arm = () => [box(.96, .95, .96, shirt, 0, -.27, 0, .1), box(.92, 1.15, .92, skin, 0, -1.2, 0, .1)];
    this.aL = limb(1.5, 1.8, this.torso, arm()); this.aR = limb(-1.5, 1.8, this.torso, arm());
    const leg = () => [box(.97, 1.65, .97, pants, 0, -.82, 0, .08), box(1, .42, 1.12, shoes, 0, -1.79, .05, .1)];
    this.lL = limb(.5, 2, this.body, leg()); this.lR = limb(-.5, 2, this.body, leg());
    this.head = new THREE.Group(); this.head.position.y = 2; this.torso.add(this.head);
    this.head.add(box(1.32, 1.25, 1.25, skin, 0, .64, 0, .28));
    this.f = new THREE.Mesh(new THREE.PlaneGeometry(1.12, 1.12), face('smile')); this.f.position.set(0, .6, .64); this.head.add(this.f);
    const h = (w, hh, d, x, y, z, rz = 0, r = .14) => { const m = box(w, hh, d, hair, x, y, z, r); m.rotation.z = rz; this.head.add(m); };
    if (style !== 'bald') { h(1.5, .42, 1.46, 0, 1.24, -.02); h(1.5, .95, .4, 0, .85, -.58); h(.24, .55, .95, .7, .95, -.2); h(.24, .55, .95, -.7, .95, -.2); }
    if (style === 'spiky') for (let i = 0; i < 9; i++) { const s = new THREE.Mesh(new THREE.ConeGeometry(.26, .75, 6), mat(hair)); s.position.set(-.56 + (i % 3) * .56, 1.58, .42 - Math.floor(i / 3) * .45); s.rotation.set(.35 - Math.floor(i / 3) * .3, 0, .4 - (i % 3) * .4); s.castShadow = true; this.head.add(s); }
    if (style === 'spiky' || style === 'fringe') for (let i = 0; i < 4; i++) h(.4, .36, .2, -.5 + i * .33, 1.12 - (i % 2) * .07, .66, .25 - i * .15, .08);
    if (style === 'long') { h(1.56, 1.9, .42, 0, .35, -.62); h(.28, 1.5, .7, .74, .45, -.2); h(.28, 1.5, .7, -.74, .45, -.2); h(1.46, .28, .2, 0, 1.12, .64); }
    if (style === 'bun') { const b = new THREE.Mesh(new THREE.SphereGeometry(.48, 16, 12), mat(hair)); b.position.set(0, 1.75, -.2); b.castShadow = true; this.head.add(b); h(1.46, .26, .2, 0, 1.14, .64); }
    if (style === 'curly') for (let i = 0; i < 26; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(.27, 10, 8), mat(hair)); const a = i * 2.4, q = Math.sqrt(i / 26) * .72; s.position.set(Math.cos(a) * q, 1.55 - q * .4, Math.sin(a) * q); s.castShadow = true; this.head.add(s); }
  }
  at(x, y, z, turn = 0) { this.root.visible = true; this.root.position.set(x, y, z); this.root.rotation.y = turn; return this; }
  face(n) { this.f.material = face(n, ((this.t || 0) + this.seed) % 1.7 < .11); return this; }
  // poses: stand walk run cheer sad shock point press hold crouch wave
  pose(n, t = 0) {
    this.t = t; const { aL, aR, lL, lR, torso, head, body } = this; const s = Math.sin, b = s(t * 3) * .04;
    for (const p of [aL, aR, lL, lR, torso, head, body]) p.rotation.set(0, 0, 0); body.position.y = 0; torso.scale.y = 1 + b * .25;
    aL.rotation.z = .07 + b; aR.rotation.z = -.07 - b; head.rotation.z = s(t * 1.7) * .035; head.rotation.y = s(t * 1.1) * .08;
    const go = (sp, am, arm) => { const w = s(t * sp) * am; lL.rotation.x = w; lR.rotation.x = -w; aL.rotation.x = -w * arm; aR.rotation.x = w * arm; body.position.y = Math.abs(Math.cos(t * sp)) * .16; };
    if (n === 'walk') go(8, .65, .8);
    if (n === 'run') { go(15, 1.05, 1.15); torso.rotation.x = .22; }
    if (n === 'cheer') { const j = Math.abs(s(t * 7)); body.position.y = j * .8; aL.rotation.z = 2.75 + s(t * 14) * .2; aR.rotation.z = -2.75 + s(t * 14) * .2; lL.rotation.x = -j * .4; lR.rotation.x = j * .3; }
    if (n === 'sad') { torso.rotation.x = .16; head.rotation.x = .38; aL.rotation.x = aR.rotation.x = -.1; }
    if (n === 'shock') { const k = s(t * 34) * .05; aL.rotation.set(-2.7, 0, -.42 + k); aR.rotation.set(-2.7, 0, .42 - k); torso.rotation.x = -.09; }
    if (n === 'point') { aR.rotation.x = -1.5 + s(t * 5) * .06; head.rotation.y = 0; }
    if (n === 'press') { const k = sm(t * 3.2); aR.rotation.x = lerp(-2.6, -.95, k); torso.rotation.x = .2 * k; head.rotation.x = .25; }
    if (n === 'hold') { aL.rotation.set(-1.25, 0, -.22); aR.rotation.set(-1.25, 0, .22); head.rotation.x = .22; }
    if (n === 'crouch') { body.position.y = -.85; lL.rotation.x = -1.2; lR.rotation.x = .7; torso.rotation.x = .3; aL.rotation.x = aR.rotation.x = -1.1; }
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

// ---------- places: street (x,z near 0), pitch (x=200), room (x=400) ----------
export function buildWorld(scene) {
  let seed = 7; const rnd = (a, b) => { seed = (seed * 16807) % 2147483647; return a + (b - a) * seed / 2147483647; };
  const flat = (w, d, c, x, y, z) => { const m = box(w, .1, d, c, x, y - .05, z, 0); m.castShadow = false; scene.add(m); };
  flat(170, 170, '#69b84a', 0, 0, 0); flat(170, 11, '#4b4e55', 0, .04, 0); flat(170, 3, '#c9c5bb', 0, .16, 7); flat(170, 3, '#c9c5bb', 0, .16, -7);
  for (let x = -80; x < 80; x += 7) flat(3, .4, '#f3d25a', x, .07, 0);
  for (let i = 0; i < 260; i++) { const z = rnd(9, 40) * (rnd(0, 1) > .5 ? 1 : -1); const t = box(.1, rnd(.25, .5), .1, '#4f9a37', rnd(-60, 60), .15, z, 0); t.castShadow = false; scene.add(t); }
  const roof = (w, d, h, c) => { const s = new THREE.Shape(); s.moveTo(-d / 2, 0); s.lineTo(0, h); s.lineTo(d / 2, 0); const g = new THREE.ExtrudeGeometry(s, { depth: w, bevelEnabled: false }); const m = new THREE.Mesh(g, mat(c)); m.castShadow = m.receiveShadow = true; m.rotation.y = Math.PI / 2; m.position.x = -w / 2; return m; };
  const house = (x, z, turn, wall, rf, door) => {
    const g = new THREE.Group(); g.add(box(15, 9, 10, wall, 0, 4.5, 0, .05)); for (let y = .7; y < 9; y += .7) g.add(box(15.06, .05, 10.06, new THREE.MeshStandardMaterial({ color: wall, roughness: 1 }), 0, y, 0, 0)).children.at(-1).material.color.multiplyScalar(.8);
    const r = roof(16.6, 12, 4.6, rf); r.position.y = 9; g.add(r, box(2.6, 5.2, .3, '#fff', 0, 2.6, 5.05), box(2.1, 4.8, .3, door, 0, 2.4, 5.15), box(.2, .2, .2, '#f3d25a', .75, 2.4, 5.35), box(4.4, .4, 2.6, '#b9b3a8', 0, .2, 6.2));
    for (const [wx, wy] of [[-4.7, 3.2], [4.7, 3.2], [-4.7, 7], [0, 7.2], [4.7, 7]]) g.add(box(2.7, 2.5, .25, '#fff', wx, wy, 5.05), box(2.2, 2, .25, mat('#7fc4ea', { roughness: .15, metalness: .2 }), wx, wy, 5.12, .02), box(.12, 2, .3, '#fff', wx, wy, 5.14, 0), box(2.2, .12, .3, '#fff', wx, wy, 5.14, 0));
    g.add(box(1.5, 4, 1.5, '#9a5140', 4.6, 12.4, -1.5)); g.position.set(x, 0, z); g.rotation.y = turn; scene.add(g);
  };
  const cols = [['#f1dfb8', '#8a4334', '#3f7fbf'], ['#a9cfe6', '#4d5563', '#d8453d'], ['#f0b7a2', '#5c4033', '#3d8f63'], ['#d3e3b5', '#7a3b3b', '#7a4fb0']];
  for (let i = 0; i < 6; i++) { house(-50 + i * 20, -20, 0, ...cols[i % 4]); house(-50 + i * 20, 22, Math.PI, ...cols[(i + 2) % 4]); }
  const tree = (x, z, s = 1) => { const g = new THREE.Group(); const tr = new THREE.Mesh(new THREE.CylinderGeometry(.5, .75, 5, 8), mat('#7b5233')); tr.position.y = 2.5; tr.castShadow = true; g.add(tr); for (let i = 0; i < 7; i++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(rnd(1.7, 2.5), 1), mat(['#3f9142', '#4fa84a', '#5cb653'][i % 3], { flatShading: true })); b.position.set(rnd(-1.8, 1.8), rnd(5.3, 8.4), rnd(-1.8, 1.8)); b.castShadow = true; g.add(b); } g.scale.setScalar(s); g.position.set(x, 0, z); scene.add(g); };
  for (let i = 0; i < 7; i++) { tree(-60 + i * 20, -12, rnd(.85, 1.15)); tree(-60 + i * 20, 13.5, rnd(.85, 1.15)); }
  for (let x = -60; x < 60; x += 1.1) if (Math.abs((x + 200) % 20 - 10) > 2.6) scene.add(box(.7, 2, .2, '#fbfbf7', x, 1, -9.4, .05));
  // open gate in front of the house at x=-10
  const gate = new THREE.Group(); for (let i = 0; i < 4; i++) gate.add(box(.7, 2, .2, '#fbfbf7', .5 + i * 1.05, 1, 0, .05)); gate.add(box(4.2, .3, .16, '#fbfbf7', 2, 1.4, -.12)); gate.position.set(-12.6, 0, -9.4); scene.add(gate);
  // pitch
  flat(90, 90, '#57ab43', 200, 0, 0); for (let i = 0; i < 9; i += 2) flat(10, 90, '#62b84c', 160 + i * 10, .02, 0); for (const z of [-9]) { flat(50, .4, '#fff', 200, .06, z); }
  for (const x of [-7, 7]) scene.add(box(.45, 7, .45, '#fff', 200 + x, 3.5, -9)); scene.add(box(14.4, .45, .45, '#fff', 200, 7, -9));
  const net = new THREE.GridHelper(14, 20, '#fff', '#fff'); net.rotation.x = Math.PI / 2; net.scale.z = .5; net.position.set(200, 3.5, -11); scene.add(net);
  for (let i = 0; i < 5; i++) { scene.add(box(60, 1.6, 3, '#8d95a5', 200, .8 + i * 1.6, -20 - i * 3)); for (let j = 0; j < 24; j++) scene.add(box(1.2, 1.8, .9, ['#d8322f', '#2f6fd8', '#f3c63a', '#3da35d', '#fff'][(i * 3 + j * 7) % 5], 172 + j * 2.4, 2.5 + i * 1.6, -20 - i * 3), box(.85, .85, .8, ['#f0b98a', '#8a5a3a', '#ffd9b8'][(i + j) % 3], 172 + j * 2.4, 3.9 + i * 1.6, -20 - i * 3, .2)); }
  // bedroom
  flat(24, 24, '#b98455', 400, 0, 0); for (let i = -11; i < 12; i += 2) flat(.06, 24, '#8f6240', 400 + i, .01, 0);
  scene.add(box(24, 14, .4, '#8fb8de', 400, 7, -8, 0), box(.4, 14, 24, '#7ea9d2', 389, 7, 0, 0), box(24, .8, .5, '#fff', 400, .4, -7.8), box(6.5, 5.5, .3, '#fff', 402.5, 8, -7.75), box(5.8, 4.8, .3, mat('#bfe6ff', { emissive: '#9fd4ff', emissiveIntensity: .6 }), 402.5, 8, -7.68), box(.2, 4.8, .3, '#fff', 402.5, 8, -7.6));
  scene.add(box(6, 1.4, 9, '#8c5a34', 394, .9, -3), box(5.7, .9, 8.7, '#fff', 394, 1.8, -3, .3), box(5.9, .5, 5.8, '#3f7fd0', 394, 2.2, -1.5, .2), box(4, .7, 1.8, '#f7f7f7', 394, 2.5, -6.2, .3), box(6.2, 4.2, .5, '#7a4b29', 394, 2.1, -7.5));
  scene.add(box(4, 3, 2.4, '#e9e3d8', 407, 1.5, -6), box(2.6, 3.4, .12, '#f3c63a', 397.8, 8.5, -7.7), box(1.4, 1.4, .1, '#d8322f', 397.8, 8.7, -7.6, .3));
  // sky
  const c = document.createElement('canvas'); c.width = 4; c.height = 256; const g = c.getContext('2d'), q = g.createLinearGradient(0, 0, 0, 256); q.addColorStop(0, '#2f8fe6'); q.addColorStop(.6, '#9fd6fb'); q.addColorStop(1, '#eaf7ff'); g.fillStyle = q; g.fillRect(0, 0, 4, 256); const sky = new THREE.CanvasTexture(c); sky.colorSpace = THREE.SRGBColorSpace; scene.background = sky;
  for (let i = 0; i < 30; i++) { const m = box(rnd(9, 18), rnd(2.5, 4), rnd(5, 9), mat('#fff', { emissive: '#fff', emissiveIntensity: .35 }), rnd(-100, 300), rnd(34, 50), rnd(-95, -60) * (i % 2 ? 1 : -1), 1.2); m.castShadow = false; scene.add(m); }
  scene.fog = new THREE.Fog('#d5edfb', 60, 170);
}
// ---------- excitement: emotes over heads, confetti, dust, speed lines, flash ----------
export function emote(txt, col = '#ffd400') { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.font = '210px Anton'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 30; g.strokeStyle = '#000'; g.strokeText(txt, 128, 136); g.fillStyle = col; g.fillText(txt, 128, 136); const m = new THREE.CanvasTexture(c); m.colorSpace = THREE.SRGBColorSpace; const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: m, depthTest: false })); s.renderOrder = 9; s.at = (x, y, z, t = 9, size = 1.5) => { const k = t < .1 ? t * 13 : 1 + .3 * Math.exp(-(t - .1) * 12); s.visible = true; s.position.set(x, y + Math.sin(t * 9) * .07, z); s.scale.setScalar(size * Math.max(.01, k)); return s; }; return s; }
export function burst(n = 70, cols = ['#ff4d4d', '#ffd400', '#36c5f0', '#5ad469', '#ff8ae2'], size = .2) { const g = new THREE.Group(), P = []; for (let i = 0; i < n; i++) { const a = i * 2.399, u = ((i * 73) % 97) / 97; const m = box(size, size, size * .3, mat(cols[i % cols.length], { emissive: cols[i % cols.length], emissiveIntensity: .3 }), 0, 0, 0, 0); m.castShadow = false; g.add(m); P.push([Math.cos(a) * (1 + u * 4), 5 + u * 7, Math.sin(a) * (1 + u * 4)]); } g.at = (x, y, z, t, grav = 9) => { g.visible = true; g.position.set(x, y, z); g.children.forEach((m, i) => { const p = P[i], d = 1 - Math.exp(-t * 2); m.position.set(p[0] * d, Math.max(-y + .1, p[1] * t - grav * t * t / 2), p[2] * d); m.rotation.set(t * 7 + i, t * 5 + i, 0); }); return g; }; return g; }
export function speedlines(g, t, a = .55) { g.save(); g.translate(W / 2, H * .42); g.fillStyle = `rgba(255,255,255,${a})`; const s = Math.floor(t * 15); for (let i = 0; i < 44; i++) { const q = i / 44 * Math.PI * 2 + ((i * 37 + s * 13) % 10) * .012, r = 560 + ((i * 53 + s * 29) % 9) * 42, w = .008 + ((i * 17 + s * 7) % 5) * .004; g.beginPath(); g.moveTo(Math.cos(q) * r, Math.sin(q) * r); g.lineTo(Math.cos(q - w) * 1700, Math.sin(q - w) * 1700); g.lineTo(Math.cos(q + w) * 1700, Math.sin(q + w) * 1700); g.fill(); } g.restore(); }
const pill = (g, txt, y, size, bg, fg, k = 1) => { g.save(); g.translate(W / 2, y); g.scale(k, k); g.font = size + 'px Anton'; const w = Math.min(980, g.measureText(txt).width + 90); g.fillStyle = 'rgba(0,0,0,.35)'; g.beginPath(); g.roundRect(-w / 2, -size * .78 + 10, w, size * 1.56, 40); g.fill(); g.fillStyle = bg; g.beginPath(); g.roundRect(-w / 2, -size * .78, w, size * 1.56, 40); g.fill(); g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, size * .04, w - 60); g.restore(); };
export function hook(g, txt, t) { if (t < 2.4) pill(g, txt, 230, 92, '#ffd400', '#111', t < .12 ? .6 + t * 4 : 1 + Math.sin(t * 9) * .015); }
export function endcard(g, txt, t) { const k = Math.min(1, t * 7); g.fillStyle = `rgba(0,0,0,${.3 * k})`; g.fillRect(0, 0, W, H); pill(g, txt, 300, 108, '#ffd400', '#111', k); if (t > .35) pill(g, 'COMMENT BELOW', 490, 66, '#fff', '#111', Math.min(1, (t - .35) * 7) + Math.sin(t * 8) * .03); }
export function undoButton(s = 1) { const g = new THREE.Group(); const cap = new THREE.Mesh(new THREE.CylinderGeometry(.62, .68, .5, 28), mat('#ef2020', { roughness: .3, emissive: '#a00', emissiveIntensity: .35 })); cap.position.y = .72; cap.castShadow = true; g.add(box(1.9, .6, 1.9, '#30343c', 0, .3, 0, .14), box(1.6, .1, 1.6, '#f3c63a', 0, .6, 0, .04), cap); g.scale.setScalar(s); g.cap = cap; g.press = k => { cap.position.y = .72 - .22 * k; }; g.at = (x, y, z, r = 0) => { g.visible = true; g.position.set(x, y, z); g.rotation.y = r; return g; }; return g; }

// ---------- captions and overlays ----------
export function caption(g, timing, t) {
  for (const l of timing.lines) for (const [w, a, b] of l.words) if (t >= a && t < b + .05) {
    const txt = w.replace(/[".,]/g, '').toUpperCase(), k = 1 + .14 * (1 - ease((t - a) / .1)); g.save(); g.translate(W / 2, H * .66); g.scale(k, k); g.font = '150px Anton'; const m = g.measureText(txt).width; if (m > 960) g.scale(960 / m, 960 / m);
    g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 26; g.strokeStyle = '#000'; g.strokeText(txt, 0, 0); g.fillStyle = /!|\?|\d/.test(w) || (globalThis.KEYWORDS || []).includes(txt) ? '#ffd400' : '#fff'; g.fillText(txt, 0, 0); g.restore(); return;
  }
}
export function rewind(g, t) { g.save(); g.fillStyle = 'rgba(30,70,150,.28)'; g.fillRect(0, 0, W, H); g.fillStyle = 'rgba(255,255,255,.10)'; for (let y = (t * 900) % 24; y < H; y += 24) g.fillRect(0, y, W, 5); g.fillStyle = 'rgba(255,255,255,.4)'; for (let i = 0; i < 4; i++) g.fillRect(0, H - ((t * 2300 + i * 517) % H), W, 16); g.fillStyle = '#fff'; g.globalAlpha = .65 + .35 * Math.sin(t * 20); for (const x of [420, 560]) { g.beginPath(); g.moveTo(x + 120, 330); g.lineTo(x, 410); g.lineTo(x + 120, 490); g.fill(); } g.restore(); }
export { THREE };
