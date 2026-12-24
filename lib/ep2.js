// CENÁRIOS E PEÇAS DO EP2 (trailer, 23/12): laboratório tecnológico da ARG, cidade bombardeada, sangue, telas vivas, logo da Barloth Research Center.
// Tudo procedural (sem pacote externo): funciona em qualquer máquina com o repositório.
import * as P from './ps1.js'; import * as RU from './ruina.js'; import * as GU from './guerra.js'; import * as T from './tgp.js';
const { THREE } = P;
export const v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const hsh = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const W = (A, n) => A.osso(n).getWorldPosition(v3());
// câmera: cam(S, pos, alvo, fov, tremor, t, rolagem)
export function cam(S, p, a, fov = 40, tr = 0, t = 0, rol = 0) { if (window.__cam) { const q = window.__cam; p = q.slice(0, 3); a = q.slice(3, 6); fov = q[6] ?? 40; tr = 0; }   /* câmera livre: só pra conferência */ const c = S.camera, k = (s, f) => tr * (Math.sin(t * f + s) + .6 * Math.sin(t * f * 2.3 + s * 3.1)); c.fov = fov; c.position.set(p[0] + k(1, 9), p[1] + k(2, 11), p[2]);
  c.lookAt(a[0] + k(4, 8), a[1] + k(5, 10), a[2]); if (rol) c.rotateZ(rol); c.updateProjectionMatrix(); }
// VOZ → boca: volume por quadro (30/s) de cada fala: material/voz-ep2-trailer.json (tools/trilha_ep2.py)
let _voz = null; export async function vozes(arq = 'voz-ep2-trailer.json') { try { _voz = await fetch(new URL('../material/' + arq, import.meta.url)).then(r => r.json()); } catch { _voz = {}; } }
export const fala = (id, u) => { const v = _voz?.[id]; if (!v || u < 0) return 0; return v[Math.floor(u * 30)] ?? 0; };

// ───────── texturas ─────────
const ret = (x, c, a, b, w, h) => { x.fillStyle = c; x.fillRect(a, b, w, h); };
export const TX = {
  painel: (base = '#39434e', jun = '#1b222a', luz = '#566371') => P.textura(64, 64, (x, w, h, r) => { ret(x, base, 0, 0, w, h); for (let i = 0; i < 260; i++) ret(x, r() < .5 ? '#ffffff08' : '#00000018', r() * w | 0, r() * h | 0, 1 + r() * 3 | 0, 1);
    ret(x, jun, 0, 0, w, 2); ret(x, jun, 0, 0, 2, h); ret(x, luz, 2, 2, w - 2, 1); ret(x, luz, 2, 2, 1, h - 2); ret(x, jun, 0, 40, w, 1); ret(x, luz, 2, 41, w - 2, 1); for (const [a, b] of [[5, 5], [57, 5], [5, 57], [57, 57], [5, 35], [57, 35]]) { ret(x, jun, a, b, 2, 2); ret(x, luz, a, b, 1, 1); }
    ret(x, jun, 20, 48, 24, 9); for (let i = 0; i < 4; i++) ret(x, '#0d1217', 21, 49 + i * 2, 22, 1); }),
  piso: (a = '#2b323a', b = '#232930') => P.textura(64, 64, (x, w, h, r) => { for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { ret(x, (i + j) % 2 ? a : b, i * 32, j * 32, 32, 32); ret(x, '#12161a', i * 32, j * 32, 32, 1); ret(x, '#12161a', i * 32, j * 32, 1, 32); ret(x, '#4a555f', i * 32 + 1, j * 32 + 1, 31, 1); }
    for (let i = 0; i < 200; i++) ret(x, r() < .5 ? '#ffffff09' : '#0000001c', r() * w | 0, r() * h | 0, 1 + r() * 4 | 0, 1); }),
  concreto: (c = '#5d5a56') => P.textura(64, 64, (x, w, h, r) => { ret(x, c, 0, 0, w, h); for (let i = 0; i < 900; i++) ret(x, r() < .5 ? '#ffffff0d' : '#00000020', r() * w | 0, r() * h | 0, 1 + r() * 2 | 0, 1); for (let i = 0; i < 5; i++) { let a = r() * w, b = r() * h; for (let k = 0; k < 14; k++) { ret(x, '#2a2826', a | 0, b | 0, 1, 1); a += r() * 3 - 1; b += r() * 2.4 - .6; } }
    ret(x, '#00000050', 0, 0, w, 1); ret(x, '#00000050', 0, 0, 1, h); }),
  // fachada: 8×16 janelas; poucas acesas, várias quebradas/pretas
  fachada: (sem, parede = '#4a4644', acesas = .1) => P.textura(64, 128, (x, w, h, r) => { ret(x, parede, 0, 0, w, h); for (let i = 0; i < 700; i++) ret(x, r() < .5 ? '#ffffff0b' : '#00000024', r() * w | 0, r() * h | 0, 1 + r() * 2 | 0, 1 + r() * 3 | 0);
    for (let j = 0; j < 16; j++) for (let i = 0; i < 8; i++) { const a = i * 8 + 2, b = j * 8 + 2, q = r(); ret(x, '#1a1818', a - 1, b - 1, 6, 7); ret(x, q < acesas ? (r() < .7 ? '#ffc468' : '#a8d0e8') : q < .55 ? '#141519' : '#2a2f38', a, b, 4, 5); if (q > .8) { ret(x, '#0a0908', a, b - 2, 4, 3); ret(x, '#0a090860', a - 1, b - 5, 6, 4); } }
    for (let i = 0; i < 6; i++) { const a = r() * w | 0, b = r() * h | 0; ret(x, '#0c0a0970', a, b, 5 + r() * 9 | 0, 14 + r() * 24 | 0); } }, { seed: sem }),
};
// ───────── TELA viva (canvas): const q = tela(w, h, px, py); q.des(x => …) ─────────
export function tela(w, h, px, py) { const c = document.createElement('canvas'); c.width = px; c.height = py; const x = c.getContext('2d'), tx = new THREE.CanvasTexture(c); tx.magFilter = tx.minFilter = THREE.NearestFilter; tx.generateMipmaps = false; tx.colorSpace = THREE.NoColorSpace;
  const m = P.malha(new THREE.PlaneGeometry(w, h), P.mat({ mapa: tx, semLuz: true })); m.x = x; m.des = f => { x.save(); f(x, px, py); x.restore(); tx.needsUpdate = true; }; return m; }

