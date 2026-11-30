// EP1 · cena 70 — a BASE DO DOM ("BASE — LOCAL: ????"). Sala de comando escura e alta, diferente de Kessinburgh (bunker de concreto):
// painéis escuros com frisos DOURADOS (a cor da facção do Dom: Oliveira e Luan também são preto e ouro), MESA DE CONFERÊNCIA longa
// apontando pro TELÃO; o DOM na cabeceira (de costas pro telão → contraluz, silhueta), OLIVEIRA e LUAN de pé, um de cada lado do telão.
// Geografia (metros): sala x −5..5, z −4..5, pé-direito 3,2. Telão na parede do fundo (z = −4), centro (0; 1,9), 3,0 × 1,7.
// Mesa (pacote de escritório, escala .85): 2,2 × 4,2, tampo a .75, eixo longo em z, cabeceira em z = −2,55. Dom em (0; −3,0) olhando +z.
// Peças: pacote "OFFICE" (material/modelos/office, fora do git) + painéis feitos aqui.
import * as P from './ps1.js';
import * as M from './modelo.js';
import * as E4 from './elenco4.js';
import * as T from './tgp.js';
import { telaCanvas } from './kessinburgh.js';
const { THREE } = P;
const OF = 'material/modelos/office/OFFICE/';
export const GEO = { FUNDO: -4, FRENTE: 5, ESQ: -5, DIR: 5, ALT: 3.2, TELAO: [0, 1.9, -3.96], TW: 3.0, TH: 1.7, MESA: [0, -.45], TOPO: .75,
  DOM: [0, -2.88], OLIVEIRA: [-2.15, -3.15], LUAN: [2.05, -3.2] };
const cache = {};
async function peca(f, esc = 1) { if (!cache[f]) cache[f] = M.carregar(OF + f, { texMax: 256 }); const m = await cache[f]; const o = m.obj.clone(true); o.scale.multiplyScalar(esc); return o; }
async function por(cena, f, x, y, z, ry = 0, esc = 1) { const o = await peca(f, esc); o.position.set(x, y, z); o.rotation.y = ry; cena.add(o); return o; }

// painel escuro com friso dourado (textura PSX pequena)
const texPainel = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#16171a'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 90; i++) { x.fillStyle = r() < .5 ? '#1c1d21' : '#121316'; x.fillRect(r() * w | 0, r() * h | 0, 1, 1); }
  x.fillStyle = '#0b0b0d'; x.fillRect(0, 0, w, 1); x.fillRect(0, 0, 1, h);                                                  // junta dos painéis
  x.fillStyle = '#8a6a1c'; x.fillRect(0, 26, w, 1); x.fillStyle = '#5a4512'; x.fillRect(0, 27, w, 1); });                      // friso dourado
const texPiso = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#121214'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 120; i++) { const v = 14 + (r() * 12 | 0); x.fillStyle = `rgb(${v},${v},${v + 3})`; x.fillRect(r() * w | 0, r() * h | 0, 1, 1); }
  x.fillStyle = '#08080a'; x.fillRect(0, 0, w, 1); x.fillRect(0, 0, 1, h); });

