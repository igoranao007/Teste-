// BRAÇO DO PHANTOM (01/01/2027, "o braço tá deformado mano", com foto de referência de quem luta com duas katanas).
//   No arquivo dele o osso do cotovelo dobra no meio do antebraço (x = .546; o cotovelo da malha está em .44), o do pulso está na palma e a luva é de mão ABERTA.
//   Aqui: juntas no lugar medido na malha, pesos refeitos só no braço, braço 5 cm mais comprido (envergadura de gente) e dedos fechados em volta do cabo. O GLB não muda.
//   const B = bracoPhantom(A); depois do corpo posado: B.posa('L', { braco, ante, lamina, mao? }) (direções no mundo) → { cabo, lamina } pra prender a espada
import * as P from './ps1.js';
const { THREE } = P, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), Q = () => new THREE.Quaternion(), ss = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
const X0 = .27, X1 = .655, MAIS = .05, puxa = x => MAIS * Math.min(1, Math.max(0, (x - X0) / (X1 - X0)));      // alonga entre o ombro e o pulso
const J0 = { upper_arm: [.185, 1.472, -.045], forearm: [.440, 1.440, -.068], hand: [.655, 1.388, -.026] }, CABO = [.772, 1.340, -.026];
const base = (d, n) => { const y = d.clone().normalize(), z = n.clone().addScaledVector(y, -n.dot(y)).normalize(), x = V().crossVectors(y, z); return Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)); };
const dobra = (p, cx, cy, a) => { const c = Math.cos(a), s = Math.sin(a), x = p.x - cx, y = p.y - cy; p.x = cx + x * c + y * s; p.y = cy - x * s + y * c; };      // a > 0: a ponta do dedo desce e volta pra palma
// pose das juntas já corrigidas (serve pros dois)
const montar = (A, R) => { const gira = (b, q) => { const pq = b.parent.getWorldQuaternion(Q()).invert(); b.quaternion.copy(pq.multiply(q)); b.updateMatrixWorld(true); };
  return { R, posa(l, { braco, ante, lamina, mao = null, torce = .5, sobe = 0 }) { const B = R[l], u = V(...braco).normalize(), f = V(...ante).normalize(), b = V(...lamina).normalize(), z = V(0, 0, 1); if (B.clav) B.clav.osso.quaternion.setFromAxisAngle(B.clav.eixo, B.sg * sobe).multiply(B.clav.q0); for (const n of ['upper_arm', 'forearm', 'hand']) B[n].osso.position.copy(B[n].pos); A.obj.updateMatrixWorld(true);
    const u0 = B.forearm.j.clone().sub(B.upper_arm.j), f0 = B.hand.j.clone().sub(B.forearm.j), a = V().crossVectors(u, f).normalize(), bu = V().crossVectors(a, u), bf = V().crossVectors(a, f);
    const qu = base(u, bu).multiply(base(u0, z).invert()); gira(B.upper_arm.osso, qu.clone().multiply(B.upper_arm.r)); if (B.delt) { B.delt.osso.position.copy(B.upper_arm.pos); B.delt.osso.quaternion.copy(B.delt.q0).slerp(B.upper_arm.osso.quaternion, .5); B.delt.osso.updateMatrixWorld(true); }
    let qf = base(f, bf).multiply(base(f0, z).invert()); const h = mao ? V(...mao) : f.clone(); h.addScaledVector(b, -h.dot(b)).normalize(); const qh = base(h, b).multiply(base(V(B.sg, B.cai ?? -.16, 0), z).invert());
    // pronação: metade do giro da mão sai no antebraço
    const d = qh.clone().multiply(qf.clone().invert()); let tw = 2 * Math.atan2(V(d.x, d.y, d.z).dot(f), d.w); tw = ((tw + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI; qf = Q().setFromAxisAngle(f, tw * torce).multiply(qf); gira(B.forearm.osso, qf.clone().multiply(B.forearm.r)); gira(B.hand.osso, qh.clone().multiply(B.hand.r));
    A.obj.updateMatrixWorld(true); const s = B.hand.osso.getWorldScale(V()).x / V().setFromMatrixScale(B.hand.W).x, cabo = B.cabo.clone().sub(B.hand.j).multiplyScalar(s).applyQuaternion(qh).add(B.hand.osso.getWorldPosition(V())); return { cabo, lamina: b, torcao: tw, pulso: h.angleTo(f), ombro: B.upper_arm.osso.getWorldPosition(V()) }; } };
};
export function bracoPhantom(A, o = {}) {
  let M = null; A.obj.traverse(m => { if (m.isSkinnedMesh && m.name === 'phantom') M = m; }); const sk = M.skeleton, nm = sk.bones.map(b => b.name.replace('.', '')), id = n => nm.indexOf(n), R = {};
  const g = M.geometry = M.geometry.clone(), po = g.attributes.position = g.attributes.position.clone(), SI = g.attributes.skinIndex = g.attributes.skinIndex.clone(), SW = g.attributes.skinWeight = g.attributes.skinWeight.clone(), inv = M.bindMatrix.clone().invert(), F = o.fecha ?? 1;
  const J = (n, sg) => { const [x, y, z] = J0[n]; return V(sg * (x + puxa(x)), y, z); };
  for (let i = 0; i < po.count; i++) { const p = V().fromBufferAttribute(po, i).applyMatrix4(M.bindMatrix), sg = p.x > 0 ? 1 : -1, l = sg > 0 ? 'L' : 'R', x = Math.abs(p.x); if (x < .12 || p.y < 1.22) continue;
    const I = [0, 1, 2, 3].map(k => [SI.getComponent(i, k), SW.getComponent(i, k)]), U = id('upper_arm' + l), Fo = id('forearm' + l), H = id('hand' + l), O = id('shoulder' + l);
    // ombro: o corte vai da axila (.27, 1.395) até o topo do ombro (.15, 1.57); d = distância pro lado do braço. Quem está do lado do tronco (costela, axila) NÃO sobe com o braço.
    // No meio entra um osso a mais ('delt'), que gira metade: o ombro vira em dois passos e não achata
    const d = (x - .21) * .825 + (p.y - 1.4825) * .566, w = ss(-.070, .004, d), m = ss(-.004, .075, d), e = ss(.395, .485, x), h = ss(.632, .682, x), gola = ss(.05, .17, x), S = {}, E3 = id('spine003'), DD = sk.bones.length + (sg > 0 ? 0 : 1); const poe = (k, v) => { if (v > 1e-4) S[k] = (S[k] ?? 0) + v; };
    for (const [k, v] of I) { if ([U, Fo, H, O].includes(k)) { poe(O, v * (1 - w) * gola); poe(E3, v * (1 - w) * (1 - gola)); } else poe(k, v * (1 - w)); } poe(DD, w * (1 - m)); poe(U, w * m * (1 - e)); poe(Fo, w * m * e * (1 - h)); poe(H, w * m * e * h);
    const L = Object.entries(S).map(([k, v]) => [+k, v]).sort((a, b) => b[1] - a[1]).slice(0, 4), T = L.reduce((a, q) => a + q[1], 0); for (let k = 0; k < 4; k++) { SI.setComponent(i, k, L[k]?.[0] ?? 0); SW.setComponent(i, k, (L[k]?.[1] ?? 0) / T); }
    // dedos: fecham em volta do cabo em duas dobras
    const q = V(x, p.y, p.z); if (x > .745) { dobra(q, .790, 1.352, F * 1.15 * ss(.785, .800, x)); dobra(q, .752, 1.372, F * .55 * ss(.745, .765, x)); } q.x += puxa(x); p.set(sg * q.x, q.y, q.z).applyMatrix4(inv); po.setXYZ(i, p.x, p.y, p.z); }
  const novo = {}; for (const [l, sg] of [['L', 1], ['R', -1]]) { const B = {}; for (const n of ['upper_arm', 'forearm', 'hand']) { const i = id(n + l), W = sk.boneInverses[i].clone().invert(), j = J(n, sg); W.setPosition(j); novo[i] = W; B[n] = { osso: sk.bones[i], j, W }; }
    const pai = sk.boneInverses[id('shoulder' + l)].clone().invert(); let ant = pai; for (const n of ['upper_arm', 'forearm', 'hand']) { B[n].pos = V().setFromMatrixPosition(ant.clone().invert().multiply(B[n].W)); ant = B[n].W; B[n].r = Q().setFromRotationMatrix(new THREE.Matrix4().extractRotation(B[n].W)); }
    { const E = new THREE.Matrix4().extractRotation(sk.boneInverses[id('spine003')].clone().invert()).invert(); B.clav = { osso: sk.bones[id('shoulder' + l)], q0: Q().setFromRotationMatrix(E.clone().multiply(new THREE.Matrix4().extractRotation(pai))), eixo: V(0, 0, 1).applyMatrix4(E) }; }   // clavícula: posição de descanso do arquivo (os clipes deixam ela caída)
    const dt = new THREE.Bone(); dt.name = 'delt' + l; B.upper_arm.osso.parent.add(dt); B.delt = { osso: dt, W: B.upper_arm.W.clone(), q0: Q().setFromRotationMatrix(new THREE.Matrix4().extractRotation(pai.clone().invert().multiply(B.upper_arm.W))) }; dt.scale.copy(B.upper_arm.osso.scale);
    B.cabo = V(sg * (CABO[0] + MAIS), CABO[1], CABO[2]); B.sg = sg; R[l] = B; }
  const SK = new THREE.Skeleton([...sk.bones, R.L.delt.osso, R.R.delt.osso], [...sk.boneInverses.map((m, i) => novo[i] ? novo[i].clone().invert() : m.clone()), R.L.delt.W.clone().invert(), R.R.delt.W.clone().invert()]); M.bind(SK, M.bindMatrix.clone());
  return montar(A, R);
}
// IGOR: o osso do cotovelo fica na barra da manga (.451) e a dobra amassa a manga; o cotovelo de gente é no meio entre ombro e pulso (.53). Só muda isso; mão, dedos e ombro são os do arquivo.
//   corpo montado com escala diferente em cada eixo (T.igor): as direções são as do mundo, igual ao resto
export function bracoIgor(A) {
  const MS = [], R = {}, E = [.530, 1.560, -.030]; A.obj.traverse(m => { if (m.isSkinnedMesh) MS.push(m); }); const sk0 = MS[0].skeleton, limpa = b => b.name.replace('.', '');
  for (const M of MS) { const sk = M.skeleton, nm = sk.bones.map(limpa), id = n => nm.indexOf(n), g = M.geometry = M.geometry.clone(), po = g.attributes.position = g.attributes.position.clone(), no = g.attributes.normal = g.attributes.normal.clone(), inv = M.bindMatrix.clone().invert(), SI = g.attributes.skinIndex = g.attributes.skinIndex.clone(), SW = g.attributes.skinWeight = g.attributes.skinWeight.clone();
    for (let i = 0; i < po.count; i++) { const p = V().fromBufferAttribute(po, i).applyMatrix4(M.bindMatrix), l = p.x > 0 ? 'L' : 'R', sl = p.x > 0 ? 1 : -1, x = Math.abs(p.x), HD = id('hand' + l);
      // punho: a malha tem 3 anéis nos dedos (.88 · .95 · 1.01); dobra nos dois de fora e a mão inteira vai com o osso da mão
      if (HD >= 0 && x > .815) { for (let k = 0; k < 4; k++) { SI.setComponent(i, k, k ? 0 : HD); SW.setComponent(i, k, k ? 0 : 1); } const q = V(x, p.y, p.z), n = V().fromBufferAttribute(no, i); n.x *= sl; let a = 0; if (x > .985) { dobra(q, .950, 1.492, 1.60); a += 1.6; } if (x > .915) { dobra(q, .890, 1.490, 1.45); a += 1.45; } if (a) { const c = Math.cos(a), e = Math.sin(a), nx = n.x; n.x = nx * c + n.y * e; n.y = -nx * e + n.y * c; no.setXYZ(i, n.x * sl, n.y, n.z); q.set(sl * q.x, q.y, q.z).applyMatrix4(inv); po.setXYZ(i, q.x, q.y, q.z); } continue; }
      const U = id('upper_arm' + l), F = id('forearm' + l), S = {}; let t = 0; for (let k = 0; k < 4; k++) { const b = SI.getComponent(i, k), w = SW.getComponent(i, k); if (b === U || b === F) t += w; else if (w) S[b] = (S[b] ?? 0) + w; }
      if (!t || x < .30) continue; const e = ss(.475, .575, x); S[U] = t * (1 - e); S[F] = t * e; const L = Object.entries(S).sort((a, b) => b[1] - a[1]).slice(0, 4), T = L.reduce((a, q) => a + q[1], 0); for (let k = 0; k < 4; k++) { SI.setComponent(i, k, +(L[k]?.[0] ?? 0)); SW.setComponent(i, k, (L[k]?.[1] ?? 0) / T); } }
    const IV = sk.boneInverses.map(m => m.clone()); for (const [l, sg] of [['L', 1], ['R', -1]]) { const i = id('forearm' + l), W = IV[i].clone().invert(); W.setPosition(sg * E[0], E[1], E[2]); IV[i] = W.invert(); } M.bind(new THREE.Skeleton(sk.bones, IV), M.bindMatrix.clone()); }
  const sk = MS[0].skeleton, nm = sk.bones.map(limpa); for (const [l, sg] of [['L', 1], ['R', -1]]) { const B = { sg, cai: -.10 }; let ant = sk.boneInverses[nm.indexOf('shoulder' + l)].clone().invert(); for (const n of ['upper_arm', 'forearm', 'hand']) { const i = nm.indexOf(n + l), W = sk.boneInverses[i].clone().invert(); B[n] = { osso: sk.bones[i], W, j: V().setFromMatrixPosition(W), r: Q().setFromRotationMatrix(new THREE.Matrix4().extractRotation(W)), pos: V().setFromMatrixPosition(ant.clone().invert().multiply(W)) }; ant = W; } B.cabo = B.hand.j.clone(); R[l] = B; }
  return montar(A, R);
}
