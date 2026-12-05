const BEATS = [{"id": "beat_1", "start": 0.0, "end": 9.45, "step": 0, "zoom": 1.03, "panX": 0}, {"id": "beat_2", "start": 9.45, "end": 24.0, "step": 1, "zoom": 1.05, "panX": -18}, {"id": "beat_3", "start": 24.0, "end": 34.1, "step": 2, "zoom": 1.05, "panX": 14}, {"id": "beat_4", "start": 34.1, "end": 53.9, "step": 3, "zoom": 1.06, "panX": 0}, {"id": "beat_5", "start": 53.9, "end": 65.9, "step": 4, "zoom": 1.04, "panX": 16}, {"id": "beat_6", "start": 65.9, "end": 71.8, "step": 5, "zoom": 1.03, "panX": 0}, {"id": "beat_7", "start": 71.8, "end": 79.8, "step": 5, "zoom": 1.01, "panX": 0}];
const TOTAL_DUR = 79.8;
const rigEl = document.getElementById("camera-rig");
const stepperEl = document.getElementById("stepper");
const tl = gsap.timeline({ paused: true });

// 1. CONTINUOUS GLOBAL LIVING MOTION
tl.fromTo("#geo-wrap", { x: 0, y: 0, rotation: 0 }, { x: -90, y: -140, rotation: 4, duration: TOTAL_DUR, ease: "none" }, 0);

document.querySelectorAll(".dust-mote").forEach((m, i) => {
  const dy = -130 - (i % 4) * 50;
  const dx = (i % 2 === 0 ? 1 : -1) * (22 + (i % 3) * 14);
  tl.to(m, { y: dy, x: dx, opacity: 0.35 + (i % 3) * 0.25, duration: 11 + (i % 5) * 3, repeat: 6, yoyo: true, ease: "sine.inOut" }, 0);
});

tl.to("#char-body", { scaleY: 1.028, transformOrigin: "50% 100%", duration: 2.3, repeat: 32, yoyo: true, ease: "sine.inOut" }, 0);
tl.fromTo("#scarf-tail", { skewX: 4, rotation: 3, transformOrigin: "right center" }, { skewX: -12, rotation: -6, duration: 1.8, repeat: 41, yoyo: true, ease: "sine.inOut" }, 0);
tl.fromTo("#char-heart-aura", { scale: 0.82, opacity: 0.25 }, { scale: 1.45, opacity: 0.72, transformOrigin: "50% 50%", duration: 1.35, repeat: 55, yoyo: true, ease: "sine.inOut" }, 0);
tl.to("#horizon-glow", { scale: 1.12, opacity: 0.9, transformOrigin: "50% 50%", duration: 3.4, repeat: 21, yoyo: true, ease: "sine.inOut" }, 0);

function setStepper(stepNum, atTime) {
  if (stepNum === 0) {
    tl.set(stepperEl, { opacity: 0 }, atTime);
    return;
  }
  tl.to(stepperEl, { opacity: 1, duration: 0.45, ease: "power2.out" }, atTime);
  document.querySelectorAll(".step-node").forEach((n) => {
    const s = Number(n.dataset.step);
    tl.call(() => {
      n.classList.remove("active", "done");
      if (stepNum >= 5 || s < stepNum) n.classList.add("done");
      else if (s === stepNum) n.classList.add("active");
    }, [], atTime);
  });
  document.querySelectorAll(".step-line").forEach((l) => {
    const ln = Number(l.dataset.line);
    tl.call(() => {
      l.classList.toggle("done", stepNum >= 5 || ln < stepNum);
    }, [], atTime);
  });
}

// 2. CONTINUOUS TEXT BEAT CHAINING
BEATS.forEach((b, idx) => {
  const el = document.getElementById(b.id);
  const dur = Math.max(0.8, b.end - b.start);

  tl.to(rigEl, { scale: b.zoom, duration: dur * 0.5, ease: "sine.inOut" }, b.start);
  tl.to(rigEl, { scale: 1.01, duration: dur * 0.5, ease: "sine.inOut" }, b.start + dur * 0.5);
  tl.to("#hills-back", { x: b.panX, duration: dur, ease: "sine.inOut" }, b.start);
  tl.to("#hills-mid", { x: b.panX * 1.6, duration: dur, ease: "sine.inOut" }, b.start);

  if (idx === 0) {
    tl.set(el, { autoAlpha: 1, y: 0 }, 0);
  } else {
    const prev = document.getElementById(BEATS[idx - 1].id);
    tl.to(prev, { autoAlpha: 0, y: -26, duration: 0.35, ease: "power2.in" }, b.start - 0.38);
    tl.fromTo(el, { autoAlpha: 0, y: 26 }, { autoAlpha: 1, y: 0, duration: 0.45, ease: "power3.out" }, b.start);
  }

  setStepper(b.step, b.start);

  const head = el.querySelector(".headline");
  if (head) {
    tl.fromTo(head, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }, b.start + 0.15);
  }
  const uline = el.querySelector(".gold-underline");
  if (uline) {
    tl.fromTo(uline, { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power3.out" }, b.start + 0.42);
  }

  el.querySelectorAll(".kw").forEach((kw) => {
    const wt = Math.max(b.start + 0.1, Number(kw.dataset.t || b.start));
    tl.to(kw, { opacity: 1, y: 0, duration: 0.26, ease: "power2.out" }, wt);
  });

  const arabic = el.querySelector(".arabic-verse");
  if (arabic) tl.fromTo(arabic, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.7, ease: "power2.out" }, b.start + 0.35);
  const latin = el.querySelector(".latin-verse");
  if (latin) tl.fromTo(latin, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.6, ease: "power2.out" }, b.start + 3.20);
});