// ───────── LOGO da ARG · BARLOTH RESEARCH CENTER (desenho próprio: globo em faixas dos anos 80 + a ilha + órbita) ─────────
// k: 0–1 = o quanto já apareceu (faixas sobem uma a uma, a órbita dá a volta, as letras acendem). cx, cy, R em px
export function logoARG(x, cx, cy, R, k = 1, brilho = -1, texto = 1) {
  const s = (a, b) => P.suave(a, b, k); x.save(); x.translate(cx, cy);
  const N = 9, g = x.createLinearGradient(0, -R, 0, R); g.addColorStop(0, '#ffe9a0'); g.addColorStop(.42, '#ff9a3c'); g.addColorStop(.72, '#e0406a'); g.addColorStop(1, '#5a3aa8');
  x.save(); x.beginPath(); x.arc(0, 0, R, 0, 7); x.clip(); x.fillStyle = g;
  for (let i = 0; i < N; i++) { const y = -R + i * 2 * R / N, e = s(.04 + i * .045, .2 + i * .045), h = 2 * R / N * (.96 - i * .062); x.globalAlpha = e; x.fillRect(-R + (1 - e) * (i % 2 ? 1 : -1) * R * 2.2, y, 2 * R, h); }
  // a ilha (silhueta com a mata e o morro) na metade de baixo
  const q = s(.42, .6); x.globalAlpha = q; x.fillStyle = '#12183c'; x.beginPath(); x.moveTo(-R * 1.1, R * .5); for (const [a, b] of [[-.8, .44], [-.62, .3], [-.5, .34], [-.3, .02], [-.16, -.16], [-.06, -.1], [.08, .1], [.2, .02], [.34, .2], [.5, .28], [.66, .36], [1.1, .5]]) x.lineTo(a * R, (b + (1 - q) * .5) * R); x.lineTo(R * 1.1, R * .6); x.closePath(); x.fill();
  x.fillStyle = '#12183c'; x.fillRect(-R, R * .5, 2 * R, R * .06); x.restore();
  // órbita: a pesquisa em volta da ilha
  const o = s(.5, .78); if (o > 0) { x.save(); x.rotate(-.38); x.scale(1, .3); x.lineWidth = R * .075; x.strokeStyle = '#f4f0e0'; x.beginPath(); x.arc(0, 0, R * 1.32, .2 * Math.PI, .2 * Math.PI + o * 1.6 * Math.PI); x.stroke(); x.restore();
    const a = .2 * Math.PI + o * 1.6 * Math.PI, c = Math.cos(-.38), d = Math.sin(-.38), ex = Math.cos(a) * R * 1.32, ey = Math.sin(a) * R * 1.32 * .3; x.fillStyle = '#ffffff'; x.beginPath(); x.arc(ex * c - ey * d, ex * d + ey * c, R * .1, 0, 7); x.fill(); }
  if (texto) { x.textAlign = 'center'; const l = s(.62, .8); x.globalAlpha = l; x.font = `italic 900 ${R * .92}px Geist, Arial, sans-serif`; const y = R * 1.98;
    x.fillStyle = '#0a1030'; x.fillText('A R G', R * .05, y + R * .05); const gt = x.createLinearGradient(0, y - R * .7, 0, y); gt.addColorStop(0, '#ffffff'); gt.addColorStop(.48, '#b8d4f4'); gt.addColorStop(.52, '#3a5aa8'); gt.addColorStop(1, '#d8e8ff'); x.fillStyle = gt; x.fillText('A R G', 0, y);
    const m = s(.78, .95); x.globalAlpha = m; x.fillStyle = '#f4f0e0'; x.font = `800 ${R * .235}px Geist, Arial, sans-serif`; try { x.letterSpacing = R * .07 * (1.6 - .6 * m) + 'px'; } catch {} x.fillText('BARLOTH RESEARCH CENTER', R * .03, R * 2.46); try { x.letterSpacing = '0px'; } catch {}
    x.fillStyle = '#ff9a3c'; x.fillRect(-R * 1.9 * m, R * 2.12, R * 3.8 * m, R * .035); }
  if (brilho >= 0 && brilho <= 1) { x.globalAlpha = Math.sin(brilho * Math.PI); x.globalCompositeOperation = 'lighter'; const bx = P.lerp(-R * .9, R * .9, brilho), by = -R * .72; const r = R * .5; x.fillStyle = '#ffffff'; for (const a of [0, Math.PI / 2]) { x.save(); x.translate(bx, by); x.rotate(a); x.beginPath(); x.moveTo(-r, 0); x.lineTo(0, R * .03); x.lineTo(r, 0); x.lineTo(0, -R * .03); x.fill(); x.restore(); } }
  x.restore();
}
// a fita tocando numa tela pequena (monitores do laboratório)
export function fitaARG(x, w, h, t) { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0c1448'); g.addColorStop(1, '#2a1a5c'); x.fillStyle = g; x.fillRect(0, 0, w, h); logoARG(x, w / 2, h * .34, h * .21, 1, (t * .3) % 1.8);
  x.fillStyle = '#ffffff'; x.textAlign = 'left'; x.font = `bold ${h * .07 | 0}px monospace`; x.fillText('PLAY ►', w * .05, h * .1); const s = 754 + t; x.fillText(`0:${String(s / 60 | 0).padStart(2, '0')}:${String(s % 60 | 0).padStart(2, '0')}`, w * .05, h * .95);
  const y = (t * 47 % 130) / 100 * h; x.fillStyle = '#ffffff30'; x.fillRect(0, y, w, 3); for (let i = 0; i < 20; i++) { x.fillStyle = '#ffffff70'; x.fillRect(hsh(i + (t * 30 | 0)) * w, y + hsh(i * 3 + (t * 30 | 0)) * 5, 4, 1); } x.fillStyle = '#00000038'; for (let j = 0; j < h; j += 2) x.fillRect(0, j, w, 1); }
