const BEATS = [{"id": "beat_1", "start": 0.0, "end": 7.05, "step": 0, "zoom": 1.03, "panX": 0}, {"id": "beat_2", "start": 7.05, "end": 23.6, "step": 1, "zoom": 1.06, "panX": -18}, {"id": "beat_3", "start": 23.6, "end": 36.3, "step": 2, "zoom": 1.04, "panX": 22}, {"id": "beat_4", "start": 36.3, "end": 48.1, "step": 3, "zoom": 1.06, "panX": -14}, {"id": "beat_5", "start": 48.1, "end": 59.55, "step": 4, "zoom": 1.05, "panX": 14}, {"id": "beat_6", "start": 59.55, "end": 68.55, "step": 5, "zoom": 1.03, "panX": 0}, {"id": "beat_7", "start": 68.55, "end": 75.8, "step": 5, "zoom": 1.01, "panX": 0}];
const TOTAL_DUR = 75.8;
const rigEl = document.getElementById("camera-rig");
const stepperEl = document.getElementById("stepper");
const tl = gsap.timeline({ paused: true });

// 1. CONTINUOUS GLOBAL LIVING MOTION (All deterministically attached to tl!)
// Geometric pattern slow drift
tl.fromTo("#geo-wrap", { x: 0, y: 0, rotation: 0 }, { x: -90, y: -140, rotation: 4, duration: TOTAL_DUR, ease: "none" }, 0);

// Dust motes rising & drifting continuously
document.querySelectorAll(".dust-mote").forEach((m, i) => {
  const dy = -140 - (i % 4) * 55;
  const dx = (i % 2 === 0 ? 1 : -1) * (24 + (i % 3) * 14);
  tl.to(m, { y: dy, x: dx, opacity: 0.35 + (i % 3) * 0.25, duration: 12 + (i % 5) * 3, repeat: 6, yoyo: true, ease: "sine.inOut" }, 0);
});

// Hero character continuous breathing, scarf flutter & heart pulse
tl.to("#char-body", { scaleY: 1.028, transformOrigin: "50% 100%", duration: 2.4, repeat: 31, yoyo: true, ease: "sine.inOut" }, 0);
tl.fromTo("#scarf-tail", { skewX: 4, rotation: 3, transformOrigin: "right center" }, { skewX: -12, rotation: -6, duration: 1.8, repeat: 41, yoyo: true, ease: "sine.inOut" }, 0);
tl.fromTo("#char-heart-aura", { scale: 0.82, opacity: 0.25 }, { scale: 1.45, opacity: 0.72, transformOrigin: "50% 50%", duration: 1.4, repeat: 53, yoyo: true, ease: "sine.inOut" }, 0);
tl.to("#horizon-glow", { scale: 1.12, opacity: 0.9, transformOrigin: "50% 50%", duration: 3.5, repeat: 21, yoyo: true, ease: "sine.inOut" }, 0);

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

  // Camera breath + gentle horizontal parallax pan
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

  const heroNum = el.querySelector(".hero-numeral");
  if (heroNum) {
    tl.fromTo(
      heroNum,
      { scale: 2.35, y: 310, opacity: 0 },
      { scale: 2.35, y: 310, opacity: 1, duration: 0.45, ease: "power3.out" },
      b.start + 0.05
    );
    tl.to(heroNum, { scale: 1.0, y: 0, duration: 0.72, ease: "power3.inOut" }, b.start + 0.85);
  }

  const head = el.querySelector(".headline");
  const textDelay = heroNum ? 1.15 : 0.15;
  if (head) {
    tl.fromTo(head, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }, b.start + textDelay);
  }
  const uline = el.querySelector(".gold-underline");
  if (uline) {
    tl.fromTo(uline, { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power3.out" }, b.start + textDelay + 0.25);
  }

  el.querySelectorAll(".kw").forEach((kw) => {
    const wt = Math.max(b.start + 0.1, Number(kw.dataset.t || b.start));
    tl.to(kw, { opacity: 1, y: 0, duration: 0.26, ease: "power2.out" }, wt);
  });

  const arabic = el.querySelector(".arabic-verse");
  if (arabic) tl.to(arabic, { opacity: 1, duration: 0.65, ease: "power2.out" }, b.start + 4.8);
  const cite = el.querySelector(".citation-box");
  if (cite) tl.to(cite, { opacity: 1, duration: 0.55, ease: "power2.out" }, b.start + textDelay + 0.9);
});

// 3. CONTINUOUS WORLD CHAINING (Morphing Props & Character Across Beats)
// Beat 1 -> Beat 2 (7.05s): Storm cloud descends & drifts; rain falls continuously; puddle ripples
tl.fromTo("#layer-storm", { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 0.9, ease: "power3.out" }, 7.05);
tl.to("#storm-cloud-body", { x: 18, y: 6, duration: 4.0, repeat: 3, yoyo: true, ease: "sine.inOut" }, 7.05);
tl.fromTo(".rain-streak", { y: -25, x: 10 }, { y: 270, x: -100, duration: 1.15, repeat: 14, ease: "none" }, 7.05);
tl.fromTo("#puddle-ring", { scaleX: 0.85, opacity: 0.2 }, { scaleX: 1.15, opacity: 0.48, transformOrigin: "50% 50%", duration: 1.2, repeat: 13, yoyo: true, ease: "sine.inOut" }, 7.05);
tl.to("#layer-storm", { opacity: 0, y: -70, duration: 0.65, ease: "power2.in" }, 23.15);

