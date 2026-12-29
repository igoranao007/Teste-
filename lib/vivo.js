// MOVIMENTO NATURAL (EP2, crítica do diretor: "movimentos travados"). Um controle de corpo por cima dos clipes, do jeito que se anima à mão:
//   quadril carrega o peso → peito vem atrás → cabeça por último → braços e mãos fecham · PÉS PLANTADOS no chão (IK) enquanto o corpo se mexe · respiração em cadeia · nunca 100% parado.
//   import * as VV from '../../lib/vivo.js';   const C = VV.corpo(A);
//   C.em(x, z, ry); C.base('m_idle_neutral', t); C.quadril([dx, dy, dz], [pitch, yaw, roll]); C.tronco([..]); C.cabeca([..]); C.respira(t); C.pe('L', {x, z, ry}); C.pe('R', …); C.mao('L', alvo, …)
// Eixos do corpo: +x = lado ESQUERDO dele, +y = cima, +z = frente. pitch + = curva pra frente · yaw + = vira pra esquerda dele · roll + = tomba pra direita dele. Tudo é função do tempo.
import * as P from './ps1.js'; import * as M from './modelo.js'; import * as V4 from './v4.js';
const { THREE } = P, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), Q = () => new THREE.Quaternion();
// CHAVES: K = [[t, valor | [x, y, z]], …] → curva cúbica que passa por todas sem ultrapassar (o "auto clamped" do Blender): não para em cada chave, faz arco
export function chaves(t, K) {
  const n = K.length; if (t <= K[0][0]) return K[0][1]; if (t >= K[n - 1][0]) return K[n - 1][1];
  let i = 0; while (t > K[i + 1][0]) i++; const arr = Array.isArray(K[0][1]), f = (q, c) => arr ? K[q][1][c] : K[q][1];
  const inc = (q, c) => (f(q + 1, c) - f(q, c)) / (K[q + 1][0] - K[q][0]), tg = (q, c) => { if (q === 0 || q === n - 1) return 0; const a = inc(q - 1, c), b = inc(q, c); return a * b <= 0 ? 0 : 2 * a * b / (a + b); };
  const h = K[i + 1][0] - K[i][0], u = (t - K[i][0]) / h, u2 = u * u, u3 = u2 * u, um = c => (2 * u3 - 3 * u2 + 1) * f(i, c) + (u3 - 2 * u2 + u) * h * tg(i, c) + (-2 * u3 + 3 * u2) * f(i + 1, c) + (u3 - u2) * h * tg(i + 1, c);
  return arr ? K[0][1].map((_, c) => um(c)) : um(0);
}
// ruído suave (soma de senos que não batem): balanço de gente viva. −1…1
// giro do osso no mundo só pelas rotações (sem tirar da matriz): corpo com escala desigual (Igor) entorta a matriz e a rotação tirada dela PULA de um quadro pro outro
export const giroMundo = b => { const q = new THREE.Quaternion(); for (let n = b; n; n = n.parent) q.premultiply(n.quaternion); return q; };
export const vento = (t, s = 0) => .5 * Math.sin(t * 1.13 + s * 1.7) + .3 * Math.sin(t * 2.31 + s * 4.1) + .2 * Math.sin(t * 3.97 + s * 7.3);
// tranco com acomodação: 0 antes de t0; bate em 1 e volta oscilando até 0 (peso, impacto, susto)
export const tranco = (t, t0, f = 3, d = 5) => t < t0 ? 0 : Math.exp(-(t - t0) * d) * Math.sin((t - t0) * f * 6.283 + .0) * 1.6;
// chega em 1 passando um pouco (assenta): antecipa? use chaves()
export const mola = (t, t0, dur = .5, passa = .12) => { const u = (t - t0) / dur; if (u <= 0) return 0; const e = 1 - Math.exp(-5.2 * u) * (Math.cos(4.2 * u) + .9 * Math.sin(4.2 * u) * (1 - passa)); return u > 2.4 ? 1 : e; };

