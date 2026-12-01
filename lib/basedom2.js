// EP1 · cena 70 v2 — a BASE DO DOM como SALA DE GUERRA (diretor, 30/11: "o Dom não pode falar de costas pros lacaios… ele precisa estar à frente,
// em outro lugar" · "ambiente mais escuro, mais sombrio" · "falta variedade e sentido de guerra; nada repetido").
// Geografia (metros): sala x −5..5, z −4..6, pé-direito 3,2.
//   TELÃO na parede do fundo (z = −4), com o mapa parado em Casmiron. OLIVEIRA e LUAN de pé na frente dele, olhando a tela.
//   MESA DE GUERRA no centro: o mapa de Barloth no tampo, alfinetes e marcadores; duas luminárias baixas por cima.
//   O DOM na outra ponta, num ESTRADO (z 3,2..5,6), sentado na poltrona atrás da mesa dele, DE FRENTE pra sala (pros dois e pro telão).
//   Atrás do Dom, a PAREDE DE MONITORES acesos: a contraluz que recorta a silhueta dele.
//   Laterais: esquerda = ARSENAL (suportes de fuzis, armários, caixas de munição, sacos de areia, cilindros);
//             direita = ESTAÇÃO DE RÁDIO e ARQUIVO (rádio, monitor, quadro de mapas, estantes gastas de 3 tipos, arquivos, capacetes, máscaras).
// Peças: pacote "Low Poly PSX Bunker" (juggypuggy, CC0) · "PSX Shelves" (munchkin-jonesy, versões "Horror") · "Free Low Poly FPS Props"
// (Top Bit Studios, CC0) · mesa de conferência do pacote de escritório. Tudo fora do git (material/modelos/…).
import * as P from './ps1.js';
import * as M from './modelo.js';
import * as E4 from './elenco4.js';
import * as T from './tgp.js';
import { telaCanvas } from './kessinburgh.js';
const { THREE } = P;
const BK = 'material/modelos/itch/minisserie/juggypuggy__low-poly-psx-bunker-pack/PSXPack_SovietBunker_01 _2_/PSXPack_SovietBunker_01/GLB/';
const SH = 'material/modelos/itch/minisserie/munchkin-jonesy__psx-shelves/PSX_ShelvesProps_v2/PSX_ShelvesProps/Horror/Items/';
const TB = 'material/modelos/itch/minisserie/top-bit-studios__free-low-poly-fps-props/Props Pack_1_LPFPS.glb';
const OF = 'material/modelos/office/OFFICE/';
export const GEO = { FUNDO: -4, FRENTE: 6, ESQ: -5, DIR: 5, ALT: 3.2, TELAO: [0, 1.9, -3.96], TW: 3.0, TH: 1.7, MESA: [0, -.1], TOPO: .75,
  OLIVEIRA: [-1.25, -2.75], LUAN: [1.3, -2.8], ESTRADO: .22, DOM: [0, 4.55], MESA_DOM: [0, 3.75] };
const cache = {};
async function carga(f) { if (!cache[f]) cache[f] = M.carregar(f, { texMax: 256 }); return cache[f]; }
async function peca(f) { const m = await carga(f); return m.obj.clone(true); }
async function por(cena, f, x, y, z, ry = 0, esc = 1) { const o = await peca(f); o.position.set(x, y, z); o.rotation.y = ry; o.scale.multiplyScalar(esc); cena.add(o); return o; }
const B = n => BK + n + '.glb';
// uma peça de dentro do arquivo da Top Bit (Cube = caixote, Cylinder = barril, Cube004 = saco de areia)
async function topbit(cena, nome, x, y, z, ry = 0, esc = 1) { const m = await carga(TB); m.obj.updateMatrixWorld(true);
  const src = m.obj.getObjectByName(nome); const o = src.clone(true); const g = new THREE.Group(); g.add(o); o.position.set(0, 0, 0);
  const b = new THREE.Box3().setFromObject(g); o.position.y -= b.min.y; o.position.x -= (b.min.x + b.max.x) / 2; o.position.z -= (b.min.z + b.max.z) / 2;
  g.scale.setScalar(esc); g.position.set(x, y, z); g.rotation.y = ry; cena.add(g); return g; }

