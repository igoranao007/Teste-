// v2 (01/12, diretor: "parece um bloco — tem que virar uma CASA"): papel de parede, lambri, rodapé, sanca, cortinas, porta, interruptor, lustre;
//   móveis PSX do itch (Swickster: sofá, mesa de centro, tapete, abajures, relógio de pêndulo, cômoda, aquecedor; Akneeee: planta);
//   a cadeira agora é de ESCRITÓRIO giratória com rodinhas (SillyShrimp, sem crédito obrigatório), vermelha. v1 preservada em lib/casaphantom.js.
// EP1 · cena 71 — a CASA DO PHANTOM (fim do episódio). Quarto/escritório de quadrinista à noite: QUENTE (a luminária da mesa), cheio de livros
// e quadrinhos, as capas que ELE fez emolduradas na parede (Star Comics: CATMAN nº 2, OMNIS nº 8, SPACEMAN vol. 6). A parede de trás EXPLODE.
// Inspiração do diretor (01/12): luz de luminária num quarto escuro, gente largada na poltrona com os pés na mesa, estantes, janela de noite — sem copiar.
// Geografia (metros): x −2,5..2,5 · z −2 (JANELA, a mesa embaixo) .. +2 (a parede de TIJOLOS que explode) · pé-direito 2,7.
//   O PHANTOM na cadeira em (0,15; −0,35), inclinada pra trás em duas pernas, os pés na mesa. Lá fora, atrás da parede: o quintal no escuro.
import * as P from './ps1.js';
import * as M from './modelo.js';
const { THREE } = P;
const OF = 'material/modelos/office/OFFICE/', SH = 'material/modelos/itch/minisserie/munchkin-jonesy__psx-shelves/PSX_ShelvesProps_v2/PSX_ShelvesProps/Normal/Items/';
const BK = 'material/modelos/itch/minisserie/juggypuggy__low-poly-psx-bunker-pack/PSXPack_SovietBunker_01 _2_/PSXPack_SovietBunker_01/GLB/';
const R = 'material/producao/minisserie/referencia/', CA = 'material/modelos/itch/minisserie/psx_casa/';
// tinge um modelo (só a cor; os uniformes de luz continuam compartilhados por referência)
const tingir = (o, cor) => o.traverse(m => { if (m.isMesh && m.material?.uniforms) { const n = m.material.clone(); n.uniforms = { ...m.material.uniforms, uCor: { value: new THREE.Color(cor) } }; m.material = n; } });
export const GEO = { ESQ: -2.5, DIR: 2.5, FRENTE: -2, FUNDO: 2, ALT: 2.7, MESA: [0, -1.5], TOPO: .76, CADEIRA: [.15, -.35] };
const cache = {};
async function carga(f) { if (!cache[f]) cache[f] = M.carregar(f, { texMax: 256 }); return cache[f]; }
async function por(cena, f, x, y, z, ry = 0, esc = 1) { const o = (await carga(f)).obj.clone(true); o.position.set(x, y, z); o.rotation.y = ry; o.scale.multiplyScalar(esc); cena.add(o); return o; }
const tex = async f => { const im = await M.imagem(f); const t = new THREE.Texture(im); t.needsUpdate = true; t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; t.colorSpace = THREE.NoColorSpace; return t; };

const texTijolo = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#3a2219'; x.fillRect(0, 0, w, h);
  for (let fy = 0; fy < 4; fy++) for (let fx = -1; fx < 3; fx++) { const v = r() * 18 | 0; x.fillStyle = `rgb(${96 + v},${50 + v / 2},${36 + v / 3})`; x.fillRect(fx * 16 + (fy % 2) * 8 + 1, fy * 8 + 1, 14, 6); }
  for (let i = 0; i < 40; i++) { x.fillStyle = 'rgba(0,0,0,.18)'; x.fillRect(r() * w | 0, r() * h | 0, 1, 1); } });
const texReboco = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#5a4a3a'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 150; i++) { const v = 76 + (r() * 22 | 0); x.fillStyle = `rgb(${v},${v - 14},${v - 28})`; x.fillRect(r() * w | 0, r() * h | 0, 1, 1); } });
const texPiso = () => P.textura(32, 32, (x, w, h, r) => { for (let i = 0; i < 4; i++) { const v = r() * 16 | 0; x.fillStyle = `rgb(${86 + v},${54 + v / 2},${30})`; x.fillRect(0, i * 8, w, 8);
  x.fillStyle = '#2a170c'; x.fillRect(0, i * 8, w, 1); x.fillRect((r() * w) | 0, i * 8, 1, 8); }
  for (let k = 0; k < 60; k++) { x.fillStyle = 'rgba(40,20,8,.25)'; x.fillRect(r() * w | 0, r() * h | 0, 2, 1); } });
