// Renderiza index.html quadro a quadro (Playwright) e manda PNG direto pro ffmpeg.
//   node render.mjs                → out/video-mudo.mp4 (30 s)
//   node render.mjs --at=2,5,14    → previews/quadro-<t>.png
import { chromium } from 'playwright';
import { spawn } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import url from 'node:url';
const DIR = path.dirname(url.fileURLToPath(import.meta.url));
const TL = JSON.parse(fs.readFileSync(path.join(DIR, 'timeline.json'), 'utf8'));
const arg = k => process.argv.find(a => a.startsWith(`--${k}=`))?.split('=')[1];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
page.on('console', m => console.log('[page]', m.text())); page.on('pageerror', e => console.error('[erro]', e.message));
const MAPA = { terr: JSON.parse(fs.readFileSync(path.join(DIR, 'material/mapa/terr.json'), 'utf8')), lug: JSON.parse(fs.readFileSync(path.join(DIR, 'material/mapa/lugares.json'), 'utf8')) };
await page.addInitScript(([tl, mapa]) => { window.TIMELINE = tl; window.MAPA = mapa; }, [TL, MAPA]);
await page.goto('file://' + path.join(DIR, 'index.html')); await page.evaluate(() => window.pronto);
const at = arg('at');
if (at) {
  fs.mkdirSync(path.join(DIR, 'previews'), { recursive: true });
  for (const t of at.split(',').map(Number)) { await page.evaluate(t => window.desenhar(t), t); await page.screenshot({ path: path.join(DIR, 'previews', `quadro-${t.toFixed(2)}.png`) }); }
} else {
  const de = Number(arg('de') ?? 0), ate = Number(arg('ate') ?? TL.dur), saida = arg('saida') ?? path.join(DIR, 'out', 'video-mudo.mp4');
  fs.mkdirSync(path.dirname(saida), { recursive: true });
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(TL.fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', saida], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n0 = Math.round(de * TL.fps), n1 = Math.round(ate * TL.fps), t0 = Date.now();
  for (let f = n0; f < n1; f++) {
    await page.evaluate(t => window.desenhar(t), f / TL.fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 60 === 0) console.log(`quadro ${f}/${n1} (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); console.log('ok →', saida);
}
await browser.close();
