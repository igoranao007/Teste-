"""gera videos/308-ep2p2-r07b/index.html a partir da travessia antiga (276): o voo, o escritório e o apartamento continuam; entram o céu com a luz verde encolhendo, o míssil que abre a porta, a lâmina na junta do cotovelo e o pouso num telhado novo (lib/telhado.js)."""
import re
R='/home/user/Teste-/'; s=open(R+'videos/276-ep2p2-c17c/index.html').read()
def t(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def corta(a,b,novo):
    """troca do começo de a até o começo de b"""
    global s; i=s.index(a); j=s.index(b,i); s=s[:i]+novo+s[j:]
s=re.sub(r'<!-- .*? -->','<!-- EP2 · PARTE 2 REFEITA · R07 B · OS TRÊS PRÉDIOS. Plano: entrega/ep2/relatorios/COREOGRAFO.md, parte 2, tabela B. Gerado por tools/monta_r07b.py (a parte nova está em novo.js) -->',s,count=1,flags=re.S)
t('dur:81.1','dur:73')
t("import { M, rit, DUR } from './cenas.js';","import * as TH_ from '../../lib/telhado.js'; import * as GU from '../../lib/guerra.js'; import * as RU from '../../lib/ruina.js'; import { M, rit, DUR } from './cenas.js'; import { novo } from './novo.js';")
t("...TE.LUZ })","...TH_.LUZT })")
t("const { AGARRA, LAN, IN1, OUT1, Q2, IN2, FL2, SAI2, Q3, IN3, PC, ROMPE, SK, TH, BL, TK, LD, DC } = M,","const AGARRA = -60, LAN = -50, TK = -1, { IN1, OUT1, Q2, IN2, FL2, SAI2, Q3, IN3, PC, ROMPE, SK, TH, BL, LD, DC } = M,")
# efeitos do chão: no lugar do pouso novo
corta("  const F = { faiscas:","  const A = await LU.arena","""  const LX = -4.5, LZ = .1, F = { faiscas: [], ondas: [{ t: aBL, p: [0, 54.6, -46], tam: 3.0 }, { t: aBL + .05, p: [0, 54.6, -46], tam: 1.8 }, { t: aLD, p: [LX, .1, LZ], tam: 6 }, { t: aLD + .08, p: [LX, 1, LZ], tam: 3 }], poeira: [{ t: aLD, p: [LX, 0, LZ], tam: 2.4, n: 20, dur: 3.4 }, { t: aLD + .1, p: [LX + 1.4, 0, LZ - 1], tam: 1.7, n: 12, dur: 2.8 }], cacos: [{ t: aLD, p: [LX, .1, LZ], n: 46, v: 6 }], rachas: [{ t: aLD, p: [LX, 0, LZ], tam: 4.2 }, { t: aLD + .03, p: [LX + .9, 0, LZ - .7], tam: 2.6 }], explosoes: [] }, G0 = { crateras: [], paredes: [], colunas: [], laminas: [], brasas: [] };
""")
t("{ ...F, luzExp: .3, misseis: [[-54, -60, 6, 16], [60, -70, 27, 16], [-20, -120, 60, 16]] })","{ ...F, casa: false, luzExp: .3, misseis: [] })")
t("QBR = T2.quebra(cena, { IMP: -60, GB: -59 }); T2.marcas(K);","TEL = await TH_.telhado(A, S, { fora: (x, z) => z > 20 && z < 330 && x > -10 && x < 40 }); T2.marcas(K);")
# corpos: o chão antigo sai, entra o que está em novo.js
corta("  const D0 = MC.duelo(","  const dedos =","")
corta("  const Oc = V(OX","  const T1 = PW.trilho","  const gT0 = () => V(0, 1.6, 0);\n")
corta("T6 = PW.trilho([[0, ...POSQ(BL)","  const fase = t =>","T6 = PW.trilho([[0, ...POSQ(BL).toArray()], [.12, ...POSQ(BL + .001).add(V(0, -.05, 0)).toArray()], [.6, -1.0, 40, -33], [1.2, -3.2, 17, -14], [aLD - aBL, LX, .22, LZ]]);\n")
corta("  const fase = t =>","  S.update = t =>","  const fase = t => t < M.DENTRO1 + .1 ? 'ceu' : t < IN1 - .3 ? 'nada' : t < M.SOLTA1 ? 'escr' : t < Q2 ? 'briga' : t < IN2 - .3 ? 'nada' : t < SAI2 + .5 ? 'apto' : t < M.MS0 ? 'nada' : t < Q3 ? 'miss' : t < IN3 - .35 ? 'nada' : t < PC ? 'colu' : t < SK ? 'rompe' : t < TH ? 'sobe' : t < BL + .12 ? 'alto' : t < LD ? 'cai' : 'chao';\n\n")
t("QBR.em(t, null, { semResto: a >= aTK });","TEL.em(t, S.camera); let vK = 0, vP = null;")
t("X2.estrago(true, true);","X2.estrago(false, false);"); t("X2.vala(1, .14); X2.caixaAr(0, false); X2.caixaAr(2, false); X2.caixaAr(1, true); X2.predio(1, 20); A.amassar(1); A.cx.position.x = -8.35;","X2.vala(0, 0); X2.caixaAr(0, true); X2.caixaAr(2, true); X2.caixaAr(1, true); X2.predio(0, -1); A.amassar(0);"); t("X2.brasa(.16);","X2.brasa(0);")
t("let lz = [], C0 =","let RP = 0, lz = [], C0 =")
corta("    if (fz === 'pega') {","    else if (fz === 'tiro' || fz === 'escr')","    if (NV.corpo(fz, t, a, (g, d) => { G = g; dirV = d; }, q => { oOn = q; })) { }\n")
corta("    else if (fz === 'cai') {","    if (location.search && fz","    else if (fz === 'cai') { const w = a - aBL, p = T6.em(w); dirV = T6.vel(w).normalize(); PW.solto(EQ, a * 2, { k: .35, w: 6, curva: -.30, cab: -.3, maoL: [.34, .40, .10], maoR: [.36, .36, .14], fecha: .3 }); PW.rigido(EQ, p, QE(-1.35 - .25 * s(.6, aLD - aBL, w), PI * .15 + (H2 - PI * .15) * s(.5, aLD - aBL, w), .5 * w * (1 - s(.7, aLD - aBL, w)))); oOn = t < BL + .6; if (oOn) { paraO(t, .1, -46.35, 0, Yq(BL) + .5, { cab: .6, tro: .6 }); for (const [l, sg] of SG) MC.puxa(CO, l, W(CO, 'spine.004').add(V(sg * .06, -.62, .22)), 1); } dedos(.35, .95); }\n")
t("'colu') { const w = a - aI3; G =","'colu') { const w = a - aI3; RP = 1.15 + 5 * w; G =")
# planos
corta("    if (t < LAN + .9) { // ——— TERRAÇO","    else if (t >= M.DENTRO1 && t < OUT1)","    const plN = NV.plano(fz, t, a, { G, pQ, pO, hQ, hO, Mm });\n    if (plN) { const { c, tr: tq, r, luzes, ...x } = plN; X_(c[0], c[1], c[2], tq, r); lin = x.lin ?? 0; linP = x.linP ?? G; claro = x.claro ?? 0; corC = x.corC ?? corC; prop = x.prop ?? 1.1; if (x.met) { met = x.met; metP = pQ; metD = dirV; } olhos = x.olhos ?? olhos; vK = x.verde ?? 0; vP = x.verdeP ?? null; forca = x.forca ?? forca; lz.push(...(luzes ?? [])); if (x.luzV && G) luzV(...x.luzV); x.dep?.forEach(q => depois.push(q)); FS.push(...(x.fs ?? [])); }\n")
i=s.index("else if (t >= BL && t < LD) {"); j=s.index("    // ═══ cenários e estilhaços ═══",i); s=s[:i]+"\n"+s[j:]
corta("    if (a >= aTK - .02) {","    CA.em(a, ES_","    NV.estilhacos(a, ES_);\n")
corta("    // a água vem depois","    // ═══ aplica ═══","")
t("K.lamina(lam[0], lam[1]);","lam = NV.lam(t, fz); K.lamina(lam[0], lam[1]); K.furado(true); TEL.verde(vK, vP);")
t("if (fz === 'nada') oOn = qOn = false;","if (RP && G) { const q = new THREE.Quaternion().setFromAxisAngle(dirV, RP); for (const o of [OB, QB]) { o.position.sub(G).applyQuaternion(q).add(G); o.quaternion.premultiply(q); o.updateMatrixWorld(true); } } NV.depoisPose(fz, t, a, G); if (fz === 'nada') oOn = qOn = false;")
t("X2.levita(t, t > LAN - 1.1 && t < LAN ? s(LAN - 1.1, LAN, t) : 0);","X2.levita(t, 0);")
t("A.clarao(claro, corC);","A.clarao(claro, corC); NV.cena(t, a, fz, G); NV.fim?.(t);")
t("A.luzes(t, lz.slice(-7));","const kLz = fz === 'ceu' || fz === 'briga' || fz === 'miss' ? .52 : 1; A.luzes(t, lz.slice(-7).map(q => ({ ...q, int: q.int * kLz })));")
corta("  const mA = P.mat({ cor: '#9ab0c4'","  CO.em(0, 0, 0); A.Ol.pose","")
t("  S.update = t => {","  const NV = await novo({ P, E2, PR, PW, MC, GU, RU, LV, CH: ch, S, cena, K, CQ, CO, EQ, EO, A, X2, TEL, ABRE: [[-.2, .62, 5.2], [-.05, 1.2, 0], 45], B, M, rit, DUR, T6, POSQ, Yq, aBL, aLD, LX, LZ, YR, YO, s, s2: (x0, x1, x) => { x = cl((x - x0) / (x1 - x0)); return x * x * (3 - 2 * x); }, V, QE, W, voaO, presoQ, pulso, paraO, dedos, desloca, HOR: (inc = 1.2, y = PI, r = 0) => QE(inc, y, r), DEI: (inc = .95, y = 0, r = 0) => QE(-inc, y, r), SG, grupo });\n  S.update = t => {")
t("hO.clone().lerp(q, .5), 50, .002 + .004","hO.clone().lerp(q, .5), 60, .002 + .004")
open(R+'videos/308-ep2p2-r07b/index.html','w').write(s)
print([k for k in ('AGUA','PING','aTK','D0.','D1.','QBR','aLAN','OX,','M.PISA','M.MAO','M.L') if k in s])