const texParede = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#121214'; x.fillRect(0, 0, w, h);                       // concreto escuro
  for (let i = 0; i < 160; i++) { const v = 12 + (r() * 14 | 0); x.fillStyle = `rgb(${v},${v},${v + 2})`; x.fillRect(r() * w | 0, r() * h | 0, 1, 1); }
  x.fillStyle = '#08080a'; x.fillRect(0, 0, w, 1); x.fillRect(0, 0, 1, h); x.fillStyle = '#3a2e12'; x.fillRect(0, 28, w, 1); });   // junta + friso fosco
const texPiso = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#0f0f11'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 140; i++) { const v = 10 + (r() * 12 | 0); x.fillStyle = `rgb(${v},${v},${v + 2})`; x.fillRect(r() * w | 0, r() * h | 0, 1, 1); }
  x.fillStyle = '#060607'; x.fillRect(0, 0, w, 1); x.fillRect(0, 0, 1, h); });

export async function montar(S, o = {}) {
  const cena = S.scene, G = GEO;
  // ── sala
  cena.add(P.caixa(10, .02, 10, P.mat({ mapa: texPiso(), rep: [10, 10] }), { pos: [0, -.01, 1] }));
  const pm = P.mat({ mapa: texParede(), rep: [10, 3] }), pl = P.mat({ mapa: texParede(), rep: [10, 3] });
  cena.add(P.caixa(10, G.ALT, .1, pm, { pos: [0, G.ALT / 2, G.FUNDO - .05] }), P.caixa(10, G.ALT, .1, pm, { pos: [0, G.ALT / 2, G.FRENTE + .05] }));
  cena.add(P.caixa(.1, G.ALT, 10, pl, { pos: [G.ESQ - .05, G.ALT / 2, 1] }), P.caixa(.1, G.ALT, 10, pl, { pos: [G.DIR + .05, G.ALT / 2, 1] }));
  cena.add(P.caixa(10, .05, 10, P.mat({ cor: '#050506' }), { pos: [0, G.ALT, 1] }));
  for (const z of [-2.5, 1.5]) await por(cena, B('SM_Env_PipeRunH_01'), 0, G.ALT - .25, z, 0, 1);                                   // canos no teto
  // ── TELÃO
  const telao = telaCanvas(320, 180);
  cena.add(P.caixa(G.TW + .16, G.TH + .16, .08, P.mat({ cor: '#0a0a0b' }), { pos: [G.TELAO[0], G.TELAO[1], G.TELAO[2] + .02] }));
  const tela = P.malha(new THREE.PlaneGeometry(G.TW, G.TH), P.mat({ mapa: telao.tex, semLuz: true }), { pos: [G.TELAO[0], G.TELAO[1], G.TELAO[2] + .065] }); cena.add(tela);
  // ── MESA DE GUERRA: o mapa no tampo, alfinetes, peças de marcação, régua; 2 luminárias baixas
  const mesa = await por(cena, OF + 'desks/conference_desk.glb', G.MESA[0], 0, G.MESA[1], Math.PI / 2, .85);
  escurecer(mesa, .38);                                                                              // madeira escura (o laranja do pacote gritava no escuro)
  const mapaTex = await M.imagem('material/producao/minisserie/referencia/logo_star_comics.png').then(im => { const t = new THREE.Texture(im); t.needsUpdate = true; t.magFilter = t.minFilter = THREE.NearestFilter; return t; }).catch(() => null);
  if (mapaTex) { const mp = P.malha(new THREE.PlaneGeometry(1.5, 2.0), P.mat({ mapa: mapaTex, cor: '#8c8c7a' }), { pos: [G.MESA[0], G.TOPO + .006, G.MESA[1]], rot: [-Math.PI / 2, 0, Math.PI / 2] }); cena.add(mp); }
  const rp = P.rng(7);
  for (let i = 0; i < 9; i++) { const c = i < 3 ? '#c21a12' : i < 6 ? '#d8b032' : '#2a4a8a', x = (rp() - .5) * 1.2, z = G.MESA[1] + (rp() - .5) * 1.7;
    cena.add(P.cilindro(.006, .006, .06, P.mat({ cor: '#bbb' }), { seg: 4, pos: [x, G.TOPO + .03, z] }), P.esfera(1, P.mat({ cor: c }), { seg: 6, segV: 4, esc: [.014, .014, .014], pos: [x, G.TOPO + .062, z] })); }
  for (const [x, z, c] of [[.25, -.5, '#3d5a2a'], [-.3, .3, '#3d5a2a'], [.1, .55, '#7a1a14']]) cena.add(P.caixa(.05, .03, .08, P.mat({ cor: c }), { pos: [x, G.TOPO + .02, G.MESA[1] + z] }));   // blocos de tropa
  cena.add(P.caixa(.03, .006, .6, P.mat({ cor: '#c8b27a' }), { pos: [.55, G.TOPO + .01, G.MESA[1] - .2], rot: [0, .3, 0] }));            // régua
  await por(cena, B('SM_Prop_Papers_01'), -.6, G.TOPO, G.MESA[1] + 1.4, .4); await por(cena, B('SM_Prop_Mug_01'), .62, G.TOPO, G.MESA[1] + 1.55, 1.1);
  for (const z of [-.9, .9]) await por(cena, B('SM_Prop_LampHanging_01'), 0, G.ALT - .8, G.MESA[1] + z);
  // ── o ESTRADO do Dom, a mesa dele, a poltrona e a PAREDE DE MONITORES atrás
  cena.add(P.caixa(4.0, G.ESTRADO, 2.6, P.mat({ cor: '#17171a' }), { pos: [0, G.ESTRADO / 2, 4.6] }));
  cena.add(P.caixa(4.0, .03, .06, P.mat({ cor: '#4a3a14' }), { pos: [0, G.ESTRADO, 3.3] }));                                       // friso na borda do estrado
  const mesaDom = await por(cena, B('SM_Prop_TableWood_01'), G.MESA_DOM[0], G.ESTRADO, G.MESA_DOM[1] + .15, 0, 1.0); mesaDom.scale.y = 1.23; escurecer(mesaDom, .55);   // mesa de comando ALTA: o tampo (1,18) na altura dos cotovelos dele (braço curto: 20 cm até o cotovelo)
  const cadDom = await por(cena, B('SM_Prop_Armchair_01'), G.DOM[0], G.ESTRADO, G.DOM[1] + .1, Math.PI, 1);
  await por(cena, B('SM_Prop_Papers_01'), -.32, G.ESTRADO + .96, G.MESA_DOM[1] + .1, .2);
  const telas = [];
  const bancada = new THREE.Group(); bancada.position.set(0, G.ESTRADO, 5.75); cena.add(bancada);
  bancada.add(P.caixa(3.6, .9, .45, P.mat({ cor: '#1c2420', semLuz: true }), { pos: [0, .45, 0] }));   // (brilho fraco próprio: o Dom preto se recorta até contra o console)                                                  // console
  for (let i = 0; i < 6; i++) { const lin = i < 4 ? 0 : 1, col = lin ? (i - 4) : i, x = lin ? (col - .5) * 1.25 : [-1.62, -.94, .94, 1.62][col], y = lin ? 1.55 : .92;   // de baixo: SÓ nos lados (atrás do Dom fica o painel aceso → as mãos e o corpo recortados)
    const tl = telaCanvas(64, 48); telas.push(tl);
    bancada.add(P.caixa(.62, .5, .45, P.mat({ cor: '#26302a', semLuz: true }), { pos: [x, y + .25, -.05] }));
    bancada.add(P.malha(new THREE.PlaneGeometry(.5, .38), P.mat({ mapa: tl.tex, semLuz: true }), { pos: [x, y + .26, -.28], rot: [0, Math.PI, 0] })); }
  bancada.add(P.caixa(3.0, .06, .45, P.mat({ cor: '#26302a', semLuz: true }), { pos: [0, 1.52, -.05] }));                                              // prateleira dos monitores de cima
  // o PAINEL TÁTICO aceso atrás dos monitores (vidro com o mapa em linhas verdes, fraco): é a contraluz que RECORTA a silhueta do Dom
  const painel = telaCanvas(192, 96); { const x = painel.x, W = 192, H = 96; const gr = x.createRadialGradient(W / 2, H * .55, 4, W / 2, H * .55, W * .6);
    gr.addColorStop(0, '#2e5a48'); gr.addColorStop(1, '#0a1712'); x.fillStyle = gr; x.fillRect(0, 0, W, H);
    x.strokeStyle = 'rgba(120,220,160,.18)'; for (let g = 0; g < W; g += 12) { x.beginPath(); x.moveTo(g, 0); x.lineTo(g, H); x.stroke(); } for (let g = 0; g < H; g += 12) { x.beginPath(); x.moveTo(0, g); x.lineTo(W, g); x.stroke(); }
    x.strokeStyle = 'rgba(150,240,180,.35)'; x.lineWidth = 2; x.beginPath(); const r = P.rng(3); x.moveTo(30, 60); for (let k = 0; k < 14; k++) x.lineTo(30 + k * 10, 60 - 30 * Math.sin(k * .5) * (.6 + .4 * r())); x.stroke();
    for (let y = 0; y < H; y += 2) { x.fillStyle = 'rgba(0,0,0,.25)'; x.fillRect(0, y, W, 1); } painel.tex.needsUpdate = true; }
  bancada.add(P.malha(new THREE.PlaneGeometry(3.9, 2.3), P.mat({ mapa: painel.tex, semLuz: true }), { pos: [0, 1.3, .2], rot: [0, Math.PI, 0] }));
  // ── ARSENAL (parede esquerda)
  // suportes na parede (1,3 × 0,5 × 0,13 m, a frente pra sala) com as armas DEITADAS na frente deles (antes ficavam atrás, escondidas)
  for (const [z, armas] of [[-2.2, ['SM_Prop_RifleBolt_01', 'SM_Prop_RifleBolt_01']], [-.6, ['SM_Prop_RifleBolt_01', 'SM_Prop_SMG_01']]]) {
    await por(cena, B('SM_Prop_WeaponRack_01'), G.ESQ + .05, 1.0, z, Math.PI / 2, 1.3);
    for (const [k, a] of armas.entries()) await por(cena, B(a), G.ESQ + .05 + .17 + .03, 1.0 + .12 + k * .3, z + (a === 'SM_Prop_SMG_01' ? .25 : 0), Math.PI / 2); }
  for (const z of [1.0, 1.65]) await por(cena, B('SM_Prop_LockerMetal_01'), G.ESQ + .3, 0, z, Math.PI / 2);
  await por(cena, B('SM_Prop_CrateAmmo_01'), -4.3, 0, 2.7, .3); await por(cena, B('SM_Prop_CrateAmmo_01'), -4.35, .38, 2.72, -.2);
  await por(cena, B('SM_Prop_AmmoCan_01'), -3.85, 0, 2.55, 1.1); await por(cena, B('SM_Prop_Footlocker_01'), -4.4, 0, 3.6, Math.PI / 2);
  await por(cena, B('SM_Prop_GasCylinder_01'), -4.75, 0, -3.6); await por(cena, B('SM_Prop_GasCylinder_01'), -4.5, 0, -3.7, 1);
  await topbit(cena, 'Cube004', -4.3, 0, 4.9, .2, .45); await topbit(cena, 'Cube004', -4.3, .3, 4.9, -.1, .45); await topbit(cena, 'Cube004', -3.7, 0, 5.2, 1.5, .45);   // sacos de areia
  await topbit(cena, 'Cube', 4.3, 0, 4.9, .4, .42); await topbit(cena, 'Cube', 4.35, .84, 4.95, .1, .32); await topbit(cena, 'Cylinder', 3.6, 0, 5.3, 0, .45);           // caixote e barril
  await por(cena, B('SM_Prop_FireExtinguisher_01'), -4.9, .9, 3.2, Math.PI / 2);
  // ── ESTAÇÃO DE RÁDIO e ARQUIVO (parede direita)
  await por(cena, B('SM_Prop_TableWood_01'), G.DIR - .45, 0, -1.9, -Math.PI / 2);
  await por(cena, B('SM_Prop_Radio_01'), G.DIR - .4, .78, -2.2, -Math.PI / 2 + .2); await por(cena, B('SM_Prop_Papers_01'), G.DIR - .5, .78, -1.6, .5);
  await por(cena, B('SM_Prop_Chair_01'), G.DIR - 1.05, 0, -1.9, -Math.PI / 2 - .4);
  await por(cena, B('SM_Env_MapBoard_01'), G.DIR - .07, 1.35, -.4, -Math.PI / 2, 1.7);
  await por(cena, SH + 'Bookcase_Tall.glb', G.DIR - .28, 0, .9, -Math.PI / 2); await por(cena, SH + 'LibraryBay.glb', G.DIR - .28, 0, 1.85, -Math.PI / 2);
  await por(cena, SH + 'Bookcase_Short.glb', G.DIR - .28, 0, 2.75, -Math.PI / 2); await por(cena, SH + 'BookPile.glb', G.DIR - .45, 0, 3.4, 2.2);
  await por(cena, B('SM_Prop_FileCabinet_01'), 3.6, 0, -3.65); await por(cena, B('SM_Prop_ShelfMetal_01'), -3.4, 0, -3.7);
  await por(cena, B('SM_Prop_Helmet_01'), -3.5, .55, -3.7, .4); await por(cena, B('SM_Prop_GasMask_01'), -3.2, .55, -3.7, -.3); await por(cena, B('SM_Prop_CartridgeBox_01'), -3.4, 1.05, -3.7, .1);
  await por(cena, B('SM_Prop_FirstAidBox_01'), -3.25, 1.05, -3.72, -.2); await por(cena, B('SM_Prop_Toolbox_01'), -3.45, .05, -3.7, .2);
  // ── os personagens (o Dom: SILHUETA INTEIRA — corpo, braços e mãos pretos; só os olhos vermelhos)
  const Dom = await E4.ator(o.dom || 'dom'); cena.add(Dom.obj); T.poses(Dom.modelo); const DD = await T.acessoriosDom(Dom, { bastao: false });
  const Ol = await E4.ator(o.oliveira || 'oliveira'), Lu = await E4.ator(o.luan || 'luan'); cena.add(Ol.obj, Lu.obj); T.poses(Ol.modelo); T.poses(Lu.modelo);
  silhuetaTotal(Dom, DD);
  return { cena, telao, tela, telas, mesa, mesaDom, cadDom, Dom, DD, Ol, Lu };
}

