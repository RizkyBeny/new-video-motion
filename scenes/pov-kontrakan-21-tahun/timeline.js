const BEATS = [{"id": "bb_beat_1", "start": 0.0, "end": 14.0, "zoom": 1.06}, {"id": "bb_beat_2", "start": 14.0, "end": 21.35, "zoom": 1.07}, {"id": "bb_beat_3", "start": 21.35, "end": 30.8, "zoom": 1.06}, {"id": "bb_beat_4", "start": 30.8, "end": 42.5, "zoom": 1.07}, {"id": "bb_beat_5", "start": 42.5, "end": 51.4, "zoom": 1.06}, {"id": "bb_beat_6", "start": 51.4, "end": 60.0, "zoom": 1.06}, {"id": "bb_beat_7", "start": 60.0, "end": 67.8, "zoom": 1.04}];
const TOTAL_DUR = 67.8;
const tl = gsap.timeline({ paused: true });

const progressFill = document.getElementById("progress-fill");
if (progressFill) tl.to(progressFill, { width: "100%", duration: TOTAL_DUR, ease: "none" }, 0);

BEATS.forEach((b, idx) => {
  const el = document.getElementById(b.id);
  const dur = Math.max(0.8, b.end - b.start);

  if (idx === 0) {
    tl.set(el, { autoAlpha: 1 }, 0);
  } else {
    const prev = document.getElementById(BEATS[idx - 1].id);
    tl.to(prev, { autoAlpha: 0, y: -18, duration: 0.3, ease: "power2.in" }, b.start - 0.32);
    tl.fromTo(el, { autoAlpha: 0, y: 18 }, { autoAlpha: 1, y: 0, duration: 0.38, ease: "power3.out" }, b.start);
  }

  const art = el.querySelector(".art-img");
  if (art) {
    const panX = (idx % 2 === 0 ? 1 : -1) * 14;
    tl.fromTo(art, { scale: 1.08, y: 20, x: -panX }, { scale: 1.01, y: 0, x: 0, duration: 0.7, ease: "power3.out" }, b.start);
    tl.to(art, { scale: b.zoom + 0.03, y: -14, x: panX, duration: Math.max(0.5, dur - 0.7), ease: "sine.inOut" }, b.start + 0.7);
  }

  const card = el.querySelector(".metric-card");
  if (card) {
    tl.fromTo(card, { scale: 0.88, opacity: 0 }, { scale: 1.0, opacity: 1, duration: 0.45, ease: "back.out(1.6)" }, b.start + 0.25);
  }

  const brush = el.querySelector(".brush-path");
  if (brush) {
    const len = typeof brush.getTotalLength === "function" ? brush.getTotalLength() + 10 : 260;
    tl.set(brush, { strokeDasharray: len, strokeDashoffset: len }, b.start);
    tl.to(brush, { strokeDashoffset: 0, duration: 0.55, ease: "power3.out" }, b.start + 0.3);
  }

  el.querySelectorAll(".kw").forEach((kw) => {
    const wt = Math.max(b.start + 0.1, Number(kw.dataset.t || b.start));
    tl.to(kw, { opacity: 1, y: 0, duration: 0.22, ease: "power2.out" }, wt);
  });
});

window.tl = tl;
window.__seek = (sec) => {
  tl.seek(sec, false);
};
