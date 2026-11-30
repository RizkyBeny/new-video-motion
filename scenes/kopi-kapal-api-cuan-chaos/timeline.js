const WORD_CUES = [{"t": 0.0, "words": ["Kenapa", "kopi", "legendaris"], "active": 0}, {"t": 0.74, "words": ["Kenapa", "kopi", "legendaris"], "active": 1}, {"t": 1.06, "words": ["Kenapa", "kopi", "legendaris"], "active": 2}, {"t": 1.52, "words": ["Indonesia", "pakai", "logo"], "active": 0}, {"t": 2.18, "words": ["Indonesia", "pakai", "logo"], "active": 1}, {"t": 3.14, "words": ["Indonesia", "pakai", "logo"], "active": 2}, {"t": 3.8, "words": ["kapal", "uap", "1927?"], "active": 0}, {"t": 4.04, "words": ["kapal", "uap", "1927?"], "active": 1}, {"t": 4.98, "words": ["kapal", "uap", "1927?"], "active": 2}, {"t": 8.06, "words": ["Semua", "berawal", "di"], "active": 0}, {"t": 8.48, "words": ["Semua", "berawal", "di"], "active": 1}, {"t": 9.04, "words": ["Semua", "berawal", "di"], "active": 2}, {"t": 9.16, "words": ["Pabean,", "Surabaya."], "active": 0}, {"t": 9.98, "words": ["Pabean,", "Surabaya."], "active": 1}, {"t": 11.78, "words": ["Tiga", "bersaudara", "mendirikan"], "active": 0}, {"t": 12.06, "words": ["Tiga", "bersaudara", "mendirikan"], "active": 1}, {"t": 12.66, "words": ["Tiga", "bersaudara", "mendirikan"], "active": 2}, {"t": 13.16, "words": ["pabrik", "kopi", "sederhana,"], "active": 0}, {"t": 13.52, "words": ["pabrik", "kopi", "sederhana,"], "active": 1}, {"t": 13.78, "words": ["pabrik", "kopi", "sederhana,"], "active": 2}, {"t": 14.92, "words": ["bernama", "Hap", "Hoo"], "active": 0}, {"t": 15.36, "words": ["bernama", "Hap", "Hoo"], "active": 1}, {"t": 15.98, "words": ["bernama", "Hap", "Hoo"], "active": 2}, {"t": 17.58, "words": ["Tjan.", "Kopinya", "dijajakan"], "active": 0}, {"t": 18.18, "words": ["Tjan.", "Kopinya", "dijajakan"], "active": 1}, {"t": 18.74, "words": ["keliling", "kampung", "&"], "active": 0}, {"t": 19.72, "words": ["Pelabuhan", "Tanjung", "Perak"], "active": 0}, {"t": 20.22, "words": ["Pelabuhan", "Tanjung", "Perak"], "active": 1}, {"t": 20.52, "words": ["Pelabuhan", "Tanjung", "Perak"], "active": 2}, {"t": 20.86, "words": ["dengan", "sepeda", "onthel,"], "active": 0}, {"t": 21.2, "words": ["dengan", "sepeda", "onthel,"], "active": 1}, {"t": 21.6, "words": ["dengan", "sepeda", "onthel,"], "active": 2}, {"t": 22.46, "words": ["menyapa", "para", "pelaut."], "active": 0}, {"t": 22.86, "words": ["menyapa", "para", "pelaut."], "active": 1}, {"t": 23.06, "words": ["menyapa", "para", "pelaut."], "active": 2}, {"t": 24.4, "words": ["Melihat", "kapal", "uap"], "active": 0}, {"t": 25.02, "words": ["Melihat", "kapal", "uap"], "active": 1}, {"t": 25.36, "words": ["Melihat", "kapal", "uap"], "active": 2}, {"t": 26.38, "words": ["simbol", "harapan", "baru,"], "active": 0}, {"t": 27.32, "words": ["Soedomo", "memilih", "Kapal"], "active": 0}, {"t": 28.8, "words": ["Soedomo", "memilih", "Kapal"], "active": 1}, {"t": 29.78, "words": ["Api", "sebagai", "identitas."], "active": 0}, {"t": 32.56, "words": ["Uniknya,", "pabrik", "induknya"], "active": 0}, {"t": 33.76, "words": ["Uniknya,", "pabrik", "induknya"], "active": 1}, {"t": 34.84, "words": ["bangkrut", "di", "1980."], "active": 0}, {"t": 35.7, "words": ["bangkrut", "di", "1980."], "active": 2}, {"t": 38.16, "words": ["Tapi", "Kapal", "Api"], "active": 0}, {"t": 39.52, "words": ["malah", "melesat", "lewat"], "active": 1}, {"t": 40.82, "words": ["inovasi", "kemasan", "praktis."], "active": 1}, {"t": 43.48, "words": ["Dari", "pelabuhan", "kecil,"], "active": 1}, {"t": 45.02, "words": ["tahun", "1985", "menembus"], "active": 1}, {"t": 47.82, "words": ["Arab", "Saudi,", "Hong"], "active": 0}, {"t": 49.66, "words": ["Kong,", "Malaysia,", "Taiwan."], "active": 1}, {"t": 52.86, "words": ["Dari", "satu", "onthel,"], "active": 1}, {"t": 55.22, "words": ["lahir", "rasa", "seabad."], "active": 1}, {"t": 58.02, "words": ["Kopi", "favoritmu", "mana?"], "active": 1}];
const ACTS = [{"fig": "01", "kicker": "FAKTA SEJARAH", "text": "Kenapa kopi legendaris pakai logo kapal uap tahun 1927?", "start": 0.0, "end": 8.48, "sx": 520, "sy": 920, "sz": 1.1, "cx": 540, "cy": 960, "zoom": 0.98}, {"fig": "02", "kicker": "FAKTA SEJARAH", "text": "Di Pabean Surabaya, tiga bersaudara mendirikan pabrik Hap Hoo Tjan.", "start": 8.48, "end": 18.18, "sx": 1720, "sy": 920, "sz": 1.1, "cx": 1740, "cy": 960, "zoom": 0.98}, {"fig": "03", "kicker": "FAKTA SEJARAH", "text": "Kopinya dijajakan keliling pelabuhan dengan sepeda onthel.", "start": 18.18, "end": 25.56, "sx": 2920, "sy": 920, "sz": 1.1, "cx": 2940, "cy": 960, "zoom": 0.98}, {"fig": "04", "kicker": "FAKTA SEJARAH", "text": "Soedomo memilih Kapal Api sebagai simbol harapan & kemajuan.", "start": 25.56, "end": 32.56, "sx": 4120, "sy": 920, "sz": 0.96, "cx": 4140, "cy": 960, "zoom": 1.06}, {"fig": "05", "kicker": "FAKTA SEJARAH", "text": "Pabrik induk bangkrut di 1980, namun inovasi kemasan melesat.", "start": 32.56, "end": 44.24, "sx": 5320, "sy": 920, "sz": 1.1, "cx": 5340, "cy": 960, "zoom": 0.98}, {"fig": "06", "kicker": "FAKTA SEJARAH", "text": "Tahun 1985 menembus Arab Saudi, Hong Kong, Malaysia & Taiwan.", "start": 44.24, "end": 53.7, "sx": 6520, "sy": 920, "sz": 1.1, "cx": 6540, "cy": 960, "zoom": 0.98}, {"fig": "07", "kicker": "FAKTA SEJARAH", "text": "Dari satu sepeda onthel, lahir rasa yang bertahan hampir seabad.", "start": 53.7, "end": 59.5, "sx": 7720, "sy": 920, "sz": 0.96, "cx": 7740, "cy": 960, "zoom": 1.06}];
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
