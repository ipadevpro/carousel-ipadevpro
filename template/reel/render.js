// node template/reel/render.js <folder reel> cek 0,2.5,8     -> cek-*.jpg
// node template/reel/render.js <folder reel> video [fps]      -> video.mp4 (dengan vo.mp3 bila ada; tanpa itu bisu.mp4)
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn, execFileSync } from 'node:child_process'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright');
const KIT = path.dirname(fileURLToPath(import.meta.url)), DIR = path.resolve(process.argv[2]), MODE = process.argv[3] || 'cek', ARG = process.argv[4];
const mime = { '.js': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2', '.html': 'text/html' };
const srv = http.createServer((q, s) => {
  const u = decodeURIComponent(q.url.split('?')[0]);
  if (u === '/') { s.setHeader('content-type', 'text/html'); return s.end(`<!doctype html><meta charset=utf-8><body><script type=importmap>{"imports":{"three":"/node_modules/three/build/three.module.js","three/addons/":"/node_modules/three/examples/jsm/","kit":"/kit.js"}}</script><script type=module src=/reel/adegan.js></script>`); }
  const base = u.startsWith('/reel/') ? DIR : KIT, f = path.join(base, u.replace(/^\/reel/, ''));
  if (!f.startsWith(base) || !fs.existsSync(f)) { s.statusCode = 404; return s.end(); }
  s.setHeader('content-type', mime[path.extname(f)] || 'application/octet-stream'); fs.createReadStream(f).pipe(s);
}).listen(0, '127.0.0.1');
await new Promise(r => srv.once('listening', r));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
async function buka() {
  const h = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  h.on('pageerror', e => { console.error('ERROR', e.message); process.exitCode = 1; }); h.on('console', m => m.type() === 'error' && console.error(m.text()));
  await h.goto(`http://127.0.0.1:${srv.address().port}/`); await h.waitForFunction('window.siap', null, { timeout: 60000 }); return h;
}
const jepret = async (h, t) => { await h.evaluate(t => renderAt(t), t); return h.screenshot({ type: 'jpeg', quality: 92 }); };
if (MODE === 'cek') {
  const h = await buka(); for (const t of ARG.split(',').map(Number)) fs.writeFileSync(path.join(DIR, `cek-${t}.jpg`), await jepret(h, t));
} else {
  const fps = +ARG || 30, h0 = await buka(), n = Math.round(await h0.evaluate('durasi') * fps); await h0.close();
  const P = 2, pot = Array.from({ length: P }, (_, i) => [Math.floor(n * i / P), Math.floor(n * (i + 1) / P)]), t0 = Date.now();
  await Promise.all(pot.map(async ([a, z], i) => {
    const h = await buka(), f = path.join(DIR, `p${i}.part.mp4`);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', fps, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', fps, f], { stdio: ['pipe', 'inherit', 'inherit'] });
    const beres = new Promise((ok, no) => ff.on('close', c => c ? no(Error('ffmpeg ' + c)) : ok()));
    for (let k = a; k < z; k++) { if (!ff.stdin.write(await jepret(h, k / fps))) await new Promise(r => ff.stdin.once('drain', r)); if (i === 0 && (k - a) % 60 === 0) console.log(`${k - a}/${z - a} ${((Date.now() - t0) / 1000).toFixed(0)}s`); }
    ff.stdin.end(); await beres;
  }));
  fs.writeFileSync(path.join(DIR, 'daftar.txt'), pot.map((_, i) => `file p${i}.part.mp4`).join('\n'));
  const run = a => execFileSync('ffmpeg', ['-v', 'error', '-y', ...a], { cwd: DIR, stdio: 'inherit' });
  run(['-f', 'concat', '-i', 'daftar.txt', '-c', 'copy', '-movflags', '+faststart', 'bisu.mp4']);
  if (fs.existsSync(path.join(DIR, 'vo.mp3'))) run(['-i', 'bisu.mp4', '-i', 'vo.mp3', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,apad', '-shortest', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'video.mp4']);
  for (const f of ['daftar.txt', ...pot.map((_, i) => `p${i}.part.mp4`)]) fs.unlinkSync(path.join(DIR, f));
}
await b.close(); srv.close();
