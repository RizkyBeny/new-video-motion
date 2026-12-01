const WORD_CUES = [{"t": 0.0, "words": ["Amal", "sebesar", "gunung,"], "active": 0, "accent": "default"}, {"t": 0.66, "words": ["Amal", "sebesar", "gunung,"], "active": 1, "accent": "default"}, {"t": 1.08, "words": ["Amal", "sebesar", "gunung,"], "active": 2, "accent": "default"}, {"t": 1.68, "words": ["tapi", "mengapa", "bisa"], "active": 0, "accent": "default"}, {"t": 1.98, "words": ["tapi", "mengapa", "bisa"], "active": 1, "accent": "default"}, {"t": 2.3, "words": ["tapi", "mengapa", "bisa"], "active": 2, "accent": "default"}, {"t": 2.58, "words": ["jadi", "debu?", "Dalam"], "active": 0, "accent": "default"}, {"t": 2.84, "words": ["jadi", "debu?", "Dalam"], "active": 1, "accent": "default"}, {"t": 4.12, "words": ["jadi", "debu?", "Dalam"], "active": 2, "accent": "default"}, {"t": 4.44, "words": ["sebuah", "hadis,", "Rasulullah"], "active": 0, "accent": "default"}, {"t": 4.78, "words": ["sebuah", "hadis,", "Rasulullah"], "active": 1, "accent": "default"}, {"t": 5.5, "words": ["sebuah", "hadis,", "Rasulullah"], "active": 2, "accent": "default"}, {"t": 5.94, "words": ["mengingatkan", "tentang", "orang-orang"], "active": 0, "accent": "default"}, {"t": 6.54, "words": ["mengingatkan", "tentang", "orang-orang"], "active": 1, "accent": "default"}, {"t": 6.82, "words": ["mengingatkan", "tentang", "orang-orang"], "active": 2, "accent": "default"}, {"t": 7.38, "words": ["yang", "datang", "pada"], "active": 0, "accent": "default"}, {"t": 7.6, "words": ["yang", "datang", "pada"], "active": 1, "accent": "default"}, {"t": 7.98, "words": ["yang", "datang", "pada"], "active": 2, "accent": "default"}, {"t": 8.2, "words": ["hari", "kiamat", "membawa"], "active": 0, "accent": "default"}, {"t": 8.4, "words": ["hari", "kiamat", "membawa"], "active": 1, "accent": "default"}, {"t": 8.86, "words": ["hari", "kiamat", "membawa"], "active": 2, "accent": "default"}, {"t": 9.34, "words": ["kebaikan", "sebesar", "gunung-gunung"], "active": 0, "accent": "default"}, {"t": 9.82, "words": ["kebaikan", "sebesar", "gunung-gunung"], "active": 1, "accent": "default"}, {"t": 10.4, "words": ["kebaikan", "sebesar", "gunung-gunung"], "active": 2, "accent": "default"}, {"t": 10.88, "words": ["Tihamah.", "Namun,", "Allah"], "active": 0, "accent": "default"}, {"t": 11.94, "words": ["Tihamah.", "Namun,", "Allah"], "active": 1, "accent": "default"}, {"t": 13.0, "words": ["Tihamah.", "Namun,", "Allah"], "active": 2, "accent": "default"}, {"t": 13.24, "words": ["menjadikannya", "seperti", "debu"], "active": 0, "accent": "default"}, {"t": 13.88, "words": ["menjadikannya", "seperti", "debu"], "active": 1, "accent": "default"}, {"t": 14.18, "words": ["menjadikannya", "seperti", "debu"], "active": 2, "accent": "default"}, {"t": 14.7, "words": ["yang", "berterbangan.", "Ketika"], "active": 0, "accent": "default"}, {"t": 14.84, "words": ["yang", "berterbangan.", "Ketika"], "active": 1, "accent": "default"}, {"t": 16.48, "words": ["yang", "berterbangan.", "Ketika"], "active": 2, "accent": "default"}, {"t": 16.86, "words": ["ditanya", "tentang", "mereka,"], "active": 0, "accent": "default"}, {"t": 17.16, "words": ["ditanya", "tentang", "mereka,"], "active": 1, "accent": "default"}, {"t": 17.44, "words": ["ditanya", "tentang", "mereka,"], "active": 2, "accent": "default"}, {"t": 18.3, "words": ["beliau", "menjelaskan:", "mereka"], "active": 0, "accent": "default"}, {"t": 18.5, "words": ["beliau", "menjelaskan:", "mereka"], "active": 1, "accent": "default"}, {"t": 19.72, "words": ["beliau", "menjelaskan:", "mereka"], "active": 2, "accent": "default"}, {"t": 20.06, "words": ["juga", "beribadah", "pada"], "active": 0, "accent": "default"}, {"t": 20.32, "words": ["juga", "beribadah", "pada"], "active": 1, "accent": "default"}, {"t": 20.82, "words": ["juga", "beribadah", "pada"], "active": 2, "accent": "default"}, {"t": 21.0, "words": ["malam", "hari.", "Tetapi"], "active": 0, "accent": "default"}, {"t": 21.28, "words": ["malam", "hari.", "Tetapi"], "active": 1, "accent": "default"}, {"t": 21.94, "words": ["malam", "hari.", "Tetapi"], "active": 2, "accent": "default"}, {"t": 22.24, "words": ["ketika", "sendirian,", "mereka"], "active": 0, "accent": "default"}, {"t": 22.54, "words": ["ketika", "sendirian,", "mereka"], "active": 1, "accent": "default"}, {"t": 23.14, "words": ["ketika", "sendirian,", "mereka"], "active": 2, "accent": "default"}, {"t": 23.62, "words": ["melanggar", "larangan-larangan", "Allah."], "active": 0, "accent": "default"}, {"t": 24.16, "words": ["melanggar", "larangan-larangan", "Allah."], "active": 1, "accent": "default"}, {"t": 24.9, "words": ["melanggar", "larangan-larangan", "Allah."], "active": 2, "accent": "default"}, {"t": 26.1, "words": ["Dalam", "hadis", "lain,"], "active": 0, "accent": "default"}, {"t": 26.78, "words": ["Dalam", "hadis", "lain,"], "active": 1, "accent": "default"}, {"t": 27.02, "words": ["Dalam", "hadis", "lain,"], "active": 2, "accent": "default"}, {"t": 27.72, "words": ["ada", "orang", "yang"], "active": 0, "accent": "default"}, {"t": 27.92, "words": ["ada", "orang", "yang"], "active": 1, "accent": "default"}, {"t": 28.16, "words": ["ada", "orang", "yang"], "active": 2, "accent": "default"}, {"t": 28.36, "words": ["berjuang,", "mempelajari", "dan"], "active": 0, "accent": "default"}, {"t": 29.18, "words": ["berjuang,", "mempelajari", "dan"], "active": 1, "accent": "default"}, {"t": 29.7, "words": ["berjuang,", "mempelajari", "dan"], "active": 2, "accent": "default"}, {"t": 29.92, "words": ["mengajarkan", "ilmu,", "serta"], "active": 0, "accent": "default"}, {"t": 30.32, "words": ["mengajarkan", "ilmu,", "serta"], "active": 1, "accent": "default"}, {"t": 31.08, "words": ["mengajarkan", "ilmu,", "serta"], "active": 2, "accent": "default"}, {"t": 31.3, "words": ["bersedekah.", "Namun,", "yang"], "active": 0, "accent": "default"}, {"t": 32.48, "words": ["bersedekah.", "Namun,", "yang"], "active": 1, "accent": "default"}, {"t": 32.86, "words": ["bersedekah.", "Namun,", "yang"], "active": 2, "accent": "default"}, {"t": 33.0, "words": ["mereka", "cari", "adalah"], "active": 0, "accent": "default"}, {"t": 33.18, "words": ["mereka", "cari", "adalah"], "active": 1, "accent": "default"}, {"t": 33.62, "words": ["mereka", "cari", "adalah"], "active": 2, "accent": "default"}, {"t": 33.82, "words": ["sebutan", "dan", "pujian"], "active": 0, "accent": "default"}, {"t": 34.34, "words": ["sebutan", "dan", "pujian"], "active": 1, "accent": "default"}, {"t": 34.56, "words": ["sebutan", "dan", "pujian"], "active": 2, "accent": "default"}, {"t": 34.94, "words": ["manusia.", "Dua", "peringatan"], "active": 0, "accent": "default"}, {"t": 36.56, "words": ["manusia.", "Dua", "peringatan"], "active": 1, "accent": "default"}, {"t": 36.86, "words": ["manusia.", "Dua", "peringatan"], "active": 2, "accent": "default"}, {"t": 37.2, "words": ["ini", "mengajak", "kita"], "active": 0, "accent": "default"}, {"t": 37.52, "words": ["ini", "mengajak", "kita"], "active": 1, "accent": "default"}, {"t": 37.88, "words": ["ini", "mengajak", "kita"], "active": 2, "accent": "default"}, {"t": 38.12, "words": ["bercermin.", "Bagaimana", "kita"], "active": 0, "accent": "default"}, {"t": 39.18, "words": ["bercermin.", "Bagaimana", "kita"], "active": 1, "accent": "default"}, {"t": 39.6, "words": ["bercermin.", "Bagaimana", "kita"], "active": 2, "accent": "default"}, {"t": 39.84, "words": ["menjaga", "diri", "ketika"], "active": 0, "accent": "default"}, {"t": 40.14, "words": ["menjaga", "diri", "ketika"], "active": 1, "accent": "default"}, {"t": 40.46, "words": ["menjaga", "diri", "ketika"], "active": 2, "accent": "default"}, {"t": 40.74, "words": ["sendiri?", "Dan", "untuk"], "active": 0, "accent": "default"}, {"t": 41.08, "words": ["sendiri?", "Dan", "untuk"], "active": 1, "accent": "default"}, {"t": 41.7, "words": ["sendiri?", "Dan", "untuk"], "active": 2, "accent": "default"}, {"t": 41.96, "words": ["siapa", "kita", "beramal"], "active": 0, "accent": "default"}, {"t": 42.28, "words": ["siapa", "kita", "beramal"], "active": 1, "accent": "default"}, {"t": 42.5, "words": ["siapa", "kita", "beramal"], "active": 2, "accent": "default"}, {"t": 42.96, "words": ["ketika", "dilihat", "orang?"], "active": 0, "accent": "default"}, {"t": 43.26, "words": ["ketika", "dilihat", "orang?"], "active": 1, "accent": "default"}, {"t": 43.62, "words": ["ketika", "dilihat", "orang?"], "active": 2, "accent": "default"}, {"t": 44.82, "words": ["Kalau", "pernah", "lalai,"], "active": 0, "accent": "default"}, {"t": 45.36, "words": ["Kalau", "pernah", "lalai,"], "active": 1, "accent": "default"}, {"t": 45.62, "words": ["Kalau", "pernah", "lalai,"], "active": 2, "accent": "default"}, {"t": 46.42, "words": ["jangan", "putus", "asa"], "active": 0, "accent": "default"}, {"t": 46.56, "words": ["jangan", "putus", "asa"], "active": 1, "accent": "default"}, {"t": 46.9, "words": ["jangan", "putus", "asa"], "active": 2, "accent": "default"}, {"t": 47.16, "words": ["dari", "rahmat", "Allah."], "active": 0, "accent": "default"}, {"t": 47.4, "words": ["dari", "rahmat", "Allah."], "active": 1, "accent": "default"}, {"t": 47.68, "words": ["dari", "rahmat", "Allah."], "active": 2, "accent": "default"}, {"t": 48.64, "words": ["Kembalilah", "kepada-Nya,", "mohon"], "active": 0, "accent": "default"}, {"t": 49.1, "words": ["Kembalilah", "kepada-Nya,", "mohon"], "active": 1, "accent": "default"}, {"t": 50.02, "words": ["Kembalilah", "kepada-Nya,", "mohon"], "active": 2, "accent": "default"}, {"t": 50.2, "words": ["ampun,", "dan", "terus"], "active": 0, "accent": "default"}, {"t": 50.56, "words": ["ampun,", "dan", "terus"], "active": 1, "accent": "default"}, {"t": 50.86, "words": ["ampun,", "dan", "terus"], "active": 2, "accent": "default"}, {"t": 51.12, "words": ["perbaiki", "niat.", "Semoga"], "active": 0, "accent": "default"}, {"t": 51.46, "words": ["perbaiki", "niat.", "Semoga"], "active": 1, "accent": "default"}, {"t": 52.62, "words": ["perbaiki", "niat.", "Semoga"], "active": 2, "accent": "default"}, {"t": 53.26, "words": ["kita", "menjaga", "amal,"], "active": 0, "accent": "default"}, {"t": 53.52, "words": ["kita", "menjaga", "amal,"], "active": 1, "accent": "default"}, {"t": 53.84, "words": ["kita", "menjaga", "amal,"], "active": 2, "accent": "default"}, {"t": 54.2, "words": ["baik", "dalam", "sunyi"], "active": 0, "accent": "default"}, {"t": 54.62, "words": ["baik", "dalam", "sunyi"], "active": 1, "accent": "default"}, {"t": 54.88, "words": ["baik", "dalam", "sunyi"], "active": 2, "accent": "default"}, {"t": 55.26, "words": ["maupun", "di", "tengah"], "active": 0, "accent": "default"}, {"t": 55.64, "words": ["maupun", "di", "tengah"], "active": 1, "accent": "default"}, {"t": 55.76, "words": ["maupun", "di", "tengah"], "active": 2, "accent": "default"}, {"t": 56.04, "words": ["ramai.", "Bukan", "demi"], "active": 0, "accent": "default"}, {"t": 56.66, "words": ["ramai.", "Bukan", "demi"], "active": 1, "accent": "default"}, {"t": 57.0, "words": ["ramai.", "Bukan", "demi"], "active": 2, "accent": "default"}, {"t": 57.28, "words": ["pujian", "manusia,", "melainkan"], "active": 0, "accent": "default"}, {"t": 57.56, "words": ["pujian", "manusia,", "melainkan"], "active": 1, "accent": "default"}, {"t": 58.48, "words": ["pujian", "manusia,", "melainkan"], "active": 2, "accent": "default"}, {"t": 58.78, "words": ["untuk", "mencari", "rida"], "active": 0, "accent": "default"}, {"t": 59.06, "words": ["untuk", "mencari", "rida"], "active": 1, "accent": "default"}, {"t": 59.48, "words": ["untuk", "mencari", "rida"], "active": 2, "accent": "default"}, {"t": 59.76, "words": ["Allah."], "active": 0, "accent": "default"}];
const BEATS = [{"id": "#beat_1", "start": 0.0, "end": 4.12, "zoom": 1.02, "camY": 0, "isFirst": true}, {"id": "#beat_2", "start": 4.12, "end": 16.48, "zoom": 1.035, "camY": 0, "isFirst": false}, {"id": "#beat_3", "start": 16.48, "end": 26.1, "zoom": 1.02, "camY": 0, "isFirst": false}, {"id": "#beat_4", "start": 26.1, "end": 36.56, "zoom": 1.035, "camY": 0, "isFirst": false}, {"id": "#beat_5", "start": 36.56, "end": 44.82, "zoom": 1.02, "camY": 0, "isFirst": false}, {"id": "#beat_6", "start": 44.82, "end": 52.62, "zoom": 1.035, "camY": 0, "isFirst": false}, {"id": "#beat_7", "start": 52.62, "end": 60.37, "zoom": 1.02, "camY": 0, "isFirst": false}];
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