// dados correndo (ciano) — tipo 0 código · 1 gráfico · 2 mapa/radar · 3 barras
export function dados(x, w, h, t, tipo = 0, cor = '#4ad8ff') { x.fillStyle = '#03101a'; x.fillRect(0, 0, w, h); x.fillStyle = x.strokeStyle = cor; x.lineWidth = 1;
  if (tipo === 0) { const rol = t * 9 | 0; for (let j = 0; j < h / 5; j++) { const r = P.rng(j + rol); let a = 3 + (r() * 3 | 0) * 4; x.globalAlpha = .5 + r() * .5; while (a < w * (.4 + r() * .5)) { const l = 3 + r() * 12 | 0; x.fillRect(a, 3 + j * 5, l, 2); a += l + 3; } } }
  if (tipo === 1) { x.globalAlpha = .3; for (let i = 0; i < 6; i++) { x.fillRect(0, i * h / 6, w, 1); x.fillRect(i * w / 6, 0, 1, h); } x.globalAlpha = 1; x.beginPath(); for (let i = 0; i <= w; i += 2) { const y = h * (.5 - .22 * Math.sin(i * .09 + t * 3) * Math.sin(i * .031 + t) - .2 * Math.exp(-(((i - (t * 40) % w)) ** 2) / 20)); i ? x.lineTo(i, y) : x.moveTo(i, y); } x.stroke(); }
  if (tipo === 2) { const c = [w / 2, h / 2], R = h * .42; for (const k of [1, .66, .33]) { x.beginPath(); x.arc(...c, R * k, 0, 7); x.stroke(); } x.beginPath(); x.moveTo(...c); x.lineTo(c[0] + Math.cos(t * 2) * R, c[1] + Math.sin(t * 2) * R); x.stroke(); for (let i = 0; i < 5; i++) if (Math.sin(t * 4 + i) > 0) x.fillRect(c[0] + (hsh(i) - .5) * R * 1.4, c[1] + (hsh(i + 9) - .5) * R * 1.4, 3, 3); }
  if (tipo === 3) for (let i = 0; i < 12; i++) { const q = h * (.15 + .7 * Math.abs(Math.sin(t * (1 + hsh(i)) + i))); x.fillRect(4 + i * (w - 8) / 12, h - q, (w - 8) / 12 - 2, q); }
  x.globalAlpha = 1; }

