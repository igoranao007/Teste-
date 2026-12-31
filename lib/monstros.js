// MONSTROS (teste "Titã x cidade", 31/12). Modelos livres convertidos por tools/blender/monstros.py. Frente = +Z, pé em y = 0, altura em unidades do titã (1 = 8 m).
//   const m = await monstro(cena, 'yeti', 1.6);  m.g.position…;  m.pose('Walk', t);  m.pose('Death', u, true) (toca uma vez e para);  m.cor(k, '#fff') clareia (levou golpe);  m.cinza(k) queima
import * as P from './ps1.js'; import * as M from './modelo.js';
const { THREE } = P, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), PA = 'material/producao/personagens/monstros/exports/';
const GIRO = { dragao: 0, triceratopo: 0, aranha: 0, gorila: 0 };
export async function monstro(cena, nome, alt = 1, o = {}) {
  const m = await M.carregar(PA + nome + '.glb', { texMax: 128, ...o }), e = new THREE.Group(), g = new THREE.Group(); e.add(m.obj); g.add(e); cena.add(g);
  const base = new Map(); m.obj.traverse(n => base.set(n, [n.position.clone(), n.quaternion.clone(), n.scale.clone()]));
  const clip = {}; for (const k of m.clips) clip[k.name.split('|').pop().replace(/^(Dragon|Slime)_/, '')] = { dur: k.duration, tr: k.tracks.map(t => { const [b, p] = t.name.split('.'); return { osso: m.osso(b), p, i: t.createInterpolant() }; }).filter(t => t.osso) };
  const mts = [...new Set(m.malhas.map(q => q.material))], c0 = mts.map(q => q.uniforms.uCor.value.clone()), E = new THREE.Euler(), q1 = new THREE.Quaternion();
  const T = { ...m, g, e, clip, mts, nome };
  T.zera = () => base.forEach(([p, q, s], n) => { n.position.copy(p); n.quaternion.copy(q); n.scale.copy(s); });
  T.pose = (n, t, uma = false) => { T.zera(); const C = clip[n]; if (!C) return; const u = uma ? P.clamp(t, 0, C.dur - 1e-3) : ((t % C.dur) + C.dur) % C.dur; for (const r of C.tr) { const v = r.i.evaluate(u); r.p === 'quaternion' ? r.osso.quaternion.set(v[0], v[1], v[2], v[3]) : r.osso[r.p].set(v[0], v[1], v[2]); } g.updateMatrixWorld(true); };
  T.gira = (n, x = 0, y = 0, z = 0) => { const b = typeof n === 'string' ? m.osso(n) : n, pq = b.parent.getWorldQuaternion(new THREE.Quaternion()), rq = g.getWorldQuaternion(new THREE.Quaternion()), d = rq.clone().multiply(q1.setFromEuler(E.set(x, y, z))).multiply(rq.clone().invert()); b.quaternion.premultiply(pq.clone().invert().multiply(d).multiply(pq)); b.updateMatrixWorld(true); };
  T.cor = (k, c = '#ffffff') => mts.forEach(q => q.uniforms.uEmiss.value.set(c).multiplyScalar(k));
  T.cinza = k => mts.forEach((q, i) => q.uniforms.uCor.value.copy(c0[i]).multiplyScalar(1 - .86 * k));
  T.osso = m.osso; T.W = (n, p = [0, 0, 0]) => m.osso(n).localToWorld(V(...p));
  T.pose(clip.Idle ? 'Idle' : clip.Flying ? 'Flying' : '', 0); g.updateMatrixWorld(true);
  const bx = new THREE.Box3(), v = V(); m.malhas.forEach(q => { const a = q.geometry.attributes.position; q.updateWorldMatrix(true, false); for (let i = 0; i < a.count; i++) { v.fromBufferAttribute(a, i); if (q.isSkinnedMesh) q.applyBoneTransform(i, v); bx.expandByPoint(v.applyMatrix4(q.matrixWorld)); } });
  const t = bx.getSize(V()), c = bx.getCenter(V()), k = alt / t.y; m.obj.position.set(-c.x, -bx.min.y, -c.z); base.get(m.obj)[0].copy(m.obj.position); e.scale.setScalar(k); e.rotation.y = GIRO[nome] ?? 0; T.k = k; T.tam = t.multiplyScalar(k); g.updateMatrixWorld(true);
  return T;
}
