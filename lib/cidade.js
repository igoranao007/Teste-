// CIDADE dos anos 90 — montador de quarteirões (trailer v4, Documento Mestre §5: "montar o quarteirão primeiro").
// Ruas e calçadas com meio-fio (Downtown City MegaKit, Quaternius, CC0), prédios alinhados pela FACHADA na calçada (Downtown + PSX City
// Buildings + fachadas PSX), mobiliário urbano dos anos 90 (orelhão, semáforo, poste, banca, hidrante, ponto de ônibus — GamePip CC0,
// PSX Urban Stacked CC0, PSX Streets) e carros dos anos 80/90 estacionados (the_Atr0city, Elbolilloduro, SemaYT, Lothbrok, G@mingAssets).
//   const C = CI.cidade(cena);  await C.rua({ x, z, n: 8, eixo: 'z', faixas: 2 });  await C.predio('downtown:Building_Large_2', { x, z, rot, esc })
//   await C.ladoDaRua({ x0, z0, comp, eixo, lado, lista, semente })   (enfileira prédios encostados, frente pra rua)
// Tudo fica num grupo por cidade (C.grupo), e cada peça é registrada em C.pecas (pra checar interseção e destruir depois).
import * as P from './ps1.js';
import * as M from './modelo.js';
import * as ES from './estadio.js';
const { THREE } = P;
const T4 = 'material/modelos/itch/trailer4/';
export const DIR = {
  downtown: T4 + 'quaternius__downtown-city-megakit/x/Exports/glTF (Godot)/', psx: T4 + 'veryitchyboi__psx-assets-city-buildings/x/PSX_City_Buildings/GLB/',
  urb: T4 + 'valsekamerplant__psx-style-urban-stacked-pack/x/URBAN/', pip: T4 + 'gamepip__low-poly-street-city-props-pack-30-assets-free-cc0/x/Revline_LowPoly_Street_Props/',
  atr: T4 + 'the-atr0city__psx-vehicles-free-sampler/x/', ruas: T4 + 'the-atr0city__psx-streets-free-sampler/x/', zen: T4 + 'zenthrall__ultimate-psx-city-pack-free-sample/x/',
  sw: T4 + 'stonefletcher-productions__streetwright-starter/x/glTF/Buildings/', eb: T4 + 'elbolilloduro__cars/', roco: T4 + 'roco-studios__psx-apartment-facade-sampler/x/',
  mil: T4 + 'zsky2000__military-base-pack/x/MilitaryBase/FBX/', arm: T4 + 'eh98__low-poly-armor-free-sample/x/LowPolyArmor_FreeSample/', mbt: T4 + 'bifary-game-studio__free-low-poly-main-battle-tank-rigged-from-tiny-traffic/x/Models/',
  ray: T4 + 'raymond3__low-poly/x/', sor: T4 + 'soresa-assets__free-stylized-ruined-city/x/StylizedRuinedCity_FreeSampler/GLB/',
  rw: 'material/modelos/pacotes/retro_world/', kc: T4 + 'kenney__city-kit-commercial/x/Models/GLB format/', ki: T4 + 'kenney__city-kit-industrial/x/Models/GLB format/',
  ks: T4 + 'kenney-assets__city-kit-suburban/x/Models/GLTF format/', bow: T4 + 'bowley3d__psx-industrial-area-pack/', jam: T4 + 'jamzuz__free-psx-style-assets/x/', gat: T4 + 'gataki__psx-environment-brazil-theme/', tdy: T4 + 'studio-nik__low-poly-teddy/', mat: '', pe: 'material/modelos/pacotes/postes_eletricos/', shu: T4 + 'shurikenstudio__roleplay-town-3d-models/x/',
  farm: T4 + 'pocketdiorama__low-poly-farm-kit-free-sampler/x/LowPolyFarmKit_FreeSampler_v1.3.1/models/', loth: T4 + 'lothbroklabs__psx-haunted-farm-free-sample/x/PSX_Haunted_Farm_FREE_Sample/', loth2: T4 + 'lothbroklabs__psx-apocalypse-vehicles-free-sample/x/PSX_Apocalypse_FREE_Sample/GLB/',
};
// tamanho real (m) dos prédios PSX, que vêm normalizados em ~1 unidade: [largura alvo]
const ALTURA_PSX = { Corner_Bodega: 8, Corner_Laundromat: 8, Corner_Pawn_Shop: 8, Corner_Smoke_Shop: 8, Green_Corner_Dispensary: 8, Neon_After_Dark: 9, Butthole_Readjustment_Center: 8,
  Rusty_Corner_Diner: 7, Rusty_Brick_Walkup: 16, Rooftop_Tenement: 20, Weathered_Walk_Up: 18, Rusty_Backstreet_Clinic: 9, Industrial_Cold_Storage: 10 };
