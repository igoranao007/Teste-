// R07 B · OS TRÊS PRÉDIOS · os tempos (a página e o som leem daqui). rit(t) = tempo da ação (câmera lenta nos impactos)
const m = {}; let t = 0; const p = (n, d) => { t = Math.round((t + d) * 1000) / 1000; m[n] = t; };
p('CEU2', 2.3); p('DENTRO1', 2.6); p('IN1', 2.0); p('LADO1', 1.75); p('OUT1', .9); p('SOLTA1', 1.0); p('B2', 1.9); p('B3', 1.5); p('Q2', 1.7); m.SOCOS = [m.SOLTA1 + .85, m.SOLTA1 + 1.5, m.B2 + .45];
p('TV2', 2.3); p('IN2', 2.0); p('G2', 1.15); p('G3', 1.6); p('G4', 1.8); m.OLHO = m.G4; p('FL2', 1.7); p('SAI2', .25); p('MS0', 3.6);
p('MS1', 1.9); m.ROLA = m.MS1 + .15; p('MS2', 1.15); p('BUM', .55); p('FURO', .85); p('COT', .55); m.CRAVA = m.COT + .75; m.PUXA = m.COT + 1.55; p('Q3', 2.9);
p('IN3', .75); p('K2', 2.0); p('K3', 1.6); p('PC', 1.8); m.ROMPE = m.PC + .8;
p('P2', 3.3); p('P3', 1.9); p('SK', 2.2); p('TH', 1.75); p('PASSA', 2.5); p('H2', .75); p('BL', 1.3); p('F2', .55); p('F3', 1.15); p('LD', .30); p('L2', 2.2); p('L3', 3.4); p('L4', 3.0); m.LAM1 = m.L4 - .5; m.LAM2 = m.L4 + .75; m.DC = m.L4 - 1.0; m.PARA = m.L4 + 2.6; p('FIM', 4.6);
export const M = m, DUR = m.FIM;
export const RIT = [[0, 1], [m.IN1, .15], [m.OUT1 - .05, 1], [m.IN2, .36], [m.IN2 + .95, 1], [m.IN3, .13], [m.K2, 1]];
export const rit = x => { let a = 0; for (let i = 0; i < RIT.length; i++) { const [t0, v] = RIT[i], t1 = RIT[i + 1]?.[0] ?? 1e9; if (x <= t0) break; a += (Math.min(x, t1) - t0) * v; } return a; };