// ───────── LABORATÓRIO DA ARG ─────────
// o: { w, d, h, racks, tanques, cor (luz das faixas) } → { g, em(t, luz) , faixas }
export function laboratorio(cena, o = {}) {
  const w = o.w ?? 10, d = o.d ?? 14, h = o.h ?? 4.2, cor = o.cor ?? '#4ad8ff', g = new THREE.Group(); cena.add(g);
  const tp = o.tx?.parede ?? TX.painel(), mP = P.mat({ mapa: tp, rep: [d / 2, h / 2.1] }), mP2 = P.mat({ mapa: tp, rep: [w / 2, h / 2.1] }), mF = P.mat({ mapa: o.tx?.piso ?? TX.piso(), rep: [w / 1.6, d / 1.6] }), mT = P.mat({ mapa: o.tx?.teto ?? TX.painel('#20262d', '#0e1216', '#333e48'), rep: [w / 2, d / 2] });   // o.tx: laboratório claro do EP2 (lib/ep2p1.js)
  const esc = P.mat({ cor: '#1a2027' }), aco = P.mat({ cor: '#5a6672' }), faixa = P.mat({ cor, semLuz: true }), branca = P.mat({ cor: '#d8f0ff', semLuz: true });
  const sg = o.tx ? 3 : 1.5, pl = (a, b, m, pos, rot) => { const q = P.malha(new THREE.PlaneGeometry(a, b, Math.ceil(a * sg), Math.ceil(b * sg)), m); q.position.set(...pos); q.rotation.set(...rot); g.add(q); return q; };
  pl(w, d, mF, [0, 0, 0], [-Math.PI / 2, 0, 0]); pl(w, d, mT, [0, h, 0], [Math.PI / 2, 0, 0]); pl(d, h, mP, [-w / 2, h / 2, 0], [0, Math.PI / 2, 0]); pl(d, h, mP, [w / 2, h / 2, 0], [0, -Math.PI / 2, 0]); pl(w, h, mP2, [0, h / 2, -d / 2], [0, 0, 0]); const frente = pl(w, h, mP2, [0, h / 2, d / 2], [0, Math.PI, 0]);
  // colunas com faixa de luz, rodapé aceso, luminárias do teto em régua
  for (let z = -d / 2 + 1; z < d / 2; z += 3) for (const s of [-1, 1]) { g.add(P.caixa(.34, h, .42, aco, { pos: [s * (w / 2 - .16), h / 2, z], sy: 5 }), P.caixa(.05, h * .82, .08, faixa, { pos: [s * (w / 2 - .345), h / 2, z] })); }
  for (const s of [-1, 1]) g.add(P.caixa(.05, .05, d, faixa, { pos: [s * (w / 2 - .04), .1, 0] }), P.caixa(.3, .3, d, esc, { pos: [s * (w / 2 - .7), h - .2, 0] }));
  for (let z = -d / 2 + 2; z < d / 2; z += 3) g.add(P.caixa(w * .5, .06, .22, branca, { pos: [0, h - .06, z] }), P.caixa(w * .54, .1, .34, esc, { pos: [0, h - .04, z] }));
  // racks de servidor com LEDs que piscam (3 folhas trocadas no tempo)
  const FL = [0, 1, 2, 3].map(k => P.textura(32, 64, (x, W2, H2, r) => { ret(x, '#000', 0, 0, W2, H2); for (let j = 2; j < 62; j += 4) for (let i = 2; i < 30; i += 3) { const q = r(); if (q < .32) ret(x, q < .2 ? cor : q < .27 ? '#5aff8a' : '#ffb040', i, j, 1, 1); } }, { seed: 40 + k })), leds = [];
  const rackT = P.textura(32, 64, (x, W2, H2) => { ret(x, '#14191f', 0, 0, W2, H2); for (let j = 0; j < 64; j += 8) { ret(x, '#2a333c', 1, j + 1, 30, 6); ret(x, '#3e4a56', 1, j + 1, 30, 1); } }), mR = P.mat({ mapa: rackT });
  const rack = (x, z, ry, k) => { const q = new THREE.Group(); q.add(P.caixa(.8, 2.2, .7, mR, { pos: [0, 1.1, 0], sy: 4 })); const l = P.malha(new THREE.PlaneGeometry(.74, 2.1), P.mat({ mapa: FL[k % 4], semLuz: true, aditivo: true }), { pos: [0, 1.1, .357] }); q.add(l); leds.push([l, k]); q.position.set(x, 0, z); q.rotation.y = ry; g.add(q); return q; };
  (o.racks ?? []).forEach(([x, z, ry], k) => rack(x, z, ry, k));
  // tanques de amostra: vidro com líquido aceso, bolhas e uma FORMA parada dentro
  const bolhas = [], tanques = (o.tanques ?? []).map(([x, z, c2 = '#3affa0'], k) => { const q = new THREE.Group(); q.position.set(x, 0, z); g.add(q);
    q.add(P.cilindro(.62, .7, .35, aco, { pos: [0, .175, 0], seg: 12 }), P.cilindro(.7, .62, .3, aco, { pos: [0, 2.6, 0], seg: 12 }), P.cilindro(.63, .63, .05, P.mat({ cor: c2, semLuz: true }), { pos: [0, .37, 0], seg: 12 }));
    const corpo = P.mat({ cor: new THREE.Color(c2).multiplyScalar(.16).getStyle(), semLuz: true }); q.add(P.esfera(.13, corpo, { pos: [0, 1.85, 0] }), P.esfera(.2, corpo, { pos: [0, 1.45, 0], esc: [1, 1.5, .7] }), P.caixa(.1, .62, .1, corpo, { pos: [-.09, .92, .02], rot: [.1, 0, .05] }), P.caixa(.1, .62, .1, corpo, { pos: [.1, .9, -.02], rot: [-.15, 0, -.04] }));
    for (let i = 0; i < 9; i++) { const b = P.esfera(.018 + hsh(i + k) * .02, P.mat({ cor: '#c8ffe8', semLuz: true }), { seg: 5, segV: 4 }); q.add(b); bolhas.push([b, i + k * 9]); }
    q.add(P.cilindro(.56, .56, 2.1, P.mat({ cor: c2, semLuz: true, opac: .28, lados: THREE.DoubleSide }), { pos: [0, 1.42, 0], seg: 12, aberto: true })); return q; });
  // ARMAS de tecnologia no lugar dos tanques (diretor): vitrines com a arma flutuando num campo de luz + parede de armamento
  const vit = (o.armas ?? []).map(([x, z, k = 0, ry = 0]) => { const q = vitrineArma(k); q.position.set(x, 0, z); q.rotation.y = ry; g.add(q); return q; }), par = (o.parede ?? []).map(([x, z, ry, n]) => { const q = paredeArmas(n ?? 4); q.position.set(x, 0, z); q.rotation.y = ry; g.add(q); return q; });
  return { g, frente, rack, tanques, vitrines: vit, paredes: par, faixa, branca, em(t, k = 1) { vit.forEach((q, i) => q.em(t + i * 1.7, k)); leds.forEach(([l, i]) => { l.material.uniforms.uMapa.value = FL[(i + Math.floor(t * (3 + i % 3) + i)) % 4]; l.visible = k > .05; }); faixa.uniforms.uCor.value.set(cor).multiplyScalar(k); branca.uniforms.uCor.value.set('#d8f0ff').multiplyScalar(k);
    bolhas.forEach(([b, i]) => { const u = (t * (.18 + hsh(i) * .2) + hsh(i + 50)) % 1; b.position.set((hsh(i + 3) - .5) * .7 + .03 * Math.sin(t * 5 + i), .45 + u * 1.95, (hsh(i + 7) - .5) * .7); }); } };
}
// ARMA de tecnologia (centrada na origem, cano pra +x, ~1,1 m): 0 rifle de trilho · 1 canhão de plasma · 2 lâmina de energia · 3 pistola pesada · 4 fuzil curto
export function armaTec(k = 0) { const g = new THREE.Group(), pr = P.mat({ cor: '#1c2126' }), ac = P.mat({ cor: '#6b7682' }), cl = P.mat({ cor: '#a9b4be' }), c = ['#4ad8ff', '#ff8a30', '#ff3a4a', '#5affb0', '#4ad8ff'][k % 5], lz = P.mat({ cor: c, semLuz: true }), b = (w, h, d, m, x, y, z = 0, r = 0) => { const q = P.caixa(w, h, d, m, { pos: [x, y, z], rot: [0, 0, r] }); g.add(q); return q; }, ci = (r, l, m, x, y, z = 0, seg = 7) => { const q = P.cilindro(r, r, l, m, { pos: [x, y, z], rot: [0, 0, Math.PI / 2], seg }); g.add(q); return q; };
  if (k === 0) { b(.34, .13, .08, ac, -.12, 0); b(.3, .05, .06, pr, -.12, .09); for (const y of [.035, -.035]) b(.56, .024, .045, cl, .33, y); for (let i = 0; i < 5; i++) b(.02, .1, .07, pr, .14 + i * .1, 0); b(.5, .012, .02, lz, .33, 0); b(.05, .15, .05, pr, -.16, -.12, 0, -.25); b(.24, .07, .05, pr, -.4, -.02); b(.05, .15, .055, pr, -.53, -.04); b(.07, .16, .055, ac, .02, -.13, 0, .15); ci(.026, .2, pr, -.1, .15); b(.012, .036, .036, lz, .005, .15); }
  if (k === 1) { ci(.11, .46, ac, 0, 0, 0, 9); ci(.13, .06, pr, -.2, 0, 0, 9); ci(.13, .06, pr, .2, 0, 0, 9); ci(.075, .22, cl, .33, 0, 0, 9); ci(.06, .02, lz, .445, 0, 0, 9); for (const a of [-.09, 0, .09]) ci(.114, .022, lz, a, 0, 0, 9); b(.05, .17, .05, pr, -.1, -.18, 0, -.2); b(.05, .15, .05, pr, .18, -.17); b(.3, .05, .09, pr, 0, .13); ci(.05, .24, pr, -.36, .03); }
  if (k === 2) { b(.22, .045, .05, pr, -.42, 0); b(.05, .15, .07, ac, -.29, 0); b(.86, .06, .014, cl, .16, .012); b(.84, .016, .02, lz, .16, -.026); b(.14, .045, .013, cl, .62, .004, 0, -.18); for (let i = 0; i < 3; i++) b(.012, .05, .055, lz, -.49 + i * .07, 0); }
  if (k === 3) { b(.4, .1, .07, ac, .05, .05); b(.36, .03, .075, pr, .07, .115); b(.2, .04, .03, lz, .1, .05, .025); ci(.03, .12, cl, .3, .05); b(.075, .2, .06, pr, -.1, -.08, 0, -.2); b(.12, .07, .05, pr, .03, -.03); }
  if (k === 4) { b(.42, .12, .075, pr, 0, 0); b(.36, .04, .08, ac, 0, .08); ci(.024, .3, cl, .33, .02); b(.05, .18, .05, ac, .05, -.14, 0, .1); b(.05, .15, .05, pr, -.13, -.12, 0, -.25); b(.2, .035, .05, pr, -.3, .02); b(.04, .13, .055, pr, -.4, -.01); b(.28, .014, .082, lz, .02, .02); }
  g.cor = c; return g; }
