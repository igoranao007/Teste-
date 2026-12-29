// O OLIVEIRA VIVO (crítica do diretor na Parte 2 v2: "parece uma estátua falando ou andando parado").
// Entra DEPOIS da pose da captura (MC.atuar): respiração pesada de máquina e bicho, peso passando de um pé pro outro, o peito que empurra a frase, a cabeça que acompanha com quem fala, e gesto de braço inteiro.
//   OV.atua(CO, t, { voz: 0–1 (volume da fala agora), alvo: ponto pra onde olha, gestos: [[t0, t1, 'L'|'R', 'tipo', alvo?]], voa: 0–1, solto: 0–1 })
import * as P from './ps1.js'; import * as VV from './vivo.js'; import * as MC from './mocap.js';
const { THREE } = P, s = P.suave, sen = Math.sin, v3 = (x, y, z) => new THREE.Vector3(x, y, z), jan = (t, a, b, i = .32, f = .5) => s(a - .02, a + i, t) * (1 - s(b - f, b, t));
// tipo → [mão a partir do ombro (no corpo, em comprimentos de braço), dedos, indicador, polo, fecha]. sg = +1 esquerda, −1 direita
const TIPO = {
  abre: (sg, b) => ({ m: [sg * (.52 + .06 * b), -.30 + .10 * b, .52], dedos: [sg * .35, .15, .9], indice: [-sg * .2, .1, .9], polo: [sg * .7, -.8, -.2], fecha: .12 }),          // palma aberta pro lado: "olha em volta"
  corta: (sg, b) => ({ m: [sg * (.10 + .55 * b), -.18 - .22 * b, .66 - .10 * b], dedos: [sg * .2, -.1, 1], indice: [0, .9, .2], polo: [sg * .9, -.7, -.2], fecha: .08 }),         // a mão corta o ar na horizontal: acabou o assunto
  punho: (sg, b) => ({ m: [sg * .10, -.02 + .16 * b, .50], dedos: [-sg * .2, .7, .5], indice: [-sg * .9, .1, 0], polo: [sg * .9, -.8, -.1], fecha: .85 }),                        // punho fechado na frente do peito
  peito: (sg, b) => ({ m: [-sg * .18, -.30 + .04 * b, .34], dedos: [-sg * 1, .15, -.1], indice: [0, .9, .2], polo: [sg * .9, -.7, .1], fecha: .2 }),
  para: (sg, b) => ({ m: [sg * .02, .06 + .03 * b, .86], dedos: [0, 1, .15], indice: [-sg, .1, 0], polo: [sg * .8, -.8, -.1], fecha: .02 }),                                    // palma na frente: para aí
};
export function voa(CO, t, k, ry) { if (k <= 0) return;   // pernas penduradas do voo (as do trailer): uma dobrada, a outra solta, balançando
  for (const [q, sg, dob] of [['L', 1, .34], ['R', -1, .10]]) { const hp = CO.W('thigh.' + q), a = dob + .06 * sen(t * 1.5 + sg), c = CO.perna * (.985 - dob * .26), p = hp.add(CO.dir(sg * (.05 + .02 * sen(t * 1.1 + sg)), -Math.cos(a * .35) * c, -sen(a) * c * .55)); CO.pe(q, { x: p.x, z: p.z, y: p.y - CO.tornozelo, ry: ry + sg * .15, calc: .85, joelho: sg * .1 }, k); } }
export function atua(CO, t, o = {}) { const f = o.voz ?? 0, k = o.solto ?? 1, ar = o.voa ?? 0;
  const pes = ar > 0 ? [] : ['L', 'R'].map(q => { const b = CO.A.osso('foot.' + q); return [q, b.getWorldPosition(v3()), b.getWorldQuaternion(new THREE.Quaternion())]; });   // o peso muda, o pé não sai do lugar
  CO.quadril([.020 * VV.vento(t * .55, 2) * k, -.008 * Math.abs(VV.vento(t * .5, 6)) * k, .010 * VV.vento(t * .4, 4) * k], [.015 * VV.vento(t * .6, 7), .035 * VV.vento(t * .45, 3) * k, .025 * VV.vento(t * .55, 2) * k]);
  for (const [q, p, r] of pes) { MC.puxa(CO, q, p, 1, 'pe'); const b = CO.A.osso('foot.' + q); b.quaternion.copy(b.parent.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(r)); b.updateWorldMatrix(false, true); }
  CO.respira(t, { forca: 3.4 + 2 * (o.folego ?? 0), f: .30 + .14 * (o.folego ?? 0) });
  CO.tronco([.07 * f + .02 * VV.vento(t * .8, 1), .05 * VV.vento(t * .5, 8) * k + .05 * f * sen(t * 1.9), .03 * f * sen(t * 2.6)]);
  if (o.alvo) CO.olhar(o.alvo, o.olha ?? .8, .28);
  CO.cabeca([-.05 * f + .10 * f * sen(t * 6.1), .07 * VV.vento(t * .6, 9) + .10 * f * sen(t * 2.7), .06 * f * sen(t * 3.6) + .025 * VV.vento(t * .5, 5)]);
  for (const [t0, t1, q, tp] of o.gestos ?? []) { const w = jan(t, t0, t1) * k; if (w <= 0) continue; const sg = q === 'L' ? 1 : -1, bat = s(t0 + .18, t0 + .62, t) * (1 - .35 * s(t0 + .8, t0 + 1.5, t)) + .10 * f * sen(t * 7), g = TIPO[tp](sg, bat), O = CO.W('upper_arm.' + q); CO.tronco([.03 * w, sg * -.07 * w * bat, 0]);
    CO.mao(q, CO.W('upper_arm.' + q).add(CO.dir(...g.m).multiplyScalar(CO.braco)), { dedos: g.dedos, indice: g.indice, polo: g.polo, fecha: g.fecha }, w); } }

// O MESMO corpo vivo pras cenas de conversa (corpo do vivo.js, dentro do pos do K.vive): peso trocando de pé, peito que empurra a frase, ombro e cabeça batendo na sílaba. O pé fica plantado
export function vida(C, t, o = {}) { const k = o.k ?? 1, f = (o.voz ?? 0) * k; if (k <= .01) return; const pes = ['L', 'R'].map(q => { const b = C.A.osso('foot.' + q); return [q, b.getWorldPosition(v3()), b.getWorldQuaternion(new THREE.Quaternion())]; }), w = VV.vento(t * .32, 3), g = VV.vento(t * .5, 7);
  C.quadril([.034 * w * k, -.012 * Math.abs(w) * k, .012 * g * k], [.02 * g * k, .05 * VV.vento(t * .36, 5) * k, .040 * w * k]);
  for (const [q, p, r] of pes) { MC.puxa(C, q, p, 1, 'pe'); const b = C.A.osso('foot.' + q); b.quaternion.copy(b.parent.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(r)); b.updateWorldMatrix(false, true); }
  C.tronco([.09 * f + .025 * g * k, .06 * VV.vento(t * .44, 8) * k + .07 * f * sen(t * 1.9), -.045 * w * k + .04 * f * sen(t * 2.6)]); for (const q of 'LR') C.ombro?.(q, [0, 0, (q === 'L' ? 1 : -1) * .07 * f * (.5 + .5 * sen(t * 4.3))]);
  C.cabeca([.10 * f * sen(t * 6.1) - .04 * f, .06 * VV.vento(t * .6, 9) * k + .09 * f * sen(t * 2.7), .07 * f * sen(t * 3.6) + .03 * w * k]); }