// Beat 2 -> Beat 3 (23.60s): Steps cascade up; Character walks up onto step 2; Mihrab glows & pulses
tl.fromTo("#layer-steps", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.75, ease: "power3.out" }, 23.60);
tl.fromTo(".step-bar", { x: 40, opacity: 0 }, { x: 0, opacity: 1, stagger: 0.08, duration: 0.5, ease: "power2.out" }, 23.60);
tl.to("#hero-char", { x: 445, y: 714, scale: 0.92, duration: 1.35, ease: "power2.inOut" }, 23.70);
tl.to("#hero-char", { x: 525, y: 666, duration: 4.5, ease: "sine.inOut" }, 26.50);
tl.to("#mihrab-pulse", { scale: 1.18, opacity: 0.95, transformOrigin: "50% 50%", duration: 1.8, repeat: 6, yoyo: true, ease: "sine.inOut" }, 23.60);
tl.to("#tether-line", { strokeDashoffset: -120, duration: 12.5, ease: "none" }, 23.60);
tl.to("#layer-steps", { opacity: 0, y: 60, duration: 0.6, ease: "power2.in" }, 35.80);

// Beat 3 -> Beat 4 (36.30s): Character returns center; Crowd glides in; Acceptance ripples expand
tl.to("#hero-char", { x: 540, y: 812, scale: 1.0, duration: 0.95, ease: "power3.inOut" }, 36.15);
tl.fromTo("#layer-crowd", { opacity: 0 }, { opacity: 1, duration: 0.6, ease: "power2.out" }, 36.35);
tl.fromTo("#crowd-left", { x: -75, opacity: 0 }, { x: 0, opacity: 1, duration: 0.9, ease: "power3.out" }, 36.40);
tl.fromTo("#crowd-right", { x: 75, opacity: 0 }, { x: 0, opacity: 1, duration: 0.9, ease: "power3.out" }, 36.40);
tl.fromTo("#accept-ring-1", { scale: 0.55, opacity: 0.75 }, { scale: 1.55, opacity: 0, transformOrigin: "50% 50%", duration: 2.4, repeat: 4, ease: "power1.out" }, 36.60);
tl.fromTo("#accept-ring-2", { scale: 0.65, opacity: 0.55 }, { scale: 1.65, opacity: 0, transformOrigin: "50% 50%", duration: 2.8, repeat: 3, ease: "power1.out" }, 37.20);
tl.to("#layer-crowd", { opacity: 0, duration: 0.55, ease: "power2.in" }, 47.65);

// Beat 4 -> Beat 5 (48.10s): Geometric star spins slowly; Return loop draws & pulses
tl.fromTo("#layer-return", { opacity: 0 }, { opacity: 1, duration: 0.65, ease: "power2.out" }, 48.10);
tl.fromTo("#big-star", { rotation: -20, scale: 0.85 }, { rotation: 25, scale: 1.05, transformOrigin: "50% 50%", duration: 11.4, ease: "sine.inOut" }, 48.10);
const loopPath = document.getElementById("return-loop");
const loopLen = loopPath && typeof loopPath.getTotalLength === "function" ? loopPath.getTotalLength() + 10 : 950;
tl.set("#return-loop", { strokeDasharray: loopLen, strokeDashoffset: loopLen }, 48.10);
tl.to("#return-loop", { strokeDashoffset: 0, duration: 2.4, ease: "power2.inOut" }, 49.00);
tl.fromTo("#return-arrow", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1.0, transformOrigin: "50% 50%", duration: 0.4, ease: "back.out(2)" }, 51.20);
tl.to("#layer-return", { opacity: 0, scale: 0.92, transformOrigin: "540px 595px", duration: 0.55, ease: "power2.in" }, 59.05);

// Beat 5 -> Beat 6 (59.55s): Character fades into central glowing Heart + 4 icons orbit 110 deg!
tl.to("#hero-char", { opacity: 0, scale: 0.65, y: 760, duration: 0.65, ease: "power2.in" }, 59.25);
tl.fromTo("#layer-orbit", { opacity: 0 }, { opacity: 1, duration: 0.6, ease: "power2.out" }, 59.55);
tl.fromTo("#big-heart", { scale: 0.6 }, { scale: 2.35, duration: 0.8, ease: "back.out(1.6)" }, 59.60);
tl.to("#big-heart", { scale: 2.15, duration: 1.4, repeat: 5, yoyo: true, ease: "sine.inOut" }, 60.40);
tl.fromTo(".orbit-item", { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, stagger: 0.12, duration: 0.5, ease: "back.out(1.7)" }, 59.85);
tl.fromTo("#orbit-ring", { rotation: 0 }, { rotation: 115, svgOrigin: "540 500", duration: 9.0, ease: "none" }, 59.55);
tl.to("#layer-orbit", { opacity: 0, scale: 0.75, transformOrigin: "540px 500px", duration: 0.55, ease: "power2.in" }, 68.05);

// Beat 6 -> Beat 7 (68.55s): Save Bookmark Badge floats & pulses gently
tl.fromTo("#layer-save", { opacity: 0, scale: 0.78, transformOrigin: "540px 500px" }, { opacity: 1, scale: 1.0, duration: 0.65, ease: "back.out(1.5)" }, 68.55);
tl.to("#layer-save", { y: -14, scale: 1.05, transformOrigin: "540px 500px", duration: 1.6, repeat: 4, yoyo: true, ease: "sine.inOut" }, 69.20);

window.tl = tl;
window.__seek = (sec) => {
  tl.seek(sec, false);
};
