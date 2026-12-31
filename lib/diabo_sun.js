// DIABO SUN: asas, rabo e tridente. Chamar SEMPRE depois do pose() do quadro (o pose devolve só os ossos dos clipes; aqui todos os da asa e do rabo são escritos).
//   import * as DS from '../../lib/diabo_sun.js';   a.pose('m_idle_neutral', t); DS.vida(a, t, { asa: .3, bate: 0, tridente: true });
// asa 0 = fechada nas costas … 1 = aberta · bate 0…1 = força da batida · tridente: true segura em pé (braço direito), 'fora' esconde
import * as P from './ps1.js';
const { THREE } = P, Q = () => new THREE.Quaternion(), V = (...a) => new THREE.Vector3(...a), qr = Q(), qa = Q(), qb = Q(), qp = Q(), v = V(), w = V(), B = new WeakMap();
const X = V(1, 0, 0), Y = V(0, 1, 0), Z = V(0, 0, 1), D = Math.PI / 180;
export function gira(a, b, ei, g) {                                              // gira o osso em volta de um eixo do PERSONAGEM (x lado, y cima, z frente)
  b.updateWorldMatrix(true, false); a.obj.getWorldQuaternion(qr); qa.setFromAxisAngle(v.copy(ei).applyQuaternion(qr), g * D); b.getWorldQuaternion(qb); qa.multiply(qb); b.parent.getWorldQuaternion(qp); b.quaternion.copy(qp.invert().multiply(qa)); }
export function mira(a, b, filho, dir) { b.updateWorldMatrix(true, true); a.obj.getWorldQuaternion(qr); b.getWorldPosition(w); const f = filho.getWorldPosition(V()).sub(w).normalize(); qa.setFromUnitVectors(f, v.copy(dir).normalize().applyQuaternion(qr)); b.getWorldQuaternion(qb); qa.multiply(qb); b.parent.getWorldQuaternion(qp); b.quaternion.copy(qp.invert().multiply(qa)); }
export function vida(a, t, o = {}) {
  let c = B.get(a); if (!c) { c = { q: [] }; a.modelo.obj.traverse(n => { if (n.isBone && /^(asa|rabo)/.test(n.name)) c.q.push([n, n.quaternion.clone()]); }); c.tri = a.malhas.find(m => m.name === 'tridente'); B.set(a, c); }
  for (const [n, q] of c.q) n.quaternion.copy(q);
  const asa = o.asa ?? .35, bate = o.bate ?? 0, f = t * Math.PI * 2 * (o.ritmo ?? 1.5), g = Math.sin(t * 1.5) * 1.6;
  for (const [L, s] of [['L', 1], ['R', -1]]) { const k = n => a.osso(`asa${String(n).padStart(2, '0')}.${L}`), fe = 1 - asa;
    gira(a, k(0), Y, s * (52 * fe + g * .6)); gira(a, k(0), Z, s * (bate * 26 * Math.sin(f)));                          // raiz: fecha pra trás, bate pra cima e pra baixo
    gira(a, k(2), Z, s * (-34 * fe + g + bate * 20 * Math.sin(f - .7))); gira(a, k(4), Z, s * (-22 * fe + g + bate * 18 * Math.sin(f - 1.3)));   // ponta atrasa
    gira(a, k(9), Z, s * -16 * fe); gira(a, k(6), Z, s * -5 * fe); }
  const mx = o.rabo ?? 1; for (let i = 0; i < 8; i++) { const b = a.osso('rabo.' + i); gira(a, b, X, [-26, -22, -8, 10, 24, 30, 26, 18][i]); gira(a, b, Y, mx * (7 * Math.sin(t * 1.9 - i * .55) + 3 * Math.sin(t * .83 + i))); }
  if (c.tri) c.tri.visible = o.tridente !== 'fora';
  if (o.tridente === true) {                                              // em pé, do lado direito: cotovelo dobrado, mão fechada no cabo
    const ub = a.osso('upper_arm.R'), fb = a.osso('forearm.R'), hb = a.osso('hand.R'), r = Math.sin(t * 1.5) * .012;
    mira(a, ub, fb, V(-.42, -1, .02 + r)); mira(a, fb, hb, V(-.42, .10 + r, 1)); dedos(a, 'R', 1);
    hb.updateWorldMatrix(true, false); a.obj.getWorldQuaternion(qr); hb.getWorldQuaternion(qb); const e = eixo(a, c); v.copy(e).applyQuaternion(qb); w.set(-.05, 1, .10).normalize().applyQuaternion(qr); qa.setFromUnitVectors(v, w).multiply(qb); hb.parent.getWorldQuaternion(qp); hb.quaternion.copy(qp.invert().multiply(qa)); }
}
function eixo(a, c) {                                                     // direção do cabo (do pé pro garfo) no osso da mão, medida na malha
  if (c.eixo) return c.eixo; const g = c.tri.geometry.attributes.position, sk = c.tri.skeleton, i = sk.bones.findIndex(b => b === a.osso('hand.R')), M = sk.boneInverses[i].clone().multiply(c.tri.bindMatrix), P_ = []; for (let k = 0; k < g.count; k++) P_.push(V().fromBufferAttribute(g, k).applyMatrix4(M));
  let A = P_[0], b = A; for (let k = 0; k < 4; k++) { b = P_.reduce((m, p) => p.distanceTo(A) > m.distanceTo(A) ? p : m, A); [A, b] = [b, A]; }
  const perto = q => P_.filter(p => p.distanceTo(q) < A.distanceTo(b) * .22).length; return c.eixo = (perto(A) > perto(b) ? A.clone().sub(b) : b.clone().sub(A)).normalize(); }
export function dedos(a, L, k) { const s = L === 'L' ? 1 : -1; for (const n of ['f_index', 'f_middle', 'f_ring', 'f_pinky']) for (const [j, g] of [['01', 62], ['02', 74], ['03', 50]]) { const b = a.osso(`${n}.${j}.${L}`), h = a.osso('hand.' + L), i1 = a.osso('f_index.01.' + L), p1 = a.osso('f_pinky.01.' + L); if (!b) continue;
    const ei = p1.getWorldPosition(V()).sub(i1.getWorldPosition(V())).normalize(); b.updateWorldMatrix(true, false); qa.setFromAxisAngle(ei, s * k * g * D); b.getWorldQuaternion(qb); qa.multiply(qb); b.parent.getWorldQuaternion(qp); b.quaternion.copy(qp.invert().multiply(qa)); } }