// escurece as malhas de um objeto (multiplica a cor; o material é clonado, mas os uniformes de luz continuam compartilhados)
export function escurecer(obj, k) { obj.traverse(m => { if (!m.isMesh || !m.material?.uniforms) return; const u = Object.assign({}, m.material.uniforms); u.uCor = { value: u.uCor.value.clone().multiplyScalar(k) };
  const n = m.material.clone(); n.uniforms = u; for (const key of Object.keys(m.material.uniforms)) if (key !== 'uCor') n.uniforms[key] = m.material.uniforms[key]; m.material = n; }); }
// CONTRALUZ: um FIO de luz fraca (a cor dos monitores atrás dele) contornando a silhueta — ele continua PRETO, mas o contorno desenha os braços e
// as mãos mesmo por cima do corpo (casca invertida: a mesma malha um pouco maior, só as faces de trás, na cor da luz)
export function contraluz(Dom, DD = {}, cor = '#1f3b32', mm = .003) {
  const lista = []; Dom.obj.traverse(m => { if (m.isMesh && /^(arms|dom_bracadeira)/.test(m.name)) lista.push(m); });   // SÓ braços e mãos (o corpo fica silhueta pura)
  for (const m of lista) { m.updateWorldMatrix(true, false); const esc = m.getWorldScale(new THREE.Vector3()).x || 1;
    const mat = P.mat({ cor, semLuz: true, lados: THREE.BackSide, inflar: mm / esc });
    const h = m.isSkinnedMesh ? new THREE.SkinnedMesh(m.geometry, mat) : new THREE.Mesh(m.geometry, mat);
    if (m.isSkinnedMesh) h.bind(m.skeleton, m.bindMatrix);
    h.position.copy(m.position); h.quaternion.copy(m.quaternion); h.scale.copy(m.scale); h.frustumCulled = false; m.parent.add(h); }
}
export function silhuetaTotal(Dom, DD = {}) {
  const preto = P.mat({ cor: '#030304' });
  Dom.obj.traverse(m => { if (m.isMesh) m.material = preto; });
  for (const v of Object.values(DD)) { const o = v?.isObject3D ? v : v?.obj?.isObject3D ? v.obj : v?.malha?.isObject3D ? v.malha : null; o?.traverse(m => { if (m.isMesh) m.material = preto; }); }
  contraluz(Dom, DD);
  const olhoM = P.mat({ cor: '#ff1a10', semLuz: true }), olhos = new THREE.Group();
  for (const s of [-1, 1]) olhos.add(P.esfera(1, olhoM, { seg: 6, segV: 4, esc: [.02, .011, .006], pos: [s * .05, 0, 0] }));
  const miolo = P.esfera(1, preto, { seg: 10, segV: 8, esc: [.15, .17, .15] });
  Dom.obj.parent?.add(olhos, miolo); Dom.olhos = olhos; Dom.miolo = miolo; return olhos;
}

