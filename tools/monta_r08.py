"""R08: a luta aprovada (193 + 194), MESMOS golpes, cortes e câmeras, no telhado novo (lib/telhado.js), com o olho direito da máscara furado e a mandíbula do Oliveira nas falas. gera 309 e 310."""
import re, shutil
R='/home/user/Teste-/'
def gera(de, para, off, mis, sangue):
    s=open(f'{R}videos/{de}/index.html').read()
    def t(a,b):
        nonlocal s; assert s.count(a)==1,(de,s.count(a),a); s=s.replace(a,b)
    s=re.sub(r'<!-- .*? -->',f'<!-- EP2 · PARTE 2 REFEITA · R08 · a luta aprovada ({de}) no telhado novo. Gerado por tools/monta_r08.py: não editar aqui -->',s,count=1,flags=re.S)
    t("import * as MC from '../../lib/mocap.js';","import * as MC from '../../lib/mocap.js'; import * as TH_ from '../../lib/telhado.js'; import * as FL from '../../lib/falas.js';")
    t("...TE.LUZ }","...TH_.LUZT }")
    s,n=re.subn(r"luzExp: \.3, misseis: \[\[.*?\]\] \}\)","luzExp: .3, casa: false, misseis: [] })",s); assert n==1
    t("X2 = LT.tec(A),",f"X2 = LT.tec(A), TEL = await TH_.telhado(A, S, {{ misseis: {mis} }}), VOZ = await FL.voz('r08', {off}),")
    s,n=re.subn(r"K\.olhos\(olhos\); (K\.lamina\([^)]*\); )A\.queixo\(-1\.18 \+ 1\.45 \* cl\(jaw\), 27\);",lambda m:"K.olhos(olhos); K.furado(true); "+m[1]+f"A.queixo(-1.18 + 1.45 * cl(Math.max(jaw, VOZ('oliveira', t))), 27); TEL.em(t, S.camera); TEL.verde(.9); TEL.sangue({sangue});",s); assert n==1
    open(f'{R}videos/{para}/index.html','w').write(s); shutil.copy(f'{R}videos/{de}/cenas.js',f'{R}videos/{para}/cenas.js')
gera('193-luta-completa-p1','309-ep2p2-r08a',0,'[[-54, -22, -70, 3, 15], [70, -20, -80, 14, 15], [-34, -22, -120, 24, 15], [52, -24, -110, 36, 15]]','s(20, 30, t)')
gera('194-luta-completa-p2','310-ep2p2-r08b',58.3,'[[-54, -22, -70, 4, 15], [70, -20, -80, 19, 15], [-34, -22, -120, 31, 15], [52, -24, -110, 47, 15], [-60, -22, -100, 62, 15]]','1')
