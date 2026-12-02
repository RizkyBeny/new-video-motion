const BEATS = [{"id": "#sb_beat_1", "start": 0.0, "end": 7.75, "zoom": 1.06, "isFirst": true}, {"id": "#sb_beat_2", "start": 7.75, "end": 17.95, "zoom": 1.08, "isFirst": false}, {"id": "#sb_beat_3", "start": 17.95, "end": 26.7, "zoom": 1.07, "isFirst": false}, {"id": "#sb_beat_4", "start": 26.7, "end": 36.8, "zoom": 1.07, "isFirst": false}, {"id": "#sb_beat_5", "start": 36.8, "end": 41.95, "zoom": 1.06, "isFirst": false}, {"id": "#sb_beat_6", "start": 41.95, "end": 48.15, "zoom": 1.07, "isFirst": false}, {"id": "#sb_beat_7", "start": 48.15, "end": 51.65, "zoom": 1.06, "isFirst": false}, {"id": "#sb_beat_8", "start": 51.65, "end": 57.95, "zoom": 1.08, "isFirst": false}, {"id": "#sb_beat_9", "start": 57.95, "end": 68.7, "zoom": 1.09, "isFirst": false}, {"id": "#sb_beat_10", "start": 68.7, "end": 74.25, "zoom": 1.06, "isFirst": false}, {"id": "#sb_beat_11", "start": 74.25, "end": 80.75, "zoom": 1.05, "isFirst": false}];
const rigEl = document.getElementById("camera-rig");
const tl = gsap.timeline({ paused: true });

gsap.to(".dust-layer", { y: -45, x: 18, duration: 14, yoyo: true, repeat: -1, ease: "sine.inOut" });

