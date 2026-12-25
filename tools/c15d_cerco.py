"""Parte 1, última cena (15 D-F), voo refeito a pedido do diretor: "pq o Luan saía e voltava? ele deveria cercar e rodear". Nasce da página 245 (que fica guardada); muda só o trajeto do planador. uso: python3 tools/c15d_cerco.py"""
s = open('videos/245-ep2p1-c15d/index.html').read()
def tr(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
def linha(ini, novo):
    global s
    i = s.index(ini); j = s.index('\n', i); s = s[:i] + novo + s[j:]
# o cerco: volta fechada em torno dos dois, sempre no mesmo sentido, saindo de onde ele parou e chegando onde vai parar. Nunca passa de R metros deles
tr("  // entrada: passa por cima, solta a bomba,", """  const roda = (t0, A, t1, B, o = {}) => { const R_ = o.R ?? 8.4, h = o.h ?? 4.6, zc = o.zc ?? 21.2, c = t => cx(t) + (o.dx ?? 0), a0 = Math.atan2(A[0] - c(t0), A[2] - zc), a1 = Math.atan2(B[0] - c(t1), B[2] - zc), r0 = Math.hypot(A[0] - c(t0), A[2] - zc), r1 = Math.hypot(B[0] - c(t1), B[2] - zc), T = t1 - t0, d0 = ((a0 - a1) % (2 * PI) + 2 * PI) % (2 * PI), n = Math.max(0, Math.round(((o.v ?? 12.5) * T / (R_ * .84) - d0) / (2 * PI))), G = d0 + n * 2 * PI; for (let t = t0; t <= t1 + .01; t += .14) { const u = P.clamp((t - t0) / T), e_ = .45 * u * u * (3 - 2 * u) + .55 * (u + (u * u * (3 - 2 * u) - u) * .5), g = a0 - G * e_, m = s(0, .20, u) * (1 - s(.80, 1, u)), rr = L(L(r0, r1, u), R_, m); pv(t, c(t) + sen(g) * rr, L(L(A[1], B[1], u), h + .9 * sen(g * 1.0 + 1), m), zc + Math.cos(g) * rr * L(1, o.ac ?? .50, m)); } };
  // entrada: passa por cima, solta a bomba,""")
linha("  vs_(f(7), [[1.2,", "  roda(f(7) + .62, [31.1, 2.3, 20.6], e(9) - .22, [23.6, 2.4, 19.7]);")
linha("  vs_(f(9), [[.8,", "  roda(f(9) + .5, [25.5, 2.4, 18.8], e(11) - .62, [30.4, 1.95, 21.1], { R: 7.8, h: 4.2 });")
linha("  vs_(f(11), [[1.0,", "  roda(f(11) + .62, [30.4, 1.95, 21.2], HOV - .22, [25.9, 2.25, 19.4], { R: 6.8, h: 3.9, ac: .42, zc: 21.4 });")
linha("  vs_(f(13), [[.85,", "  roda(f(13) + .47, [31.0, 2.35, 20.8], e(15) - .27, [23.9, 2.45, 20.0], { R: 6.6, h: 3.7 });")
linha("  vs_(AP, [[.5, 26.5", "  roda(AP + .1, [23.9, 2.45, 20.0], e(16) - .52, [35.3, 2.25, 21.4], { R: 7.6, h: 4.4 });")
# o golpe: abre a volta por cima do bar, sem sumir, e mergulha
linha("  vs_(f(17), [[1.0,", "  roda(f(17) + .52, [35.0, 2.25, 21.5], D1 - 2.9, [17.0, 7.2, 19.6], { R: 9.6, h: 6.0, v: 13.5, ac: .36, zc: 21.9 });")
linha("  vs_(D1, [[-4.4,", """  vs_(D1, [[-2.5, 11.5, 8.0, 19.6], [-2.05, 6.0, 7.2, 20.3], [-1.6, 6.4, 4.8, 21.0], [-1.2, 11.8, 3.0, 21.1], [-.42, 30.4, 2.55, 20.9], [0, 41.5, 3.0, 20.5], [.4, 50, 6.4, 17.0], [.9, 56, 12.5, 11.5], [1.6, 57, 19, 5.0]]);
  // enquanto o pai morre ele NÃO vai embora: fica rodando lá no alto, devagar, feito urubu
  { const a0 = D1 + 2.6, a1 = VOLT - .3; for (let t = a0; t <= a1; t += .5) { const u = t - a0, g = 1.9 + u * .50; pv(t, 36 + sen(g) * L(24, 15, s(0, 20, u)), L(24, 20, s(0, 6, u)) + 1.5 * sen(u * .37), 14.5 + Math.cos(g) * 8); } }""")
linha("  vs_(VOLT, [[-.6,", "  { const g1 = 1.9 + (VOLT - .3 - D1 - 2.6) * .50, x = t => { const u = P.clamp((t - VOLT + .3) / 5.6), g = g1 + (Math.ceil((g1 + 1.9) / (2 * PI)) * 2 * PI - 1.9 + 2 * PI - g1) * u, r = L(15, 3.4, s(0, .9, u)); return [36 + sen(g) * r, L(20, 2.6, s(0, .92, u)), L(14.5, 20.6, s(0, .8, u)) + Math.cos(g) * r * L(.53, .55, u)]; }; for (let t = VOLT; t < VOLT + 5.1; t += .16) pv(t, ...x(t)); }")
# o fim: voltas cada vez mais rápidas em volta do Quazin, abre a última e entra reto. A câmera nunca perde ele
linha("  vs_(MACRO, [[1.6,", "  { const cx0 = 35.4, a0 = MACRO + 1.15, a1 = FIM - 4.35, g0 = Math.atan2(39.7 - cx0, 22.1 - 21), G = 3 * 2 * PI + g0 - Math.atan2(41.2 - cx0, 18.2 - 21); for (let t = a0; t <= a1 + .01; t += .12) { const u = P.clamp((t - a0) / (a1 - a0)), g = g0 - G * (.35 * u + .65 * u * u), rr = L(4.4, 7.2, s(0, .35, u)); pv(t, cx0 + sen(g) * rr, L(1.95, 4.4, s(0, .5, u)) + .6 * sen(g + 1) * s(0, .3, u), 21 + Math.cos(g) * rr * L(1, .46, s(0, .25, u))); } }")
tr("vs_(FIM, [[-5.6, 152, 15, -5], [-4.3, 139, 11.5, -4], [-3.2, 114, 7.5, -3], [-2.45, 94, 5.0, -2.5], [-1.8, 76, 3.6, -1.2],", "vs_(FIM, [[-3.95, 48.0, 5.6, 14.0], [-3.5, 56.5, 8.0, 6.0], [-3.0, 69, 9.6, -2.6], [-2.55, 79.5, 9.0, -7.0], [-2.15, 84.5, 6.6, -5.2], [-1.75, 75.5, 4.2, -1.4],")
tr("PAS = [f(7) + 3.98, f(13) + 4.18, AP + 3.55, PASS]", "PAS = [f(7) + 2.6, f(9) + 3.2, f(13) + 3.0, AP + 3.2, PASS]")
tr("LIGA = t => (t < D1 + 14 || t > VOLT - .5)", "LIGA = t => t >= 0")
tr(" + (t > MACRO + 1.0 && t < FIM - 6.4 ? PI * s(MACRO + 1.0, MACRO + 1.7, t) : 0)", "")
# de cima: o rastro verde fecha o anel em volta dos dois
tr("[AP + 2.95, (u, t) => chP(t, -3.1, .6, 1.6, { fov: 60, k: .40 })]", "[AP + 2.95, u => { const x = cx(K.t); return W([x + .6 + .25 * u, 15.5 - .5 * u, 16.8], [x + .3, .2, 21.6], 50, { tr: .002 }); }]")
tr("FA = u => [[38.7 + .08 * u, .80, 17.0], [37.5, 1.50, 22.5], 48,", "FA = u => [[37.4 + .08 * u, .85, 14.2], [36.4, 2.05, 22.5], 50,")
# o mesmo planador tecnológico da Parte 2, pra não trocar de modelo na emenda
tr('PN.planador(cena)', 'PN.planador(cena, { tech: true })')
import re
s = re.sub(r'(<script>VIDEO=)', r'<!-- voo refeito: ele cerca e não vai embora (tools/c15d_cerco.py) -->\n\1', s, count=1)
open('videos/296-ep2p1-c15d-cerco/index.html', 'w').write(s)