async function acha(chave) {
  const [pac, nome] = chave.split(':'); const base = DIR[pac];
  if (pac === 'downtown') return base + nome + '.gltf';
  if (pac === 'psx') return base + nome + '.glb';
  return base + nome;                           // caminho relativo dentro do pacote
}
export function cidade(cena, o = {}) {
  const grupo = new THREE.Group(); cena.add(grupo); const pecas = [], R = P.rng(o.semente ?? 1);
  const poe = async (chave, op = {}) => {
    const m = await M.carregar(await acha(chave), { texMax: op.texMax ?? (op.psx ? 4096 : 128), ...(chave.startsWith('downtown:') ? { mat: { corVertice: false } } : {}), ...(op.mat ? { mat: op.mat } : {}) }); const obj = m.obj;   // o Downtown guarda máscara de desgaste na cor de vértice: não multiplicar
    const [pac, nome] = chave.split(':');
    // TINGE: pacotes de cor chapada de brinquedo (vermelho/azul puros) → cor dessaturada puxada pra um tom (verde-oliva, concreto, ferrugem)
    if (op.tinge) { const [cor, k] = op.tinge, alvo = new THREE.Color(cor); obj.traverse(n => { if (!n.isMesh) return; for (const mt of [].concat(n.material)) { const c = mt.uniforms?.uCor?.value; if (!c) continue;
      const l = c.r * .3 + c.g * .59 + c.b * .11; c.lerp(alvo.clone().multiplyScalar(.45 + l * .9), k); } }); }
    // escala pela ALTURA real em metros: os PSX vêm normalizados em ~1 unidade; qualquer outro pacote aceita `alt` (ex.: FBX em centímetros)
    if (pac === 'psx' || op.alt) { const b0 = new THREE.Box3().setFromObject(obj), h = b0.max.y - b0.min.y; obj.scale.multiplyScalar((op.alt ?? ALTURA_PSX[nome] ?? 9) / h); }
    else if (op.esc) obj.scale.multiplyScalar(op.esc);
    // apoia no chão (base em y = op.y), e, se pedido, alinha a FACHADA (frente = +z local) na linha z = 0 local.
    // A caixa é medida com o grupo ainda na ORIGEM e sem giro (espaço local); só depois o grupo vai pro lugar.
    // PSX: pacotes de cor chapada (Kenney: a cor vem de uma PALETA na textura) → a cor da paleta vira cor de vértice e a textura passa
    // a ser uma foto de 64 px (concreto, tijolo…) projetada em caixa, em metros: as janelas continuam escuras, mas tudo ganha grão e sujeira
    if (op.psx) { const tx = await ES.sbs(op.psx[0], 64), metro = op.psx[1] ?? 3; obj.updateMatrixWorld(true); const cvs = document.createElement('canvas'), cx = cvs.getContext('2d', { willReadFrequently: true });
      obj.traverse(n => { if (!n.isMesh) return; const mts = [].concat(n.material), pal = mts[0].uniforms?.uMapa?.value?.image, flip = mts[0].uniforms?.uMapa?.value?.flipY; let geo = n.geometry.index ? n.geometry.toNonIndexed() : n.geometry.clone();
        const uv0 = geo.attributes.uv, cor = new Float32Array(geo.attributes.position.count * 3);
        // cor-base de cada vértice = a do material do grupo dele (modelos de vários materiais chapados, ex. o ursinho: marrom, bege, preto)
        const baseDe = mi => { const c = (mts[mi] ?? mts[0]).uniforms?.uCor?.value?.clone() ?? new THREE.Color(1, 1, 1); return pal ? c : c.convertLinearToSRGB(); };
        const grupoDe = new Int32Array(geo.attributes.position.count); for (const gr of geo.groups) grupoDe.fill(gr.materialIndex ?? 0, gr.start, gr.start + gr.count);
        const bases = mts.map((_, i) => baseDe(i));
        let px = null, W = 0, H = 0; if (pal && uv0) { W = cvs.width = pal.width; H = cvs.height = pal.height; cx.drawImage(pal, 0, 0); px = cx.getImageData(0, 0, W, H).data; }
        for (let i = 0; i < cor.length / 3; i++) { let r = 1, g = 1, b = 1;
          if (px) { const u = ((uv0.getX(i) % 1) + 1) % 1, v = ((uv0.getY(i) % 1) + 1) % 1, k = (Math.min(H - 1, Math.floor((flip ? 1 - v : v) * H)) * W + Math.min(W - 1, Math.floor(u * W))) * 4; r = px[k] / 255; g = px[k + 1] / 255; b = px[k + 2] / 255; }
          const base = bases[grupoDe[i]] ?? bases[0]; cor[i * 3] = r * base.r; cor[i * 3 + 1] = g * base.g; cor[i * 3 + 2] = b * base.b; }
        geo.setAttribute('color', new THREE.BufferAttribute(cor, 3));
        const sc = new THREE.Vector3(); n.getWorldScale(sc); geo.scale(sc.x, sc.y, sc.z); geo = ES.uvCaixa(geo, metro); geo.scale(1 / sc.x, 1 / sc.y, 1 / sc.z); n.geometry = geo;
        n.material = mts.map(mt => { const m2 = P.mat({ mapa: tx, cor: op.psx[2] ?? '#ffffff', corVertice: true }); return m2; }); if (n.material.length === 1) n.material = n.material[0]; }); }
    const g = new THREE.Group(); g.add(obj); g.updateMatrixWorld(true);
    const bl = new THREE.Box3().setFromObject(obj); obj.position.y -= bl.min.y;
    if (op.alinhaFrente) obj.position.z -= bl.max.z;
    if (op.centro) { obj.position.x -= (bl.min.x + bl.max.x) / 2; if (!op.alinhaFrente) obj.position.z -= (bl.min.z + bl.max.z) / 2; }
    g.position.set(op.x ?? 0, op.y ?? 0, op.z ?? 0); g.rotation.y = op.rot ?? 0; grupo.add(g);
    g.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(g); pecas.push({ chave, g, bb }); return { g, obj, bb, larg: bl.max.x - bl.min.x, prof: bl.max.z - bl.min.z };
  };
  // é PRÉDIO? (só prédios entram na checagem de sobreposição; rua, carro e poste não)
  const ehPredio = c => /psx:|Building|sw:|zen:|roco:|kc:building|ki:building|ks:house|bow:|Buildings Prebuild|mil:(Quarter|Refectory|Storage|RadioStation)|shu:(houses|shops)|farm:(barn|fup_barn|silo)/.test(c);
  // a caixa `bb` (de uma peça recém-posta `eu`) invade algum prédio já posto mais que `tol` metros?
  const invade = (eu, tol = .3) => pecas.some(q => q !== eu && ehPredio(q.chave) && Math.min(eu.bb.max.x, q.bb.max.x) - Math.max(eu.bb.min.x, q.bb.min.x) > tol && Math.min(eu.bb.max.z, q.bb.max.z) - Math.max(eu.bb.min.z, q.bb.min.z) > tol);
  // tira a última peça posta (quando ela não coube)
  const tira = p => { grupo.remove(p.g); const i = pecas.findIndex(q => q.g === p.g); if (i >= 0) pecas.splice(i, 1); };
  // RUA reta de n segmentos de 6 m ao longo do eixo; 2 ou 4 faixas; com calçada e meio-fio (já fazem parte da peça)
  const rua = async ({ x = 0, z = 0, n = 6, eixo = 'z', faixas = 2 }) => { const nome = faixas === 4 ? 'Street_4Lane' : 'Street_2Lane';
    for (let i = 0; i < n; i++) await poe('downtown:' + nome, { x: eixo === 'x' ? x + i * 6 : x, z: eixo === 'z' ? z - i * 6 : z, rot: eixo === 'z' ? Math.PI / 2 : 0 }); };
  const cruzamento = async ({ x = 0, z = 0 }) => poe('downtown:Street_4WayIntersection', { x, z });
  // um LADO DA RUA: prédios encostados um no outro, de frente pra rua. eixo 'z': a rua corre em z, os prédios ficam em x = x0 (lado ±1)
  const ladoDaRua = async ({ x0, z0, comp, lado = 1, lista, folga = .2, eixo = 'z', tentativas = 4 }) => {
    // enfileira prédios encostados (sem sobrepor): cada um é posto, medido já girado, e empurrado até encostar no anterior.
    // O que passaria do fim do trecho (entraria na rua transversal) é trocado por outro prédio; se nenhum couber, o trecho acaba ali.
    let cur = z0; const coloca = [];
    while ((eixo === 'z' ? z0 - cur : cur - z0) < comp - 3) { let ok = false;
      for (let k = 0; k < tentativas && !ok; k++) { const it0 = lista[Math.floor(R() * lista.length)], it = typeof it0 === 'string' ? { chave: it0 } : it0;   // item: 'pac:nome' ou { chave, alt, psx, tinge }
        const rot = eixo === 'z' ? (lado > 0 ? -Math.PI / 2 : Math.PI / 2) : (lado > 0 ? Math.PI : 0), ex = { alt: it.alt, psx: it.psx, tinge: it.tinge };
        const p = await poe(it.chave, eixo === 'z' ? { x: x0, z: cur, rot, alinhaFrente: true, centro: true, ...ex } : { x: cur, z: x0, rot, alinhaFrente: true, centro: true, ...ex });
        const bb = new THREE.Box3().setFromObject(p.g); let w;
        if (eixo === 'z') { w = bb.max.z - bb.min.z; p.g.position.z += cur - bb.max.z; } else { w = bb.max.x - bb.min.x; p.g.position.x += cur - bb.min.x; }
        p.g.updateMatrixWorld(true); p.bb.setFromObject(p.g);
        const passa = (eixo === 'z' ? z0 - (cur - w) : (cur + w) - z0) > comp + .3;
        // não coube (passa do fim do trecho, ou encosta em prédio de outra fileira na esquina): tira e tenta outro
        if (passa || invade(pecas.find(q => q.g === p.g))) { tira(p); continue; }
        coloca.push(p); ok = true; cur += (eixo === 'z' ? -1 : 1) * (w + folga); }
      if (!ok) { if ((eixo === 'z' ? z0 - cur : cur - z0) < comp - 10) { cur += (eixo === 'z' ? -1 : 1) * 6; continue; } break; } }   // vão de 6 m (beco/terreno) e segue
    return coloca; };
  // um TRECHO de rua entre a e b (ao longo do eixo), com os segmentos de 6 m esticados pra fechar exato (sem buraco nem sobreposição)
  const trecho = async (eixo, fixo, a, b, nome = 'Street_2Lane') => { const lo = Math.min(a, b), len = Math.abs(a - b); if (len < .5) return;
    const n = Math.max(1, Math.round(len / 6)), k = len / (n * 6);
    for (let i = 0; i < n; i++) { const c = lo + (i + .5) * len / n;
      const p = await poe('downtown:' + nome, eixo === 'z' ? { x: fixo, z: c, rot: Math.PI / 2 } : { x: c, z: fixo }); p.g.scale.x = k; p.g.updateMatrixWorld(true); p.bb.setFromObject(p.g); } };
  // GRADE de QUARTEIRÕES: ruas nas linhas xs (correm em z) e zs (correm em x, em ordem DEcrescente), cruzamentos em cada encontro,
  // e cada quarteirão com prédios em todo o contorno, de frente pras quatro ruas (o miolo fica de pátio/estacionamento, como na vida real).
  //   listaDa(eixo, valor) → lista de prédios pra fileira que dá pra rua (eixo, valor) (ex.: a rua comercial tem lojas); null = `lista`
  //   vazio(i, j) → true = não constrói o quarteirão i,j (praça, terreno); semRua(eixo, valor, a, b) → true = não põe esse trecho de rua
  //   larga(eixo, valor) → true = AVENIDA de 4 faixas (18 m) nessa linha, em vez da rua de 2 faixas (12 m)
  const grade = async ({ xs, zs, lista, listaDa = () => null, vazio = () => false, semRua = () => false, semCruz = () => false, larga = () => false, H = 12.33 }) => {
    const nomeDa = (e, v) => larga(e, v) ? 'Street_4Lane' : 'Street_2Lane', W = (e, v) => larga(e, v) ? 9.2 : 6.2;
    for (const x of xs) for (let j = 0; j < zs.length - 1; j++) if (!semRua('z', x, zs[j], zs[j + 1])) await trecho('z', x, zs[j] - H, zs[j + 1] + H, nomeDa('z', x));
    for (const z of zs) for (let i = 0; i < xs.length - 1; i++) if (!semRua('x', z, xs[i], xs[i + 1])) await trecho('x', z, xs[i] + H, xs[i + 1] - H, nomeDa('x', z));
    for (const x of xs) for (const z of zs) if (!semCruz(x, z)) await cruzamento({ x, z });
    for (let i = 0; i < xs.length - 1; i++) for (let j = 0; j < zs.length - 1; j++) { if (vazio(i, j)) continue;
      const xa = xs[i] + W('z', xs[i]), xb = xs[i + 1] - W('z', xs[i + 1]), za = zs[j] - W('x', zs[j]), zb = zs[j + 1] + W('x', zs[j + 1]);
      await ladoDaRua({ x0: xa, z0: za, comp: za - zb, lado: 1, lista: listaDa('z', xs[i]) ?? lista });
      await ladoDaRua({ x0: xb, z0: za, comp: za - zb, lado: -1, lista: listaDa('z', xs[i + 1]) ?? lista });
      await ladoDaRua({ x0: za, z0: xa, comp: xb - xa, lado: -1, eixo: 'x', lista: listaDa('x', zs[j]) ?? lista });
      await ladoDaRua({ x0: zb, z0: xa, comp: xb - xa, lado: 1, eixo: 'x', lista: listaDa('x', zs[j + 1]) ?? lista }); } };
  // um BAIRRO de fundo: quarteirões em grade preenchendo uma área (fora das ruas), pra cidade não terminar no vazio
  const bairro = async ({ x0, x1, z0, z1, passo = 22, lista, evita = () => false }) => {
    for (let x = x0; x <= x1; x += passo) for (let z = z0; z <= z1; z += passo) { if (evita(x, z)) continue;
      const p = await poe(lista[Math.floor(R() * lista.length)], { x: x + (R() - .5) * 4, z: z + (R() - .5) * 4, rot: Math.floor(R() * 4) * Math.PI / 2, centro: true });
      p.g.updateMatrixWorld(true); p.bb.setFromObject(p.g); if (invade(pecas.find(q => q.g === p.g))) tira(p); } };
  // MOBILIÁRIO e CARROS ao longo da calçada
  const enfeita = async ({ x, z0, comp, lado = 1, itens, passo = 7, recuo = 4.2, pula = () => false }) => {
    const r = []; for (let z = z0; z > z0 - comp; z -= passo * (.7 + .6 * R())) { const it = itens[Math.floor(R() * itens.length)]; if (pula(z)) continue;
      r.push(await poe(it.chave, { x: x + lado * (it.recuo ?? recuo), z, rot: (it.rot ?? 0) + (lado > 0 ? -Math.PI / 2 : Math.PI / 2), esc: it.esc, alt: it.alt, centro: true })); }
    return r; };
  // LOTES (cidade rural / subúrbio): casas RECUADAS da estrada, cada uma no seu terreno, com cerca na frente (com vão do portão) e
  // árvores nas laterais do quintal; frentes de lote irregulares. lista = [{ chave, alt, tinge: [[cor, k], ...] }]
  const lotes = async ({ x0, z0, comp, lado = 1, lista, recuo = [11, 17], frente = [22, 32], cerca = null, arvores = [], evita = () => false, eixo = 'z' }) => {
    // eixo 'z': a estrada corre em z na linha x = x0; eixo 'x': corre em x na linha z = x0 (z0 = começo, avançando pra +x)
    const EZ = eixo === 'z', P2 = (perp, ao) => EZ ? { x: perp, z: ao } : { x: ao, z: perp }, dir = EZ ? -1 : 1;
    const rotCasa = EZ ? (lado > 0 ? -Math.PI / 2 : Math.PI / 2) : (lado > 0 ? Math.PI : 0), rotCerca = EZ ? Math.PI / 2 : 0;
    const lo = b => EZ ? b.min.z : b.min.x, hi = b => EZ ? b.max.z : b.max.x;
    const r = []; let a = z0, passoCerca = 0;
    while (Math.abs(a - z0) < comp) { const fr = P.lerp(frente[0], frente[1], R()), ac = a + dir * fr / 2; if (Math.abs(a + dir * fr - z0) > comp) break; a += dir * fr; if (evita(ac)) continue;   // o lote não passa do fim do trecho (senão a cerca invade a estrada)
      const it = lista[Math.floor(R() * lista.length)], rec = P.lerp(recuo[0], recuo[1], R());
      const p = await poe(it.chave, { ...P2(x0 + lado * rec, ac), rot: rotCasa + (R() - .5) * .1, alinhaFrente: true, centro: true, alt: it.alt, tinge: it.tinge ? it.tinge[Math.floor(R() * it.tinge.length)] : undefined });
      const eu = pecas.find(q => q.g === p.g); if (hi(eu.bb) - lo(eu.bb) > fr - 2 || invade(eu)) { tira(p); continue; } r.push(p);
      if (cerca) { if (!passoCerca) { const c0 = await poe(cerca, { x: 0, z: 0 }); const b = c0.bb; passoCerca = Math.max(b.max.x - b.min.x, b.max.z - b.min.z); tira(c0); }
        for (let k = -fr / 2 + passoCerca / 2; k < fr / 2 - passoCerca / 2; k += passoCerca) if (Math.abs(k) > 1.6) await poe(cerca, { ...P2(x0 + lado * (rec - 3.5), ac + k), rot: rotCerca, centro: true }); }
      // árvores nas laterais do quintal (fora da largura da casa)
      for (const s of [-1, 1]) if (arvores.length && R() < .75) { const at = s > 0 ? Math.max(hi(eu.bb) + 2.5, ac + 2) : Math.min(lo(eu.bb) - 2.5, ac - 2);
        if (Math.abs(at - ac) < fr / 2 - 1) await poe(arvores[Math.floor(R() * arvores.length)], { ...P2(x0 + lado * (rec + 2 + R() * 9), at), alt: 6 + R() * 6, rot: R() * 6.28, centro: true }); } }
    return r; };
  // POSTES de madeira com FIAÇÃO (3 fios com barriga entre um poste e outro), ao longo de z na linha x
  const postes = async ({ x, z0, z1, passo = 32, chave = 'pe:pole_wood_a_lod_0.glb', alt = 9 }) => {
    const topos = []; for (let z = z0; z >= z1; z -= passo * (.9 + .2 * R())) { const p = await poe(chave, { x, z, alt, rot: Math.PI / 2 + (R() - .5) * .08, centro: true }); topos.push([x, alt - .35, z]); }
    const fio = P.mat({ cor: '#1a1a1a' });
    for (let i = 0; i + 1 < topos.length; i++) for (const dx of [-.7, 0, .7]) { const a = new THREE.Vector3(topos[i][0] + dx, topos[i][1] - (dx ? 0 : .4), topos[i][2]), b = new THREE.Vector3(topos[i + 1][0] + dx, topos[i + 1][1] - (dx ? 0 : .4), topos[i + 1][2]);
      const pts = []; for (let k = 0; k <= 8; k++) { const u = k / 8, v = a.clone().lerp(b, u); v.y -= 1.1 * 4 * u * (1 - u); pts.push(v); }
      grupo.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 8, .035, 3), fio)); }
    return topos; };
  // checagem geométrica (Doc §5): pares de prédios com caixas se cruzando mais que `tol` metros
  const intersecoes = (tol = .4) => { const out = []; const pr = pecas.filter(p => ehPredio(p.chave));
    for (let i = 0; i < pr.length; i++) for (let j = i + 1; j < pr.length; j++) { const a = pr[i].bb, b = pr[j].bb;
      const ix = Math.min(a.max.x, b.max.x) - Math.max(a.min.x, b.min.x), iz = Math.min(a.max.z, b.max.z) - Math.max(a.min.z, b.min.z);
      if (ix > tol && iz > tol) out.push([pr[i].chave, pr[j].chave, +ix.toFixed(2), +iz.toFixed(2)]); } return out; };
  return { grupo, pecas, poe, rua, cruzamento, ladoDaRua, bairro, enfeita, intersecoes, trecho, grade, lotes, postes };
}
