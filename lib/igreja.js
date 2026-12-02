// IGREJA MATRIZ de Santa Clarissa (revisão do trailer v4, Diretiva §3) — construída aqui, em blocos subdivididos (pra poder ser
// danificada depois), no partido das matrizes coloniais de língua portuguesa (as cidades vizinhas no mapa: Nova Coimbra, Santa Maria
// do Vale, Porto São Grande): FACHADA com duas TORRES sineiras (sinos nas aberturas, coruchéus de 4 águas), corpo central com portada
// em arco e moldura de cantaria, três janelas do coro, ÓCULO (onde entra o vitral da santa), cornija e FRONTÃO recortado; NAVE com
// pilastras e janelas em arco nas duas laterais; TELHADO de duas águas em telha; CAPELA-MOR mais estreita atrás; ADRO com escadaria.
// Paredes caiadas (reboco claro com sujeira), cantaria de pedra nas molduras e quinas. Frente = +z; origem no centro da base da fachada.
//   const IG = await IGR.matriz(cena, { x, z, rot, esc })  → { grupo, partes: { torreE, torreD, nave, telhado, fachada, capela }, oculo }
import * as P from './ps1.js';
import * as ES from './estadio.js';
const { THREE } = P;
const caixa = (w, h, d, mat, pos, metro = 2, seg = 3) => { const m = new THREE.Mesh(ES.uvCaixa(new THREE.BoxGeometry(w, h, d, Math.max(1, Math.round(w / seg)), Math.max(1, Math.round(h / seg)), Math.max(1, Math.round(d / seg))), metro), mat); m.position.set(...pos); return m; };
const telhaTex = () => P.textura(16, 16, (x, w, h, r) => { for (let j = 0; j < h; j += 4) for (let i = 0; i < w; i++) { const k = ((i + (j / 4 % 2) * 2) % 4) / 4; x.fillStyle = `rgb(${150 - k * 50 + r() * 14},${74 - k * 26 + r() * 8},${48 - k * 16})`; x.fillRect(i, j, 1, 4); } x.fillStyle = 'rgba(40,20,10,.5)'; for (let j = 3; j < h; j += 4) x.fillRect(0, j, w, 1); }, { seed: 4 });
// reboco CAIADO: branco-creme com manchas suaves de umidade e sujeira (baixo contraste, não o granulado do concreto)
const calTex = () => P.textura(32, 32, (x, w, h, r) => { x.fillStyle = '#ece4d2'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 140; i++) { x.fillStyle = ['rgba(120,110,90,.10)', 'rgba(255,255,250,.18)', 'rgba(90,80,60,.08)'][Math.floor(r() * 3)]; x.fillRect(Math.floor(r() * w), Math.floor(r() * h), 1 + Math.floor(r() * 3), 1 + Math.floor(r() * 3)); }
  for (let k = 0; k < 4; k++) { const cx = Math.floor(r() * w); x.fillStyle = 'rgba(90,85,70,.10)'; x.fillRect(cx, Math.floor(h * .5), 1, Math.floor(h * .5)); } }, { seed: 21 });
