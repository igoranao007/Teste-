// uso: node tools/varre_ator.mjs <video> <nome do ator, ex. ator:gusta> [passo=1/15] — lista os quadros em que o ator aparece PELA METADE
// (parte dos ossos dentro do quadro e parte fora) ou colado na câmera — os "fantasmas" de borda. Mede pelos ossos projetados na câmera.
import { chromium } from 'playwright'; import http from 'http'; import { readFileSync, existsSync, statSync } from 'fs'; import path from 'path';
const [name, ator, passo = 1 / 15] = process.argv.slice(2), ROOT = process.cwd();
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.glb': 'model/gltf-binary', '.woff2': 'font/woff2' };
const s = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!existsSync(p) || statSync(p).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' }); r.end(readFileSync(p)); });
await new Promise(r => s.listen(0, r));
const b = await chromium.launch({ args: ['--enable-gpu', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 480, height: 270 } });
await p.addInitScript(() => { window.__render = true; });
await p.goto(`http://127.0.0.1:${s.address().port}/videos/${name}/index.html`); await p.waitForFunction(() => window.__ready);
const dur = await p.evaluate(() => window.VIDEO.dur);
for (let t = 0; t < dur; t += +passo) {
  const r = await p.evaluate(([t, ator]) => { window.__seek(t); const S = window.__S, c = S.camera; let a = null; S.scene.traverse(o => { if (o.name === ator) a = o; });
    if (!a || !a.visible) return null; const ossos = []; a.traverse(o => { if (o.isBone) ossos.push(o); }); let dentro = 0, perto = 9; const v = new (c.position.constructor)();
    for (const o of ossos) { o.getWorldPosition(v); perto = Math.min(perto, v.distanceTo(c.position)); v.project(c); if (v.z < 1 && Math.abs(v.x) < 1 && Math.abs(v.y) < 1) dentro++; }
    return { dentro, n: ossos.length, perto: +perto.toFixed(2) }; }, [t, ator]);
  if (r && r.dentro > 0 && (r.dentro < r.n || r.perto < .45)) console.log(t.toFixed(2), `${r.dentro}/${r.n} ossos no quadro`, 'perto', r.perto);
}
await b.close(); s.close();
