// CENA 17 C · os tempos (a página e o som leem daqui). Tudo em segundos de verdade; rit(t) = tempo da ação (câmera lenta nos impactos).
const m = {}; let t = 0; const p = (n, d) => { t = Math.round((t + d) * 1000) / 1000; m[n] = t; };
p('FECHA', 1.9); p('ACORDA', 1.0); p('C1', .2); m.ANDA = m.C1 + .9; p('C2', 3.1); p('C3', 1.7); m.ABAIXA = m.C3 - .35; p('AGARRA', .75); p('C4', .85); m.ERGUE = m.C4 - .1; p('C5', 2.3); p('VIRA', 2.4); p('LAN', 1.75);
p('CIDADE1', .9); p('DENTRO1', 1.15); p('IN1', 2.7); p('LADO1', 1.75); p('OUT1', .9); p('SOLTA1', 1.0); p('B2', 1.9); p('B3', 1.5); p('Q2', 1.7); m.SOCOS = [m.SOLTA1 + .85, m.SOLTA1 + 1.5, m.B2 + .45];
p('TV2', 2.3); p('IN2', 2.6); p('G2', 1.15); p('G3', 1.6); p('G4', 1.8); m.OLHO = m.G4; p('FL2', 1.7); p('SAI2', .25); p('Q3', 4.3); p('IN3', 1.9); p('K2', 2.0); p('K3', 1.8); p('PC', 2.0); m.ROMPE = m.PC + .8;
p('P2', 3.3); p('P3', 1.9); p('SK', 2.2); p('TH', 1.75); p('PASSA', 2.3); p('H2', .75); p('BL', 1.3); p('F2', .55); p('F3', .75); p('TK', .30); p('LD', 1.25); p('L2', 2.0); p('L3', 2.9); m.DC = m.L3 - .9; p('L4', 3.4); m.PISA = m.DC + 4.5; m.MAO = m.L4 + 1.2; p('FIM', 3.6);
export const M = m, DUR = m.FIM;
export const RIT = [[0, 1], [m.IN1, .15], [m.OUT1 - .05, 1], [m.IN2, .36], [m.IN2 + .95, 1], [m.IN3, .13], [m.K2, 1], [m.TK, .17], [m.LD, 1]];
export const rit = x => { let a = 0; for (let i = 0; i < RIT.length; i++) { const [t0, v] = RIT[i], t1 = RIT[i + 1]?.[0] ?? 1e9; if (x <= t0) break; a += (Math.min(x, t1) - t0) * v; } return a; };