export async function matriz(cena, o = {}) {
  const g = new THREE.Group(); g.position.set(o.x ?? 0, 0, o.z ?? 0); g.rotation.y = o.rot ?? 0; if (o.esc) g.scale.setScalar(o.esc); cena.add(g);
  const cal = P.mat({ mapa: calTex(), cor: '#ffffff' }), cant = P.mat({ mapa: await ES.sbs('Photoreal_Stone_03'), cor: '#bdb096' });
  const madeira = P.mat({ mapa: await ES.sbs('Photoreal_Wood_03'), cor: '#7a5032' }), vidro = P.mat({ cor: '#23272c' }), escuro = P.mat({ cor: '#14120f' });
  const telha = P.mat({ mapa: telhaTex(), cor: '#d8b8a0', rep: [8, 6] }), bronze = P.mat({ cor: '#7a6234' });
  const partes = {}, add = (nome, ...ms) => { const pg = partes[nome] ?? (partes[nome] = new THREE.Group()); ms.forEach(m => pg.add(m)); if (!pg.parent) g.add(pg); };
  // ── medidas
  const TL = 5.4, TH = 18, CW = 10.4, CH = 15, NW = 15, NL = o.NL ?? 34, NH = 13, XT = CW / 2 + TL / 2;
  // ── ADRO e escadaria (3 degraus de cantaria na largura da fachada)
  for (let k = 0; k < 3; k++) add('adro', caixa(CW + 2 * TL + 4 - k * 1.2, .18, 4.2 - k * 1.1, cant, [0, .09 + k * .18, 2.6 - k * .55], 2));
  // ── TORRES: corpo caiado com cunhais de cantaria, cornijas, a sineira aberta com o SINO, coruchéu de 4 águas
  for (const s of [-1, 1]) { const T = s < 0 ? 'torreE' : 'torreD', x = s * XT;
    add(T, caixa(TL, TH, TL, cal, [x, TH / 2 + .54, -TL / 2 + .6]));
    for (const cx of [-1, 1]) for (const cz of [-1, 1]) add(T, caixa(.6, TH, .6, cant, [x + cx * (TL / 2 - .25), TH / 2 + .54, -TL / 2 + .6 + cz * (TL / 2 - .25)], 1));
    for (const y of [CH - .2, TH + .5]) add(T, caixa(TL + .6, .5, TL + .6, cant, [x, y, -TL / 2 + .6], 1));
    // janelinha da torre (frente) e a sineira: 4 pilares de canto + arcos (vão escuro) + sino de bronze dentro
    add(T, caixa(1.0, 2.0, .2, vidro, [x, 11, .72]), caixa(1.4, .25, .3, cant, [x, 12.1, .75], 1), caixa(1.4, .25, .3, cant, [x, 9.9, .75], 1));
    const SB = TH + .75, SH = 4.6;
    for (const cx of [-1, 1]) for (const cz of [-1, 1]) add(T, caixa(1.3, SH, 1.3, cal, [x + cx * (TL / 2 - .65), SB + SH / 2, -TL / 2 + .6 + cz * (TL / 2 - .65)], 1));
    add(T, caixa(TL - 2.6, .9, TL - .2, cal, [x, SB + SH - .45, -TL / 2 + .6], 1), caixa(TL - .2, .9, TL - 2.6, cal, [x, SB + SH - .45, -TL / 2 + .6], 1));
    const sino = new THREE.Mesh(new THREE.CylinderGeometry(.35, .85, 1.3, 8, 1, true), P.mat({ cor: '#7a6234', lados: THREE.DoubleSide })); sino.position.set(x, SB + 2.3, -TL / 2 + .6); add(T, sino);
    add(T, caixa(TL + .7, .6, TL + .7, cant, [x, SB + SH + .3, -TL / 2 + .6], 1));
    const cor = new THREE.Mesh(new THREE.ConeGeometry(TL * .72, 5.2, 4, 3), telha); cor.rotation.y = Math.PI / 4; cor.position.set(x, SB + SH + .6 + 2.6, -TL / 2 + .6); add(T, cor);
    const cruz = new THREE.Group(); cruz.add(caixa(.14, 1.6, .14, escuro, [0, .8, 0], 1), caixa(.8, .14, .14, escuro, [0, 1.1, 0], 1)); cruz.position.set(x, SB + SH + .6 + 5.2, -TL / 2 + .6); add(T, cruz); }
  // ── CORPO CENTRAL da fachada: parede, pilastras, PORTADA em arco, 3 janelas do coro, ÓCULO, cornija, FRONTÃO recortado
  add('fachada', caixa(CW, CH, 1.2, cal, [0, CH / 2 + .54, 0]));
  for (const px of [-CW / 2 + .4, CW / 2 - .4]) add('fachada', caixa(.8, CH, .3, cant, [px, CH / 2 + .54, .7], 1));
  { const PW = 3.0, PH = 5.2, y0 = .54; add('fachada', caixa(PW, PH, .3, madeira, [0, y0 + PH / 2, .62], 1));
    const arco = new THREE.Mesh(new THREE.CircleGeometry(PW / 2, 10, 0, Math.PI), madeira); arco.position.set(0, y0 + PH, .78); add('fachada', arco);
    add('fachada', caixa(.45, PH + .4, .4, cant, [-PW / 2 - .22, y0 + PH / 2, .75], 1), caixa(.45, PH + .4, .4, cant, [PW / 2 + .22, y0 + PH / 2, .75], 1), caixa(PW + 1.4, .5, .45, cant, [0, y0 + PH + PW / 2 + .3, .76], 1));
    add('fachada', caixa(.08, PH - .2, .05, escuro, [0, y0 + PH / 2, .79], 1)); }
  for (const wx of [-3.3, 0, 3.3]) { add('fachada', caixa(1.2, 2.2, .2, vidro, [wx, 9.4, .62]), caixa(1.7, .25, .4, cant, [wx, 10.65, .75], 1), caixa(1.7, .25, .4, cant, [wx, 8.2, .75], 1)); }
  const oculo = new THREE.Group(); oculo.position.set(0, 12.6, .7); add('fachada', oculo);
  { const anel = new THREE.Mesh(new THREE.RingGeometry(1.25, 1.6, 16), cant); anel.position.set(0, 12.6, .78); add('fachada', anel); }
  add('fachada', caixa(CW + .4, .6, 1.6, cant, [0, CH + .54, .1], 1));
  { const fr = new THREE.Shape(); fr.moveTo(-CW / 2, 0); fr.lineTo(-CW / 2, 1.2); fr.quadraticCurveTo(-CW / 4, 1.4, -2, 3.2); fr.lineTo(-1.2, 4.2); fr.lineTo(1.2, 4.2); fr.lineTo(2, 3.2); fr.quadraticCurveTo(CW / 4, 1.4, CW / 2, 1.2); fr.lineTo(CW / 2, 0);
    const fg = new THREE.Mesh(ES.uvCaixa(new THREE.ExtrudeGeometry(fr, { depth: 1.0, bevelEnabled: false }), 2), cal); fg.position.set(0, CH + .84, -.5); add('fachada', fg);
    add('fachada', caixa(2.6, .35, 1.2, cant, [0, CH + .84 + 4.35, 0], 1));
    const cz = new THREE.Group(); cz.add(caixa(.16, 2.0, .16, escuro, [0, 1.0, 0], 1), caixa(1.0, .16, .16, escuro, [0, 1.35, 0], 1)); cz.position.set(0, CH + .84 + 4.5, 0); add('fachada', cz); }
  // ── NAVE: paredes laterais com pilastras e 5 janelas em arco de cada lado; empena de fundo; TELHADO de duas águas em telha
  const zN = -.6 - NL / 2;
  for (const s of [-1, 1]) { add('nave', caixa(.9, NH, NL, cal, [s * NW / 2, NH / 2 + .54, zN]));
    for (let k = 0; k <= 5; k++) add('nave', caixa(.5, NH, .7, cant, [s * (NW / 2 + .3), NH / 2 + .54, -.6 - k * NL / 5], 1));
    for (let k = 0; k < 5; k++) { const zz = -.6 - (k + .5) * NL / 5; add('nave', caixa(.2, 3.4, 1.4, vidro, [s * (NW / 2 + .47), 8, zz]), caixa(.35, .25, 1.9, cant, [s * (NW / 2 + .5), 9.8, zz], 1), caixa(.35, .25, 1.9, cant, [s * (NW / 2 + .5), 6.2, zz], 1)); }
    add('nave', caixa(.7, .5, NL + .6, cant, [s * (NW / 2 + .15), NH + .54, zN], 1)); }
  add('nave', caixa(NW, NH, .9, cal, [0, NH / 2 + .54, -.6 - NL]));
  { const L = Math.hypot(NW / 2 + .8, 5.4), ang = Math.atan2(5.4, NW / 2 + .8);
    for (const s of [-1, 1]) { const ag = caixa(L, .35, NL + 1.6, telha, [s * (NW / 4 + .4), NH + .54 + 2.7, zN], 1); ag.rotation.z = -s * ang; add('telhado', ag); }
    const emp = new THREE.Shape(); emp.moveTo(-NW / 2, 0); emp.lineTo(0, 5.2); emp.lineTo(NW / 2, 0);
    const eg = new THREE.Mesh(ES.uvCaixa(new THREE.ExtrudeGeometry(emp, { depth: .8, bevelEnabled: false }), 2), cal); eg.position.set(0, NH + .54, -.6 - NL - .4); add('nave', eg); }
  // ── CAPELA-MOR atrás (mais estreita e mais baixa), com o seu telhado
  { const CWm = 10, CL = 10, CHm = 11, zc = -.6 - NL - CL / 2;
    add('capela', caixa(CWm, CHm, CL, cal, [0, CHm / 2 + .54, zc]));
    const L = Math.hypot(CWm / 2 + .6, 3.8), ang = Math.atan2(3.8, CWm / 2 + .6);
    for (const s of [-1, 1]) { const ag = caixa(L, .3, CL + 1, telha, [s * (CWm / 4 + .3), CHm + .54 + 1.9, zc], 1); ag.rotation.z = -s * ang; add('capela', ag); } }
  g.updateMatrixWorld(true);
  return { grupo: g, partes, oculo, medidas: { TL, TH, CW, CH, NW, NL, NH } };
}