export function vitrineArma(k = 0) { const g = new THREE.Group(), ac = P.mat({ cor: '#4c5762' }), pr = P.mat({ cor: '#151a1f' }), a = armaTec(k), c = a.cor, lz = P.mat({ cor: c, semLuz: true }); g.add(P.caixa(1.35, .72, .62, pr, { pos: [0, .36, 0], sx: 2 }), P.caixa(1.42, .06, .69, ac, { pos: [0, .75, 0] }), P.caixa(1.2, .03, .46, lz, { pos: [0, .785, 0] }), P.caixa(1.42, .1, .69, ac, { pos: [0, 2.05, 0] }), P.caixa(1.2, .02, .46, lz, { pos: [0, 1.99, 0] })); for (const x of [-.67, .67]) g.add(P.caixa(.06, 1.24, .06, ac, { pos: [x, 1.4, -.3] }));
  const tela1 = tela(.42, .3, 84, 60); tela1.position.set(.36, .5, .316); g.add(tela1); const campo = P.mat({ cor: c, semLuz: true, aditivo: true, opac: .11, lados: THREE.DoubleSide }); g.add(P.caixa(1.16, 1.2, .42, campo, { pos: [0, 1.39, 0] })); a.scale.setScalar(1.05); g.add(a);
  const an = [0, 1].map(i => { const q = P.malha(new THREE.RingGeometry(.3, .315, 20), P.mat({ cor: c, semLuz: true, aditivo: true, opac: .7, lados: THREE.DoubleSide })); q.rotation.y = Math.PI / 2; g.add(q); return q; });
  g.em = (t, k2 = 1) => { a.position.set(0, 1.4 + .035 * Math.sin(t * 1.3), 0); a.rotation.set(.25 * Math.sin(t * .6), .32 * Math.sin(t * .45), .06); an.forEach((q, i) => { const u = (t * .32 + i * .5) % 1; q.position.set(-.55 + 1.1 * u, 1.4, 0); q.material.uniforms.uOpac.value = .7 * Math.sin(u * Math.PI) * k2; }); campo.uniforms.uOpac.value = (.09 + .025 * Math.sin(t * 9)) * k2; lz.uniforms.uCor.value.set(c).multiplyScalar(k2); tela1.des((x, w, h) => dados(x, w, h, t, 1 + (k % 3), c)); }; g.cor = c; return g; }
