// c.bang / c.what pop over heads; boom: s = impact (flash, shake); lines = speed lines
import { Person, Dog, undoButton, box, rewind, emote, burst, THREE, ease } from 'town';
export const keywords = ['UNDO', 'BUTTON', 'GONE', 'GOAL', 'PRESSED', 'BACK', 'ELSE'];
export const hook = 'WOULD YOU PRESS IT?', ask = 'WHAT WOULD YOU UNDO?';
export function setup(scene) {
  const c = {
    me: new Person({ shirt: '#2f6fd8', trim: '#fff', hair: '#5a321c', style: 'spiky' }), leo: new Person({ shirt: '#f3c63a', trim: '#e8722a', pants: '#3b7a57', hair: '#c96a24', style: 'fringe', size: .72 }),
    dale: new Person({ shirt: '#4c8c5a', trim: '#2d5c39', pants: '#6b5640', shoes: '#3a2a20', style: 'bald', skin: '#ffd0a8' }), daleHair: new Person({ shirt: '#4c8c5a', trim: '#2d5c39', pants: '#6b5640', shoes: '#3a2a20', hair: '#e858b0', style: 'curly', skin: '#ffd0a8' }),
    price: new Person({ shirt: '#8a4fb0', trim: '#f0c6ff', pants: '#443355', hair: '#b9b9c2', style: 'bun', skin: '#8a5a3a' }), dog: new Dog(), btn: undoButton(), btn2: undoButton(),
    ball: new THREE.Mesh(new THREE.IcosahedronGeometry(.6, 2), new THREE.MeshStandardMaterial({ color: '#fff', flatShading: true })), sand: new THREE.Group(), ice: new THREE.Group(), note: box(1.6, 1.1, .05, '#fff9dc'), bang: emote('!', '#ff3b3b'), what: emote('?'), party: burst(90), dust: burst(26, ['#e9e2d2', '#cfc6b4'], .32), bits: burst(24, ['#ff9cc4', '#fff'], .22),
  };
  c.ball.castShadow = true; c.sand.add(box(1.5, .22, 1.3, '#e0b070', 0, 0, 0), box(1.6, .12, 1.4, '#4fae46', 0, .17, 0), box(1.45, .16, 1.25, '#e8505b', 0, .3, 0), box(1.5, .22, 1.3, '#e0b070', 0, .48, 0));
  const cone = new THREE.Mesh(new THREE.ConeGeometry(.3, .9, 12), new THREE.MeshStandardMaterial({ color: '#d99a52' })); cone.rotation.x = Math.PI; const sc = new THREE.Mesh(new THREE.SphereGeometry(.4, 16, 12), new THREE.MeshStandardMaterial({ color: '#ff9cc4' })); sc.position.y = .6; c.ice.add(cone, sc);
  for (let i = 0; i < 4; i++) c.note.add(box(1.2, .06, .02, '#5a6a8a', 0, .3 - i * .2, .035, 0)); for (const o of Object.values(c)) scene.add(o.root || o); return c;
}
const put = (o, x, y, z, rx = 0, ry = 0) => { o.visible = true; o.position.set(x, y, z); o.rotation.set(rx, ry, 0); };
const Z = -5.8, G = -10;  // pavement in front of the houses
export const shots = [
  [{ cam: [[0, 4.6, 9.5], [0, 4.2, 6.2]], look: [[0, 3, Z]], boom: .22, play: (c, t) => { const y = Math.max(0, 9 * (1 - t / .22)); c.btn.at(0, .2 + y, Z + 2.2, t * .9).press(0); if (t > .22) c.dust.at(0, .2, Z + 2.2, t - .22, 16); const f = t > .22; c.me.at(-1.75, .1, Z, .3).pose(f ? 'shock' : 'stand', t).face(f ? 'shock' : 'smile'); c.leo.at(1.8, .1, Z, -.3).pose(f ? 'cheer' : 'stand', t).face('happy'); } },
   { cam: [[-6, 4.5, 11], [6, 4.5, 11]], linear: 1, look: [[-5, 2.6, Z], [5, 2.6, Z]], play: (c, t) => { [c.dale, c.price, c.me, c.leo].forEach((p, i) => p.at(-6 + i * 4, .1, Z, 0).pose('hold', t + i).face(['smile', 'smug', 'happy', 'happy'][i])); c.btn.at(-2, 2.6, Z + 1.7); c.btn2.at(2, 2.6, Z + 1.7); } }],
  [{ cam: [[.6, 5, .5], [0, 4.6, -.8]], look: [[0, 4.1, Z]], boom: .08, play: (c, t) => { c.daleHair.at(0, .1, Z).pose('shock', t).face('shock'); c.bang.at(0, 6.1, Z + .9, t, 1.1); } },
   { cam: [[0, 4.8, .6], [.4, 4.6, -.4]], look: [[0, 3.9, Z]], play: (c, t) => c.dale.at(0, .1, Z).pose('stand', t).face('smug') }],
  [{ cam: [[3, 4.4, 0], [1.6, 4.2, -.6]], look: [[10, 3.4, Z]], play: (c, t) => { c.price.at(10, .1, Z, -.7).pose('hold', t).face('sad'); put(c.sand, 9, 2.6, Z + 1.4, .3, t); } }],
  [{ cam: [[10, 4.3, .2], [10, 4.4, -1.4]], look: [[10, 4.1, Z]], shake: .05, play: (c, t) => { c.price.at(10, .1, Z, 0).pose('point', t).face('angry'); c.bang.at(10.85, 4.9, Z + 1, t, .8); } }],
  [{ cam: [[-3, 2.4, 1.2], [-1, 2.6, .6]], look: [[0, 2.3, Z]], play: (c, t) => { c.leo.at(0, .1, Z, 0).pose('hold', t).face('happy'); put(c.ice, -.95, 2.35, Z + 1.3); } }],
  [{ cam: [[1.6, 2.4, .4], [1, 1.5, -.6]], look: [[0, 2.6, Z], [0, 1.3, Z + 1.4]], play: (c, t, k) => { c.leo.at(0, .1, Z, 0).pose(k > .4 ? 'shock' : 'hold', t).face('shock'); put(c.ice, 0, Math.max(.6, 2.9 - t * t * 9), Z + 1.6, Math.min(2.7, t * 6)); if (t > .5) c.bits.at(0, .5, Z + 1.6, t - .5, 14); } }],
  [{ cam: [[404, 5.5, 8], [403, 4.8, 5]], look: [[400, 3.2, -1]], play: (c, t) => { c.me.at(400, 0, -1, .3).pose('hold', t).face('smug'); c.btn.at(400.5, 2.7, .7, .3); } }],
  [{ cam: [[207, 3.2, -6], [205, 3, -6]], look: [[201.5, 2.4, 5], [200.8, 2.4, 1]], lines: 1, play: (c, t) => { c.me.at(202 - t * 1.5, 0, 6 - t * 4, Math.PI + .3).pose('run', t).face('angry'); c.dust.at(202.3 - t * 1.5, .1, 7.5 - t * 4, .12 + t % .3, 14); put(c.ball, 201 - t * 2, .6, 3 - t * 4.5, -t * 9); } },
   { cam: [[198, 1.8, 9], [199, 2.4, 6]], look: [[201.5, 3.6, -9]], lines: 1, shake: .06, play: (c, t, k) => { put(c.ball, 200 + k * 4.5, .8 + k * 4.4, 2 - k * 12.6, -t * 14); } }],
  [{ cam: [[200, 1.4, 12], [200, 2, 8.4]], look: [[200, 4, 0]], boom: .02, play: (c, t) => { c.me.at(200, 0, 0, 0).pose('cheer', t).face('happy'); c.party.at(200, 1, -1.5, t); } }],
  [{ cam: [[G + 5, 4.4, 1], [G + 3, 3.2, -1]], look: [[G, 2.4, Z]], play: (c, t) => { c.leo.at(G, .1, Z, .3).pose('sad', t).face('sad'); } }],
  [{ cam: [[G - 6, 3, 2], [G - 4, 3, .5]], look: [[G, 2, -9]], play: (c, t) => c.leo.at(G + 1.8, .1, Z - 1, -.4).pose('point', t).face('sad') }],
  [{ cam: [[G + .5, 3.2, -1.5], [G, 2.2, -4]], look: [[G, 1.4, -12]], play: (c, t) => c.what.at(G, 2.6, -8.6, t, 2.4) },
   { cam: [[G + 3, 4.4, 1], [G + 2, 4.2, -.8]], look: [[G, 4, Z]], boom: .05, play: (c, t) => { c.me.at(G, .1, Z, .3).pose('shock', t).face('shock'); c.bang.at(G + .2, 6.2, Z + .5, t, 1.1); } }],
  [{ cam: [[-4, 3.6, 13], [8, 3.6, 13]], linear: 1, lines: 1, look: [[-11, 2.6, 0], [1, 2.6, 0]], play: (c, t) => { c.me.at(-12 + t * 13, 0, 1, 1.4).pose('run', t).face('shock'); c.leo.at(-15.5 + t * 13, 0, -1, 1.4).pose('run', t + .2).face('sad'); } }],
  [{ cam: [[2, 4.8, .6], [1, 4.3, -1.4]], look: [[0, 3, Z + 1]], play: (c, t) => { c.me.at(0, .1, Z, .1).pose('hold', t).face('flat'); c.btn.at(.1, 2.5, Z + 1.7, .1).press(0); } }],
  [{ cam: [[0, 5.6, -.4], [0, 4.6, -2]], look: [[0, 2.9, Z + 1.8]], play: (c, t) => { c.me.at(0, .1, Z, 0).pose('hold', t).face('sad'); c.btn.at(0, 2.5, Z + 1.8); } }],
  [{ cam: [[203, 3, 9], [198, 3, 9]], look: [[200, 3.8, 0]], play: (c, t) => c.me.at(200, 0, 0, 0).pose('cheer', t).face('happy'), over: (g, t) => { g.fillStyle = 'rgba(255,240,200,.28)'; g.fillRect(0, 0, 1080, 1920); } }],
  [{ cam: [[1.6, 2.6, 1], [1.2, 2.5, -1.4]], look: [[0, 2.5, Z]], play: (c, t) => { c.leo.at(0, .1, Z, .2).pose('sad', t).face('sad'); } }],
  [{ cam: [[-2.6, 5.4, 1.2], [-2, 4.9, .2]], look: [[-.6, 3, Z + 1]], boom: .32, play: (c, t, k) => { c.me.at(0, .1, Z, 0).pose('press', t).face('flat'); c.btn.at(-1.45, 1.6, Z + 1.75).press(ease((t - .25) * 9)); } },
   { cam: [[200, 2, 8.4], [200, 1.4, 13]], look: [[200, 4, 0]], play: (c, t) => c.me.at(200, 0, 0, 0).pose('cheer', 9 - t * 3).face('happy'), over: (g, t) => rewind(g, t) }],
  [{ cam: [[G + 4, 2.4, 3], [G + 2, 2.2, .6]], look: [[G - .3, 1.8, Z]], play: (c, t) => { c.party.at(G, .5, Z - 1.5, t); c.dog.at(G + .8, .1, Z + .5, .5).pose('run', t); c.leo.at(G - 1.6, .1, Z, .5).pose('cheer', t).face('happy'); } }],
  [{ cam: [[G + 5, 3.4, -.5], [G + 3.5, 3.2, -2.5]], look: [[G, 2.4, -8.5]], play: (c, t) => { c.me.at(G, .1, -7.4, Math.PI + .5).pose('press', t); } }],
  [{ cam: [[-6, 3.6, 5], [6, 3.6, 5]], linear: 1, look: [[0, 2.6, Z]], play: (c, t) => { c.me.at(-1.4, .1, Z, .1).pose('stand', t).face('smile'); c.leo.at(1.5, .1, Z, -.1).pose('wave', t).face('happy'); c.dog.at(4.2, .1, Z, -.3).pose('stand', t); } }],
  [{ cam: [[404, 6, 7], [401, 5, 4]], look: [[395, 3, -2]], play: (c, t) => { c.btn2.at(394.6, 2.5, -.5, .5).press(0); c.me.at(399.4, 0, -2, -1.2).pose('shock', t).face('shock'); c.bang.at(395, 4.9, -.5, t, 1.2); } },
   { boom: .02, cam: [[398.4, 5, 3.6], [396.6, 4.2, 2.2]], look: [[394.6, 3, -.5]], play: (c, t) => c.btn2.at(394.6, 2.5, -.5, .5).press(0) }],
  [{ cam: [[397, 5, 3.8], [395.8, 4.5, 2.4]], look: [[395, 3.3, .2]], play: (c, t) => { c.btn2.at(394.6, 2.5, -.5, .5).press(0); put(c.note, 395, 3.15, .9, -.35, .35); } }],
  [{ cam: [[402, 5, 5], [401, 4.8, 3.4]], look: [[398.6, 3.9, -1]], play: (c, t) => { c.me.at(398.5, 0, -1, .55).pose('hold', t).face('smile'); put(c.note, 399.35, 3.5, .45, -.3, .55); } },
   { cam: [[399, 5, 12.5], [399, 4.6, 11]], look: [[398.8, 3.7, -1]], play: (c, t) => { c.me.at(400, 0, -1, -.1).pose('hold', t).face('happy'); c.party.at(399, 3, -3, t, 6); c.btn2.at(400, 2.6, .8); c.leo.at(397.3, 0, -.6, .2).pose('cheer', t).face('happy'); } }],
];
