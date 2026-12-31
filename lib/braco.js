// BRAÇO DE GENTE (31/12, pedido do diretor com foto de referência): braço, antebraço, pulso e dedos com articulação de verdade, por cima do clipe.
//   Antes: antebraço torcido 82° na marra, pulso travado reto, mão espalmada e o braço inteiro aberto pra não encostar no corpo.
//   Agora: parado = pende do ombro, cotovelo levemente dobrado, palma virada pra coxa, dedos soltos · andando = balança contra a perna, dobra mais quando vai pra frente
//          correndo = cotovelo em ~90°, punho fechado, cotovelo puxa pra trás e a mão sobe até o peito · gesto = direção do clipe, com cotovelo, palma e dedos corrigidos
//   Liga por personagem em ELENCO: bracos: true ou { lado: graus a mais longe do corpo (roupa larga), dobra, amp, luva: mão em bloco (base JashiPSX), os quatro dedos dobram juntos }. Quem não tem 'bracos' fica igual ao que era.
import * as P from './ps1.js'; import * as MA from './mao.js';
const { THREE } = P, G = Math.PI / 180, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), Q = () => new THREE.Quaternion(), lerp = (a, b, k) => a + (b - a) * k, cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const TIPO = n => /^(m_)?idle($|_neutral|_relaxed|_alert|_looking|_weight)|^u_Idle_Loop/.test(n) ? 'parado' : /^walk$|^u_Walk_Loop|^m_walk/.test(n) ? 'anda' : /^run$|^u_(Jog|Sprint)|^m_(run|jog)/.test(n) ? 'corre' : 'gesto';
// base ortonormal: d = ao longo do osso, n = lado pra onde o cotovelo dobra
const base = (d, n) => { const y = d.clone().normalize(), z = n.clone().addScaledVector(y, -n.dot(y)).normalize(), x = V().crossVectors(y, z); return Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)); };
export function ligar({ raiz, osso, bind, cfg = {}, dedos = true }) {
  const c = cfg === true ? {} : cfg, LADO = c.lado ?? 0, DOBRA = c.dobra ?? 0, AMP = c.amp ?? 1, B = {}, FASE = {}, A = { obj: raiz, osso, luva: !!c.luva };
  const giro = b => { const q = Q(); for (let n = b; n && n !== raiz; n = n.parent) q.premultiply(n.quaternion); return q; };   // giro do osso visto do personagem
  const pos = b => raiz.worldToLocal(b.getWorldPosition(V()));
  raiz.updateMatrixWorld(true);
  for (const [s, sg] of [['L', 1], ['R', -1]]) {                          // pose de descanso (T): direção de cada osso; cotovelo dobra pra frente (+z)
    const o = ['upper_arm.', 'forearm.', 'hand.'].map(n => osso(n + s)), dd = osso('f_middle.01.' + s); if (o.some(b => !b)) return null; const p = [...o, dd].map(b => b && pos(b)), u = p[1].clone().sub(p[0]), f = p[2].clone().sub(p[1]), h = f.clone();
    B[s] = { sg, o, sh: osso('shoulder.' + s), q0: [u, f, h].map((d, i) => base(d, V(0, 0, 1)).invert().multiply(giro(o[i]))) };
  }
  const tor = osso('spine.003'), tor0 = tor ? giro(tor).invert() : null, coxa = { L: osso('thigh.L'), R: osso('thigh.R') }, perna = { L: osso('shin.L'), R: osso('shin.R') };
  const ang = s => { const d = pos(perna[s]).sub(pos(coxa[s])); return Math.atan2(d.z, -d.y); };
  // fase do passo: em que ponto do clipe a perna DIREITA está mais à frente (o braço esquerdo vai junto com ela)
  function fase(nome, dur, cru) { if (FASE[nome] !== undefined) return FASE[nome]; let a = 0, b = 0; for (let i = 0; i < 24; i++) { cru(nome, dur * i / 24); raiz.updateMatrixWorld(true); const d = ang('R') - ang('L'), w = i / 24 * 2 * Math.PI; a += d * Math.cos(w); b += d * Math.sin(w); } return FASE[nome] = Math.atan2(b, a); }
  // receita → { a: frente(+)/trás, ab: afasta do corpo, c: cotovelo, i: antebraço pra dentro, p: palma pra trás, pu: pulso, f: mão }
  function receita(tipo, s, t, ph) { const L = s === 'L', d = L ? 0 : 1.9;
    if (tipo === 'parado') return { a: (L ? 1 : -2) + 1.0 * Math.sin(t * 1.15 + d), ab: 7 + LADO + .8 * Math.sin(t * 1.5), c: (L ? 17 : 21) + DOBRA + 1.6 * Math.sin(t * .9 + d), i: 14, p: L ? 24 : 18, pu: 6, f: { a: 'solta', b: 'punho', k: L ? .10 : .16 } };
    const w = Math.cos(ph + (L ? 0 : Math.PI)), w2 = Math.cos(ph - .38 + (L ? 0 : Math.PI));      // o antebraço chega um tico depois do braço
    if (tipo === 'anda') return { a: 1 + 19 * AMP * w, ab: 7 + LADO, c: 20 + DOBRA + 13 * AMP * w2, i: 14 + 6 * w, p: 20, pu: 4 - 6 * w2, f: { a: 'solta', b: 'punho', k: .22 } };
    return { a: -14 + 36 * AMP * w, ab: 13 + LADO, c: 94 + 10 * w2, i: 20 + 12 * w, p: 6, pu: 2, f: { a: 'solta', b: 'punho', k: .86 } }; }
  const inv = Q(), escreve = (b, q) => { inv.copy(giro(b.parent)).invert(); b.quaternion.copy(inv.multiply(q)); };
  function monta(s, u, n, cot, dentro, palma, pulso) { const k = B[s], sg = k.sg; n = n.clone().addScaledVector(u, -n.dot(u)).normalize(); const f = u.clone().multiplyScalar(Math.cos(cot)).addScaledVector(n, Math.sin(cot)).normalize();
    if (dentro) f.applyAxisAngle(u, -sg * dentro * Math.sin(cot > .6 ? 1 : cot / .6));
    const nf = u.clone().multiplyScalar(-Math.sin(cot)).addScaledVector(n, Math.cos(cot)), tw = -sg * palma, nh = nf.clone().applyAxisAngle(f, tw), nm = nf.clone().applyAxisAngle(f, tw * .5), h = f.clone(), pal = V().crossVectors(f, nh).multiplyScalar(sg); h.multiplyScalar(Math.cos(pulso)).addScaledVector(pal, Math.sin(pulso));
    return [base(u, n).multiply(k.q0[0]), base(f, nm).multiply(k.q0[1]), base(h, nh).multiply(k.q0[2])]; }
  // depois do clipe já escrito nos ossos. L = [[nome, t, dur, peso], …]
  return function (L, t, cru, refaz) {
    const M = L.filter(x => x[3] > 0).map(([n, tt, dur, w]) => { const tipo = TIPO(n); return { tipo, tt, w, ph: /anda|corre/.test(tipo) ? 2 * Math.PI * tt / dur - (FASE[n] ?? (() => { const f = fase(n, dur, cru); refaz(); return f; })()) : 0 }; });
    raiz.updateMatrixWorld(true); const wg = M.filter(m => m.tipo === 'gesto').reduce((a, m) => a + m.w, 0), R = M.filter(m => m.tipo !== 'gesto'), qT = tor ? giro(tor).multiply(tor0) : Q(), meio = Q().slerp(qT, .55);
    for (const s of ['L', 'R']) { const k = B[s], sg = k.sg; let gs = null, fm = null;
      if (wg > .001) { const p = k.o.map(pos), u = p[1].clone().sub(p[0]).normalize(), f = p[2].clone().sub(p[1]).normalize();          // gesto: aproveita pra onde o clipe aponta
        const cai = cl(-u.y * 1.3 - .25); if (LADO + 5 > 0) { u.applyAxisAngle(V(0, 0, 1), sg * (LADO + 5) * G * cai); f.applyAxisAngle(V(0, 0, 1), sg * (LADO + 5) * G * cai * .6); }
        let cot = Math.acos(cl(u.dot(f), -1, 1)); const n = f.clone().addScaledVector(u, -f.dot(u)), fr = V(-sg * .25, .15, 1).applyQuaternion(qT); fr.addScaledVector(u, -fr.dot(u)).normalize(); const e = cl((cot / G - 8) / 22); n.normalize().multiplyScalar(e).addScaledVector(fr, 1 - e); if (n.lengthSq() < .01) n.copy(fr); cot = Math.max(cot, 12 * G);
        gs = monta(s, u, n, cot, 0, (22 + 20 * cl((cot / G - 40) / 50)) * G, 8 * G); fm = /Punch|attack|soco|fight|combat|Boxing/i.test(L[0][0]) ? 'punho' : A.luva ? { a: 'aberta', b: 'solta', k: .25 } : { a: 'explica', b: 'solta', k: cl(1.3 - cot / G / 60) }; }
      if (R.length) { const S = R.reduce((a, m) => a + m.w, 0), z = {}; for (const m of R) { const r = receita(m.tipo, s, m.tt, m.ph), w = m.w / S; for (const c1 of ['a', 'ab', 'c', 'i', 'p', 'pu']) z[c1] = (z[c1] ?? 0) + r[c1] * w; z.f = z.f ? { a: MA.resolve(z.f), b: r.f, k: w } : r.f; }
        const u = V(sg * Math.sin(z.ab * G), -Math.cos(z.ab * G) * Math.cos(z.a * G), Math.cos(z.ab * G) * Math.sin(z.a * G)).applyQuaternion(meio), n = V(-sg * .10, 0, 1).applyQuaternion(meio), r = monta(s, u, n, z.c * G, z.i * G, z.p * G, z.pu * G);
        gs = gs ? r.map((q, i) => q.slerp(gs[i], wg)) : r; fm = fm ? { a: MA.resolve(z.f), b: MA.resolve(fm), k: wg } : z.f;
        if (k.sh) k.sh.quaternion.slerp(bind(k.sh), .7 * (1 - wg)); }                                                      // ombro solto, sem ficar encolhido
      k.o.forEach((b, i) => escreve(b, gs[i])); if (dedos) MA.posar(A, s, A.luva && wg < .5 && !R.some(m => m.tipo === 'corre') ? { a: 'aberta', b: 'solta', k: .55 } : fm); }
  };
}
