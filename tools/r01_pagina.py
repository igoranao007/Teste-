"""Parte 2 refeita, cena R01 (o agarrão): nasce da página da última cena da Parte 1 (mesmo lugar, mesmas poses, mesmo quadro final) e continua dali. uso: python3 tools/r01_pagina.py"""
import glob, re
s = open('videos/296-ep2p1-c15d-cerco/index.html').read(); F = 202.58
def tr(a, b, n=1):
    global s
    assert s.count(a) >= 1, a[:80]; s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
tr('RF.rua(K, cena, S, { praca: true,', 'RF.rua(K, cena, S, { praca: true, cidade: false,')
tr('dur:202.58', 'dur:231.2'); tr("CN.abrir('c15d'", "CN.abrir('p16n'"); tr('K.dur', 'FIM0', 0); tr('window.SETUP = async () => {', 'const FIM0 = 202.58; window.SETUP = async () => {'); tr("import { foto, mistura }", "import * as LA from '../../lib/luta_ar.js'; import * as BNO from '../../lib/barloth_noite.js'; import { foto, mistura }")
tr("[-.36, 42.8, 1.45, 19.6], [0, 37.2, 1.25, 22.2], [.5, 28, 1.4, 24]", "...ROTA"); tr("  // ═══ trajetos ═══", open('videos/292-ep2p2-r01/rota.js').read() + "\n  // ═══ trajetos ═══")
tr("VO.dinamica(emV, 0, FIM + .4,", "VO.dinamica(emV, 0, FIM + 29.2,"); tr("if (t > FIM - .5) q.rol *=", "if (t > FIM - .5 && t < FIM + .1) q.rol *="); tr("const x = 0", "const x = 0") if False else None
tr("{ x: 35.2, z: 22.5 }; return Math.atan2(q.x - p.x, q.z - p.z)", "{ x: 35.2, z: 22.5 }; if (t > FIM + 3) return RUMO(t); return Math.atan2(q.x - p.x, q.z - p.z)")
tr("Math.ceil(FIM * 30) + 2", "Math.ceil((FIM + 30) * 30) + 2", 0)
i = s.rindex('};\n</script>'); s = s[:i] + open('videos/292-ep2p2-r01/depois.js').read() + s[i:]
s = re.sub(r'<!-- EP2.*?-->', '<!-- EP2 · PARTE 2 REFEITA · R01 · O AGARRÃO. Continua do último quadro da Parte 1. Gerada por tools/r01_pagina.py (a base é a cena 15 D–F) -->', s, count=1, flags=re.S)
open('videos/292-ep2p2-r01/index.html', 'w').write(s)
