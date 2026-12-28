"""gera videos/307-ep2p2-r07/index.html a partir da 305: mesmo terraço, mesmo elenco, e as poses do fim da luta (Luan encostado, Quazin ajoelhado) continuando do segundo em que a 305 acabou. A cena fica em chegada.js"""
R='/home/user/Teste-/'; s=open(R+'videos/305-ep2p2-r06b/index.html').read()
FIM=158.56; OFF0=101.6; LOC=round(FIM-OFF0,2)
E={'16':(132.5,2.24),'17':(140.94,1.6)}
def t(a,b,n=1):
    global s; assert s.count(a)>=1,(a,s.count(a)); s=s.replace(a,b)
import re
s=re.sub(r'<!-- .*? -->',"<!-- EP2 · PARTE 2 REFEITA · R07 A · A CHEGADA DO OLIVEIRA. Plano: entrega/ep2/relatorios/COREOGRAFO.md, parte 2, tabela A. Gerado por tools/monta_r07.py -->",s,count=1,flags=re.S)
t("await CN.abrir('r06b', PR.LUZ16)","await CN.abrir('r07', PR.LUZ16)")
t("const OFF = 101.6",f"const OFF = {-LOC}")
t("e = n => K.J.em('p16_' + n) - OFF, f = n => K.J.fim('p16_' + n) - OFF",f"e = n => ({{ 16: {E['16'][0]-OFF0:.3f}, 17: {E['17'][0]-OFF0:.3f} }})[n], f = n => ({{ 16: {sum(E['16'])-OFF0:.3f}, 17: {sum(E['17'])-OFF0:.3f} }})[n]")
t("(K.dur - OFF)",str(LOC)); t("FIM: K.dur","FIM: 0")
t("import { luta } from './luta.js'","import * as LG from '../../lib/luta_ar.js'; import * as FMC from '../../lib/farmacia.js'; import { drone } from '../../lib/drone2.js'; import { chegada } from './chegada.js'")
i=s.index("  await luta({"); j=s.index("});",i)
s=s[:i]+"  await K.ator('oliveira', { par: null, rota: ret }); const OL = K.el.oliveira, CO = OL.C;\n"+s[i:j].replace("await luta({","await chegada({ OL, CO, FMC, LG, drone,").replace("P, E2,","P, E2,",1)+s[j:]
open(R+'videos/307-ep2p2-r07/index.html','w').write(s)
