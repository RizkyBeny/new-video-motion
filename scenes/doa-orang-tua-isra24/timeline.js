const BEATS = [{"id": "beat_1", "start": 0.0, "end": 7.9, "step": 0, "zoom": 1.03, "panX": 0}, {"id": "beat_2", "start": 7.9, "end": 19.4, "step": 1, "zoom": 1.05, "panX": -18}, {"id": "beat_3", "start": 19.4, "end": 31.55, "step": 2, "zoom": 1.04, "panX": 18}, {"id": "beat_4", "start": 31.55, "end": 45.7, "step": 3, "zoom": 1.06, "panX": 0}, {"id": "beat_5", "start": 45.7, "end": 56.45, "step": 4, "zoom": 1.04, "panX": 16}, {"id": "beat_6", "start": 56.45, "end": 64.45, "step": 5, "zoom": 1.03, "panX": 0}, {"id": "beat_7", "start": 64.45, "end": 72.3, "step": 5, "zoom": 1.01, "panX": 0}];
const TOTAL_DUR = 72.3;
const rigEl = document.getElementById("camera-rig");
const stepperEl = document.getElementById("stepper");
const tl = gsap.timeline({ paused: true });

// 1. CONTINUOUS GLOBAL LIVING MOTION (Deterministic on tl)
tl.fromTo("#geo-wrap", { x: 0, y: 0, rotation: 0 }, { x: -90, y: -140, rotation: 4, duration: TOTAL_DUR, ease: "none" }, 0);

document.querySelectorAll(".dust-mote").forEach((m, i) => {
  const dy = -130 - (i % 4) * 50;
  const dx = (i % 2 === 0 ? 1 : -1) * (22 + (i % 3) * 14);
  tl.to(m, { y: dy, x: dx, opacity: 0.35 + (i % 3) * 0.25, duration: 11 + (i % 5) * 3, repeat: 6, yoyo: true, ease: "sine.inOut" }, 0);
});

tl.to("#char-body", { scaleY: 1.028, transformOrigin: "50% 100%", duration: 2.3, repeat: 30, yoyo: true, ease: "sine.inOut" }, 0);
tl.fromTo("#scarf-tail", { skewX: 4, rotation: 3, transformOrigin: "right center" }, { skewX: -12, rotation: -6, duration: 1.8, repeat: 39, yoyo: true, ease: "sine.inOut" }, 0);
tl.fromTo("#char-heart-aura", { scale: 0.82, opacity: 0.28 }, { scale: 1.48, opacity: 0.78, transformOrigin: "50% 50%", duration: 1.35, repeat: 52, yoyo: true, ease: "sine.inOut" }, 0);
tl.to("#horizon-glow", { scale: 1.14, opacity: 0.92, transformOrigin: "50% 50%", duration: 3.4, repeat: 20, yoyo: true, ease: "sine.inOut" }, 0);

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
  if (latin) tl.fromTo(latin, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.6, ease: "power2.out" }, b.start + 2.35);
});

// 3. CONTINUOUS WORLD CHAINING
// Beat 2 (7.90s): Child moves left, distant parents appear on right hill, dashed distance line fades in
tl.to("#hero-char", { x: 335, y: 812, duration: 1.15, ease: "power2.inOut" }, 7.90);
tl.fromTo("#parents-group", { opacity: 0, x: 830 }, { opacity: 1, x: 760, duration: 1.1, ease: "power3.out" }, 8.10);
tl.fromTo("#distance-line", { opacity: 0 }, { opacity: 0.55, duration: 0.8, ease: "power2.out" }, 9.20);

// Beat 3 (19.40s): Distance line fades; Golden prayer beam draws from child's heart to parents!
tl.to("#distance-line", { opacity: 0, duration: 0.45, ease: "power2.in" }, 19.30);
const beamPath = document.getElementById("prayer-beam");
const beamLen = beamPath && typeof beamPath.getTotalLength === "function" ? beamPath.getTotalLength() + 10 : 620;
tl.set("#prayer-beam", { opacity: 1, strokeDasharray: beamLen, strokeDashoffset: beamLen }, 19.60);
tl.to("#prayer-beam", { strokeDashoffset: 0, duration: 2.1, ease: "power2.inOut" }, 19.70);
tl.fromTo("#prayer-orb", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 19.70);
tl.to("#prayer-orb", { cx: 760, cy: 655, duration: 2.1, ease: "power2.inOut" }, 19.70);
tl.to("#prayer-orb", { opacity: 0, duration: 0.4 }, 21.85);
tl.to("#parents-glow", { opacity: 0.75, duration: 1.0, ease: "power2.out" }, 21.50);