// ── AURA DO DOM (cena 71, aprovada pelo diretor; agora reutilizável — 67 v7, 01/12): a SILHUETA preta já feita (silhuetaTotal) +
//   olhos/miolo PRESOS no osso da cabeça (acompanham pose e aceno), CONTORNO amarelo-alaranjado (casca invertida em todas as malhas),
//   HALO quente atrás e FAÍSCAS miúdas saindo do corpo e subindo. Chamar DEPOIS de silhuetaTotal(Dom, DD) e com o Dom já posto na cena.
//   const AU = auraDom(Dom, cena, { ry });  …  a cada quadro, depois de posar: AU.atualizar(t, k, brilhoOlhos)   (k 0–1 = força da aura)
export function auraDom(Dom, cena, o = {}) {
  const v3 = (x, y, z) => new THREE.Vector3(x, y, z), ry = o.ry ?? Dom.obj.rotation.y, F0 = v3(Math.sin(ry), 0, Math.cos(ry));
  const W = n => Dom.osso(n).getWorldPosition(v3(0, 0, 0));
  Dom.obj.updateMatrixWorld(true);
  { const hd = W('spine.005'), cab = Dom.osso('spine.005');
    Dom.olhos.position.copy(hd).addScaledVector(F0, .33).add(v3(0, .12, 0)); Dom.olhos.rotation.set(0, ry, 0); Dom.miolo.position.copy(hd).addScaledVector(F0, .02).add(v3(0, .1, 0));
    cena.add(Dom.olhos); cena.add(Dom.miolo); cab.attach(Dom.olhos); cab.attach(Dom.miolo); }
  const contornoM = P.mat({ cor: '#000000', semLuz: true, lados: THREE.BackSide, inflar: 0 }), contorno = [];
  { const lista = []; Dom.obj.traverse(m => { if (m.isMesh && m !== Dom.miolo && !Dom.olhos.children.includes(m)) lista.push(m); });
    for (const m of lista) { m.updateWorldMatrix(true, false); const esc = m.getWorldScale(v3(0, 0, 0)).x || 1, mat = contornoM.clone(); mat.uniforms = { ...contornoM.uniforms, uInflar: { value: (o.espessura ?? .007) / esc } };
      const h = m.isSkinnedMesh ? new THREE.SkinnedMesh(m.geometry, mat) : new THREE.Mesh(m.geometry, mat); if (m.isSkinnedMesh) h.bind(m.skeleton, m.bindMatrix);
      h.position.copy(m.position); h.quaternion.copy(m.quaternion); h.scale.copy(m.scale); h.frustumCulled = false; m.parent.add(h); contorno.push(h); } }
  const haloM = P.mat({ mapa: P.textura(32, 32, (x, w, h) => { const g = x.createRadialGradient(w / 2, h / 2, 1, w / 2, h / 2, w / 2); g.addColorStop(0, '#ffc060'); g.addColorStop(.4, '#c06010'); g.addColorStop(1, '#000000'); x.fillStyle = g; x.fillRect(0, 0, w, h); }), semLuz: true, aditivo: true, cor: '#000' });
  const halo = P.malha(new THREE.PlaneGeometry(2.4, 3.4), haloM); halo.rotation.y = ry; cena.add(halo);
  const NP = o.particulas ?? 380, pGeo = new THREE.BufferGeometry(), pPos = new Float32Array(NP * 3), pCor = new Float32Array(NP * 3);
  pGeo.setAttribute('position', new THREE.BufferAttribute(pPos, 3)); pGeo.setAttribute('color', new THREE.BufferAttribute(pCor, 3));
  const faiscas = new THREE.Points(pGeo, new THREE.PointsMaterial({ size: o.tamFaisca ?? .03, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, sizeAttenuation: true }));
  faiscas.frustumCulled = false; faiscas.renderOrder = 12; cena.add(faiscas);
  const OSSOS = ['spine', 'spine.001', 'spine.002', 'spine.003', 'spine.004', 'spine.005', 'upper_arm.L', 'upper_arm.R', 'forearm.L', 'forearm.R', 'hand.L', 'hand.R', 'thigh.L', 'thigh.R', 'shin.L', 'shin.R'].filter(n => Dom.osso(n));
  const hsh = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  return { contorno, halo, faiscas,
    atualizar(t, k = 1, brilho = 1) {
      const vis = Dom.obj.visible; Dom.obj.updateMatrixWorld(true);
      const kk = k * (.85 + .15 * Math.sin(t * 7.1)); contornoM.uniforms.uCor.value.setRGB(kk, .62 * kk, .16 * kk); for (const h of contorno) h.visible = vis;
      const c = W('spine.003'); halo.position.copy(c).addScaledVector(F0, -.4); halo.visible = vis; haloM.uniforms.uCor.value.setScalar(.75 * k * (.9 + .1 * Math.sin(t * 3.7)));
      Dom.olhos.visible = vis && brilho > .02; Dom.miolo.visible = vis; Dom.olhos.children.forEach(m => m.material.uniforms.uCor.value.setRGB(brilho, .1 * brilho, .05 * brilho));
      faiscas.visible = vis && k > .01; if (!faiscas.visible) return;
      const ossos = OSSOS.map(W);
      for (let i = 0; i < NP; i++) { const L = 1.1 + 1.3 * hsh(i), fase = hsh(i + 900) * L, cc = Math.floor((t + fase) / L), u = ((t + fase) % L) / L, sd = i * 131 + cc * 977;
        const b = ossos[Math.floor(hsh(sd) * ossos.length)], ox = (hsh(sd + 1) - .5) * .22, oy = (hsh(sd + 2) - .5) * .2, oz = (hsh(sd + 3) - .5) * .22, sob = .35 + .5 * hsh(sd + 4), lat = (hsh(sd + 5) - .5) * .5;
        const tt = u * L; pPos[i * 3] = b.x + ox * (1 + tt * 1.5) + lat * tt + .05 * Math.sin(tt * 6 + i); pPos[i * 3 + 1] = b.y + oy + sob * tt; pPos[i * 3 + 2] = b.z + oz * (1 + tt * 1.5) + .05 * Math.cos(tt * 5 + i);
        const e = k * Math.pow(1 - u, 1.4) * Math.min(1, u * 10) * (.7 + .3 * Math.sin(t * 23 + i)), f = 1 - u;
        pCor[i * 3] = e; pCor[i * 3 + 1] = e * (.25 + .55 * f); pCor[i * 3 + 2] = e * .12 * f; }
      pGeo.attributes.position.needsUpdate = true; pGeo.attributes.color.needsUpdate = true; } };
}