// 3. CONTINUOUS WORLD CHAINING
// Beat 2 (9.45s): Character moves left, comparison pedestals & line rise on right
tl.to("#hero-char", { x: 335, y: 812, duration: 1.1, ease: "power2.inOut" }, 9.45);
tl.fromTo("#layer-compare", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.9, ease: "power3.out" }, 9.55);
tl.to("#layer-compare", { opacity: 0, y: 40, duration: 0.6, ease: "power2.in" }, 23.50);

// Beat 3 (24.00s): Character centers, dark mist briefly clouds heart then lifts
tl.to("#hero-char", { x: 540, y: 812, duration: 0.95, ease: "power2.inOut" }, 24.00);
tl.fromTo("#layer-mist", { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1.05, transformOrigin: "540px 650px", duration: 1.5, ease: "power2.out" }, 24.20);
tl.to("#mist-1", { x: 40, duration: 4.5, yoyo: true, repeat: 1, ease: "sine.inOut" }, 24.20);
tl.to("#layer-mist", { opacity: 0, y: -80, duration: 1.2, ease: "power2.in" }, 32.80);

// Beat 4 (34.10s): Cleansing 8-point star rotates & golden heart ripples expand
tl.fromTo("#layer-cleanse", { opacity: 0 }, { opacity: 1, duration: 0.7 }, 34.15);
tl.fromTo("#cleanse-star", { rotation: -18, scale: 0.88 }, { rotation: 24, scale: 1.06, transformOrigin: "50% 50%", duration: 19.5, ease: "sine.inOut" }, 34.15);
tl.fromTo("#cleanse-ring-1", { scale: 0.55, opacity: 0.75 }, { scale: 1.6, opacity: 0, transformOrigin: "50% 50%", duration: 2.6, repeat: 6, ease: "power1.out" }, 34.30);
tl.fromTo("#cleanse-ring-2", { scale: 0.65, opacity: 0.55 }, { scale: 1.7, opacity: 0, transformOrigin: "50% 50%", duration: 3.0, repeat: 5, ease: "power1.out" }, 34.90);
tl.to("#layer-cleanse", { opacity: 0, duration: 0.55 }, 53.35);

// Beat 5 (53.90s): Dual blessing paths — child left, blessed peer right
tl.to("#hero-char", { x: 350, y: 812, duration: 0.95, ease: "power2.inOut" }, 53.90);
tl.fromTo("#layer-bless", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.85, ease: "power3.out" }, 54.05);
tl.to("#layer-bless", { opacity: 0, duration: 0.55 }, 65.35);

// Beat 6 (65.90s): Pure Gold Heart & Balance Rings
tl.to("#hero-char", { opacity: 0, scale: 0.7, duration: 0.55, ease: "power2.in" }, 65.50);
tl.fromTo("#layer-balance", { opacity: 0 }, { opacity: 1, duration: 0.6 }, 65.90);
tl.fromTo("#big-heart", { scale: 0.6 }, { scale: 2.3, duration: 0.8, ease: "back.out(1.6)" }, 65.95);
tl.fromTo("#bal-ring-1", { rotation: 0 }, { rotation: 80, svgOrigin: "540 510", duration: 6.0, ease: "none" }, 65.90);
tl.fromTo("#bal-ring-2", { rotation: 0 }, { rotation: -55, svgOrigin: "540 510", duration: 6.0, ease: "none" }, 65.90);
tl.to("#layer-balance", { opacity: 0, scale: 0.78, transformOrigin: "540px 510px", duration: 0.5 }, 71.30);

// Beat 7 (71.80s): Save Bookmark Badge floats dead-center
tl.fromTo("#layer-save", { opacity: 0, scale: 0.78, transformOrigin: "540px 500px" }, { opacity: 1, scale: 1.0, duration: 0.65, ease: "back.out(1.5)" }, 71.80);
tl.to("#layer-save", { y: -12, scale: 1.05, transformOrigin: "540px 500px", duration: 1.6, repeat: 4, yoyo: true, ease: "sine.inOut" }, 72.45);

window.tl = tl;
window.__seek = (sec) => {
  tl.seek(sec, false);
};
