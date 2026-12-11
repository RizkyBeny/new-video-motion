/**
 * Render final 1080x1920 MP4 deterministically via Playwright image2pipe -> FFmpeg + VO audio mix.
 * Usage: node modules/renderer/render_final.mjs <scene_html> <vo_wav> <output_mp4> [fps=30] [duration_sec=46.2]
 */
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const [sceneHtml, voWav, outputMp4, fpsArg, durArg] = process.argv.slice(2);
if (!sceneHtml || !voWav || !outputMp4) {
  console.error('Usage: node render_final.mjs <scene_html> <vo_wav> <output_mp4> [fps] [duration_sec]');
  process.exit(1);
}

const fps = Number(fpsArg || 30);
const duration = Number(durArg || 46.2);
const totalFrames = Math.ceil(duration * fps);

fs.mkdirSync(path.dirname(outputMp4), { recursive: true });

const ff = spawn(
  'ffmpeg',
  [
    '-y',
    '-f', 'image2pipe',
    '-vcodec', 'mjpeg',
    '-r', String(fps),
    '-i', 'pipe:0',
    '-i', voWav,
    '-c:v', 'libx264',
    '-preset', 'medium',
    '-crf', '18',
    '-pix_fmt', 'yuv420p',
    '-c:a', 'aac',
    '-b:a', '192k',
    '-shortest',
    outputMp4,
  ],
  { stdio: ['pipe', 'inherit', 'inherit'] }
);

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto(`file://${path.resolve(sceneHtml)}`, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(120);

for (let i = 0; i < totalFrames; i++) {
  const t = i / fps;
  await page.evaluate((sec) => {
    if (typeof window.__seek === 'function') {
      window.__seek(sec);
    } else if (window.gsap?.globalTimeline) {
      window.gsap.globalTimeline.pause().seek(sec, false);
    }
  }, t);
  const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
  if (!ff.stdin.write(buf)) {
    await new Promise((r) => ff.stdin.once('drain', r));
  }
  if (i % (fps * 5) === 0) {
    console.log(`Rendered ${i}/${totalFrames} frames (${t.toFixed(1)}s)`);
  }
}

ff.stdin.end();
await browser.close();

await new Promise((resolve, reject) => {
  ff.on('exit', (code) => (code === 0 ? resolve() : reject(new Error(`ffmpeg exited ${code}`))));
});

console.log(`Final video rendered: ${outputMp4}`);
