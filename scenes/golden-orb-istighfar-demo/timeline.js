const BEATS = [{"id": "go_beat_1", "start": 0.0, "end": 3.5, "metaphor": "bloom_flower"}, {"id": "go_beat_2", "start": 3.5, "end": 6.8, "metaphor": "shield_deflect"}, {"id": "go_beat_3", "start": 6.8, "end": 9.8, "metaphor": "stair_climb"}, {"id": "go_beat_4", "start": 9.8, "end": 13.0, "metaphor": "orbit_summary"}];
const tl = gsap.timeline({ paused: true });

BEATS.forEach((b, idx) => {
  const el = document.getElementById(b.id);
  const t0 = b.start;
  tl.set(el, { autoAlpha: 1 }, t0);
  if (idx > 0) {
    tl.to(document.getElementById(BEATS[idx - 1].id), { autoAlpha: 0, duration: 0.22 }, t0);
  }
  tl.fromTo(el.querySelector(".hero-line"), { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.42, ease: "power3.out" }, t0 + 0.15);
  tl.fromTo(el.querySelector(".sub-line"), { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.42, ease: "power3.out" }, t0 + 0.55);

  if (b.metaphor === "bloom_flower") {
    tl.to(el.querySelector(".cloud-group"), { opacity: 1, duration: 0.45 }, t0 + 0.1);
    tl.fromTo(el.querySelector(".stem"), { scaleY: 0, transformOrigin: "bottom" }, { scaleY: 1, duration: 0.7, ease: "power2.out" }, t0 + 0.6);
    tl.fromTo(el.querySelector(".bloom-head"), { scale: 0 }, { scale: 1, duration: 0.55, ease: "back.out(2.0)" }, t0 + 1.35);
    tl.to(el.querySelector(".cloud-group"), { opacity: 0.2, duration: 0.5 }, t0 + 1.8);
  } else if (b.metaphor === "shield_deflect") {
    tl.fromTo(el.querySelector(".shield-ring"), { scale: 0.2, opacity: 0, transformOrigin: "center" }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.7)" }, t0 + 0.1);
    const paths = [[120, 120, 240, 230, 90, 140], [480, 110, 355, 225, 510, 130], [490, 260, 360, 270, 520, 210]];
    el.querySelectorAll(".shard").forEach((sh, k) => {
      const [sx, sy, hx, hy, rx, ry] = paths[k % paths.length];
      const st = t0 + 0.35 + k * 0.6;
      tl.fromTo(sh, { x: sx, y: sy, opacity: 0 }, { x: hx, y: hy, opacity: 1, duration: 0.22, ease: "power2.in" }, st);
      tl.to(sh, { x: rx, y: ry, opacity: 0, rotation: 140, duration: 0.38, ease: "power2.out" }, st + 0.22);
    });
  } else if (b.metaphor === "stair_climb") {
    tl.fromTo(el.querySelector(".stairs-fill"), { opacity: 0 }, { opacity: 0.75, duration: 0.45 }, t0 + 0.15);
    const hops = [[232, 280], [277, 245], [322, 210], [367, 175]];
    const orb = el.querySelector(".hop-orb");
    tl.set(orb, { attr: { cx: 205, cy: 316 } }, t0);
    hops.forEach(([hx, hy], k) => {
      tl.to(orb, { attr: { cx: hx, cy: hy }, duration: 0.34, ease: "bounce.out" }, t0 + 0.6 + k * 0.45);
    });
  } else if (b.metaphor === "orbit_summary") {
    tl.fromTo(el.querySelector(".aura-big"), { scale: 0.4, opacity: 0, svgOrigin: "300 235" }, { scale: 1, opacity: 1, duration: 0.7, ease: "power2.out" }, t0 + 0.15);
    tl.to(el.querySelector(".orbit-ring"), { rotation: 360, svgOrigin: "300 235", duration: Math.max(2.0, b.end - t0), ease: "none" }, t0 + 0.2);
  }
});

window.__seek = (sec) => { tl.seek(sec, false); };
window.__seek(0);
