"""gera videos/305-ep2p2-r06b/index.html: cabeça + peças do fim vindas da 303 (encostado, ajoelhado, máscara) com o relógio deslocado em OFF; o miolo da luta fica em luta.js"""
import re, json
R='/home/user/Teste-/'; s=open(R+'videos/303-ep2p2-r06/index.html').read(); L=s.split('\n')
def linha(ini): 
    r=[l for l in L if l.strip().startswith(ini)]; assert len(r)==1,(ini,len(r)); return r[0]
def bloco(ini,fim):
    i=next(k for k,l in enumerate(L) if l.strip().startswith(ini)); j=next(k for k in range(i+1,len(L)) if L[k].strip().startswith(fim)); return '\n'.join(L[i:j])
OFF=101.6
cab=s[:s.index("<script>VIDEO=")]
cab=re.sub(r'<!-- .*? -->',"<!-- EP2 · PARTE 2 REFEITA · R06 (v2) · LUAN × QUAZIN NO TERRAÇO, 2:30. Roteiro da luta: entrega/ep2/relatorios/COREOGRAFO.md, parte 1. O Quazin só quer a porta; o Luan não deixa. Gerado por tools/monta_r06b.py -->",cab,flags=re.S)
imp=linha("import * as P").replace("import { adaga } from","import * as CH from '../../lib/chao.js'; import { ferido } from '../../lib/ferido.js'; import { luta } from './luta.js'; import { adaga } from")
sh=lambda x: x.replace("K.J.v('luan', t)","K.J.v('luan', t + OFF)").replace("K.J.v('quazin', t)","K.J.v('quazin', t + OFF)").replace("K.dur","(K.dur - OFF)")
c1=linha("const { THREE } = P")
marcas=linha("const LEV = 3.4").split("; if (location.search)")[0]
fim='\n'.join(sh(x) for x in [linha("const XL = .02"),linha("const SM = [0, 1, 2]"),bloco("const encosta = t","const corte ="),linha("const corte ="),linha("const olho = ()"),bloco("const joelho = (C, t)","const P0 = v3"),linha("const P0 = v3")])
elenco=sh(bloco("const ret = [[0, 0, 0, 0]","const V = await PN"))
s2=f"""{cab}<script>VIDEO={{w:1920,h:1080,fps:30,dur:154}}</script><script src="../../lib/boot.js"></script>
<style>#stage{{background:#000;overflow:hidden}}.layer{{position:absolute;inset:0;width:100%;height:100%}}</style></head><body><div id="stage"></div>
<script type="module">
{imp}
{c1}
window.SETUP = async () => {{
  const OFF = {OFF}, K = await CN.abrir('r06b', PR.LUZ16), {{ cena, S, vx }} = K, e = n => K.J.em('p16_' + n) - OFF, f = n => K.J.fim('p16_' + n) - OFF;
{marcas}; 
  // ═══ elenco ═══
{elenco}
  const V = await PN.planador(cena, {{ tech: true }}), AD = adaga(cena), B = await MC.banco(), os = (C, n = 'spine.005') => C.W(n);
  // ═══ o fim (igual à imagem do trailer): relógio próprio, t − OFF ═══
{fim}
  await luta({{ P, E2, CN, FX, PW, PG, PN, TE, TR_, GU, LV, RU, VV, MC, R, PR, CH, ferido, K, OFF, LU, Q, CL, CG, CQ, KZ, sanM, V, AD, B, os, SM, encosta, corte, olho, joelho, XL, PAR }});
}};
</script></body></html>
"""
open(R+'videos/305-ep2p2-r06b/index.html','w').write(s2)
J=json.load(open(R+'material/ep2/r06.json')); F=J['falas']; V=J['voz']
o={'dur':154.0,'falas':{'r06_02':{'q':'quazin','t':23.95,'d':.9,'tx':'Volta aqui!'},'r06_03':{'q':'luan','t':65.4,'d':1.2,'tx':'Por que tu não cai?!'},'p16_16':{**F['p16_16'],'t':round(F['p16_16']['t']+OFF,2)},'p16_17':{**F['p16_17'],'t':round(F['p16_17']['t']+OFF,2)},'r06_01':{'q':'luan','t':143.9,'d':5.4,'tx':'Ela morreu naquela cadeira. Sentada. E ele lá, entregando formulário.'}},'voz':{**V,'r06_02':[.8]*27,'r06_03':[.8]*36,'r06_01':[.6]*160}}
import os
if not os.path.exists(R+'material/ep2/r06b.json'): json.dump(o,open(R+'material/ep2/r06b.json','w'),ensure_ascii=False)
