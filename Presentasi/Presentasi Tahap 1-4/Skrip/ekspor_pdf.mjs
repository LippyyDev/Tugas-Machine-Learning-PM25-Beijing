// Ekspor slide HTML ke dua PDF (tema terang, keadaan akhir tiap slide, 16:9).
// Pakai: node ekspor_pdf.mjs <folder slide> <folder keluaran> [T slide 1, default 36.6, sama dengan bingkai diam slide 1]
// Perlu: pustaka playwright dan peramban Chromium. Slide dilayani lewat http lokal.
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';

const [dir, out, tArg] = process.argv.slice(2);
const T1 = tArg ?? '36.6';
const SPLIT = 6;                       // Bagian 1 = slide 1 sampai 6 (Baseline), Bagian 2 = sisanya
const N = 10;
const MIME = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png', '.json': 'application/json', '.mp4': 'video/mp4' };
const srv = http.createServer((q, r) => {
  const f = path.join(dir, decodeURIComponent(q.url.split('?')[0].split('#')[0]));
  if (!f.startsWith(path.resolve(dir)) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); r.end(); return; }
  r.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
}).listen(0);
const port = srv.address().port;

const br = await chromium.launch();
const ctx = await br.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1, reducedMotion: 'no-preference' });
await ctx.addInitScript(() => { try { localStorage.setItem('ml-tema', 'light'); } catch (e) {} });
const shots = [];
for (let i = 1; i <= N; i++) {
  const p = await ctx.newPage();
  const url = i === 1 ? `SLIDE1.html?t=${T1}#t=light` : `SLIDE${i}.html#t=light`;
  await p.goto(`http://localhost:${port}/${url}`, { waitUntil: 'load' });
  await p.waitForTimeout(1500);
  if (i > 1) {
    const last = await p.evaluate(() => (typeof LAST !== 'undefined' ? LAST : 0));
    await p.goto(`http://localhost:${port}/SLIDE${i}.html?step=${last}#t=light`, { waitUntil: 'load' });
  }
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(3500);
  const f = path.join(out, `s${String(i).padStart(2, '0')}.png`);
  await p.addStyleTag({ content: '#t-btn,#t-dock,#dock{display:none!important}' });
  await p.screenshot({ path: f });
  shots.push(f); await p.close();
}
const mk = async (files, name) => {
  const html = `<style>@page{size:1920px 1080px;margin:0}*{margin:0}img{display:block;width:1920px;height:1080px;page-break-after:always}</style>` +
    files.map(f => `<img src="data:image/png;base64,${fs.readFileSync(f).toString('base64')}">`).join('');
  const p = await ctx.newPage(); await p.setContent(html);
  await p.pdf({ path: path.join(out, name), width: '1920px', height: '1080px', printBackground: true }); await p.close();
};
await mk(shots.slice(0, SPLIT), 'Presentasi PM25 Beijing Bagian 1.pdf');
await mk(shots.slice(SPLIT), 'Presentasi PM25 Beijing Bagian 2.pdf');
await br.close(); srv.close();