export function paredeArmas(n = 4) { const g = new THREE.Group(), pr = P.mat({ cor: '#11161b' }), ac = P.mat({ cor: '#3e4954' }), lz = P.mat({ cor: '#4ad8ff', semLuz: true }), H = 2.5; g.add(P.caixa(1.7, H, .1, pr, { pos: [0, H / 2 + .1, .05], sy: 3 }), P.caixa(1.76, .05, .16, ac, { pos: [0, H + .12, .08] }), P.caixa(1.6, .03, .05, lz, { pos: [0, H + .07, .15] })); for (const x of [-.86, .86]) g.add(P.caixa(.05, H, .16, ac, { pos: [x, H / 2 + .1, .08] })); for (let i = 0; i < n; i++) { const a = armaTec([0, 4, 1, 3, 2][i % 5]), y = .55 + i * (H - .6) / Math.max(1, n - 1); a.position.set(0, y, .17); g.add(a, P.caixa(1.5, .02, .05, ac, { pos: [0, y - .19, .12] })); for (const x of [-.3, .22]) g.add(P.caixa(.03, .09, .1, ac, { pos: [x, y - .09, .12] })); } return g; }
// MESA com computador (gabinete, monitor(es), teclado, mouse, videocassete): origem no chão, o usuário fica em +z olhando pra −z
export async function estacao(o = {}) {
  const g = new THREE.Group(), esc = P.mat({ cor: '#232a32' }), aco = P.mat({ cor: '#4a5560' }), pre = P.mat({ cor: '#101418' }), Y = .76, telas = [];
  g.add(P.caixa(o.larg ?? 2.4, .06, .95, aco, { pos: [0, Y - .03, 0], sx: 6, sz: 2 }), P.caixa(o.larg ?? 2.4, .02, .03, P.mat({ cor: '#4ad8ff', semLuz: true }), { pos: [0, Y - .05, .485] })); for (const s of [-1, 1]) g.add(P.caixa(.08, Y, .85, esc, { pos: [s * ((o.larg ?? 2.4) / 2 - .06), Y / 2, 0] }));
  const mon = (x, w, h, ry, k) => { const m = new THREE.Group(); m.position.set(x, Y, -.2 + Math.abs(x) * .16); m.rotation.y = ry; m.add(P.caixa(w + .08, h + .08, .3, pre, { pos: [0, .2 + h / 2, -.16] }), P.caixa(w * .6, h * .7, .2, pre, { pos: [0, .2 + h / 2, -.38] }), P.caixa(.3, .16, .26, pre, { pos: [0, .08, -.16] })); const q = tela(w, h, 160, 120); q.position.set(0, .2 + h / 2, .0); m.add(q); g.add(m); telas.push(q); return m; };
  if (o.monitores !== 0) { mon(0, .72, .54, 0); if ((o.monitores ?? 3) > 1) { mon(-.86, .6, .45, .42); mon(.86, .6, .45, -.42); } }
  const tec = new THREE.Group(); tec.position.set(0, Y, .26); tec.add(P.caixa(.5, .025, .17, pre, { pos: [0, .0125, 0] })); for (let j = 0; j < 4; j++) for (let i = 0; i < 13; i++) tec.add(P.caixa(.028, .014, .028, P.mat({ cor: (i * 7 + j * 3) % 11 === 0 ? '#4ad8ff' : '#3a444e' }), { pos: [-.21 + i * .035, .03, -.055 + j * .036] })); g.add(tec);
  // videocassete com a fita no bico + leds
  const vcr = new THREE.Group(); vcr.position.set(.62, Y, .12); vcr.add(P.caixa(.46, .11, .32, pre, { pos: [0, .055, 0] }), P.caixa(.21, .035, .02, P.mat({ cor: '#050607' }), { pos: [-.07, .07, .155] }), P.caixa(.08, .026, .01, P.mat({ cor: '#ff5030', semLuz: true }), { pos: [.15, .07, .162] })); g.add(vcr);
  const f = await T.fitaVHS(); f.position.set(-.55, Y + .015, .2); f.rotation.set(-Math.PI / 2, 0, .4); g.add(f);
  g.add(P.cilindro(.035, .03, .09, P.mat({ cor: '#c8ccd0' }), { pos: [.36, Y + .045, .28], seg: 8 }));
  return { g, telas, teclado: tec, Y, vcr, fita: f };
}
export function cadeira() { const g = new THREE.Group(), p = P.mat({ cor: '#1c2228' }), a = P.mat({ cor: '#59636e' }); g.add(P.caixa(.5, .08, .5, p, { pos: [0, .46, 0] }), P.caixa(.46, .62, .07, p, { pos: [0, .86, .27], rot: [.1, 0, 0] }), P.cilindro(.03, .03, .36, a, { pos: [0, .26, 0], seg: 6 })); for (let i = 0; i < 5; i++) { const q = i * 1.2566; g.add(P.caixa(.05, .04, .3, a, { pos: [Math.sin(q) * .14, .07, Math.cos(q) * .14], rot: [0, q, 0] })); } return g; }

// ───────── SANGUE ─────────
// mancha irregular (plano com recorte por alfa); tipo: 'poca' | 'mao' | 'escorrido' | 'respingo'
export function sangue(w, h, tipo = 'poca', sem = 1, cor = ['#4a0606', '#7a0c0a']) { const t = P.textura(64, 64, (x, a, b, r) => { x.clearRect(0, 0, a, b); const bola = (cx, cy, q, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 14; i++) { const g = i / 14 * 6.283, k = q * (.75 + r() * .5); x.lineTo(cx + Math.cos(g) * k, cy + Math.sin(g) * k); } x.fill(); };
    const fio = (cx, cy, L, l) => { let k = cx; for (let y = cy; y < cy + L; y++) { x.fillRect(k | 0, y | 0, l, 1); if (r() < .12) k += r() < .5 ? -1 : 1; } x.fillRect((k | 0) - 1, (cy + L) | 0, l + 2, 2); };
    if (tipo === 'poca') { bola(32, 32, 24, cor[0]); bola(30, 33, 16, cor[1]); for (let i = 0; i < 14; i++) bola(r() * 64, r() * 64, 1 + r() * 2.4, cor[0]); }
    if (tipo === 'respingo') for (let i = 0; i < 46; i++) { const g = r() * 6.28, q = r() ** 1.6 * 30; bola(32 + Math.cos(g) * q, 32 + Math.sin(g) * q, .8 + (1 - q / 30) * 5 * r(), r() < .5 ? cor[0] : cor[1]); }
    if (tipo === 'mao') { x.fillStyle = cor[1]; bola(32, 30, 9, cor[1]); for (const [a1, L, dx] of [[-.5, 15, -8], [-.17, 19, -3], [.08, 20, 2], [.34, 17, 7], [1.15, 12, 10]]) for (let k = 5; k < L; k += 1.2) if (r() < .93) bola(32 + dx * .6 + Math.sin(a1) * k, 28 - Math.cos(a1) * k, 2.2, r() < .7 ? cor[1] : cor[0]); x.fillStyle = cor[0]; for (let i = 0; i < 6; i++) fio(24 + r() * 16, 34, 8 + r() * 20, 1 + (r() < .4)); }
    if (tipo === 'escorrido') { x.fillStyle = cor[0]; for (let i = 0; i < 11; i++) { x.fillStyle = r() < .5 ? cor[0] : cor[1]; fio(6 + r() * 52, r() * 8, 18 + r() * 34, 1 + (r() * 3 | 0)); } bola(32, 7, 9, cor[1]); bola(18, 8, 7, cor[0]); bola(46, 7, 8, cor[0]); } }, { seed: sem, niveis: 0 });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, alphaTest: .4, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, fog: false })); return m; }
