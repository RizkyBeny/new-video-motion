const WORD_CUES = [{"t": 0.0, "words": ["Hampir", "100", "tahun"], "active": 0}, {"t": 0.6, "words": ["Hampir", "100", "tahun"], "active": 1}, {"t": 0.88, "words": ["Hampir", "100", "tahun"], "active": 2}, {"t": 1.3, "words": ["bertahan,", "begini", "cara"], "active": 0}, {"t": 2.26, "words": ["bertahan,", "begini", "cara"], "active": 1}, {"t": 2.7, "words": ["bertahan,", "begini", "cara"], "active": 2}, {"t": 2.96, "words": ["kecebang", "o", "mengalahkan"], "active": 0}, {"t": 3.44, "words": ["kecebang", "o", "mengalahkan"], "active": 1}, {"t": 3.66, "words": ["kecebang", "o", "mengalahkan"], "active": 2}, {"t": 4.32, "words": ["ratusan", "merek", "kecaplain."], "active": 0}, {"t": 4.74, "words": ["ratusan", "merek", "kecaplain."], "active": 1}, {"t": 5.14, "words": ["ratusan", "merek", "kecaplain."], "active": 2}, {"t": 6.2, "words": ["Kisahnya", "bermula", "tahun"], "active": 0}, {"t": 6.88, "words": ["Kisahnya", "bermula", "tahun"], "active": 1}, {"t": 7.28, "words": ["Kisahnya", "bermula", "tahun"], "active": 2}, {"t": 7.58, "words": ["1928,", "di", "garasi"], "active": 0}, {"t": 9.98, "words": ["1928,", "di", "garasi"], "active": 1}, {"t": 10.02, "words": ["1928,", "di", "garasi"], "active": 2}, {"t": 10.42, "words": ["rumah", "sederhana", "kawasan"], "active": 0}, {"t": 10.62, "words": ["rumah", "sederhana", "kawasan"], "active": 1}, {"t": 11.2, "words": ["rumah", "sederhana", "kawasan"], "active": 2}, {"t": 11.72, "words": ["venteng", "tanggerang,", "dirintis"], "active": 0}, {"t": 12.22, "words": ["venteng", "tanggerang,", "dirintis"], "active": 1}, {"t": 13.24, "words": ["venteng", "tanggerang,", "dirintis"], "active": 2}, {"t": 13.7, "words": ["unus", "karta", "dinata"], "active": 0}, {"t": 14.02, "words": ["unus", "karta", "dinata"], "active": 1}, {"t": 14.24, "words": ["unus", "karta", "dinata"], "active": 2}, {"t": 14.68, "words": ["dan", "coa", "engni"], "active": 0}, {"t": 15.0, "words": ["dan", "coa", "engni"], "active": 1}, {"t": 15.4, "words": ["dan", "coa", "engni"], "active": 2}, {"t": 15.82, "words": ["o.", "Mereka", "memilih"], "active": 0}, {"t": 16.78, "words": ["o.", "Mereka", "memilih"], "active": 1}, {"t": 17.24, "words": ["o.", "Mereka", "memilih"], "active": 2}, {"t": 17.68, "words": ["nama", "bang", "o,"], "active": 0}, {"t": 17.88, "words": ["nama", "bang", "o,"], "active": 1}, {"t": 18.18, "words": ["nama", "bang", "o,"], "active": 2}, {"t": 18.74, "words": ["terinspirasi", "burung", "bang"], "active": 0}, {"t": 19.38, "words": ["terinspirasi", "burung", "bang"], "active": 1}, {"t": 19.68, "words": ["terinspirasi", "burung", "bang"], "active": 2}, {"t": 19.86, "words": ["o", "yang", "melambangkan"], "active": 0}, {"t": 20.04, "words": ["o", "yang", "melambangkan"], "active": 1}, {"t": 20.26, "words": ["o", "yang", "melambangkan"], "active": 2}, {"t": 20.86, "words": ["ketekunan", "dan", "harapan"], "active": 0}, {"t": 21.5, "words": ["ketekunan", "dan", "harapan"], "active": 1}, {"t": 21.72, "words": ["ketekunan", "dan", "harapan"], "active": 2}, {"t": 22.12, "words": ["usaha", "terbang", "tinggi."], "active": 0}, {"t": 22.64, "words": ["usaha", "terbang", "tinggi."], "active": 1}, {"t": 23.04, "words": ["usaha", "terbang", "tinggi."], "active": 2}, {"t": 24.66, "words": ["Saat", "banyak", "pesaing"], "active": 0}, {"t": 25.06, "words": ["Saat", "banyak", "pesaing"], "active": 1}, {"t": 25.3, "words": ["Saat", "banyak", "pesaing"], "active": 2}, {"t": 25.7, "words": ["memakai", "kedelai", "biasa"], "active": 0}, {"t": 26.14, "words": ["memakai", "kedelai", "biasa"], "active": 1}, {"t": 26.48, "words": ["memakai", "kedelai", "biasa"], "active": 2}, {"t": 26.82, "words": ["demi", "menekan", "biaya,"], "active": 0}, {"t": 27.12, "words": ["demi", "menekan", "biaya,"], "active": 1}, {"t": 27.5, "words": ["demi", "menekan", "biaya,"], "active": 2}, {"t": 27.78, "words": ["mereka", "justru", "setiap"], "active": 0}, {"t": 28.52, "words": ["mereka", "justru", "setiap"], "active": 1}, {"t": 28.96, "words": ["mereka", "justru", "setiap"], "active": 2}, {"t": 29.42, "words": ["pada", "kedelai", "hitam"], "active": 0}, {"t": 29.6, "words": ["pada", "kedelai", "hitam"], "active": 1}, {"t": 29.92, "words": ["pada", "kedelai", "hitam"], "active": 2}, {"t": 30.28, "words": ["pilihan", "berfermentasi", "alami."], "active": 0}, {"t": 30.66, "words": ["pilihan", "berfermentasi", "alami."], "active": 1}, {"t": 31.52, "words": ["pilihan", "berfermentasi", "alami."], "active": 2}, {"t": 32.84, "words": ["Konsisten", "si", "rasa"], "active": 0}, {"t": 33.26, "words": ["Konsisten", "si", "rasa"], "active": 1}, {"t": 33.54, "words": ["Konsisten", "si", "rasa"], "active": 2}, {"t": 33.76, "words": ["guri", "manisnya", "membuat"], "active": 0}, {"t": 34.06, "words": ["guri", "manisnya", "membuat"], "active": 1}, {"t": 34.62, "words": ["guri", "manisnya", "membuat"], "active": 2}, {"t": 35.02, "words": ["bang", "o", "cepat"], "active": 0}, {"t": 35.28, "words": ["bang", "o", "cepat"], "active": 1}, {"t": 35.38, "words": ["bang", "o", "cepat"], "active": 2}, {"t": 35.68, "words": ["di", "cintai", "pedagang"], "active": 0}, {"t": 35.84, "words": ["di", "cintai", "pedagang"], "active": 1}, {"t": 36.2, "words": ["di", "cintai", "pedagang"], "active": 2}, {"t": 36.64, "words": ["sate,", "soto,", "hingga"], "active": 0}, {"t": 37.54, "words": ["sate,", "soto,", "hingga"], "active": 1}, {"t": 38.2, "words": ["sate,", "soto,", "hingga"], "active": 2}, {"t": 38.44, "words": ["warumakan", "nusantara.", "Puncaknya,"], "active": 0}, {"t": 38.98, "words": ["warumakan", "nusantara.", "Puncaknya,"], "active": 1}, {"t": 40.52, "words": ["warumakan", "nusantara.", "Puncaknya,"], "active": 2}, {"t": 41.54, "words": ["tahun", "2021,", "raksaksa"], "active": 0}, {"t": 41.76, "words": ["tahun", "2021,", "raksaksa"], "active": 1}, {"t": 43.06, "words": ["tahun", "2021,", "raksaksa"], "active": 2}, {"t": 43.44, "words": ["unilever", "mengakuisisi", "bang"], "active": 0}, {"t": 43.94, "words": ["unilever", "mengakuisisi", "bang"], "active": 1}, {"t": 44.6, "words": ["unilever", "mengakuisisi", "bang"], "active": 2}, {"t": 44.86, "words": ["o", "dan", "membawa"], "active": 0}, {"t": 45.04, "words": ["o", "dan", "membawa"], "active": 1}, {"t": 45.48, "words": ["o", "dan", "membawa"], "active": 2}, {"t": 45.82, "words": ["racikan", "garasi", "ini"], "active": 0}, {"t": 46.24, "words": ["racikan", "garasi", "ini"], "active": 1}, {"t": 46.64, "words": ["racikan", "garasi", "ini"], "active": 2}, {"t": 46.9, "words": ["menembus", "pasar", "global."], "active": 0}, {"t": 47.3, "words": ["menembus", "pasar", "global."], "active": 1}, {"t": 47.66, "words": ["menembus", "pasar", "global."], "active": 2}, {"t": 48.9, "words": ["Dari", "garasi", "kecil,"], "active": 0}, {"t": 49.26, "words": ["Dari", "garasi", "kecil,"], "active": 1}, {"t": 49.64, "words": ["Dari", "garasi", "kecil,"], "active": 2}, {"t": 50.18, "words": ["hingga", "hampil", "seabat"], "active": 0}, {"t": 50.46, "words": ["hingga", "hampil", "seabat"], "active": 1}, {"t": 50.82, "words": ["hingga", "hampil", "seabat"], "active": 2}, {"t": 51.2, "words": ["-berdiri,", "rasa", "otentik"], "active": 0}, {"t": 52.1, "words": ["-berdiri,", "rasa", "otentik"], "active": 1}, {"t": 52.24, "words": ["-berdiri,", "rasa", "otentik"], "active": 2}, {"t": 52.8, "words": ["selalu", "menang.", "Tim"], "active": 0}, {"t": 53.14, "words": ["selalu", "menang.", "Tim"], "active": 1}, {"t": 54.32, "words": ["selalu", "menang.", "Tim"], "active": 2}, {"t": 54.58, "words": ["kecebang", "o", "atau"], "active": 0}, {"t": 54.98, "words": ["kecebang", "o", "atau"], "active": 1}, {"t": 55.24, "words": ["kecebang", "o", "atau"], "active": 2}, {"t": 55.5, "words": ["merek", "lain?"], "active": 0}, {"t": 55.82, "words": ["merek", "lain?"], "active": 1}];
const ACTS = [{"fig": "00", "kicker": "ARSIP KULINER", "text": "SEJARAH KECAP BANGO — Dari Garasi Rumah ke Meja Makan Dunia", "start": 0.0, "end": 2.2, "sx": 540, "sy": 960, "sz": 1.02, "cx": 540, "cy": 960, "zoom": 1.06}, {"fig": "01", "kicker": "FAKTA SEJARAH", "text": "Hampir 100 tahun bertahan—cara Kecap Bango kalahkan ratusan merek lain.", "start": 2.2, "end": 6.2, "sx": 1720, "sy": 930, "sz": 1.12, "cx": 1740, "cy": 960, "zoom": 1.03}, {"fig": "02", "kicker": "FAKTA SEJARAH", "text": "Tahun 1928 dirintis di garasi rumah kawasan Benteng, Tangerang.", "start": 6.2, "end": 16.7, "sx": 2920, "sy": 930, "sz": 1.12, "cx": 2940, "cy": 960, "zoom": 1.03}, {"fig": "03", "kicker": "FAKTA SEJARAH", "text": "Nama Bango terinspirasi burung bangau: simbol ketekunan & harapan tinggi.", "start": 16.7, "end": 24.6, "sx": 4120, "sy": 930, "sz": 1.12, "cx": 4140, "cy": 960, "zoom": 1.03}, {"fig": "04", "kicker": "FAKTA SEJARAH", "text": "Setia memakai kedelai hitam pilihan saat pesaing pilih bahan murah.", "start": 24.6, "end": 33.2, "sx": 5320, "sy": 930, "sz": 1.12, "cx": 5340, "cy": 960, "zoom": 1.03}, {"fig": "05", "kicker": "FAKTA SEJARAH", "text": "Rasa gurih manisnya dicintai pedagang sate, soto, hingga warung Nusantara.", "start": 33.2, "end": 40.5, "sx": 6520, "sy": 930, "sz": 1.12, "cx": 6540, "cy": 960, "zoom": 1.03}, {"fig": "06", "kicker": "FAKTA SEJARAH", "text": "Tahun 2001 diakuisisi Unilever, racikan garasi menembus pasar global.", "start": 40.5, "end": 48.85, "sx": 7720, "sy": 930, "sz": 1.12, "cx": 7740, "cy": 960, "zoom": 1.03}, {"fig": "07", "kicker": "FAKTA SEJARAH", "text": "Dari garasi kecil hingga seabad berdiri, rasa otentik selalu menang.", "start": 48.85, "end": 56.5, "sx": 8920, "sy": 930, "sz": 1.0, "cx": 8940, "cy": 960, "zoom": 1.08}];
const subEl = document.getElementById("subtitle-pill");
const figNumEl = document.getElementById("fig-num");
const kickerEl = document.getElementById("hud-kicker");
const typeEl = document.getElementById("hud-typewriter");