const texPapel = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#4b3b25'; x.fillRect(0, 0, w, h);          // PAPEL DE PAREDE: listras e um florão miúdo, gasto
  for (let i = 0; i < 4; i++) { x.fillStyle = '#58452b'; x.fillRect(i * 8, 0, 3, h); x.fillStyle = '#3f311f'; x.fillRect(i * 8 + 3, 0, 1, h); }
  for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) { x.fillStyle = '#6a5434'; const cx = i * 8 + 5.5, cy = j * 8 + (i % 2) * 4 + 2; x.fillRect(cx, cy, 1, 3); x.fillRect(cx - 1, cy + 1, 3, 1); }
  for (let i = 0; i < 70; i++) { x.fillStyle = 'rgba(20,12,4,.22)'; x.fillRect(r() * w | 0, r() * h | 0, 1, 1 + (r() * 2 | 0)); } });
const texLambri = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#3a2213'; x.fillRect(0, 0, w, h);              // LAMBRI de madeira (painéis com moldura)
  for (let i = 0; i < 2; i++) { x.fillStyle = '#2a170b'; x.fillRect(i * 16, 0, 1, h); x.fillStyle = '#4a2c18'; x.fillRect(i * 16 + 3, 4, 10, h - 8); x.fillStyle = '#2e1a0c'; x.strokeStyle = '#2a170b'; x.strokeRect(i * 16 + 3.5, 4.5, 9, h - 9); }
  for (let i = 0; i < 50; i++) { x.fillStyle = 'rgba(15,8,2,.3)'; x.fillRect(r() * w | 0, r() * h | 0, 1, 2 + (r() * 3 | 0)); } });
const texCortina = () => P.textura(16, 32, (x, w, h) => { for (let i = 0; i < w; i++) { const k = .55 + .45 * Math.sin(i / w * Math.PI * 4) ** 2; x.fillStyle = `rgb(${92 * k | 0},${22 * k | 0},${24 * k | 0})`; x.fillRect(i, 0, 1, h); } });
const texForro = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#2c2016'; x.fillRect(0, 0, w, h); for (let i = 0; i < 4; i++) { x.fillStyle = '#1e150d'; x.fillRect(0, i * 8, w, 1); }
  for (let i = 0; i < 60; i++) { x.fillStyle = 'rgba(70,56,40,.4)'; x.fillRect(r() * w | 0, r() * h | 0, 1, 1); } });
const texNoite = () => P.textura(64, 64, (x, w, h, r) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0b1424'); g.addColorStop(1, '#1d2c40'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.fillStyle = '#dfe6f2'; x.beginPath(); x.arc(46, 14, 5, 0, 7); x.fill();
  for (let i = 0; i < 25; i++) { x.fillStyle = 'rgba(220,230,255,.6)'; x.fillRect(r() * w | 0, r() * 30 | 0, 1, 1); }
  x.fillStyle = '#050a10'; for (let k = 0; k < 9; k++) { const bx = k * 8 - 2 + r() * 4, hh = 18 + r() * 14; x.beginPath(); x.moveTo(bx, h); x.lineTo(bx + 5, h - hh); x.lineTo(bx + 10, h); x.fill(); } }, { niveis: 0 });