export async function montar(S) {
  const cena = S.scene, G = GEO;
  // ── sala: piso polido escuro, paredes de painel com friso dourado, teto preto com uma fileira de luzes fracas
  cena.add(P.caixa(10, .02, 9, P.mat({ mapa: texPiso(), rep: [10, 9] }), { pos: [0, -.01, .5] }));
  const pm = P.mat({ mapa: texPainel(), rep: [10, 3] }), pl = P.mat({ mapa: texPainel(), rep: [9, 3] });
  cena.add(P.caixa(10, G.ALT, .1, pm, { pos: [0, G.ALT / 2, G.FUNDO - .05] }), P.caixa(10, G.ALT, .1, pm, { pos: [0, G.ALT / 2, G.FRENTE + .05] }));
  cena.add(P.caixa(.1, G.ALT, 9, pl, { pos: [G.ESQ - .05, G.ALT / 2, .5] }), P.caixa(.1, G.ALT, 9, pl, { pos: [G.DIR + .05, G.ALT / 2, .5] }));
  cena.add(P.caixa(10, .05, 9, P.mat({ cor: '#060607' }), { pos: [0, G.ALT, .5] }));
  for (const z of [-2.2, .5, 3.2]) cena.add(P.caixa(.9, .03, .12, P.mat({ cor: '#d9c27a', semLuz: true }), { pos: [0, G.ALT - .03, z] }));   // luminárias de teto (fracas)
  // ── o TELÃO (moldura preta com friso dourado) e a tela em canvas
  const telao = telaCanvas(320, 180);
  cena.add(P.caixa(G.TW + .16, G.TH + .16, .08, P.mat({ cor: '#0a0a0b' }), { pos: [G.TELAO[0], G.TELAO[1], G.TELAO[2] + .02] }));
  cena.add(P.caixa(G.TW + .22, .02, .1, P.mat({ cor: '#8a6a1c' }), { pos: [G.TELAO[0], G.TELAO[1] - G.TH / 2 - .1, G.TELAO[2] + .04] }));
  const tela = P.malha(new THREE.PlaneGeometry(G.TW, G.TH), P.mat({ mapa: telao.tex, semLuz: true }), { pos: [G.TELAO[0], G.TELAO[1], G.TELAO[2] + .065] }); cena.add(tela);
  // ── MESA longa (eixo em z), cabeceira perto do telão; a cadeira do Dom; as cadeiras vazias dos lados (a reunião é só com os dois em pé)
  const mesa = await por(cena, 'desks/conference_desk.glb', G.MESA[0], 0, G.MESA[1], Math.PI / 2, .85);
  const cadDom = await por(cena, 'chairs/office_chair_fancy.glb', G.DOM[0], 0, G.DOM[1], Math.PI, .95);   // assento virado pra mesa (o encosto pro telão)
  for (const z of [-1.6, -.3, 1.0]) for (const s of [-1, 1]) await por(cena, 'chairs/office_chair_black.glb', s * 1.45, 0, G.MESA[1] + z + .2, s > 0 ? -Math.PI / 2 : Math.PI / 2, .92);
  // ── na mesa: a LUMINÁRIA de mesa do Dom (a luz quente que só pega os braços dele), pastas, copo
  const lamp = await por(cena, 'extras/square_desklamp.glb', .55, G.TOPO, -2.35, -2.4, 1.1);
  await por(cena, 'stationary/paper_stack.glb', -.45, G.TOPO, -2.25, .3, 1);
  await por(cena, 'extras/glass.glb', .68, G.TOPO, -2.2, 0, 1);   // (v2: fora do eixo das câmeras baixas do Dom — aparecia como uma mancha no meio do plano)
  // ── laterais: estantes com livros e arquivos (poder, arquivo de inteligência)
  // (v2: as estantes vinham VAZIAS) — livros e pastas apoiados em cada prateleira (filhos da estante: giram com ela, não flutuam)
  const rnd = P.rng(70), LIV = ['book_things/books.glb', 'book_things/books_alt.glb', 'book_things/books_alt2.glb', 'book_things/file_binder.glb', 'book_things/file_binder_alt.glb', 'book_things/file_binder_alt2.glb'];
  const encher = async est => { for (const y of [.05, .65, 1.32, 1.88]) { let x = -.92;
    while (x < .7) { const f = LIV[Math.floor(rnd() * LIV.length)], o = await peca(f); const b = new THREE.Box3().setFromObject(o), w = b.max.x - b.min.x;
      if (x + w > .95) break; o.position.set(x - b.min.x, y, 0); est.add(o); x += w + (rnd() < .3 ? .12 + rnd() * .2 : .01); } } };
  for (const z of [-2.6, -.4, 1.8]) for (const [x, ry] of [[G.ESQ + .3, Math.PI / 2], [G.DIR - .3, -Math.PI / 2]]) await encher(await por(cena, 'book_things/book_case_with_back.glb', x, 0, z, ry, .9));
  await por(cena, 'file_cabinets/file_cabinet_large_shelf_fancy.glb', -3.4, 0, -3.65, 0, 1); await por(cena, 'file_cabinets/file_cabinet_large_shelf_fancy.glb', 3.4, 0, -3.65, 0, 1);
  // ── os personagens
  const Dom = await E4.ator('dom'); cena.add(Dom.obj); T.poses(Dom.modelo); const DD = await T.acessoriosDom(Dom, { bastao: false });   // sentado: sem o bastão (mãos livres)
  const Ol = await E4.ator('oliveira'), Lu = await E4.ator('luan'); cena.add(Ol.obj, Lu.obj); T.poses(Ol.modelo); T.poses(Lu.modelo);
  silhueta(Dom, DD);
  return { cena, telao, tela, mesa, cadDom, lamp, Dom, DD, Ol, Lu };
}

