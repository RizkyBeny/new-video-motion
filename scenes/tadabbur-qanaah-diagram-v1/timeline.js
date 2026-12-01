const WORD_CUES = [{"t": 0.0, "words": ["Kenapa", "makin", "kita"], "active": 0, "accent": "default"}, {"t": 0.6, "words": ["Kenapa", "makin", "kita"], "active": 1, "accent": "default"}, {"t": 0.94, "words": ["Kenapa", "makin", "kita"], "active": 2, "accent": "default"}, {"t": 1.2, "words": ["kejar", "dunia,", "justru"], "active": 0, "accent": "default"}, {"t": 1.48, "words": ["kejar", "dunia,", "justru"], "active": 1, "accent": "default"}, {"t": 2.34, "words": ["kejar", "dunia,", "justru"], "active": 2, "accent": "default"}, {"t": 2.64, "words": ["makin", "sulit", "merasa"], "active": 0, "accent": "default"}, {"t": 2.98, "words": ["makin", "sulit", "merasa"], "active": 1, "accent": "default"}, {"t": 3.32, "words": ["makin", "sulit", "merasa"], "active": 2, "accent": "default"}, {"t": 3.6, "words": ["cukup?", "Target", "kerja"], "active": 0, "accent": "default"}, {"t": 4.5, "words": ["cukup?", "Target", "kerja"], "active": 1, "accent": "default"}, {"t": 4.86, "words": ["cukup?", "Target", "kerja"], "active": 2, "accent": "default"}, {"t": 5.22, "words": ["tercapai,", "saldo", "bertambah,"], "active": 0, "accent": "default"}, {"t": 6.24, "words": ["tercapai,", "saldo", "bertambah,"], "active": 1, "accent": "default"}, {"t": 6.46, "words": ["tercapai,", "saldo", "bertambah,"], "active": 2, "accent": "default"}, {"t": 7.36, "words": ["tapi", "malam", "hari"], "active": 0, "accent": "default"}, {"t": 7.66, "words": ["tapi", "malam", "hari"], "active": 1, "accent": "default"}, {"t": 7.94, "words": ["tapi", "malam", "hari"], "active": 2, "accent": "default"}, {"t": 8.18, "words": ["dada", "masih", "terasa"], "active": 0, "accent": "default"}, {"t": 8.38, "words": ["dada", "masih", "terasa"], "active": 1, "accent": "default"}, {"t": 8.72, "words": ["dada", "masih", "terasa"], "active": 2, "accent": "default"}, {"t": 9.04, "words": ["sesak", "dan", "gelisa"], "active": 0, "accent": "coral"}, {"t": 9.42, "words": ["sesak", "dan", "gelisa"], "active": 1, "accent": "default"}, {"t": 9.62, "words": ["sesak", "dan", "gelisa"], "active": 2, "accent": "default"}, {"t": 9.96, "words": ["tanpa", "sebab.", "Masalahnya,"], "active": 0, "accent": "default"}, {"t": 10.38, "words": ["tanpa", "sebab.", "Masalahnya,"], "active": 1, "accent": "default"}, {"t": 11.44, "words": ["tanpa", "sebab.", "Masalahnya,"], "active": 2, "accent": "default"}, {"t": 12.52, "words": ["kita", "sering", "mengukur"], "active": 0, "accent": "default"}, {"t": 12.76, "words": ["kita", "sering", "mengukur"], "active": 1, "accent": "default"}, {"t": 13.0, "words": ["kita", "sering", "mengukur"], "active": 2, "accent": "default"}, {"t": 13.4, "words": ["ketenangan", "dari", "apa"], "active": 0, "accent": "default"}, {"t": 13.78, "words": ["ketenangan", "dari", "apa"], "active": 1, "accent": "default"}, {"t": 14.06, "words": ["ketenangan", "dari", "apa"], "active": 2, "accent": "default"}, {"t": 14.32, "words": ["yang", "dilihat", "mata,"], "active": 0, "accent": "default"}, {"t": 14.52, "words": ["yang", "dilihat", "mata,"], "active": 1, "accent": "default"}, {"t": 14.82, "words": ["yang", "dilihat", "mata,"], "active": 2, "accent": "default"}, {"t": 15.62, "words": ["bukan", "dari", "berkah"], "active": 0, "accent": "default"}, {"t": 15.84, "words": ["bukan", "dari", "berkah"], "active": 1, "accent": "default"}, {"t": 16.1, "words": ["bukan", "dari", "berkah"], "active": 2, "accent": "emerald"}, {"t": 16.54, "words": ["yang", "kita", "terima."], "active": 0, "accent": "default"}, {"t": 16.66, "words": ["yang", "kita", "terima."], "active": 1, "accent": "default"}, {"t": 16.9, "words": ["yang", "kita", "terima."], "active": 2, "accent": "default"}, {"t": 18.16, "words": ["Pepatah", "ulama", "menyebut,"], "active": 0, "accent": "default"}, {"t": 18.6, "words": ["Pepatah", "ulama", "menyebut,"], "active": 1, "accent": "default"}, {"t": 18.86, "words": ["Pepatah", "ulama", "menyebut,"], "active": 2, "accent": "default"}, {"t": 19.68, "words": ["dunia", "seperti", "air"], "active": 0, "accent": "default"}, {"t": 20.04, "words": ["dunia", "seperti", "air"], "active": 1, "accent": "default"}, {"t": 20.26, "words": ["dunia", "seperti", "air"], "active": 2, "accent": "default"}, {"t": 20.64, "words": ["laut,", "semakin", "diminum,"], "active": 0, "accent": "default"}, {"t": 21.4, "words": ["laut,", "semakin", "diminum,"], "active": 1, "accent": "default"}, {"t": 21.7, "words": ["laut,", "semakin", "diminum,"], "active": 2, "accent": "default"}, {"t": 22.6, "words": ["justru", "semakin", "membuat"], "active": 0, "accent": "default"}, {"t": 22.88, "words": ["justru", "semakin", "membuat"], "active": 1, "accent": "default"}, {"t": 23.24, "words": ["justru", "semakin", "membuat"], "active": 2, "accent": "default"}, {"t": 23.54, "words": ["kita", "kehausan.", "Al"], "active": 0, "accent": "default"}, {"t": 23.82, "words": ["kita", "kehausan.", "Al"], "active": 1, "accent": "coral"}, {"t": 25.2, "words": ["kita", "kehausan.", "Al"], "active": 2, "accent": "default"}, {"t": 25.5, "words": ["-Quran", "Surat", "-Araat"], "active": 0, "accent": "default"}, {"t": 25.76, "words": ["-Quran", "Surat", "-Araat"], "active": 1, "accent": "default"}, {"t": 26.14, "words": ["-Quran", "Surat", "-Araat"], "active": 2, "accent": "default"}, {"t": 26.62, "words": ["ayat", "28", "mengingatkan,"], "active": 0, "accent": "default"}, {"t": 26.88, "words": ["ayat", "28", "mengingatkan,"], "active": 1, "accent": "default"}, {"t": 27.22, "words": ["ayat", "28", "mengingatkan,"], "active": 2, "accent": "default"}, {"t": 28.12, "words": ["hanya", "dengan", "mengingat"], "active": 0, "accent": "default"}, {"t": 28.96, "words": ["hanya", "dengan", "mengingat"], "active": 1, "accent": "default"}, {"t": 29.26, "words": ["hanya", "dengan", "mengingat"], "active": 2, "accent": "default"}, {"t": 29.66, "words": ["Allah", "hati", "menjadi"], "active": 0, "accent": "emerald"}, {"t": 29.94, "words": ["Allah", "hati", "menjadi"], "active": 1, "accent": "default"}, {"t": 30.62, "words": ["Allah", "hati", "menjadi"], "active": 2, "accent": "default"}, {"t": 30.84, "words": ["tenang.", "Ketenangan", "lahir"], "active": 0, "accent": "emerald"}, {"t": 31.94, "words": ["tenang.", "Ketenangan", "lahir"], "active": 1, "accent": "emerald"}, {"t": 32.5, "words": ["tenang.", "Ketenangan", "lahir"], "active": 2, "accent": "default"}, {"t": 32.92, "words": ["saat", "kita", "melatih"], "active": 0, "accent": "default"}, {"t": 33.08, "words": ["saat", "kita", "melatih"], "active": 1, "accent": "default"}, {"t": 33.38, "words": ["saat", "kita", "melatih"], "active": 2, "accent": "default"}, {"t": 33.74, "words": ["qana'ah,", "bersyukur", "atas"], "active": 0, "accent": "emerald"}, {"t": 34.64, "words": ["qana'ah,", "bersyukur", "atas"], "active": 1, "accent": "emerald"}, {"t": 35.08, "words": ["qana'ah,", "bersyukur", "atas"], "active": 2, "accent": "default"}, {"t": 35.36, "words": ["hari", "ini", "sambil"], "active": 0, "accent": "default"}, {"t": 35.54, "words": ["hari", "ini", "sambil"], "active": 1, "accent": "default"}, {"t": 35.86, "words": ["hari", "ini", "sambil"], "active": 2, "accent": "default"}, {"t": 36.46, "words": ["tetap", "berikhtiar", "sebaik"], "active": 0, "accent": "default"}, {"t": 36.7, "words": ["tetap", "berikhtiar", "sebaik"], "active": 1, "accent": "default"}, {"t": 37.28, "words": ["tetap", "berikhtiar", "sebaik"], "active": 2, "accent": "default"}, {"t": 37.74, "words": ["mungkin.", "Malam", "ini,"], "active": 0, "accent": "default"}, {"t": 38.94, "words": ["mungkin.", "Malam", "ini,"], "active": 1, "accent": "default"}, {"t": 39.16, "words": ["mungkin.", "Malam", "ini,"], "active": 2, "accent": "default"}, {"t": 39.84, "words": ["coba", "tarik", "napas"], "active": 0, "accent": "default"}, {"t": 40.06, "words": ["coba", "tarik", "napas"], "active": 1, "accent": "default"}, {"t": 40.36, "words": ["coba", "tarik", "napas"], "active": 2, "accent": "default"}, {"t": 40.76, "words": ["dan", "ucapkan", "alhamdulillah."], "active": 0, "accent": "default"}, {"t": 40.94, "words": ["dan", "ucapkan", "alhamdulillah."], "active": 1, "accent": "default"}, {"t": 41.46, "words": ["dan", "ucapkan", "alhamdulillah."], "active": 2, "accent": "emerald"}, {"t": 42.96, "words": ["Simpan", "video", "ini"], "active": 0, "accent": "default"}, {"t": 43.4, "words": ["Simpan", "video", "ini"], "active": 1, "accent": "default"}, {"t": 43.72, "words": ["Simpan", "video", "ini"], "active": 2, "accent": "default"}, {"t": 44.02, "words": ["jika", "hati", "membutuhkan"], "active": 0, "accent": "default"}, {"t": 44.32, "words": ["jika", "hati", "membutuhkan"], "active": 1, "accent": "default"}, {"t": 44.58, "words": ["jika", "hati", "membutuhkan"], "active": 2, "accent": "default"}, {"t": 44.96, "words": ["pengingat."], "active": 0, "accent": "default"}];
const BEATS = [{"id": "#beat_1", "start": 0.0, "end": 4.45, "zoom": 1.05, "camY": 0, "isFirst": true}, {"id": "#beat_2", "start": 4.45, "end": 11.4, "zoom": 1.06, "camY": -10, "isFirst": false}, {"id": "#beat_3", "start": 11.4, "end": 18.1, "zoom": 1.05, "camY": 0, "isFirst": false}, {"id": "#beat_4", "start": 18.1, "end": 25.1, "zoom": 1.07, "camY": 8, "isFirst": false}, {"id": "#beat_5", "start": 25.1, "end": 31.9, "zoom": 1.04, "camY": -6, "isFirst": false}, {"id": "#beat_6", "start": 31.9, "end": 38.9, "zoom": 1.01, "camY": 0, "isFirst": false}, {"id": "#beat_7", "start": 38.9, "end": 42.9, "zoom": 1.06, "camY": -4, "isFirst": false}, {"id": "#beat_8", "start": 42.9, "end": 46.0, "zoom": 1.06, "camY": -8, "isFirst": false}];
const subEl = document.getElementById("subtitle-pill");
const rigEl = document.getElementById("camera-rig");

