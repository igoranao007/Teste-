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
const R = 'material/producao/minisserie/referencia/';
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
const texNoite = () => P.textura(64, 64, (x, w, h, r) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0b1424'); g.addColorStop(1, '#1d2c40'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.fillStyle = '#dfe6f2'; x.beginPath(); x.arc(46, 14, 5, 0, 7); x.fill();
  for (let i = 0; i < 25; i++) { x.fillStyle = 'rgba(220,230,255,.6)'; x.fillRect(r() * w | 0, r() * 30 | 0, 1, 1); }
  x.fillStyle = '#050a10'; for (let k = 0; k < 9; k++) { const bx = k * 8 - 2 + r() * 4, hh = 18 + r() * 14; x.beginPath(); x.moveTo(bx, h); x.lineTo(bx + 5, h - hh); x.lineTo(bx + 10, h); x.fill(); } }, { niveis: 0 });

export async function montar(S) {
  const cena = S.scene, G = GEO;
  // ── piso, teto, paredes (a do FUNDO é de tijolos soltos: explode)
  cena.add(P.caixa(5, .02, 4, P.mat({ mapa: texPiso(), rep: [5, 6] }), { pos: [0, -.01, 0] }));
  cena.add(P.caixa(5, .04, 4, P.mat({ cor: '#20150e' }), { pos: [0, G.ALT, 0] }));
  const reb = P.mat({ mapa: texReboco(), rep: [5, 3] });
  cena.add(P.caixa(.1, G.ALT, 4, reb, { pos: [G.ESQ - .05, G.ALT / 2, 0] }), P.caixa(.1, G.ALT, 4, reb, { pos: [G.DIR + .05, G.ALT / 2, 0] }));
  // parede da FRENTE com a JANELA (1,4 × 1,1, peitoril a 0,95)
  const jx = 0, jy = 1.5, jw = 1.4, jh = 1.1;
  for (const [w, h, x, y] of [[(5 - jw) / 2, G.ALT, -(jw / 2 + (5 - jw) / 4), G.ALT / 2], [(5 - jw) / 2, G.ALT, jw / 2 + (5 - jw) / 4, G.ALT / 2], [jw, jy - jh / 2, 0, (jy - jh / 2) / 2], [jw, G.ALT - jy - jh / 2, 0, jy + jh / 2 + (G.ALT - jy - jh / 2) / 2]])
    cena.add(P.caixa(w, h, .12, reb, { pos: [x, y, G.FRENTE - .06] }));
  cena.add(P.malha(new THREE.PlaneGeometry(jw + .4, jh + .3), P.mat({ mapa: texNoite(), semLuz: true }), { pos: [jx, jy, G.FRENTE - .6] }));
  const mad = P.mat({ cor: '#3b2414' });
  for (const [w, h, x, y] of [[jw + .08, .06, 0, jy + jh / 2], [jw + .08, .08, 0, jy - jh / 2], [.06, jh, -jw / 2, jy], [.06, jh, jw / 2, jy], [.04, jh, 0, jy], [jw, .04, 0, jy]]) cena.add(P.caixa(w, h, .1, mad, { pos: [x, y, G.FRENTE + .01] }));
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
  await por(cena, OF + 'extras/mug_alt.glb', .62, G.TOPO, G.MESA[1] - .15, 2.2, 1.1);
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
  await por(cena, SH + 'Bookcase_Short.glb', G.ESQ + .3, 0, .9, Math.PI / 2, 1.0); await por(cena, SH + 'WallShelf.glb', G.DIR - .12, 1.25, 1.55, -Math.PI / 2, 1.1);
  const pilha = async (x, z, n, ry) => { for (let k = 0; k < n; k++) await por(cena, SH + 'BookPile.glb', x + (k % 2) * .03, k * .2, z, ry + k * .7, 1); };
  await pilha(-1.7, -1.4, 2, .3); await pilha(1.5, 1.35, 1, 1.1); await pilha(-1.95, .1, 1, 2.2);
  const revistas = await Promise.all(['quadrinho_catman.png', 'quadrinho_omnis.png', 'quadrinho_spaceman.png'].map(f => tex(R + f)));
  const rr = P.rng(71);
  for (const [x, z, n] of [[-1.2, -1.75, 9], [1.25, -1.65, 6], [-2.1, -.6, 12], [.9, 1.55, 7], [-1.05, 1.5, 5]]) for (let k = 0; k < n; k++) {
    const g = new THREE.Group(); g.add(P.caixa(.18, .008, .27, P.mat({ cor: ['#c8c0a8', '#b8b090', '#d8d0b8'][k % 3] }), { pos: [0, .004, 0] }), P.malha(new THREE.PlaneGeometry(.18, .27), P.mat({ mapa: revistas[(k + n) % 3] }), { pos: [0, .009, 0], rot: [-Math.PI / 2, 0, 0] }));
    g.position.set(x + (rr() - .5) * .05, k * .009, z + (rr() - .5) * .05); g.rotation.y = (rr() - .5) * .6; cena.add(g); }
  // ── a CADEIRA (inclinada pra trás, girando no pé de trás) e o PORTA-RETRATO
  const cad = new THREE.Group(); cad.position.set(G.CADEIRA[0], 0, G.CADEIRA[1] + .22); cena.add(cad);
  const cadeira = await por(cena, BK + 'SM_Prop_Chair_01.glb', 0, 0, -.22, Math.PI, 1); cena.remove(cadeira); cad.add(cadeira);
  const foto = await tex(R + 'porta_retrato_phantom.png'), retrato = new THREE.Group();
  retrato.add(P.caixa(.15, .21, .016, P.mat({ cor: '#2a1a10' })), P.malha(new THREE.PlaneGeometry(.12, .18), P.mat({ mapa: foto }), { pos: [0, 0, .009] }));
  cena.add(retrato);
  return { cena, blocos, lamp, lampada, capas, cad, retrato };
}
