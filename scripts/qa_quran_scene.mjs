/**
 * QA for scenes/quran-dalam-angka: console errors, text overflow, bbox bounds,
 * and a labelled keyframe sheet.
 * Usage: node scripts/qa_quran_scene.mjs <scene_html> <out_dir>
 */
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const scenePath = process.argv[2] || 'scenes/quran-dalam-angka/index.html';
const outDir = process.argv[3] || '/tmp/qa-quran2';
fs.mkdirSync(outDir, { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });

await page.goto(`file://${path.resolve(scenePath)}`, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);

const times = (process.argv[4] || '0.6,3.2,5.2,6.9,7.6,9.3,10.4,11.6,14.2,17.2,19.6,20.9,22.6,24.1,25.0,26.6,27.6,28.4,29.4,30.7,32.4,33.6,35.0,36.2,38.0').split(',').map(Number);

const report = { errors: [], overflow: [], bounds: [], frames: [] };

for (let i = 0; i < times.length; i++) {
  const t = times[i];
  await page.evaluate((sec) => window.__seek(sec), t);
  await page.waitForTimeout(60);
  const info = await page.evaluate(() => {
    const out = { overflow: [], outOfBounds: [], visibleText: [] };
    document.querySelectorAll('.ar-hero, .wit-ar, .brand, .sub, .trans, .cta-ar, .conc-ar, .outro-title').forEach((el) => {
      const cs = getComputedStyle(el);
      if (cs.visibility === 'hidden' || Number(cs.opacity) < 0.05) return;
      if (el.scrollWidth > el.clientWidth + 2) {
        out.overflow.push(`${el.className || el.id} ${el.scrollWidth}>${el.clientWidth} "${el.textContent.trim().slice(0, 40)}"`);
      }
      const r = el.getBoundingClientRect();
      if (r.width && (r.left < -2 || r.right > 1082 || r.top < 0 || r.bottom > 1922)) {
        out.outOfBounds.push(`${el.className || el.id} [${r.left.toFixed(0)},${r.top.toFixed(0)},${r.right.toFixed(0)},${r.bottom.toFixed(0)}]`);
      }
      if (el.matches('.ar-hero, .wit-ar')) out.visibleText.push({ cls: el.className, w: Math.round(r.width), left: Math.round(r.left), right: Math.round(r.right) });
    });
    return out;
  });
  report.overflow.push(...info.overflow.map((x) => `${t}s ${x}`));
  report.bounds.push(...info.outOfBounds.map((x) => `${t}s ${x}`));
  report.frames.push({ t, visibleText: info.visibleText });

  const file = path.join(outDir, `kf_${String(i + 1).padStart(2, '0')}_${t}s.png`);
  await page.screenshot({ path: file });
}
report.errors = errors;

fs.writeFileSync(path.join(outDir, 'qa.json'), JSON.stringify(report, null, 2));
console.log(JSON.stringify({ errors, overflow: report.overflow, bounds: report.bounds, frames: times.length }, null, 2));
await browser.close();