// mãos sujas: pinta de vermelho os vértices das mãos do Igor (cor por vértice do motor)
export function sujarMaos(I, k = .8) { for (const ml of I.corpo.malhas) { const c = ml.geometry?.attributes?.color; if (!c || !ml.isSkinnedMesh) continue; const alvo = new THREE.Color('#c79a62'), q = new THREE.Color(); for (let i = 0; i < c.count; i++) { q.setRGB(c.getX(i), c.getY(i), c.getZ(i)); const cr = q.clone(), n = Math.max(cr.r, .001); if (Math.abs(cr.g / n - alvo.g / alvo.r) < .05 && Math.abs(cr.b / n - alvo.b / alvo.r) < .07 && hsh(i) < k) c.setXYZ(i, .42 + hsh(i + 5) * .2, .03, .025); } c.needsUpdate = true; } }
// ferida presa num osso: pos em metros a partir do osso, no espaço do corpo PARADO
export function prender(A, osso, obj, p, rot = [0, 0, 0]) { A.obj.updateMatrixWorld(true); const b = A.osso(osso), q = A.obj.getWorldQuaternion(new THREE.Quaternion()), w = b.getWorldPosition(v3()).add(v3(...p).applyQuaternion(q)); (A.obj.parent ?? A.obj).add(obj); obj.position.copy(w); obj.quaternion.copy(q).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(...rot))); obj.updateMatrixWorld(true); b.attach(obj); return obj; }

// ───────── CIDADE BOMBARDEADA (noite) ─────────
// quarteirões de prédios com janelas; `quebrados` (0–1) perdem o topo em dente; o.pular(x,z,l) → true pula (ex.: onde fica o terraço)
export function cidade(cena, o = {}) {
  const R = P.rng(o.semente ?? 5), g = new THREE.Group(); cena.add(g); const pred = [], N = 7, F = Array.from({ length: N }, (_, k) => TX.fachada(70 + k, ['#4a4644', '#3e4248', '#574c42', '#45403f', '#4f5054', '#3a3a3e', '#5a4a40'][k], o.acesas ?? .1)), topo = P.mat({ cor: '#2a2726' });
  const dx = o.passo ?? 26, n = o.n ?? 7;
  for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) { const x = i * dx + (R() - .5) * 5, z = j * dx + (R() - .5) * 5, l = 11 + R() * 8, p = 11 + R() * 8, h = (o.alt?.(x, z, R()) ?? 16 + R() ** 2 * 52), qb = R() < (o.quebrados ?? .4), k = R() * N | 0; if (o.pular?.(x, z, l)) { R(); continue; }
    const m = P.mat({ mapa: F[k], rep: [Math.max(1, Math.round(l / 12)), Math.max(1, Math.round(h / 26))] }), seg = qb ? 7 : 2, geo = new THREE.BoxGeometry(l, h, p, seg, 6, seg), a = geo.attributes.position;
    if (qb) { const s0 = R() * 99, inc = (R() - .5) * 1.2; for (let q = 0; q < a.count; q++) if (a.getY(q) > h / 2 - .01) { const e = hsh(Math.round(a.getX(q) * 3) * 1.7 + Math.round(a.getZ(q) * 3) * 2.9 + s0); a.setY(q, h / 2 - (e > .72 ? .3 + (e - .72) * .6 : e * .16) * Math.min(h, 34) + a.getX(q) * inc * .5 - h * .04); } geo.computeVertexNormals(); }
    const b = P.malha(geo, m); b.position.set(x, h / 2 + (o.y0 ?? 0), z); g.add(b); if (!qb && R() < .7) { g.add(P.caixa(l * .3, 2.4, p * .3, topo, { pos: [x + l * .2, h + 1.2 + (o.y0 ?? 0), z] })); if (R() < .4) g.add(P.caixa(.25, 9, .25, topo, { pos: [x - l * .2, h + 4.5 + (o.y0 ?? 0), z] })); }
    pred.push({ x, z, l, p, h: h + (o.y0 ?? 0), malha: b, qb }); }
  const ch = P.malha(new THREE.PlaneGeometry(900, 900, 40, 40), P.mat({ mapa: TX.concreto('#2e2c2b'), rep: [90, 90] })); ch.rotation.x = -Math.PI / 2; ch.position.y = o.y0 ?? 0; g.add(ch);
  return { g, pred };
}
// ponto de impacto num prédio de verdade: o mais perto de (x, z); k = altura (1 = topo). Fogo e explosão nascem encostados nele, nunca no ar
export function alvo(C, x, z, k = 1) { const q = C.pred.reduce((a, b) => (b.x - x) ** 2 + (b.z - z) ** 2 < (a.x - x) ** 2 + (a.z - z) ** 2 ? b : a); return k >= 1 ? [q.x, q.h - (q.qb ? (q.h) * .2 : .5), q.z] : [q.x, q.h * k, q.z + q.p / 2 + .4]; }
// chuva de mísseis: lista [{ para, t, tam, de? }] → mísseis com rastro + explosão + fogo que fica; em(t, cam, extras)
export function ataque(cena, L, o = {}) {
  const M = GU.misseis(cena, L.map((a, i) => ({ de: a.de ?? [a.para[0] + (hsh(i) - .3) * 120, a.para[1] + 150, a.para[2] - 60 - hsh(i + 4) * 80], para: a.para, t0: a.t - (a.voo ?? 1.5), t1: a.t, arco: .04, tamRastro: o.rastro ?? 2.6, tamCab: o.cab ?? 4.5, rastro: 60, cresce: 1.6, some: .12, corRastro: '#b0a090' })));
  const E = GU.explosoes(cena, L.map(a => ({ pos: a.para, t0: a.t, tam: a.tam ?? 14, frag: 24, corFrag: '#2a2624' }))), Fo = GU.focos(cena, L.filter(a => a.fogo !== 0).map(a => ({ pos: a.para, tam: (a.tam ?? 14) * (o.semChama ? .004 : .3), larg: o.semChama ? (a.tam ?? 14) * .7 : undefined, alt: 40, n: o.nFum ?? 22, opac: o.opFum ?? .5, t0: a.t + .1, int: 1.8, raio: 40 })).concat(o.focos ?? []), { vento: [3, 1], corFumaca: o.corFumaca ?? '#241f1e', semente: 3 });
  // brasa: clarão laranja que soma luz por cima da bola de fogo (de noite a explosão tem que ACENDER o céu)
  const gt = P.textura(64, 64, (x, w, h) => { const g = x.createRadialGradient(w / 2, h / 2, 1, w / 2, h / 2, w / 2); g.addColorStop(0, '#fff0c0'); g.addColorStop(.18, '#ffb040'); g.addColorStop(.45, '#b83c08'); g.addColorStop(1, '#000'); x.fillStyle = g; x.fillRect(0, 0, w, h); }, { niveis: 0 });
  const BR = L.map(a => { const q = new THREE.Sprite(new THREE.SpriteMaterial({ map: gt, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, fog: false })); q.position.set(a.para[0], a.para[1] + (a.tam ?? 14) * .3, a.para[2] + 2); q.renderOrder = 6; cena.add(q); return q; });
  return { em(t, cam, extras = [], kl = 1) { BR.forEach((q, i) => { const u = t - L[i].t, T = L[i].tam ?? 14; q.visible = u >= 0 && u < 2.6; if (q.visible) { q.scale.setScalar(T * (2.2 + 1.6 * (1 - Math.exp(-u * 5)))); q.material.opacity = Math.exp(-u * 1.7) * (.85 + .15 * Math.sin(t * 40)); } }); const a = M.atualizar(t), b = E.atualizar(t); Fo.atualizar(t, cam, [...extras, ...b.sort((p, q) => q.int - p.int).slice(0, 2).map(l => kl === 1 ? l : { ...l, int: l.int * kl }), ...a.slice(0, 1)]); return b.reduce((s, q) => s + q.int, 0); } };
}
// MANDÍBULA do Oliveira no motor (as medidas de tools/blender/mandibula_oliveira.py, já aprovadas): gira os vértices do queixo em volta da dobradiça. → falar(0–1)
export function mandibula(A) { const ms = A.malhas.filter(q => /cabeca_godzilla/i.test(q.name)); if (!ms.length) return () => {}; const L = [];
  for (const m of ms) { m.geometry = m.geometry.clone(); const p = m.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), f = p.getZ(i), k = P.clamp((f - .19) / .21), corte = 1.94 - .015 * k; if (f < .17 || y > corte || y < 1.80) continue; const w = P.clamp((f - .17) / .07) * P.clamp((y - 1.80) / .03); if (w > 0) L.push([p, i, y, f, w]); } }
  return (v, g = 17) => { const a = v * g * Math.PI / 180; for (const [p, i, y, f, w] of L) { const q = a * w, dy = y - 1.935, dz = f - .19; p.setY(i, 1.935 + dy * Math.cos(q) - dz * Math.sin(q)); p.setZ(i, .19 + dy * Math.sin(q) + dz * Math.cos(q)); } for (const m of ms) m.geometry.attributes.position.needsUpdate = true; return L.length; }; }