function renderHUDAt(t) {
  let act = ACTS[0];
  for (let i = 0; i < ACTS.length; i++) {
    if (t >= ACTS[i].start) act = ACTS[i];
    else break;
  }
  figNumEl.textContent = act.fig;
  kickerEl.textContent = `FIG. ${act.fig} • ${act.kicker}`;
  const elapsed = Math.max(0, t - act.start);
  const typeDur = Math.min(2.2, Math.max(1.0, (act.end - act.start) * 0.45));
  const frac = Math.min(1, elapsed / typeDur);
  const count = Math.max(1, Math.floor(act.text.length * frac));
  typeEl.textContent = act.text.slice(0, count);
}

function renderSubtitleAt(t) {
  if (!WORD_CUES.length) { subEl.style.display = "none"; return; }
  let current = WORD_CUES[0];
  for (let i = 0; i < WORD_CUES.length; i++) {
    if (WORD_CUES[i].t <= t) current = WORD_CUES[i];
    else break;
  }
  subEl.innerHTML = current.words
    .map((w, i) => `<span class="${i === current.active ? 'w-active' : 'w-inactive'}">${w}</span>`)
    .join("");
}

const tl = gsap.timeline({ paused: true });
const world = document.getElementById("world-canvas");

// Initial camera placement at FIG. 01
const a0 = ACTS[0];
gsap.set(world, {
  x: 540 - a0.sx * a0.sz,
  y: 960 - a0.sy * a0.sz,
  scale: a0.sz,
});