// O DOM NÃO É REVELADO (roteiro): o corpo, a cabeça, o chapéu e o cajado viram SILHUETA PRETA; só os BRAÇOS (antebraço e mão) ficam com a
// cor e a luz normais — os braços de cima escurecem aos poucos pelo peso dos ossos. Dois OLHOS VERMELHOS (como na cena 67) acendem quando ele fala.
export function silhueta(Dom, DD = {}) {
  const preto = P.mat({ cor: '#040405' }), BR = /^(forearm|hand|f_|thumb|palm)/;
  const pinta = o => o?.traverse?.(m => { if (m.isMesh) m.material = preto; });                                       // chapéu, véu, capa, capote, rosto: silhueta
  for (const v of Object.values(DD)) { if (v?.isObject3D) pinta(v); else if (v?.obj?.isObject3D) pinta(v.obj); else if (v?.malha?.isObject3D) pinta(v.malha); }
  Dom.obj.traverse(o => {
    if (!o.isMesh) return;
    const braco = /^(arms|dom_bracadeira|dom_linhas_bracos)/.test(o.name);
    if (!braco) { o.material = preto; return; }
    if (!o.isSkinnedMesh) return;
    const g = o.geometry, si = g.attributes.skinIndex, sw = g.attributes.skinWeight, bones = o.skeleton.bones, n = si.count, cor = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { let w = 0; for (let k = 0; k < 4; k++) { const b = bones[si.getComponent(i, k)]; if (b && BR.test(b.name.replace(/\./g, ''))) w += sw.getComponent(i, k); }
      const v = .03 + .97 * Math.min(1, Math.max(0, (w - .15) / .6)); cor[i * 3] = cor[i * 3 + 1] = cor[i * 3 + 2] = v; }
    g.setAttribute('color', new THREE.BufferAttribute(cor, 3));
    const m = o.material.clone(); m.uniforms = Object.assign({}, o.material.uniforms); m.vertexColors = true; m.needsUpdate = true; o.material = m;   // (uniformes de luz continuam compartilhados)
  });
  const olhoM = P.mat({ cor: '#ff1a10', semLuz: true }), olhos = new THREE.Group();
  for (const s of [-1, 1]) olhos.add(P.esfera(1, olhoM, { seg: 6, segV: 4, esc: [.02, .011, .006], pos: [s * .05, 0, 0] }));
  // (v2) as frestas entre a aba, o véu e o corpo deixavam o TELÃO aceso aparecer atrás da cabeça (pareciam dois olhos brancos):
  // um miolo preto dentro da cabeça fecha a silhueta
  const miolo = P.esfera(1, preto, { seg: 10, segV: 8, esc: [.15, .17, .15] }); Dom.miolo = miolo;
  if (Dom.obj.parent) { Dom.obj.parent.add(olhos); Dom.obj.parent.add(miolo); } Dom.olhos = olhos; return olhos;
}
