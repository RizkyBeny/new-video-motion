/**
 * Extract keyframe PNGs across scenes for the Keyframe Blueprint Approval Gate.
 * Usage: node modules/renderer/keyframes.mjs <scene_html_path> <output_dir> [timestamps_csv]
 */
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const scenePath = process.argv[2];
const outDir = process.argv[3];
const times = (process.argv[4] || '0,2,5,10,15').split(',').map(Number);

if (!scenePath || !outDir) {
  console.error('Usage: node keyframes.mjs <scene_html_path> <output_dir> [timestamps_csv]');
  process.exit(1);
}

fs.mkdirSync(outDir, { recursive: true });
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto(`file://${path.resolve(scenePath)}`);

for (let i = 0; i < times.length; i++) {
  const t = times[i];
  await page.evaluate((sec) => {
    if (typeof window.__seek === 'function') {
      window.__seek(sec);
    } else if (window.gsap?.globalTimeline) {
      window.gsap.globalTimeline.pause().seek(sec, false);
    }
  }, t);
  const out = path.join(outDir, `kf_${String(i + 1).padStart(2, '0')}_${t}s.png`);
  await page.screenshot({ path: out });
  console.log(`Saved keyframe: ${out}`);
}

await browser.close();