// Beat 4 (31.55s): Beam fades, child & parents part slightly, rotating geometric star & blessing ripples appear
tl.to("#prayer-beam", { opacity: 0, duration: 0.5 }, 31.30);
tl.to("#hero-char", { x: 540, y: 812, duration: 1.0, ease: "power3.inOut" }, 31.55);
tl.to("#parents-group", { opacity: 0.25, duration: 0.8 }, 31.55);
tl.fromTo("#layer-ayat", { opacity: 0 }, { opacity: 1, duration: 0.7 }, 31.65);
tl.fromTo("#ayat-star", { rotation: -18, scale: 0.88 }, { rotation: 24, scale: 1.06, transformOrigin: "50% 50%", duration: 14.0, ease: "sine.inOut" }, 31.65);
tl.fromTo("#ayat-ring-1", { scale: 0.55, opacity: 0.75 }, { scale: 1.6, opacity: 0, transformOrigin: "50% 50%", duration: 2.6, repeat: 4, ease: "power1.out" }, 31.80);
tl.fromTo("#ayat-ring-2", { scale: 0.65, opacity: 0.55 }, { scale: 1.7, opacity: 0, transformOrigin: "50% 50%", duration: 3.0, repeat: 4, ease: "power1.out" }, 32.40);
tl.to("#layer-ayat", { opacity: 0, duration: 0.55 }, 45.20);

// Beat 5 (45.70s): Protective golden halo surrounds parents while child looks toward them
tl.to("#hero-char", { x: 345, y: 812, duration: 0.9, ease: "power2.inOut" }, 45.70);
tl.to("#parents-group", { opacity: 1, duration: 0.7 }, 45.75);
tl.fromTo("#parents-halo", { opacity: 0, scale: 0.7, rotation: 0 }, { opacity: 0.85, scale: 1.0, rotation: 45, transformOrigin: "50% 50%", duration: 10.5, ease: "sine.inOut" }, 45.90);
tl.to("#parents-glow", { opacity: 1.0, duration: 1.2, repeat: 4, yoyo: true, ease: "sine.inOut" }, 46.00);

// Beat 6 (56.45s): Child & parents dissolve into central luminous Heart with 2 rotating protective rings
tl.to(["#hero-char", "#parents-group"], { opacity: 0, scale: 0.75, duration: 0.6, ease: "power2.in" }, 56.10);
tl.fromTo("#layer-care", { opacity: 0 }, { opacity: 1, duration: 0.65 }, 56.45);
tl.fromTo("#big-heart", { scale: 0.6 }, { scale: 2.35, duration: 0.85, ease: "back.out(1.6)" }, 56.50);
tl.to("#big-heart", { scale: 2.15, duration: 1.4, repeat: 4, yoyo: true, ease: "sine.inOut" }, 57.35);
tl.fromTo("#care-ring-1", { rotation: 0 }, { rotation: 90, svgOrigin: "540 510", duration: 8.0, ease: "none" }, 56.45);
tl.fromTo("#care-ring-2", { rotation: 0 }, { rotation: -60, svgOrigin: "540 510", duration: 8.0, ease: "none" }, 56.45);
tl.to("#layer-care", { opacity: 0, scale: 0.78, transformOrigin: "540px 510px", duration: 0.55 }, 63.95);

// Beat 7 (64.45s): Save Bookmark Badge floats dead-center
tl.fromTo("#layer-save", { opacity: 0, scale: 0.78, transformOrigin: "540px 500px" }, { opacity: 1, scale: 1.0, duration: 0.65, ease: "back.out(1.5)" }, 64.45);
tl.to("#layer-save", { y: -12, scale: 1.05, transformOrigin: "540px 500px", duration: 1.6, repeat: 4, yoyo: true, ease: "sine.inOut" }, 65.10);

window.tl = tl;
window.__seek = (sec) => {
  tl.seek(sec, false);
};