BEATS.forEach((b, idx) => {
  const el = document.querySelector(b.id);
  const dur = Math.max(0.8, b.end - b.start);

  // Bang-Motion shot-size & parallax breath
  tl.fromTo(rigEl, { scale: 1.00 }, { scale: b.zoom, duration: dur, ease: "sine.inOut" }, b.start);

  if (idx === 0) {
    tl.set(el, { autoAlpha: 1 }, 0);
  } else {
    tl.fromTo(el, { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, duration: 0.42, ease: "power4.out" }, b.start);
  }

  // SVG stroke build-on -> color bloom
  el.querySelectorAll(".draw-line").forEach((p, pIdx) => {
    const len = typeof p.getTotalLength === "function" ? p.getTotalLength() + 20 : 420;
    tl.set(p, { strokeDasharray: len, strokeDashoffset: len }, b.start);
    tl.to(p, { strokeDashoffset: 0, duration: 0.72, ease: "power3.out" }, b.start + 0.08 + pIdx * 0.06);
  });
  el.querySelectorAll(".fill-layer").forEach((fl) => {
    tl.fromTo(fl, { opacity: 0 }, { opacity: 1, duration: 0.55, ease: "power2.out" }, b.start + 0.38);
  });

  // Bang-Motion soft blur-in text reveal + underline draw
  el.querySelectorAll(".sb-blur").forEach((node) => {
    const delay = Number(node.dataset.delay || 0);
    if (!(b.isFirst && delay === 0)) {
      tl.fromTo(node, { opacity: 0, filter: "blur(7px)", y: 14 }, { opacity: 1, filter: "blur(0px)", y: 0, duration: 0.48, ease: "power4.out" }, b.start + delay);
    }
  });
  const uline = el.querySelector(".title-underline");
  if (uline) tl.fromTo(uline, { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power3.out" }, b.start + 0.35);

  // Bidirectional Light-Ray, Conical Beam, Multi-Orb Bokeh & Ground Ripples
  const orb = el.querySelector(".golden-orb");
  const beam = el.querySelector(".divine-beam");
  const ray = el.querySelector(".light-ray");
  const isUp = ray && ray.classList.contains("ray-up");
  if (ray) {
    const rLen = typeof ray.getTotalLength === "function" ? ray.getTotalLength() + 10 : 360;
    tl.set(ray, { strokeDasharray: rLen, strokeDashoffset: rLen, opacity: 0.9 }, b.start);
    tl.to(ray, { strokeDashoffset: 0, duration: 0.95, ease: "power2.out" }, b.start + 0.55);
  }
  if (beam) tl.fromTo(beam, { opacity: 0 }, { opacity: 0.9, duration: 0.85, ease: "power2.out" }, b.start + 0.85);
  if (orb) {
    const startY = isUp ? 415 : 135;
    const endY = isUp ? 135 : 395;
    tl.fromTo(orb, { cy: startY, cx: isUp ? 350 : 495, opacity: 0.35 }, { cy: endY, cx: isUp ? 495 : 350, opacity: 1, duration: Math.min(2.2, dur * 0.5), ease: "sine.inOut" }, b.start + 0.35);
  }
  el.querySelectorAll(".glow-orb").forEach((go, gIdx) => {
    tl.fromTo(go, { opacity: 0.25, scale: 0.85 }, { opacity: 0.95, scale: 1.2, y: isUp ? -28 : 16, duration: 2.1 + gIdx * 0.4, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start + gIdx * 0.25);
  });
  const gRip1 = el.querySelector(".ground-ripple");
  const gRip2 = el.querySelector(".ground-ripple-2");
  if (gRip1) tl.fromTo(gRip1, { opacity: 0, scale: 0.4, transformOrigin: "center" }, { opacity: 0.65, scale: 1.15, duration: 1.4, ease: "power2.out", repeat: -1, repeatDelay: 0.8 }, b.start + 1.0);
  if (gRip2) tl.fromTo(gRip2, { opacity: 0, scale: 0.4, transformOrigin: "center" }, { opacity: 0.45, scale: 1.25, duration: 1.6, ease: "power2.out", repeat: -1, repeatDelay: 0.8 }, b.start + 1.3);

  // Per-vignette hero kinetic life
  const cloud = el.querySelector(".cloud-drift");
  if (cloud) tl.to(cloud, { x: 14, y: -4, duration: 2.8, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start);
  const waveFront = el.querySelector(".wave-front");
  if (waveFront) tl.to(waveFront, { x: -16, duration: 2.7, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start);
  const shellTop = el.querySelector(".shell-top");
  if (shellTop) tl.fromTo(shellTop, { rotation: 0 }, { rotation: -18, duration: 1.4, ease: "power2.out" }, b.start + 0.8);
  const cLeft = el.querySelector(".chain-left");
  const cRight = el.querySelector(".chain-right");
  const cSpark = el.querySelector(".chain-spark");
  if (cLeft && cRight) {
    tl.to(cLeft, { x: -24, rotation: -6, duration: 0.55, ease: "back.out(1.8)" }, b.start + 1.1);
    tl.to(cRight, { x: 24, rotation: 6, duration: 0.55, ease: "back.out(1.8)" }, b.start + 1.1);
    if (cSpark) tl.fromTo(cSpark, { scale: 0.3, opacity: 0 }, { scale: 1.15, opacity: 1, duration: 0.4, ease: "back.out(2)" }, b.start + 1.1);
  }
  const needle = el.querySelector(".compass-needle");
  if (needle) tl.fromTo(needle, { rotation: -115 }, { rotation: 0, duration: 1.25, ease: "back.out(1.7)" }, b.start + 0.65);
  const clockHand = el.querySelector(".clock-hand");
  if (clockHand) tl.fromTo(clockHand, { rotation: -35 }, { rotation: 45, duration: Math.max(2.0, dur - 0.6), ease: "sine.inOut" }, b.start + 0.4);
  const steam = el.querySelector(".steam-rise");
  if (steam) tl.fromTo(steam, { y: 10, opacity: 0.2 }, { y: -18, opacity: 0.85, duration: 1.8, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start + 0.4);
  const lantern = el.querySelector(".lantern-sway");
  if (lantern) tl.to(lantern, { rotation: 4, duration: 2.0, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start);
  const halo = el.querySelector(".halo-pulse");
  if (halo) tl.to(halo, { scale: 1.18, opacity: 0.34, duration: 1.6, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start + 0.5);
  const canopy = el.querySelector(".canopy-sway");
  if (canopy) tl.to(canopy, { rotation: 2.2, duration: 2.4, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start);
  const whale = el.querySelector(".whale-bob");
  if (whale) tl.to(whale, { y: -10, duration: 2.2, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start);
  const waveBack = el.querySelector(".wave-back");
  if (waveBack) tl.to(waveBack, { x: 16, duration: 2.5, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start);
  el.querySelectorAll(".star").forEach((st, sIdx) => {
    tl.to(st, { opacity: 0.25, duration: 1.1 + sIdx * 0.25, yoyo: true, repeat: -1, ease: "sine.inOut" }, b.start);
  });

  if (idx < BEATS.length - 1) {
    tl.to(el, { autoAlpha: 0, y: -22, duration: 0.28, ease: "power2.in" }, Math.max(b.start + 0.4, b.end - 0.22));
  }
});

window.__seek = (sec) => {
  tl.seek(sec, false);
};
window.__seek(0);
