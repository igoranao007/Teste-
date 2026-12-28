// volume da voz por quadro, pras páginas que não usam lib/cena.js: const V = await voz('r08', off); V('oliveira', t) → 0…1
export async function voz(id, off = 0) { const J = await fetch(new URL(`../material/ep2/${id}.json`, import.meta.url)).then(r => r.ok ? r.json() : { falas: {}, voz: {} }).catch(() => ({ falas: {}, voz: {} }));
  return (q, t) => { t += off; for (const [n, f] of Object.entries(J.falas)) if (f.q === q && t >= f.t && t < f.t + f.d) { const L = J.voz[n] ?? [], i = (t - f.t) * 30, a = L[i | 0] ?? 0, b = L[(i | 0) + 1] ?? 0; return a + (b - a) * (i % 1); } return 0; }; }
