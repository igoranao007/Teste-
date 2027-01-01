// Filma trechos das cenas direto em pé (1080x1920, sem recortar o vídeo deitado).
// uso: node tools/vertical.mjs <planos.json> <pasta de saída> [--foto] [--conc=4]
// plano: { id, cena, t, n, cx0, cx1, zoom, tira } · cx = centro do quadro em 0..1280 da cena deitada · --foto: só 3 quadros por plano (jpg)
import { chromium } from 'playwright'; import { spawn } from 'child_process'; import http from 'http'; import { readFileSync, existsSync, statSync, readdirSync, mkdirSync, writeFileSync, renameSync } from 'fs'; import path from 'path';
const ROOT = process.cwd(), [arq, sai] = process.argv.slice(2), FOTO = process.argv.includes('--foto'), CONC = +(process.argv.find(a => a.startsWith('--conc='))?.slice(7) ?? 4), L = JSON.parse(readFileSync(arq)); mkdirSync(sai, { recursive: true });
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.glb': 'model/gltf-binary', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!p.startsWith(ROOT) || !existsSync(p) || statSync(p).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' }); r.end(readFileSync(p)); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const BASE = `http://127.0.0.1:${srv.address().port}`;
const fila = L.filter(p => FOTO || !existsSync(`${sai}/${p.id}.mp4`)).sort((a, b) => a.cena.localeCompare(b.cena));
async function operario() {
  const nav = await chromium.launch({ args: ['--enable-gpu', '--ignore-gpu-blocklist', '--use-gl=angle', '--use-angle=swiftshader'] }); let pg = null, atual = null;
  for (;;) {
    let i = fila.findIndex(p => p.cena === atual); if (i < 0) i = 0; const p = fila.splice(i, 1)[0]; if (!p) break;
    if (p.cena !== atual) { await pg?.close(); pg = await nav.newPage({ viewport: { width: 1080, height: 1920 } }); pg.on('pageerror', e => console.log(p.cena, e.message));
      await pg.addInitScript(() => { window.__render = true; window.__DIV = 1; let v; Object.defineProperty(window, 'VIDEO', { get: () => v, set: x => { v = { ...x, w: 1080, h: 1920 }; }, configurable: true }); });
      const d = readdirSync('videos').find(n => n.startsWith(p.cena)); await pg.goto(`${BASE}/videos/${d}/index.html`); await pg.waitForFunction(() => window.__ready === true, null, { timeout: 90000 }); atual = p.cena; }
    await pg.evaluate(tira => { const K = window.__K; if (!K) return; K.__todos ??= K.planos; K.planos = K.__todos.filter(q => !tira.some(x => Math.abs(q[0] - x) < .12)); }, p.tira ?? []);   // trocas de camera que este short nao quer
    const T0 = Date.now(), foto = async k => { const u = p.n > 1 ? k / (p.n - 1) : 0, cx = p.cx0 + (p.cx1 - p.cx0) * u;
      await pg.evaluate(([cx, z]) => { const S = window.__S, H = S.H, W = H * 16 / 9; S.camera.zoom = z; S.camera.setViewOffset(W, H, W / 2 + (cx / 1280 - .5) * W * z - S.W / 2, 0, S.W, H); }, [cx, p.zoom ?? 1]);
      await pg.evaluate(t => window.__seek(t), p.t + k / 30); return pg.screenshot({ type: 'jpeg', quality: 95, caret: 'hide' }); };
    if (FOTO) { for (const [j, k] of [0, p.n >> 1, p.n - 1].entries()) writeFileSync(`${sai}/${p.id}_${j}.jpg`, await foto(k)); }
    else { const tmp = `${sai}/${p.id}.tmp.mp4`, ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', tmp]);
      for (let k = 0; k < p.n; k++) { const b = await foto(k); if (!ff.stdin.write(b)) await new Promise(r => ff.stdin.once('drain', r)); } ff.stdin.end(); await new Promise(r => ff.on('close', r)); renameSync(tmp, `${sai}/${p.id}.mp4`); }
    console.log(p.id, p.cena, ((Date.now() - T0) / 1000).toFixed(1) + 's');
  }
  await nav.close();
}
await Promise.all(Array.from({ length: CONC }, operario)); srv.close(); process.exit(0);
