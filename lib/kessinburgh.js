// EP1 · cena 69 — a BASE DE KESSINBURGH (renegados anti-caos: Dod, Corsa, Zangão, Entrada). Bunker subterrâneo + base militar.
// Cenário: "Low Poly PSX Bunker Pack" (juggypuggy, CC0 — material/producao/minisserie/ASSETS.md), em escala real (metros).
// Geografia (metros, mundo): sala 12 × 8 × 2,6. Parede do FUNDO em z = −4 (TELÃO no centro), esquerda x = −6, direita x = +6, frente z = +4.
//   DOD: estação meteorológica na parede ESQUERDA, sentado em (−4,55; −1,3) de frente pra parede (−x).
//   CORSA: computador na parede DIREITA, sentado em (4,5; −1,2) de frente pra parede (+x).
//   ZANGÃO e ENTRADA: no meio, sentados frente a frente em volta de um caixote com enlatados: Zangão (−0,8; 0,9), Entrada (0,8; 0,9).
import * as P from './ps1.js';
import * as M from './modelo.js';
import * as T from './tgp.js';
import * as E4 from './elenco4.js';
const { THREE } = P;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
export const BK = 'material/modelos/itch/minisserie/juggypuggy__low-poly-psx-bunker-pack/PSXPack_SovietBunker_01 _2_/PSXPack_SovietBunker_01/GLB/';
export const GEO = {
  FUNDO: -4, ESQ: -6, DIR: 6, FRENTE: 4, ALT: 2.6,
  TELAO: [0, 1.55, -3.9], DOD: [-4.55, -1.3], CORSA: [4.43, -1.2], ZANGAO: [-1.15, .9], ENTRADA: [1.17, .9],   /* 30/11: Corsa pra trás (joelhos atravessavam a mesa); Entrada/Zangão longe do caixote */ CAIXOTE: [0, .9],
  // v5: a MESA (centro) e as cadeiras nas pontas, frente a frente (um pouco viradas pra câmera da frente)
  MESA: [0, .9], ZANGAO5: [-1.0, .92], RYZ5: Math.PI / 2 - .22, ENTRADA5: [1.0, .88], RYE5: -Math.PI / 2 + .22,
};
const cache = {};
async function peca(nome) { if (!cache[nome]) cache[nome] = M.carregar(BK + nome + '.glb', { texMax: 256 }); const m = await cache[nome]; return m.obj.clone(true); }
async function por(cena, nome, x, y, z, ry = 0, esc = 1) { const o = await peca(nome); o.position.set(x, y, z); o.rotation.y = ry; o.scale.multiplyScalar(esc); cena.add(o); return o; }

// a tela de um monitor: canvas → textura (pixelada)
export function telaCanvas(w, h) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const x = cv.getContext('2d');
  const tex = new THREE.CanvasTexture(cv); tex.magFilter = tex.minFilter = THREE.NearestFilter; tex.generateMipmaps = false; tex.colorSpace = THREE.NoColorSpace; return { cv, x, tex }; }
// monitor CRT simples (caixa + tela emissiva) virado pra +z local
function crt(cena, tela, larg = .42, alt = .34, prof = .38, cor = '#3c403a') {
  const g = new THREE.Group(); cena.add(g);
  g.add(P.caixa(larg, alt, prof, P.mat({ cor, corVertice: true }), { pos: [0, alt / 2, 0] }));
  g.add(P.caixa(larg * .5, .03, prof * .6, P.mat({ cor: '#2a2d29' }), { pos: [0, .015, 0] }));
  const sc = P.malha(new THREE.PlaneGeometry(larg * .82, alt * .74), P.mat({ mapa: tela.tex, semLuz: true }), { pos: [0, alt * .52, prof / 2 + .002] }); g.add(sc);
  return g;
}