function renderSubtitleAt(t) {
  if (!WORD_CUES.length) { subEl.style.display = "none"; return; }
  let current = WORD_CUES[0];
  for (let i = 0; i < WORD_CUES.length; i++) {
    if (WORD_CUES[i].t <= t) current = WORD_CUES[i];
    else break;
  }
  const accCls = current.accent === "emerald" ? "acc-emerald" : (current.accent === "coral" ? "acc-coral" : (current.accent === "blue" ? "acc-blue" : ""));
  subEl.innerHTML = current.words
    .map((w, i) => i <= current.active
      ? `<span class="w-spoken ${i === current.active ? accCls : ''}">${w}</span>`
      : `<span class="w-upcoming">${w}</span>`)
    .join("");
}

const tl = gsap.timeline({ paused: true });

BEATS.forEach((b, idx) => {
  const el = document.querySelector(b.id);
  const dur = Math.max(0.6, b.end - b.start);

  // Continuous camera breath & shot-size choreography (anti-PPT)
  if (idx === 0) {
    gsap.set(rigEl, { scale: 1.0, y: 0 });
    tl.to(rigEl, { scale: b.zoom, y: b.camY, duration: dur, ease: "sine.inOut" }, 0);
  } else {
    tl.to(rigEl, { scale: b.zoom, y: b.camY, duration: Math.min(1.1, dur * 0.45), ease: "power3.out" }, b.start);
    tl.to(rigEl, { scale: b.zoom + 0.035, y: b.camY - 10, duration: Math.max(0.4, dur - 1.1), ease: "sine.inOut" }, b.start + Math.min(1.1, dur * 0.45));
  }

  tl.set(el, { autoAlpha: 1 }, b.start);

  el.querySelectorAll(".beat-el").forEach((item) => {
    const delay = Number(item.dataset.delay || 0);
    const at = b.start + delay;

    if (item.classList.contains("cover-wrap")) {
      // Beat 1 Cover: thumbnail-ready at t=0.0s, with kinetic VO-synced choreography across 0.0-4.4s!
      const headline = item.querySelector(".cover-headline");
      const dash = item.querySelector(".cover-dash");
      const cols = item.querySelectorAll(".eq-col");
      const op = item.querySelector(".eq-op");
      if (headline) tl.fromTo(headline, { scale: 1.10, rotation: -3.5 }, { scale: 1.0, rotation: -1.5, duration: 0.42, ease: "back.out(2.0)" }, 0.04);
      if (dash) tl.fromTo(dash, { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power3.out" }, 0.20);
      if (cols[0]) {
        tl.to(cols[0], { y: -12, scale: 1.14, duration: 0.50, ease: "back.out(1.7)" }, 0.95);
        tl.to(cols[0], { y: 4, scale: 0.93, opacity: 0.60, duration: 0.45, ease: "power2.inOut" }, 2.35);
      }
      if (op) {
        tl.fromTo(op, { scale: 0.55, rotation: -18 }, { scale: 1.24, rotation: 0, duration: 0.35, ease: "back.out(2.2)" }, 2.05);
        tl.to(op, { scale: 1.0, duration: 0.25, ease: "power2.out" }, 2.40);
      }
      if (cols[1]) {
        tl.to(cols[1], { y: -12, scale: 1.15, duration: 0.55, ease: "back.out(1.8)" }, 2.55);
      }
    } else if (!(b.isFirst && delay === 0)) {
      if (item.classList.contains("tape-banner")) {
        tl.from(item, { scale: 1.26, y: 20, opacity: 0, duration: 0.42, ease: "back.out(1.9)" }, at);
      } else if (item.classList.contains("compare-row")) {
        tl.from(item, { x: -56, opacity: 0, duration: 0.44, ease: "power4.out" }, at);
      } else if (item.classList.contains("stack-row")) {
        tl.from(item, { x: 64, opacity: 0, duration: 0.45, ease: "power4.out" }, at);
      } else if (item.classList.contains("circle-badge")) {
        tl.from(item, { scale: 0.55, y: 24, opacity: 0, duration: 0.45, ease: "back.out(1.8)" }, at);
        tl.to(item, { y: "+=7", duration: 2.1, yoyo: true, repeat: -1, ease: "sine.inOut" }, at + 0.5);
      } else {
        tl.from(item, { y: 30, scale: 0.94, opacity: 0, duration: 0.46, ease: "power4.out" }, at);
      }
    }

    const strike = item.querySelector(".strike-line");
    if (strike) {
      tl.from(strike, { scaleX: 0, duration: 0.34, ease: "power3.out" }, at + 0.38);
    }

    const arcs = item.querySelectorAll(".loop-arc");
    const tagsRight = item.querySelectorAll(".lt-top-right, .lt-bot-right");
    const tagsLeft = item.querySelectorAll(".lt-top-left, .lt-bot-left");
    arcs.forEach((arc, aIdx) => {
      const len = typeof arc.getTotalLength === "function" ? arc.getTotalLength() + 20 : 480;
      const arcAt = aIdx === 0 ? at + 0.15 : at + 1.45;
      tl.set(arc, { strokeDasharray: len, strokeDashoffset: len }, 0);
      tl.to(arc, { strokeDashoffset: 0, duration: 0.65, ease: "power2.out" }, arcAt);
    });
    if (tagsRight.length) tl.from(tagsRight, { scale: 0.7, opacity: 0, duration: 0.32, stagger: 0.25, ease: "back.out(1.7)" }, at + 0.2);
    if (tagsLeft.length) tl.from(tagsLeft, { scale: 0.7, opacity: 0, duration: 0.32, stagger: 0.25, ease: "back.out(1.7)" }, at + 1.5);
  });

  // Asymmetric fast exit (power2.in) before next beat
  if (idx < BEATS.length - 1) {
    tl.to(el, { y: -38, scale: 0.95, autoAlpha: 0, duration: 0.28, ease: "power2.in" }, Math.max(b.start + 0.3, b.end - 0.18));
  }
});

window.__seek = (sec) => {
  tl.seek(sec, false);
  renderSubtitleAt(sec);
};
window.__seek(0);