// CORETO de praça (o da praça da matriz): base octogonal de alvenaria com escadinha, 8 colunas de ferro, guarda-corpo, telhado de 8 águas
export async function coreto(cena, o = {}) {
  const g = new THREE.Group(); g.position.set(o.x ?? 0, 0, o.z ?? 0); g.rotation.y = o.rot ?? 0; cena.add(g);
  const R = o.raio ?? 4.2, cal = P.mat({ mapa: calTex(), cor: '#f2ead8' }), ferro = P.mat({ cor: '#2e3a34' }), telha = P.mat({ mapa: telhaTex(), cor: '#d8b8a0', rep: [4, 2] }), cant = P.mat({ mapa: await ES.sbs('Photoreal_Stone_03'), cor: '#bdb096' });
  const base = new THREE.Mesh(ES.uvCaixa(new THREE.CylinderGeometry(R, R + .2, 1.3, 8, 2), 1.5), cal); base.position.y = .65; base.rotation.y = Math.PI / 8; g.add(base);
  const piso = new THREE.Mesh(ES.uvCaixa(new THREE.CylinderGeometry(R + .25, R + .25, .2, 8), 1.5), cant); piso.position.y = 1.4; piso.rotation.y = Math.PI / 8; g.add(piso);
  for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2, x = Math.cos(a) * (R - .2), z = Math.sin(a) * (R - .2);
    g.add(caixa(.18, 3.4, .18, ferro, [x, 3.2, z], 1));
    const a2 = (k + 1) / 8 * Math.PI * 2, x2 = Math.cos(a2) * (R - .2), z2 = Math.sin(a2) * (R - .2), L = Math.hypot(x2 - x, z2 - z);
    if (k !== 0) { const gr = caixa(L, .08, .08, ferro, [(x + x2) / 2, 2.4, (z + z2) / 2], 1); gr.rotation.y = -Math.atan2(z2 - z, x2 - x); g.add(gr); const gr2 = gr.clone(); gr2.position.y = 1.95; g.add(gr2); } }
  const teto = new THREE.Mesh(new THREE.ConeGeometry(R + .9, 2.4, 8, 2), telha); teto.position.y = 6.1; teto.rotation.y = Math.PI / 8; g.add(teto);
  for (let k = 0; k < 3; k++) g.add(caixa(2.2, .22, .5, cant, [R + .3 + k * .45, 1.2 - k * .4, 0], 1));
  return g;
}