export async function montar(S, o = {}) {   // o.mesa (v5): MESA de refeição no lugar do caixote · o.zangao/o.entrada: versão do modelo
  const cena = S.scene;
  // ── a SALA: piso, teto, paredes de concreto modulares (4 m), canos, cabos, luminárias penduradas
  for (const x of [-4, 0, 4]) for (const z of [-2, 2]) { await por(cena, 'SM_Env_FloorConcrete_01', x, 0, z); await por(cena, 'SM_Env_CeilingConcrete_01', x, GEO.ALT, z); }
  for (const x of [-4, 0, 4]) { await por(cena, 'SM_Env_WallConcrete_01', x, 0, GEO.FUNDO); await por(cena, 'SM_Env_WallConcrete_01', x, 0, GEO.FRENTE, Math.PI); }
  for (const z of [-2, 2]) { await por(cena, 'SM_Env_WallConcrete_01', GEO.ESQ, 0, z, Math.PI / 2); await por(cena, 'SM_Env_WallConcrete_01', GEO.DIR, 0, z, -Math.PI / 2); }
  await por(cena, 'SM_Env_PipeRunH_01', 0, 2.3, -3.75); await por(cena, 'SM_Env_CableRun_01', -2, 2.5, 0); await por(cena, 'SM_Env_CableRun_01', 2.5, 2.5, 0, Math.PI / 2);
  for (const [x, z] of [[-3.5, -1.4], [0, o.mesa ? .9 : .6], [3.5, -1.4], [0, -2.6]]) await por(cena, 'SM_Prop_LampHanging_01', x, GEO.ALT - .43, z);   // v5: a do meio fica SOBRE a mesa
  for (const x of [-5.6, 5.6]) await por(cena, 'SM_Env_PipeRun_01', x, 0, -3.85);
  await por(cena, 'SM_Env_WallVent_01', -2.5, 2.1, -3.93); await por(cena, 'SM_Env_WallVent_01', 2.5, 2.1, -3.93);
  await por(cena, 'SM_Env_FuseBox_01', 5.92, 1.4, 1.5, -Math.PI / 2); await por(cena, 'SM_Env_WallClock_01', -2.2, 2.0, -3.93);
  // porta metálica (entrada da base) na parede da frente-direita · escada de serviço na esquerda
  await por(cena, 'SM_Env_DoorFrame_01', 3.2, 0, 3.92, Math.PI); await por(cena, 'SM_Env_DoorMetal_01', 3.2, 0, 3.9, Math.PI);
  await por(cena, 'SM_Env_LadderMetal_01', -5.92, 0, 2.6, Math.PI / 2);
  // ── BASE MILITAR: sacos de areia, caixotes de munição, armas no rack, armários, mapa, pôster, barris, extintor
  await por(cena, 'SM_Prop_WeaponRack_01', -2.2, .9, -3.9); await por(cena, 'SM_Prop_SMG_01', -2.45, 1.05, -3.84, 0); await por(cena, 'SM_Prop_RifleBolt_01', -2.0, 1.25, -3.84);
  for (const x of [3.0, 3.85]) await por(cena, 'SM_Prop_LockerMetal_01', x, 0, -3.65);
  await por(cena, 'SM_Env_MapBoard_01', 5.93, 1.5, -.1, -Math.PI / 2); await por(cena, 'SM_Env_Poster_01', -5.93, 1.55, .9, Math.PI / 2);
  for (const [x, z, r] of [[-5.3, 3.2, .3], [-4.4, 3.4, 0], [5.3, 2.6, -.4]]) await por(cena, 'SM_Prop_SandbagStack_01', x, 0, z, r);
  await por(cena, 'SM_Prop_SandbagStack_01', -4.85, .5, 3.3, .15);
  for (const [x, z, n] of [[-1.8, -3.45, 'SM_Prop_CrateAmmo_01'], [-1.75, -3.45, 'SM_Prop_CrateAmmo_01'], [1.9, -3.4, 'SM_Prop_CrateWood_01'], [5.4, 3.4, 'SM_Prop_CrateWood_01'], [-5.5, -3.4, 'SM_Prop_BarrelRust_01'], [-4.9, -3.5, 'SM_Prop_BarrelBlue_01'], [5.5, -3.4, 'SM_Prop_GasCylinder_01'], [2.4, 3.5, 'SM_Prop_Footlocker_01'], [-3.0, 3.55, 'SM_Prop_Cot_01'], [-2.2, 3.5, 'SM_Prop_AmmoCan_01']])
    await por(cena, n, x, n === 'SM_Prop_CrateAmmo_01' && x === -1.75 ? .36 : 0, z);
  await por(cena, 'SM_Prop_FireExtinguisher_01', 5.85, 0, 3.2); await por(cena, 'SM_Prop_ShelfMetal_01', -5.75, 0, -2.9, Math.PI / 2);
  await por(cena, 'SM_Prop_CanFood_02', -5.75, 1.06, -2.75); await por(cena, 'SM_Prop_CanFood_03', -5.75, 1.06, -3.0); await por(cena, 'SM_Prop_PreserveJar_01', -5.75, 1.5, -2.85);
  // ── TELÃO no fundo (o ALERTA): moldura + tela de 2,6 × 1,46 m
  const telao = telaCanvas(320, 180);
  const T0 = new THREE.Group(); T0.position.set(...GEO.TELAO); cena.add(T0);
  T0.add(P.caixa(2.78, 1.62, .12, P.mat({ cor: '#1d201c', corVertice: true })));
  T0.add(P.malha(new THREE.PlaneGeometry(2.6, 1.46), P.mat({ mapa: telao.tex, semLuz: true }), { pos: [0, 0, .065] }));
  // ── DOD: ESTAÇÃO METEOROLÓGICA (mesa na parede esquerda, dois monitores verdes, rádio, papéis, caneca)
  const mesaD = await por(cena, 'SM_Prop_TableWood_01', -5.45, 0, -1.3, Math.PI / 2);
  const telaD1 = telaCanvas(128, 96), telaD2 = telaCanvas(128, 96);
  const mD1 = crt(cena, telaD1); mD1.position.set(-5.62, .78, -1.62); mD1.rotation.y = Math.PI / 2;
  const mD2 = crt(cena, telaD2, .36, .3, .34); mD2.position.set(-5.62, .78, -.98); mD2.rotation.y = Math.PI / 2 - .25;
  await por(cena, 'SM_Prop_Radio_01', -5.6, .78, -.55, Math.PI / 2); await por(cena, 'SM_Prop_Mug_01', -5.25, .78, -.72);
  const papD = await por(cena, 'SM_Prop_Papers_01', -5.34, .78, -1.3, Math.PI / 2);   // em cima da mesa (antes sobrava pra fora da borda)
  const cadD = await por(cena, 'SM_Prop_Chair_01', GEO.DOD[0], 0, GEO.DOD[1], -Math.PI / 2);
  // ── CORSA: o COMPUTADOR (mesa na parede direita, monitor, teclado, mouse)
  await por(cena, 'SM_Prop_TableWood_01', 5.35, 0, -1.2, -Math.PI / 2);
  const telaC = telaCanvas(112, 84);
  const mC = crt(cena, telaC, .46, .37, .4, '#c9c2ae'); mC.position.set(5.5, .78, -1.2); mC.rotation.y = -Math.PI / 2;
  const tecl = P.caixa(.14, .025, .42, P.mat({ cor: '#bdb6a2', corVertice: true })); tecl.position.set(5.08, .79, -1.2); cena.add(tecl);
  const mouse = P.caixa(.07, .03, .1, P.mat({ cor: '#cfc8b4', corVertice: true })); mouse.position.set(5.04, .79, -.8); cena.add(mouse);   // v4: 4 cm mais perto da borda (fora do alcance do Corsa)
  await por(cena, 'SM_Prop_CartonBox_01', 5.6, .78, -.45, -Math.PI / 2 + .3); await por(cena, 'SM_Prop_BottleVodka_01', 5.7, .78, -1.75);
  const cadC = await por(cena, 'SM_Prop_Chair_01', GEO.CORSA[0], 0, GEO.CORSA[1], Math.PI / 2);
  let cadZ, cadE, mesa = null;
  if (!o.mesa) {
  // ── ZANGÃO e ENTRADA: cadeiras em volta de um caixote com enlatados (até a v4)
  await por(cena, 'SM_Prop_CrateWood_01', GEO.CAIXOTE[0], 0, GEO.CAIXOTE[1], .2);
  for (const [n, x, z] of [['SM_Prop_CanFood_01', -.12, .85], ['SM_Prop_CanFood_02', .1, .95], ['SM_Prop_CanFood_03', .02, .78]]) await por(cena, n, x, .42, z);
  cadZ = await por(cena, 'SM_Prop_Chair_01', GEO.ZANGAO[0], 0, GEO.ZANGAO[1], Math.PI / 2 - .55);
  cadE = await por(cena, 'SM_Prop_Chair_01', GEO.ENTRADA[0], 0, GEO.ENTRADA[1], -Math.PI / 2 + .55);
  } else {
  // ── v5 (diretor: "uma mesa de verdade pra refeição"): MESA de madeira (1,4 × 0,7, tampo a 0,78) no centro, sob a luminária; o ZANGÃO
  // numa ponta e o ENTRADA na outra, frente a frente. O Zangão fica a ~5 cm da borda (o braço-toco dele não alcança mais longe).
  // Na mesa: pratos de ágata (esmalte branco com borda azul, padrão de campanha), canecas, talheres, chaleira, latas abertas, pão.
  const M5 = GEO.MESA; mesa = await por(cena, 'SM_Prop_TableWood_01', M5[0], 0, M5[1], 0);
  cadZ = await por(cena, 'SM_Prop_Chair_01', GEO.ZANGAO5[0], 0, GEO.ZANGAO5[1], GEO.RYZ5);
  cadE = await por(cena, 'SM_Prop_Chair_01', GEO.ENTRADA5[0], 0, GEO.ENTRADA5[1], GEO.RYE5);
  const Y = .78, esmalte = P.mat({ cor: '#e9e6dc' }), borda = P.mat({ cor: '#25406e' }), feijao = P.mat({ cor: '#6a3a1e' }), pao = P.mat({ cor: '#b07a3c' }), metal = P.mat({ cor: '#b9bcb6' });
  const prato = (x, z, comida) => { const g = new THREE.Group(); g.position.set(x, Y, z); cena.add(g);
    g.add(P.cilindro(.115, .095, .022, borda, { seg: 12, pos: [0, .011, 0] }), P.cilindro(.105, .09, .024, esmalte, { seg: 12, pos: [0, .013, 0] }));
    if (comida === 'feijao') g.add(P.esfera(1, feijao, { seg: 7, segV: 4, esc: [.07, .022, .06], pos: [.01, .026, 0] }));
    if (comida === 'pao') g.add(P.caixa(.11, .045, .06, pao, { pos: [0, .045, 0], rot: [0, .4, 0] }));
    return g; };
  const talher = (x, z, ry) => { const g = new THREE.Group(); g.position.set(x, Y + .004, z); g.rotation.y = ry; cena.add(g);
    g.add(P.caixa(.012, .005, .12, metal, { pos: [0, 0, 0] }), P.caixa(.026, .006, .035, metal, { pos: [0, 0, .07] })); return g; };
  const pE = prato(M5[0] + .5, M5[1] - .02, 'feijao'), pZ = prato(M5[0] - .5, M5[1] + .02, 'pao');
  talher(M5[0] - .5, M5[1] - .2, .2);                                                        // o garfo/colher do Zangão (ele come da lata)
  const caneE = await por(cena, 'SM_Prop_Mug_01', M5[0] + .46, Y, M5[1] + .22, -1.2), caneZ = await por(cena, 'SM_Prop_Mug_01', M5[0] - .42, Y, M5[1] + .24, 2.4);
  await por(cena, 'SM_Prop_Kettle_01', M5[0] + .02, Y, M5[1] + .2, .6);
  for (const [n, x, z] of [['SM_Prop_CanFood_02', -.12, -.18], ['SM_Prop_CanFood_03', .14, -.2], ['SM_Prop_CanFood_01', .02, -.05]]) await por(cena, n, M5[0] + x, Y, M5[1] + z);
  await por(cena, 'SM_Prop_PreserveJar_01', M5[0] - .2, Y, M5[1] + .22);
  const tabua = P.caixa(.22, .02, .13, P.mat({ cor: '#7a5432' }), { pos: [M5[0] - .02, Y + .01, M5[1] + .02] }); cena.add(tabua);
  cena.add(P.caixa(.16, .06, .08, pao, { pos: [M5[0] - .02, Y + .05, M5[1] + .02] }));          // o pão na tábua
  mesa = { obj: mesa, pratoE: pE, pratoZ: pZ, canecaE: caneE, canecaZ: caneZ, topo: Y };
  }
  // ── os QUATRO
  const Dod = await T.dod({ anim: true }); cena.add(Dod.obj);
  const Co = await E4.ator('corsa'), Za = await E4.ator(o.zangao || 'zangao_militar_v3'), En = await E4.ator(o.entrada || 'entrada');
  cena.add(Co.obj, Za.obj, En.obj); for (const A of [Co, Za, En]) T.poses(A.modelo);
  return { cena, telao, telaD1, telaD2, telaC, mouse, papD, Dod, Co, Za, En, mesa, cad: { D: cadD, C: cadC, Z: cadZ, E: cadE }, monitores: { mD1, mD2, mC } };
}
