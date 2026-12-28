"""R09: continua DENTRO da luta aprovada (194), depois do último quadro. gera 311; o que é novo está em videos/311-ep2p2-r09/fim.js"""
import re, shutil
R='/home/user/Teste-/'; s=open(R+'videos/310-ep2p2-r08b/index.html').read()
def t(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
s=re.sub(r'<!-- .*? -->','<!-- EP2 · PARTE 2 REFEITA · R09 · depois da luta. Gerado por tools/monta_r09.py: não editar aqui, editar fim.js -->',s,count=1,flags=re.S)
s,n=re.subn(r'dur:85\.55','dur:84',s); assert n==1
t("import * as FL from '../../lib/falas.js';","import * as FL from '../../lib/falas.js'; import { fim, MK } from './fim.js';")
t("VOZ = await FL.voz('r08', 58.3)","VOZ = await FL.voz('r09', -DUR)")
s,n=re.subn(r"\{ misseis: \[\[.*?\]\] \}\)","{ misseis: MK.misseis(DUR) })",s); assert n==1
t("  S.update = t => { t = Math.min(t, DUR - 1e-3); const i","  const N9 = await fim({ A, S, K, CQ, CO, X2, TEL, B, H: Math.PI / 2, FX, W, LF });\n  S.update = w => { const t = DUR + w, i")
t("pose(a); X2.anelNormal();","N9.pose(w); X2.anelNormal();")
t("    // ── aplica\n","    { const r = N9.plano(w, { hQ, pQ, hO, pO, sQ, sO }); C0 = r.c; tr = r.tr ?? .0016; rol = r.r ?? 0; lz = r.luzes ?? []; olhos = r.olhos ?? 0; lam = r.lam ?? [0, 0]; jaw = r.jaw ?? 0; semO = !!r.semO; hud = r.hud ?? null; forca = r.forca ?? .8; brO = r.brO ?? 1; lev = 0; prop = 0; claro = r.claro ?? 0; lin = 0; depois.length = 0; r.dep?.forEach(f => depois.push(f)); }\n    // ── aplica\n")
t("TEL.verde(.9);","TEL.verde(N9.verde(w), [-14, -36, -345]); N9.cena(w, t);")
t("const pre = s(DUR - 1.1, DUR - .35, t);","const pre = N9.preto(w);")
open(R+'videos/311-ep2p2-r09/index.html','w').write(s); shutil.copy(R+'videos/194-luta-completa-p2/cenas.js',R+'videos/311-ep2p2-r09/cenas.js')
