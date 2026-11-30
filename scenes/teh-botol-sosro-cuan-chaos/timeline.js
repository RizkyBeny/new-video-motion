const WORD_CUES = [{"t": 0.0, "words": ["Semua", "orang", "salah"], "active": 0}, {"t": 0.6, "words": ["Semua", "orang", "salah"], "active": 1}, {"t": 0.86, "words": ["Semua", "orang", "salah"], "active": 2}, {"t": 1.4, "words": ["soal", "Teh", "Botol"], "active": 0}, {"t": 1.84, "words": ["soal", "Teh", "Botol"], "active": 1}, {"t": 2.04, "words": ["soal", "Teh", "Botol"], "active": 2}, {"t": 2.3, "words": ["Sosro,", "ide", "botol"], "active": 0}, {"t": 3.22, "words": ["Sosro,", "ide", "botol"], "active": 1}, {"t": 3.42, "words": ["Sosro,", "ide", "botol"], "active": 2}, {"t": 3.88, "words": ["ikoniknya", "jujurulahir", "dari"], "active": 0}, {"t": 4.52, "words": ["ikoniknya", "jujurulahir", "dari"], "active": 1}, {"t": 5.4, "words": ["ikoniknya", "jujurulahir", "dari"], "active": 2}, {"t": 5.6, "words": ["kegagalan", "total.", "Semua"], "active": 0}, {"t": 6.22, "words": ["kegagalan", "total.", "Semua"], "active": 1}, {"t": 7.24, "words": ["kegagalan", "total.", "Semua"], "active": 2}, {"t": 7.64, "words": ["berawal", "di", "tahun"], "active": 0}, {"t": 8.14, "words": ["berawal", "di", "tahun"], "active": 1}, {"t": 8.28, "words": ["berawal", "di", "tahun"], "active": 2}, {"t": 8.5, "words": ["1940", "saat", "keluarga"], "active": 0}, {"t": 9.5, "words": ["1940", "saat", "keluarga"], "active": 1}, {"t": 10.7, "words": ["1940", "saat", "keluarga"], "active": 2}, {"t": 11.22, "words": ["Sosro", "Jojo", "merintis"], "active": 0}, {"t": 11.6, "words": ["Sosro", "Jojo", "merintis"], "active": 1}, {"t": 11.98, "words": ["Sosro", "Jojo", "merintis"], "active": 2}, {"t": 12.64, "words": ["Teh", "seduh", "Teh"], "active": 0}, {"t": 12.98, "words": ["Teh", "seduh", "Teh"], "active": 1}, {"t": 13.24, "words": ["Teh", "seduh", "Teh"], "active": 2}, {"t": 13.64, "words": ["Chap", "Botol", "diselaui"], "active": 0}, {"t": 13.82, "words": ["Chap", "Botol", "diselaui"], "active": 1}, {"t": 14.24, "words": ["Chap", "Botol", "diselaui"], "active": 2}, {"t": 14.98, "words": ["jawa", "tengah.", "Tahun"], "active": 0}, {"t": 15.32, "words": ["jawa", "tengah.", "Tahun"], "active": 1}, {"t": 16.36, "words": ["jawa", "tengah.", "Tahun"], "active": 2}, {"t": 16.74, "words": ["1965", "mereka", "nekat"], "active": 0}, {"t": 18.22, "words": ["1965", "mereka", "nekat"], "active": 1}, {"t": 18.92, "words": ["1965", "mereka", "nekat"], "active": 2}, {"t": 19.38, "words": ["menggelar", "cici", "perasa"], "active": 0}, {"t": 19.86, "words": ["menggelar", "cici", "perasa"], "active": 1}, {"t": 20.18, "words": ["menggelar", "cici", "perasa"], "active": 2}, {"t": 20.52, "words": ["di", "pasar", "Jakarta"], "active": 0}, {"t": 20.74, "words": ["di", "pasar", "Jakarta"], "active": 1}, {"t": 20.98, "words": ["di", "pasar", "Jakarta"], "active": 2}, {"t": 21.52, "words": ["dengan", "menyeduh", "Teh"], "active": 0}, {"t": 22.1, "words": ["dengan", "menyeduh", "Teh"], "active": 1}, {"t": 22.5, "words": ["dengan", "menyeduh", "Teh"], "active": 2}, {"t": 22.96, "words": ["langsung", "di", "tempat."], "active": 0}, {"t": 23.24, "words": ["langsung", "di", "tempat."], "active": 1}, {"t": 23.4, "words": ["langsung", "di", "tempat."], "active": 2}, {"t": 24.28, "words": ["Tapi", "hasilnya", "kegagal"], "active": 0}, {"t": 24.74, "words": ["Tapi", "hasilnya", "kegagal"], "active": 1}, {"t": 25.42, "words": ["Tapi", "hasilnya", "kegagal"], "active": 2}, {"t": 25.82, "words": ["total.", "Teh", "panasnya"], "active": 0}, {"t": 26.84, "words": ["total.", "Teh", "panasnya"], "active": 1}, {"t": 26.98, "words": ["total.", "Teh", "panasnya"], "active": 2}, {"t": 27.52, "words": ["sering", "tumpah", "di"], "active": 0}, {"t": 27.82, "words": ["sering", "tumpah", "di"], "active": 1}, {"t": 28.2, "words": ["sering", "tumpah", "di"], "active": 2}, {"t": 28.34, "words": ["mobil", "bakterbuka", "dan"], "active": 0}, {"t": 28.54, "words": ["mobil", "bakterbuka", "dan"], "active": 1}, {"t": 29.18, "words": ["mobil", "bakterbuka", "dan"], "active": 2}, {"t": 29.76, "words": ["warga", "pun", "anggan"], "active": 0}, {"t": 30.04, "words": ["warga", "pun", "anggan"], "active": 1}, {"t": 30.32, "words": ["warga", "pun", "anggan"], "active": 2}, {"t": 30.72, "words": ["menunggu", "lama.", "Dari"], "active": 0}, {"t": 31.08, "words": ["menunggu", "lama.", "Dari"], "active": 1}, {"t": 32.22, "words": ["menunggu", "lama.", "Dari"], "active": 2}, {"t": 32.42, "words": ["masalah", "itulah", "lahir"], "active": 0}, {"t": 32.78, "words": ["masalah", "itulah", "lahir"], "active": 1}, {"t": 33.22, "words": ["masalah", "itulah", "lahir"], "active": 2}, {"t": 33.64, "words": ["ide", "berilihan", "di"], "active": 0}, {"t": 33.92, "words": ["ide", "berilihan", "di"], "active": 1}, {"t": 34.42, "words": ["ide", "berilihan", "di"], "active": 2}, {"t": 34.62, "words": ["tahun", "1969,", "menggemas"], "active": 0}, {"t": 34.86, "words": ["tahun", "1969,", "menggemas"], "active": 1}, {"t": 37.28, "words": ["tahun", "1969,", "menggemas"], "active": 2}, {"t": 37.56, "words": ["Teh", "Matang", "langsung"], "active": 0}, {"t": 37.92, "words": ["Teh", "Matang", "langsung"], "active": 1}, {"t": 38.32, "words": ["Teh", "Matang", "langsung"], "active": 2}, {"t": 38.86, "words": ["ke", "dalam", "botol"], "active": 0}, {"t": 39.04, "words": ["ke", "dalam", "botol"], "active": 1}, {"t": 39.24, "words": ["ke", "dalam", "botol"], "active": 2}, {"t": 39.6, "words": ["kaca", "bekas", "limun."], "active": 0}, {"t": 39.88, "words": ["kaca", "bekas", "limun."], "active": 1}, {"t": 40.14, "words": ["kaca", "bekas", "limun."], "active": 2}, {"t": 41.2, "words": ["Hingga", "tahun", "1974,"], "active": 0}, {"t": 41.62, "words": ["Hingga", "tahun", "1974,"], "active": 1}, {"t": 41.92, "words": ["Hingga", "tahun", "1974,"], "active": 2}, {"t": 43.98, "words": ["PT", "Sinar", "Sosro"], "active": 0}, {"t": 44.16, "words": ["PT", "Sinar", "Sosro"], "active": 1}, {"t": 44.56, "words": ["PT", "Sinar", "Sosro"], "active": 2}, {"t": 44.96, "words": ["resmi", "berdiri", "dan"], "active": 0}, {"t": 45.36, "words": ["resmi", "berdiri", "dan"], "active": 1}, {"t": 45.84, "words": ["resmi", "berdiri", "dan"], "active": 2}, {"t": 46.26, "words": ["mengubah", "budaya", "minun"], "active": 0}, {"t": 46.66, "words": ["mengubah", "budaya", "minun"], "active": 1}, {"t": 47.02, "words": ["mengubah", "budaya", "minun"], "active": 2}, {"t": 47.4, "words": ["Teh", "di", "Indonesia"], "active": 0}, {"t": 47.68, "words": ["Teh", "di", "Indonesia"], "active": 1}, {"t": 47.82, "words": ["Teh", "di", "Indonesia"], "active": 2}, {"t": 48.22, "words": ["selamanya.", "Dari", "Teh"], "active": 0}, {"t": 49.56, "words": ["selamanya.", "Dari", "Teh"], "active": 1}, {"t": 50.02, "words": ["selamanya.", "Dari", "Teh"], "active": 2}, {"t": 50.38, "words": ["yang", "tumpah", "di"], "active": 0}, {"t": 50.52, "words": ["yang", "tumpah", "di"], "active": 1}, {"t": 50.94, "words": ["yang", "tumpah", "di"], "active": 2}, {"t": 51.1, "words": ["jalan,", "lahir", "minuman"], "active": 0}, {"t": 51.86, "words": ["jalan,", "lahir", "minuman"], "active": 1}, {"t": 52.12, "words": ["jalan,", "lahir", "minuman"], "active": 2}, {"t": 52.46, "words": ["legindaris", "lintas", "generasi."], "active": 0}, {"t": 53.02, "words": ["legindaris", "lintas", "generasi."], "active": 1}, {"t": 53.58, "words": ["legindaris", "lintas", "generasi."], "active": 2}, {"t": 54.82, "words": ["Kalau", "kamu,", "Tim"], "active": 0}, {"t": 55.14, "words": ["Kalau", "kamu,", "Tim"], "active": 1}, {"t": 56.06, "words": ["Kalau", "kamu,", "Tim"], "active": 2}, {"t": 56.2, "words": ["Teh", "Botol", "atau"], "active": 0}, {"t": 56.48, "words": ["Teh", "Botol", "atau"], "active": 1}, {"t": 56.88, "words": ["Teh", "Botol", "atau"], "active": 2}, {"t": 57.34, "words": ["Teh", "Tawar?"], "active": 0}, {"t": 57.76, "words": ["Teh", "Tawar?"], "active": 1}];
const ACTS = [{"fig": "00", "kicker": "ARSIP KULINER", "text": "SEJARAH TEH BOTOL SOSRO — Dari Teh Tumpah Jadi Legenda", "start": 0.0, "end": 2.2, "sx": 540, "sy": 960, "sz": 1.02, "cx": 540, "cy": 960, "zoom": 1.06}, {"fig": "01", "kicker": "FAKTA SEJARAH", "text": "Semua orang salah soal Teh Botol Sosro—ide botolnya lahir dari kegagalan!", "start": 2.2, "end": 7.24, "sx": 1720, "sy": 930, "sz": 1.12, "cx": 1740, "cy": 960, "zoom": 1.03}, {"fig": "02", "kicker": "FAKTA SEJARAH", "text": "Tahun 1940, keluarga Sosrodjojo merintis Teh Cap Botol di Slawi.", "start": 7.24, "end": 16.0, "sx": 2920, "sy": 930, "sz": 1.12, "cx": 2940, "cy": 960, "zoom": 1.03}, {"fig": "03", "kicker": "FAKTA SEJARAH", "text": "Tahun 1965 mereka nekat menggelar cicip rasa di pasar Jakarta.", "start": 16.0, "end": 24.5, "sx": 4120, "sy": 930, "sz": 1.12, "cx": 4140, "cy": 960, "zoom": 1.03}, {"fig": "04", "kicker": "FAKTA SEJARAH", "text": "Teh panas tumpah di mobil bak terbuka dan warga enggan menunggu.", "start": 24.5, "end": 32.5, "sx": 5320, "sy": 930, "sz": 1.12, "cx": 5340, "cy": 960, "zoom": 1.03}, {"fig": "05", "kicker": "FAKTA SEJARAH", "text": "Tahun 1969 lahir ide gila: kemas teh matang ke dalam botol kaca.", "start": 32.5, "end": 42.5, "sx": 6520, "sy": 930, "sz": 1.12, "cx": 6540, "cy": 960, "zoom": 1.03}, {"fig": "06", "kicker": "FAKTA SEJARAH", "text": "Tahun 1974 PT Sinar Sosro berdiri dan mengubah budaya minum teh.", "start": 42.5, "end": 51.5, "sx": 7720, "sy": 930, "sz": 1.12, "cx": 7740, "cy": 960, "zoom": 1.03}, {"fig": "07", "kicker": "FAKTA SEJARAH", "text": "Dari teh yang tumpah di jalan, lahir minuman legendaris lintas generasi.", "start": 51.5, "end": 58.5, "sx": 8920, "sy": 930, "sz": 1.0, "cx": 8940, "cy": 960, "zoom": 1.08}];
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