// Continuous camera choreography: pan + zoom across EVERY single Act (zero static dead air!)
ACTS.forEach((act, idx) => {
  const dur = Math.max(0.8, act.end - act.start);
  const endX = 540 - act.cx * act.zoom;
  const endY = 960 - act.cy * act.zoom;
  if (idx > 0) {
    const startX = 540 - act.sx * act.sz;
    const startY = 960 - act.sy * act.sz;
    tl.to(world, { x: startX, y: startY, scale: act.sz, duration: 1.15, ease: "power2.inOut" }, Math.max(0, act.start - 0.55));
    tl.to(world, { x: endX, y: endY, scale: act.zoom, duration: Math.max(0.6, dur - 0.6), ease: "sine.inOut" }, act.start + 0.6);
  } else {
    tl.to(world, { x: endX, y: endY, scale: act.zoom, duration: dur, ease: "sine.inOut" }, 0);
  }
});

// Pop-in clippings with snappy overshoot + subtle organic paper float
document.querySelectorAll(".world-el").forEach((el, idx) => {
  const t = Number(el.dataset.t || 0);
  const fx = Number(el.dataset.fx || -70);
  const fy = Number(el.dataset.fy || 35);
  tl.from(el, { x: fx, y: fy, scale: 0.82, opacity: 0, duration: 0.48, ease: "back.out(1.6)" }, t);
  tl.to(el, { y: "+=7", rotation: idx % 2 === 0 ? "+=1.2" : "-=1.2", duration: 2.4, yoyo: true, repeat: -1, ease: "sine.inOut" }, t + 0.5);
});

