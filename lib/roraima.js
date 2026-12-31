// RORAIMA: pega do facão. Chamar SEMPRE depois do pose() do quadro.
//   import * as RR from '../../lib/roraima.js';   a.pose('m_idle_neutral', t); RR.facao(a, t, { pose: 'ombro' });
// pose: 'foto' (cruzado na frente do rosto, a foto da ficha) · 'ombro' (apoiado no ombro) · 'baixo' (pendurado do lado) · 'guarda' · 'fora' (esconde) · false (só fecha a mão; o braço fica no clipe)
// de/para + k: passa de uma pose pra outra ({ pose: 'baixo', para: 'foto', k: 0…1 })
import * as P from './ps1.js';
import { mira, dedos } from './diabo_sun.js';
const { THREE } = P, V = (...a) => new THREE.Vector3(...a), Q = () => new THREE.Quaternion(), M4 = () => new THREE.Matrix4(), C = new WeakMap();
export const POSES = {                                                    // braço, antebraço, ponta da lâmina, fio (no espaço do personagem: x lado esquerdo dele, y cima, z frente)
  foto: [[-.40, -.72, .60], [.70, .56, .44], [.50, .86, .06], [.86, -.50, .10]],
  ombro: [[-.22, -1, .10], [.02, .42, .90], [-.10, .56, -.82], [0, .82, .56]],
  baixo: [[-.28, -1, .02], [-.16, -1, .22], [-.06, -.34, 1], [-.10, -1, -.34]],
  guarda: [[-.45, -.75, .35], [.10, .42, .90], [.22, .95, .16], [0, -.16, 1]],
};
const base = (l, f) => { const z = V(...l).normalize(), x = V(...f); x.addScaledVector(z, -x.dot(z)).normalize(); return M4().makeBasis(x, V().crossVectors(z, x), z); };
export function facao(a, t, o = {}) {
  let c = C.get(a); if (!c) { const m = a.malhas.find(q => q.name === 'facao'), b = a.osso('hand.R'), i = m.skeleton.bones.indexOf(b), q = Q(); M4().copy(m.skeleton.boneInverses[i]).invert().decompose(V(), q, V()); C.set(a, c = { m, b, q, I: base([0, 0, 1], [-1, 0, 0]).invert() }); }
  c.m.visible = o.pose !== 'fora'; if (o.pose === 'fora') return; dedos(a, 'R', 1);
  const polegar = () => { for (const [i, j, d] of [['01', '02', [-.40, -.80, .42]], ['02', '03', [-.95, -.30, .12]]]) mira(a, a.osso(`thumb.${i}.R`), a.osso(`thumb.${j}.R`), V(...d).applyQuaternion(c.q.clone().invert()).applyQuaternion(c.b.getWorldQuaternion(Q())).applyQuaternion(a.obj.getWorldQuaternion(Q()).invert())); };   // polegar fecha por cima dos dedos
  if (o.pose === false) return polegar();
  const A = POSES[o.pose ?? 'ombro'], B = POSES[o.para] ?? A, k = o.k ?? 0, s = Math.sin(t * 1.5) * .012, mix = i => A[i].map((v, j) => v + (B[i][j] - v) * k + (i < 2 && j === 1 ? s : 0));
  mira(a, a.osso('upper_arm.R'), a.osso('forearm.R'), V(...mix(0))); mira(a, a.osso('forearm.R'), c.b, V(...mix(1)));
  const qa = Q().setFromRotationMatrix(base(A[2], A[3]).multiply(c.I)), qb = Q().setFromRotationMatrix(base(B[2], B[3]).multiply(c.I)), qr = a.obj.getWorldQuaternion(Q()), qp = c.b.parent.getWorldQuaternion(Q());
  c.b.quaternion.copy(qp.invert().multiply(qr).multiply(qa.slerp(qb, k)).multiply(c.q)); c.b.updateWorldMatrix(true, true); polegar();
}