// DECALQUE: pinta uma mancha na própria malha (rosto, camisa) por projeção de frente; segue o esqueleto. c = [x, y] no mundo com o ator parado na origem; tx = textura com alfa
export function decalque(A, nome, c, larg, alt, tx, zMin = -9, infla = .0016) { const m = A.malhas.find(q => q.name === nome); if (!m) { console.warn('decalque: sem malha', nome); return null; } A.obj.updateMatrixWorld(true);
  const g = m.geometry.clone(), n = g.attributes.position.count, uv = new Float32Array(n * 2), v = v3(); for (let i = 0; i < n; i++) { m.getVertexPosition(i, v); v.applyMatrix4(m.matrixWorld); const fora = v.z < zMin; uv[i * 2] = fora ? 9 : (v.x - c[0]) / larg + .5; uv[i * 2 + 1] = fora ? 9 : (v.y - c[1]) / alt + .5; }
  g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); const t = tx.clone(); t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; t.needsUpdate = true; const mt = P.mat({ mapa: t }); mt.uniforms.uInflar.value = infla / (m.getWorldScale(v3()).x || 1); mt.polygonOffset = true; mt.polygonOffsetFactor = -1;
  const h = m.isSkinnedMesh ? new THREE.SkinnedMesh(g, mt) : new THREE.Mesh(g, mt); if (m.isSkinnedMesh) h.bind(m.skeleton, m.bindMatrix); h.position.copy(m.position); h.quaternion.copy(m.quaternion); h.scale.copy(m.scale); h.frustumCulled = false; m.parent.add(h); return h; }
// textura de ferimento pro rosto: corte na sobrancelha, olho roxo/inchado e sangue escorrendo (desenho PS1, borda transparente)
export const TX_FERIDA = () => P.textura(64, 96, (x, w, h, r) => { x.clearRect(0, 0, w, h); const el = (a, b, c, d, cor, al = 1) => { x.globalAlpha = al; x.fillStyle = cor; x.beginPath(); x.ellipse(a, b, c, d, 0, 0, 7); x.fill(); x.globalAlpha = 1; };
  el(32, 34, 17, 11, '#4a1420'); el(32, 33, 13, 8, '#2c0a14'); el(31, 36, 9, 4, '#7a1010'); x.fillStyle = '#8a0f0c'; x.beginPath(); x.moveTo(14, 13); x.lineTo(50, 27); x.lineTo(47, 32); x.lineTo(13, 18); x.fill(); x.fillStyle = '#3a0404'; x.beginPath(); x.moveTo(18, 16); x.lineTo(46, 28); x.lineTo(44, 30); x.lineTo(17, 18); x.fill();
  for (const [a, b, L, l] of [[22, 38, 40, 4], [30, 40, 52, 5], [37, 40, 34, 3], [42, 34, 46, 3], [17, 22, 30, 2]]) { let k = a; for (let y = b; y < Math.min(95, b + L); y++) { x.fillStyle = r() < .3 ? '#5a0606' : '#860d0a'; x.fillRect(k | 0, y, l, 1); if (r() < .16) k += r() < .5 ? -1 : 1; } } }, { niveis: 0 });
export const TX_SANGUE = (tipo, sem) => sangue(1, 1, tipo, sem).material.map;
