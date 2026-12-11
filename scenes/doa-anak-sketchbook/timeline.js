const SLIDES = [{"id": "sb_slide_1", "start": 0.0, "end": 9.429, "doodle": "intro_anak_pahala"}, {"id": "sb_slide_2", "start": 9.429, "end": 20.037, "doodle": "doa_orang_tua"}, {"id": "sb_slide_3", "start": 20.037, "end": 30.645, "doodle": "doa_istiqomah"}, {"id": "sb_slide_4", "start": 30.645, "end": 43.61, "doodle": "doa_ilmu_rezeki"}, {"id": "sb_slide_5", "start": 43.61, "end": 51.271, "doodle": "doa_syukur"}, {"id": "sb_slide_6", "start": 51.271, "end": 58.931, "doodle": "closing_cta"}];
const tl = gsap.timeline({ paused: true });

SLIDES.forEach((s, idx) => {
  const el = document.getElementById(s.id);
  const t0 = s.start;
  const dur = Math.max(2.0, s.end - t0);
  tl.set(el, { autoAlpha: 1 }, t0);
  if (idx > 0) {
    tl.to(document.getElementById(SLIDES[idx - 1].id), { autoAlpha: 0, duration: 0.24 }, t0);
  }

  tl.fromTo(el.querySelector(".slide-title"), { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, t0 + 0.08);
  tl.fromTo(el.querySelector(".doodle-wrap"), { opacity: 0, scale: 0.92 }, { opacity: 1, scale: 1, duration: 0.55, ease: "back.out(1.4)" }, t0 + 0.15);

  // Hand-drawn stroke reveal
  el.querySelectorAll(".draw-line").forEach((ln) => {
    const len = typeof ln.getTotalLength === "function" ? ln.getTotalLength() : 420;
    tl.fromTo(ln, { strokeDasharray: len, strokeDashoffset: len }, { strokeDashoffset: 0, duration: 0.85, ease: "power2.out" }, t0 + 0.25);
  });

  // Continuous gentle doodle float
  const cycles = Math.max(2, Math.round(dur / 1.6));
  tl.to(el.querySelector(".doodle-wrap"), { y: -8, duration: (dur - 0.6) / cycles, repeat: cycles - 1, yoyo: true, ease: "sine.inOut" }, t0 + 0.6);

  const card = el.querySelector(".arabic-card");
  if (card) {
    tl.fromTo(card, { opacity: 0, y: 28, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.3)" }, t0 + 0.45);
  }

  tl.fromTo(el.querySelector(".caption-zone"), { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.42, ease: "power3.out" }, t0 + 0.25);
  el.querySelectorAll(".hl").forEach((hl) => {
    tl.fromTo(hl, { scale: 0.92 }, { scale: 1.06, duration: 0.38, yoyo: true, repeat: 1, ease: "sine.inOut" }, t0 + 1.15);
  });

  if (s.doodle === "intro_anak_pahala") {
    el.querySelectorAll(".flow-dot").forEach((fd, k) => {
      tl.to(fd, { y: -10, duration: 0.7, repeat: Math.max(2, Math.floor(dur / 0.8)), yoyo: true, ease: "sine.inOut" }, t0 + 0.4 + k * 0.22);
    });
  }
});

window.__seek = (sec) => { tl.seek(sec, false); };
window.__seek(0);