export async function montar(S) {
  const cena = S.scene, G = GEO;
  // ── piso, teto, paredes (a do FUNDO é de tijolos soltos: explode)
  cena.add(P.caixa(5, .02, 4, P.mat({ mapa: texPiso(), rep: [5, 6] }), { pos: [0, -.01, 0] }));
  cena.add(P.caixa(5, .04, 4, P.mat({ mapa: texForro(), rep: [4, 4] }), { pos: [0, G.ALT, 0] }));
  const reb = P.mat({ mapa: texPapel(), rep: [7, 4] });
  cena.add(P.caixa(.1, G.ALT, 4, reb, { pos: [G.ESQ - .05, G.ALT / 2, 0] }), P.caixa(.1, G.ALT, 4, reb, { pos: [G.DIR + .05, G.ALT / 2, 0] }));
  // parede da FRENTE com a JANELA (1,4 × 1,1, peitoril a 0,95)
  const jx = 0, jy = 1.5, jw = 1.4, jh = 1.1;
  for (const [w, h, x, y] of [[(5 - jw) / 2, G.ALT, -(jw / 2 + (5 - jw) / 4), G.ALT / 2], [(5 - jw) / 2, G.ALT, jw / 2 + (5 - jw) / 4, G.ALT / 2], [jw, jy - jh / 2, 0, (jy - jh / 2) / 2], [jw, G.ALT - jy - jh / 2, 0, jy + jh / 2 + (G.ALT - jy - jh / 2) / 2]])
    cena.add(P.caixa(w, h, .12, reb, { pos: [x, y, G.FRENTE - .06] }));
  cena.add(P.malha(new THREE.PlaneGeometry(jw + .4, jh + .3), P.mat({ mapa: texNoite(), semLuz: true }), { pos: [jx, jy, G.FRENTE - .6] }));
  const mad = P.mat({ cor: '#3b2414' });
  for (const [w, h, x, y] of [[jw + .08, .06, 0, jy + jh / 2], [jw + .08, .08, 0, jy - jh / 2], [.06, jh, -jw / 2, jy], [.06, jh, jw / 2, jy], [.04, jh, 0, jy], [jw, .04, 0, jy]]) cena.add(P.caixa(w, h, .1, mad, { pos: [x, y, G.FRENTE + .01] }));
  // LAMBRI (até 0,95 m), a régua por cima, RODAPÉ e SANCA — nas duas laterais e na frente (menos o vão da janela)
  { const lam = P.mat({ mapa: texLambri(), rep: [6, 1] }), reg = P.mat({ cor: '#2a1609' }), san = P.mat({ cor: '#6a5a44' });
    for (const s of [-1, 1]) { const x = s < 0 ? G.ESQ + .01 : G.DIR - .01;
      cena.add(P.caixa(.02, .95, 4, lam, { pos: [x, .475, 0] }), P.caixa(.05, .05, 4, reg, { pos: [x - s * .015, .97, 0] }), P.caixa(.04, .12, 4, reg, { pos: [x - s * .01, .06, 0] }), P.caixa(.08, .08, 4, san, { pos: [x - s * .03, G.ALT - .04, 0] })); }
    for (const [w, x] of [[(5 - 1.4) / 2, -(.7 + (5 - 1.4) / 4)], [(5 - 1.4) / 2, .7 + (5 - 1.4) / 4]])
      cena.add(P.caixa(w, .95, .02, lam, { pos: [x, .475, G.FRENTE + .01] }), P.caixa(w, .05, .05, reg, { pos: [x, .97, G.FRENTE + .025] }), P.caixa(w, .12, .04, reg, { pos: [x, .06, G.FRENTE + .02] }));
    cena.add(P.caixa(1.4, .95, .02, lam, { pos: [0, .475, G.FRENTE + .01] }), P.caixa(5, .08, .08, san, { pos: [0, G.ALT - .04, G.FRENTE + .04] }), P.caixa(5, .08, .08, san, { pos: [0, G.ALT - .04, G.FUNDO - .04] })); }
  // CORTINAS (vinho, pregueadas) e a vara, nos dois lados da janela
  { const cort = P.mat({ mapa: texCortina(), rep: [2, 1] });
    for (const s of [-1, 1]) cena.add(P.caixa(.42, 1.6, .04, cort, { pos: [s * .93, 1.68, G.FRENTE + .1] }), P.caixa(.1, .14, .06, cort, { pos: [s * .8, 1.25, G.FRENTE + .11] }));
    cena.add(P.cilindro(.015, .015, 2.3, P.mat({ cor: '#5a4020' }), { pos: [0, 2.5, G.FRENTE + .12], rot: [0, 0, Math.PI / 2] })); }
  // a PORTA (parede esquerda, perto da frente), batente, maçaneta; INTERRUPTOR e TOMADA
  { const por_ = P.mat({ cor: '#4a2a16' }), bat = P.mat({ cor: '#2a1609' });
    cena.add(P.caixa(.04, 2.05, .82, por_, { pos: [G.ESQ + .03, 1.025, -1.5] }), P.caixa(.06, 2.15, .06, bat, { pos: [G.ESQ + .04, 1.075, -1.94] }), P.caixa(.06, 2.15, .06, bat, { pos: [G.ESQ + .04, 1.075, -1.06] }), P.caixa(.06, .07, .94, bat, { pos: [G.ESQ + .04, 2.13, -1.5] }));
    for (const [y, z] of [[1.5, -1.3], [.55, -1.3]]) cena.add(P.caixa(.05, .32, .26, P.mat({ cor: '#3a2010' }), { pos: [G.ESQ + .06, y, z - .05] }), P.caixa(.05, .26, .2, P.mat({ cor: '#3a2010' }), { pos: [G.ESQ + .06, y, z - .32] }));
    cena.add(P.esfera(1, P.mat({ cor: '#c8a040' }), { seg: 6, segV: 4, esc: [.03, .03, .03], pos: [G.ESQ + .1, 1.0, -1.18] }));
    cena.add(P.caixa(.015, .11, .07, P.mat({ cor: '#c8bca0' }), { pos: [G.ESQ + .01, 1.22, -.86] }), P.caixa(.015, .07, .07, P.mat({ cor: '#c8bca0' }), { pos: [G.ESQ + .01, .25, -.86] })); }
  // o LUSTRE (apagado): fio e cúpula no meio do teto
  cena.add(P.cilindro(.006, .006, .3, P.mat({ cor: '#111' }), { pos: [.2, G.ALT - .15, .55] }), P.cilindro(.06, .2, .16, P.mat({ cor: '#5a3a20' }), { pos: [.2, G.ALT - .36, .55] }));
  // parede do FUNDO: TIJOLOS (blocos de 0,5 × 0,3) — os do meio voam na explosão
  const tij = P.mat({ mapa: texTijolo(), rep: [1, 1] }), blocos = [];
  for (let j = 0; j < 9; j++) for (let i = 0; i < 10; i++) { const x = G.ESQ + .25 + i * .5, y = .15 + j * .3;
    const b = P.caixa(.5, .3, .18, tij, { pos: [x, y, G.FUNDO + .09] }); cena.add(b); blocos.push({ b, p0: b.position.clone(), r0: b.rotation.clone() }); }
  // lá fora (atrás da parede): o chão do quintal e um muro, no escuro frio
  cena.add(P.caixa(8, .02, 6, P.mat({ cor: '#0e1218' }), { pos: [0, -.02, G.FUNDO + 3.2] }), P.caixa(8, 2.4, .2, P.mat({ cor: '#11161e' }), { pos: [0, 1.2, G.FUNDO + 6] }));
  // ── a MESA de desenho embaixo da janela: luminária ACESA, papéis, canetas, caneca, revistas
  await por(cena, OF + 'desks/desk1_weathered.glb', G.MESA[0], 0, G.MESA[1], Math.PI, .86);
  // a LUMINÁRIA articulada (preta), a cabeça virada pro Phantom; a lâmpada acesa dentro da cúpula (a cabeça fica em z ≈ +0,22, y ≈ 0,33 do modelo)
  const lamp = await por(cena, OF + 'extras/circular_desklamp.glb', -.55, G.TOPO, G.MESA[1] - .1, .8, 1.4);
  lamp.traverse(m => { if (m.isMesh && m.material?.uniforms) { const n = m.material.clone(); n.uniforms = { ...m.material.uniforms, uCor: { value: new THREE.Color('#2b2b2e') } }; m.material = n; } });
  const ry = .8, cab = new THREE.Vector3(-.55 + 1.4 * .22 * Math.sin(ry), G.TOPO + 1.4 * .3, G.MESA[1] - .1 + 1.4 * .22 * Math.cos(ry));
  const lampada = P.esfera(1, P.mat({ cor: '#ffe2b0', semLuz: true }), { seg: 6, segV: 4, esc: [.035, .03, .035], pos: [cab.x, cab.y - .03, cab.z] }); cena.add(lampada);
  const halo = P.malha(new THREE.CircleGeometry(.16, 12), P.mat({ cor: '#7a4a18', semLuz: true, aditivo: true, opac: .55 }), { pos: [cab.x, G.TOPO + .004, cab.z + .05], rot: [-Math.PI / 2, 0, 0] }); cena.add(halo);   // o círculo de luz no tampo
  await por(cena, OF + 'stationary/paper_stack.glb', .1, G.TOPO, G.MESA[1] - .05, .3, 1); await por(cena, OF + 'stationary/pen.glb', .32, G.TOPO + .02, G.MESA[1] + .05, 1.2);
  const caneca = await por(cena, OF + 'extras/mug_alt.glb', .62, G.TOPO, G.MESA[1] - .15, 2.2, 1.1);
  // o QUADRO DE CORTIÇA ao lado da janela, com RASCUNHOS de página (quadros de HQ a lápis) presos com alfinete
  const corti = P.mat({ cor: '#8a6238' }); cena.add(P.caixa(.9, .7, .02, corti, { pos: [1.45, 1.55, G.FRENTE + .02] }));
  const esboco = P.textura(16, 24, (x, w, h, r) => { x.fillStyle = '#e8e2d2'; x.fillRect(0, 0, w, h); x.strokeStyle = '#6a6458';
    for (const [a, b, c, d] of [[1, 1, 14, 9], [1, 11, 6, 22], [8, 11, 14, 22]]) x.strokeRect(a + .5, b + .5, c - a, d - b);
    for (let i = 0; i < 10; i++) { x.fillStyle = '#7a7466'; x.fillRect(2 + r() * 12 | 0, 2 + r() * 20 | 0, 1 + (r() * 3 | 0), 1); } });
  for (const [x, y, rz] of [[1.2, 1.7, .08], [1.45, 1.62, -.05], [1.7, 1.68, .1], [1.3, 1.38, -.08], [1.62, 1.36, .04]]) {
    cena.add(P.malha(new THREE.PlaneGeometry(.16, .23), P.mat({ mapa: esboco }), { pos: [x, y, G.FRENTE + .035], rot: [0, 0, rz] }), P.esfera(1, P.mat({ cor: '#c21a12' }), { seg: 4, segV: 3, esc: [.008, .008, .008], pos: [x, y + .1, G.FRENTE + .04] })); }
  // TAPETE gasto embaixo da cadeira
  cena.add(P.caixa(1.8, .01, 1.3, P.mat({ mapa: P.textura(16, 16, (x, w, h, r) => { x.fillStyle = '#5a1c18'; x.fillRect(0, 0, w, h); x.strokeStyle = '#b08a4a'; x.strokeRect(1.5, 1.5, w - 3, h - 3);
    for (let i = 0; i < 30; i++) { x.fillStyle = r() < .5 ? '#4a1612' : '#6a2620'; x.fillRect(r() * w | 0, r() * h | 0, 1, 1); } }) }), { pos: [.1, .005, -.3] }));
  // ── as CAPAS DELE emolduradas (parede esquerda) e o pôster da STAR COMICS (parede direita)
  const capas = [];
  for (const [i, f] of ['quadrinho_catman.png', 'quadrinho_omnis.png', 'quadrinho_spaceman.png'].entries()) { const t = await tex(R + f), z = -1.1 + i * .85, g = new THREE.Group();
    g.add(P.caixa(.04, .66, .46, P.mat({ cor: '#18100a' }), { pos: [0, 0, 0] }), P.malha(new THREE.PlaneGeometry(.4, .6), P.mat({ mapa: t }), { pos: [.025, 0, 0], rot: [0, Math.PI / 2, 0] }));
    g.position.set(G.ESQ + .03, 1.75, z); g.rotation.z = (i - 1) * .03; cena.add(g); capas.push(g); }
  { const t = await tex(R + 'mapa_ilha_barloth.png'), g = new THREE.Group(); g.add(P.malha(new THREE.PlaneGeometry(.9, .68), P.mat({ mapa: t }), { rot: [0, -Math.PI / 2, 0] })); g.position.set(G.DIR - .02, 1.85, -1.3); cena.add(g); }
  // ── estantes (3 tipos) e livros/quadrinhos no CHÃO
  await por(cena, SH + 'Bookcase_Tall.glb', G.DIR - .25, 0, -.3, -Math.PI / 2, 1.1); await por(cena, SH + 'LibraryBay.glb', G.DIR - .25, 0, .65, -Math.PI / 2, 1.0);
  await por(cena, SH + 'Bookcase_Short.glb', G.ESQ + .3, 0, 1.55, Math.PI / 2, .9); await por(cena, SH + 'WallShelf.glb', G.DIR - .12, 1.25, 1.55, -Math.PI / 2, 1.1);
  const pilha = async (x, z, n, ry) => { for (let k = 0; k < n; k++) await por(cena, SH + 'BookPile.glb', x + (k % 2) * .03, k * .2, z, ry + k * .7, 1); };
  await pilha(-1.7, -1.35, 2, .3); await pilha(1.05, 1.6, 1, 1.1);
  const revistas = await Promise.all(['quadrinho_catman.png', 'quadrinho_omnis.png', 'quadrinho_spaceman.png'].map(f => tex(R + f)));
  const rr = P.rng(71);
  for (const [x, z, n] of [[-1.05, -1.75, 9], [1.25, -1.65, 6], [-1.3, .25, 4], [.75, 1.55, 7], [-.95, 1.5, 5]]) for (let k = 0; k < n; k++) {
    const g = new THREE.Group(); g.add(P.caixa(.18, .008, .27, P.mat({ cor: ['#c8c0a8', '#b8b090', '#d8d0b8'][k % 3] }), { pos: [0, .004, 0] }), P.malha(new THREE.PlaneGeometry(.18, .27), P.mat({ mapa: revistas[(k + n) % 3] }), { pos: [0, .009, 0], rot: [-Math.PI / 2, 0, 0] }));
    g.position.set(x + (rr() - .5) * .05, k * .009, z + (rr() - .5) * .05); g.rotation.y = (rr() - .5) * .6; cena.add(g); }
  // ── a SALA: sofá xadrez na parede esquerda, mesa de centro e tapete, abajur de pé aceso, cômoda com abajur, planta, relógio de pêndulo, aquecedor
  await por(cena, CA + 'Rug.glb', -1.45, .012, .1, Math.PI / 2, .85);
  await por(cena, CA + 'Couch.glb', G.ESQ + .42, 0, .1, Math.PI / 2, 1);
  await por(cena, CA + 'CoffeeTable.glb', -1.35, 0, .1, Math.PI / 2, .62);
  const abajur = await por(cena, CA + 'FloorLamp.glb', G.ESQ + .32, 0, 1.2, .4, 1);
  await por(cena, CA + 'Dresser.glb', -1.55, 0, G.FUNDO - .28, Math.PI, 1);
  const abajur2 = await por(cena, CA + 'TableLamp.glb', -1.75, .9, G.FUNDO - .3, .5, 1);
  await por(cena, CA + 'Planta.glb', G.DIR - .35, 0, G.FRENTE + .32, .7, 1.1);
  const relogio = await por(cena, CA + 'GrandfatherClock.glb', 1.6, 0, G.FUNDO - .3, Math.PI, 1);
  await por(cena, CA + 'Radiator.glb', -1.45, .08, G.FRENTE + .1, 0, 1);
  // as cúpulas ACESAS (luz quente de casa): um brilho em cada abajur
  const cupulas = [];
  for (const [o, y, r] of [[abajur, 1.42, .2], [abajur2, .9 + .38, .13]]) { const b = P.malha(new THREE.SphereGeometry(r, 8, 4), P.mat({ cor: '#ffcf8a', semLuz: true, aditivo: true, opac: .35 }), { pos: [o.position.x, y, o.position.z] }); cena.add(b); cupulas.push(b); }
  // ── a CADEIRA DE ESCRITÓRIO (giratória, rodinhas, vermelha): inclina pra trás pelos rodízios de trás; o assento GIRA no próprio eixo
  const cad = new THREE.Group(); cad.position.set(G.CADEIRA[0], 0, G.CADEIRA[1] + .22); cena.add(cad);
  const gira = new THREE.Group(); gira.position.set(0, 0, -.22); cad.add(gira);
  const cadeira = await por(cena, CA + 'OfficeChair_vermelha.glb', 0, 0, 0, 0, 1); cena.remove(cadeira); gira.add(cadeira);   // a frente do modelo é −z (sem girar, o encosto fica atrás dele); couro recolorido pra vermelho
  const foto = await tex(R + 'porta_retrato_phantom.png'), retrato = new THREE.Group();
  retrato.add(P.caixa(.15, .21, .016, P.mat({ cor: '#2a1a10' })), P.malha(new THREE.PlaneGeometry(.12, .18), P.mat({ mapa: foto }), { pos: [0, 0, .009] }));
  cena.add(retrato);
  return { cena, blocos, lamp, lampada, capas, cad, gira, retrato, relogio, cupulas, caneca };
}