export function corpo(A, o = {}) {
  const C = { A }, O = n => A.osso(n), W = n => O(n).getWorldPosition(v3()), at = () => A.obj.updateMatrixWorld(true), posar = (c, t, b, pb, tb) => (A.pose ?? A.clip)(c, t, b, pb, tb);
  const LEN = {}; let base = Q(), Y0 = 0;
  // medidas no corpo em pé, parado
  posar(o.parado ?? 'm_idle_neutral', 0); const p0 = A.obj.position.clone(), r0 = A.obj.rotation.y; A.obj.position.set(0, 0, 0); A.obj.rotation.y = 0; at();
  if (A.bind) for (const n of ['thigh.L', 'shin.L', 'foot.L', 'toe.L', 'thigh.R', 'shin.R', 'foot.R', 'toe.R', 'spine']) { const q = A.bind(O(n)); if (q) O(n).quaternion.copy(q); } at();
  const PE = {}; for (const s of ['L', 'R']) PE[s] = { q: O('foot.' + s).getWorldQuaternion(Q()), qt: O('toe.' + s).quaternion.clone(), y: W('foot.' + s).y, toe: W('toe.' + s).sub(W('foot.' + s)), x: W('foot.' + s).x };
  C.tornozelo = PE.L.y; C.quadrilY = W('thigh.L').y; C.perna = W('thigh.L').distanceTo(W('shin.L')) + W('shin.L').distanceTo(W('foot.L')); C.braco = W('upper_arm.L').distanceTo(W('forearm.L')) + W('forearm.L').distanceTo(W('hand.L')); C.PE = PE;
  A.obj.position.copy(p0); A.obj.rotation.y = r0;
  C.W = W; C.no = (x, y, z) => A.obj.localToWorld ? v3(x, y, z).applyQuaternion(base).add(A.obj.position) : null;                     // ponto no espaço do corpo → mundo
  C.dir = (x, y, z) => v3(x, y, z).applyQuaternion(base);
  C.em = (x, z, ry = 0, y = 0) => { A.obj.position.set(x, y, z); A.obj.rotation.set(0, ry, 0); base.setFromEuler(new THREE.Euler(0, ry, 0)); Y0 = y; at(); return C; };
  C.rumo = ry => { base.setFromEuler(new THREE.Euler(0, ry, 0)); return C; };   // só a direção (quem já foi posicionado por fora: sentado, etc.)
  // gira um osso em torno de um eixo do CORPO (não do osso), pelo próprio pivô
  C.gira = (n, [px, yw, rl], k = 1) => { const b = O(n); if (!b) return; const q = Q().setFromEuler(new THREE.Euler(px * k, yw * k, rl * k, 'YXZ')), qw = base.clone().multiply(q).multiply(base.clone().invert()), pq = giroMundo(b.parent), wq = pq.clone().multiply(b.quaternion); b.quaternion.copy(pq.invert().multiply(qw).multiply(wq)); b.updateWorldMatrix(false, true); };
  // clipe com ATRASO: braços e cabeça tocam o clipe um pouco depois do tronco (sobreposição)
  const ATR = ['spine.003', 'spine.004', 'spine.005', 'shoulder.L', 'upper_arm.L', 'forearm.L', 'shoulder.R', 'upper_arm.R', 'forearm.R'];
  C.base = (clip, t, q = {}) => { const d = q.atraso ?? .09; let S = null; if (d > 0) { posar(clip, Math.max(0, t - d), q.b ?? null, q.pb ?? 0, (q.tb ?? t) - d); S = ATR.map(n => O(n)?.quaternion.clone()); } posar(clip, t, q.b ?? null, q.pb ?? 0, q.tb ?? t); if (S) ATR.forEach((n, i) => { if (S[i]) O(n).quaternion.copy(S[i]); });
    if (q.x0 !== false) { at(); const h = W('spine'), l = A.obj.worldToLocal(h.clone()); const b = O('spine'); const alvo = v3(A.obj.position.x, h.y, A.obj.position.z); if (q.prende) { b.position.copy(b.parent.worldToLocal(alvo)); } } at(); return C; };
  C.quadril = (d = [0, 0, 0], r = null) => { const b = O('spine'); const w = W('spine').add(v3(...d).applyQuaternion(base)); b.position.copy(b.parent.worldToLocal(w)); b.updateWorldMatrix(false, true); if (r) C.gira('spine', r); at(); return C; };
  C.quadrilEm = (w, r = null, k = 1) => { const b = O('spine'); const a = W('spine').lerp(w, k); b.position.copy(b.parent.worldToLocal(a)); b.updateWorldMatrix(false, true); if (r) C.gira('spine', r); at(); return C; };
  C.tronco = (r, k = 1) => { C.gira('spine.001', r, .3 * k); C.gira('spine.002', r, .34 * k); C.gira('spine.003', r, .36 * k); return C; };
  C.cabeca = (r, k = 1) => { C.gira('spine.004', r, .38 * k); C.gira('spine.005', r, .62 * k); return C; };
  // olha pra um ponto do mundo: a cabeça faz a maior parte e o peito ajuda; limites de pescoço de gente
  C.olhar = (p, k = 1, peito = .25) => { if (k <= 0) return C; at(); const h = W('spine.005'), d = v3(...[].concat(p.toArray ? p.toArray() : p)).sub(h).applyQuaternion(base.clone().invert()), yr = Math.atan2(d.x, d.z), yw = P.clamp(yr, -1.45, 1.45) * (C.giroSuave ? 1 - P.suave(2.0, 3.05, Math.abs(yr)) : 1), pt = P.clamp(-Math.atan2(d.y, Math.hypot(d.x, d.z)), -.75, .8); C.tronco([pt * peito * .5, yw * peito, 0], k); C.cabeca([pt * (1 - peito * .5), yw * (1 - peito), yw * .06], k); return C; };
  // respiração: peito enche → ombros sobem → cabeça devolve (cada um atrasado). forca 1 = calmo · 3 = ofegante
  C.respira = (t, q = {}) => { const f = q.f ?? .27, k = q.forca ?? 1, r = a => { const u = ((t - a) * f + (q.fase ?? 0)) % 1; return u < .42 ? P.suave(0, .42, u) : 1 - P.suave(.42, 1, u); }; const a = r(0) - .5, b = r(.12) - .5, c = r(.25) - .5; C.gira('spine.002', [-.022 * k * a, 0, 0]); C.gira('spine.003', [-.03 * k * a, 0, 0]); C.gira('shoulder.L', [0, 0, .035 * k * b]); C.gira('shoulder.R', [0, 0, -.035 * k * b]); C.gira('spine.005', [.034 * k * c, 0, 0]); return C; };
  // vida: micro balanço do quadril com contrapeso no peito e na cabeça (em cima de pés plantados)
  C.viva = (t, k = 1, s = 0) => { const a = vento(t * .55, s), b = vento(t * .5 - .1, s + 3); C.quadril([.012 * k * a, -.004 * k * Math.abs(a), .007 * k * b], [0, .012 * k * b, .012 * k * a]); C.tronco([.01 * k * vento(t * .6 - .12, s + 5), .018 * k * vento(t * .43 - .1, s + 6), -.018 * k * vento(t * .55 - .12, s)]); C.cabeca([.018 * k * vento(t * .7 - .25, s + 8), .03 * k * vento(t * .5 - .3, s + 9), .014 * k * vento(t * .6 - .3, s + 2)]); return C; };
  // pé: posição no MUNDO da sola (x, z, y = altura do chão ali), ry = pra onde aponta (rad, mundo), calc = calcanhar levantado (rad; gira na ponta do pé), k = mistura
  C.pe = (s, q, k = 1) => { if (k <= 0) return C; const p = PE[s], qy = Q().setFromEuler(new THREE.Euler(q.calc ?? 0, 0, q.rol ?? 0)), yaw = Q().setFromEuler(new THREE.Euler(0, q.ry ?? A.obj.rotation.y, 0)), g = q.solto; const toe = p.toe.clone(), ank = v3(q.x, (q.y ?? Y0) + p.y, q.z);
    if (q.calc) { const piv = ank.clone().add(toe.clone().applyQuaternion(yaw)); ank.copy(piv).sub(toe.clone().applyQuaternion(yaw.clone().multiply(qy))); }
    const pol = v3(q.joelho ?? 0, q.jy ?? 0, 1).applyQuaternion(yaw), fo = O('foot.' + s), qa = fo.getWorldQuaternion(Q()); V4.ik2(A, 'thigh.' + s, 'shin.' + s, 'foot.' + s, ank, pol.toArray(), k);
    const qw = q.parede ? q.parede.clone().multiply(p.q) : yaw.clone().multiply(qy).multiply(p.q); if (g) qw.slerp(qa, g); const pq = fo.parent.getWorldQuaternion(Q()).invert(), alvo = pq.multiply(qw); fo.quaternion.slerp(alvo, k); fo.updateWorldMatrix(false, true);
    if (q.calc && !g) { const tq = O('toe.' + s); C.gira('toe.' + s, [-(q.calc) * .9, 0, 0], k); } at(); return C; };
  C.pes = (ab = .1, k = 1, o2 = {}) => { for (const s of ['L', 'R']) { const sg = s === 'L' ? 1 : -1, w = C.no(sg * ab, 0, o2['z' + s] ?? 0); C.pe(s, { x: w.x, z: w.z, ry: A.obj.rotation.y + sg * (o2.abre ?? .14) }, k); } return C; };
  // mão: IK simples até o pulso (ponto no mundo); com dedos/indice usa a pegada orientada
  C.mao = (s, p, q = {}, k = 1) => { if (k <= 0) return C; const pol = q.polo ?? [s === 'L' ? .6 : -.6, -1, -.3], pw = v3(...pol).applyQuaternion(q.mundo ? Q() : base).toArray(); if (q.dedos) { const D = v3(...q.dedos).applyQuaternion(q.mundo ? Q() : base), I = v3(...q.indice).applyQuaternion(q.mundo ? Q() : base); V4.pegar(A, s, p, D.toArray(), I.toArray(), pw, k, q.fecha ?? .5); } else V4.ik2(A, 'upper_arm.' + s, 'forearm.' + s, 'hand.' + s, p, pw, k); if (q.punho) V4.punho(A, s, q.punho * k); at(); return C; };
  C.ombro = (s, r, k = 1) => { C.gira('shoulder.' + s, r, k); return C; };
  // gravidade no braço solto: pende e balança atrasado em relação ao tronco (k = quanto) — pra braço que não tem o que fazer
  C.pende = (s, t, k = .5, q = {}) => { const sg = s === 'L' ? 1 : -1, u = W('upper_arm.' + s), L = C.braco * .97, a = vento(t * .8 - .2, sg + (q.s ?? 0)); V4.ik2(A, 'upper_arm.' + s, 'forearm.' + s, 'hand.' + s, u.add(C.dir(sg * (.09 + (q.abre ?? 0)) + .02 * a, -L * .965, .07 + .03 * a + (q.z ?? 0))), C.dir(sg * .3, 0, -1).toArray(), k); at(); return C; };
  return C;
}
// ator montado no motor (Igor: T.igor({anim:true})) → mesma interface dos outros
export const doIgor = I => ({ osso: I.corpo.osso, modelo: I.corpo, obj: I.obj, pose: I.corpo.clip, clip: I.corpo.clip, dur: I.corpo.dur, bind: I.corpo.bind, passada: I.corpo.passada });