document.querySelectorAll(".world-pop").forEach((el) => {
  const t = Number(el.dataset.t || 0);
  tl.from(el, { scale: 0.55, y: 18, opacity: 0, duration: 0.32, ease: "back.out(1.9)" }, t);
});

document.querySelectorAll(".ransom-char").forEach((ch) => {
  const t = Number(ch.dataset.t || 0);
  tl.from(ch, { scale: 0.4, y: 20, opacity: 0, duration: 0.25, ease: "back.out(1.8)" }, t);
});

document.querySelectorAll(".trim-mask").forEach((m) => {
  const len = typeof m.getTotalLength === "function" ? m.getTotalLength() + 30 : 320;
  const t = Number(m.dataset.t || 0);
  tl.set(m, { strokeDasharray: len, strokeDashoffset: len }, 0);
  tl.to(m, { strokeDashoffset: 0, duration: 0.72, ease: "power2.out" }, t);
});

document.querySelectorAll(".dashed-visible").forEach((p) => {
  const t = Number(p.dataset.t || 0);
  tl.set(p, { opacity: 0 }, 0);
  tl.set(p, { opacity: 0.95 }, t);
});

document.querySelectorAll(".prog-stroke").forEach((p) => {
  const len = typeof p.getTotalLength === "function" ? p.getTotalLength() + 20 : 280;
  const t = Number(p.dataset.t || 0);
  tl.set(p, { strokeDasharray: len, strokeDashoffset: len, opacity: 0 }, 0);
  tl.to(p, { strokeDashoffset: 0, opacity: 0.95, duration: 0.65, ease: "power2.out" }, t);
});

window.__seek = (sec) => {
  tl.seek(sec, false);
  renderHUDAt(sec);
  renderSubtitleAt(sec);
};
window.__seek(0);