gsap.set("#beat_1", {autoAlpha: 1});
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


// The cover is complete at frame zero, then responds to the spoken hook.
tl.fromTo('.reference-mountain', {scale: 0.94, y: 20}, {scale: 1.04, y: -14, duration: 3.6, ease: 'sine.inOut'}, 0);
tl.fromTo('.reference-title', {y: 12}, {y: 0, duration: 0.7, ease: 'power3.out'}, 0);
tl.fromTo('.reference-question', {opacity: 0.35, y: 18}, {opacity: 1, y: 0, duration: 0.55, ease: 'power3.out'}, 1.65);
// Individual icon and paper movements remain deterministic during export and scrubbing.
BEATS.slice(1).forEach((b, i) => {
  const icon = document.querySelector(b.id + ' .circle-badge img');
  const tape = document.querySelector(b.id + ' .tape-banner');
  const dur = Math.max(1, b.end - b.start - 0.5);
  if (icon) tl.fromTo(icon, {rotation: i % 2 ? -3 : 3, scale: .97}, {rotation: i % 2 ? 3 : -3, scale: 1.08, duration: dur, ease: 'sine.inOut'}, b.start + .35);
  if (tape) tl.to(tape, {rotation: i % 2 ? 1 : -1, duration: dur, ease: 'sine.inOut'}, b.start + .3);
});

window.__seek = (sec) => {
  tl.seek(sec, false);
  renderSubtitleAt(sec);
};
window.__seek(0);

// Preview follows the approved narration; export continues to use __seek.
const voice = document.getElementById('voice');
function fitStage() {
  const stage = document.getElementById('stage');
  const scale = Math.min(window.innerWidth / 1080, window.innerHeight / 1920);
  stage.style.transform = `translate(-50%, -50%) scale(${scale})`;
}
window.addEventListener('resize', fitStage);
fitStage();
let previewFrame = 0;
function previewTick() {
  if (voice.paused) return;
  window.__seek(voice.currentTime);
  previewFrame = requestAnimationFrame(previewTick);
}
voice.addEventListener('play', () => { cancelAnimationFrame(previewFrame); previewTick(); });
voice.addEventListener('ended', () => { window.__seek(0); });
document.addEventListener('click', () => { if (voice.paused) voice.play().catch(() => {}); else voice.pause(); });
document.addEventListener('keydown', e => { if (e.code === 'Space') { e.preventDefault(); if (voice.paused) voice.play().catch(() => {}); else voice.pause(); } });
