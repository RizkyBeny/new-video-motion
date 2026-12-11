const TOTAL_DUR = 39.8;
const BEATS = [{"n": 1, "start": 0.0, "end": 7.1, "scene": "vessel", "box": 6.3, "fill_from": 0.55, "fill_to": 6.85, "halo": 6.3}, {"n": 2, "start": 7.1, "end": 11.05, "scene": "bars", "box": 9.1, "baseline": 7.25, "past": 7.95, "arrow": 8.45, "future_from": 8.6, "future_to": 10.35}, {"n": 3, "start": 11.05, "end": 20.55, "scene": "witnesses", "box": 0.0, "rows": [{"badge": 1, "at": 13.9, "sol": 14.85, "map": 14.95}, {"badge": 2, "at": 16.02, "sol": 16.95, "map": 17.05}, {"badge": 3, "at": 18.2, "sol": 19.25, "map": 19.35}], "eq_left": 14.85, "eq_arrow": 16.02, "eq_right": 18.2, "conclusion": 19.35}, {"n": 4, "start": 20.55, "end": 24.45, "scene": "tree", "box": 23.55, "sun_from": 20.4, "sun_to": 22.45, "tree": 21.65, "bloom": 23.3}, {"n": 5, "start": 24.45, "end": 28.55, "scene": "cloud", "box": 27.3, "cloud": 24.53, "rain": 25.35, "part": 27.4, "flower": 27.75}, {"n": 6, "start": 28.55, "end": 35.3, "scene": "orbs", "box": 30.5, "heart": 29.1, "orbs": 29.5, "count16": 30.3, "count64": 31.5, "cta": 31.65}];

const SVG_NS = "http://www.w3.org/2000/svg";
const $ = (s) => document.querySelector(s);
const $$ = (s) => Array.from(document.querySelectorAll(s));

function svgEl(tag, attrs) {
  const el = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) el.setAttribute(k, String(v));
  return el;
}
function det(i, salt) {
  const x = Math.sin((i + 1) * 12.9898 + salt * 78.233) * 43758.5453;
  return x - Math.floor(x);
}
const tl = gsap.timeline({ paused: true });

// ---------------------------------------------------------------------------
// Persistent world: starfield, rays, crescent
// ---------------------------------------------------------------------------
const starfield = document.getElementById("starfield");
for (let i = 0; i < 90; i++) {
  const cx = 40 + det(i, 1) * 1000;
  const cy = 110 + det(i, 2) * 1230;
  const dm = Math.hypot(cx - 882, cy - 360);
  const x = dm < 120 ? (cx < 882 ? cx - 150 : cx + 150) : cx;
  const sparkle = i % 7 === 0;
  let node;
  if (sparkle) {
    const r = 4 + det(i, 3) * 2.6;
    const ir = r * 0.26;
    node = svgEl("polygon", {
      points: `${x},${cy - r} ${x + ir},${cy - ir} ${x + r},${cy} ${x + ir},${cy + ir} ${x},${cy + r} ${x - ir},${cy + ir} ${x - r},${cy} ${x - ir},${cy - ir}`,
      fill: i % 14 === 0 ? "#FFF2B2" : "#E6ECF5",
      opacity: (0.3 + det(i, 4) * 0.4).toFixed(2),
    });
  } else {
    node = svgEl("circle", {
      cx: x.toFixed(1), cy: cy.toFixed(1),
      r: (1.3 + det(i, 3) * 1.5).toFixed(2),
      fill: i % 6 === 0 ? "#F7DC88" : "#E6ECF5",
      opacity: (0.22 + det(i, 4) * 0.45).toFixed(2),
    });
  }
  starfield.appendChild(node);
  const baseOp = Number(node.getAttribute("opacity"));
  const period = 1.5 + (i % 6) * 0.34;
  const cycles = Math.max(2, Math.floor(TOTAL_DUR / period));
  tl.fromTo(node, { opacity: baseOp * 0.45 },
    { opacity: Math.min(0.95, baseOp * 1.4), duration: period, repeat: cycles - 1,
      yoyo: true, ease: "sine.inOut" }, (i % 9) * 0.19);
}

const rays = document.getElementById("god-rays");
for (let i = 0; i < 13; i++) {
  const angle = -78 + i * 13;
  const spread = 2.6 + (i % 3) * 0.85;
  const len = 1420;
  const a1 = ((angle - spread) * Math.PI) / 180;
  const a2 = ((angle + spread) * Math.PI) / 180;
  const pt1 = `0,0 ${(Math.sin(a1) * len).toFixed(1)},${(-Math.cos(a1) * len).toFixed(1)} ${(Math.sin(a2) * len).toFixed(1)},${(-Math.cos(a2) * len).toFixed(1)}`;
  const wide = ((angle - spread * 2.6) * Math.PI) / 180;
  const wide2 = ((angle + spread * 2.6) * Math.PI) / 180;
  rays.appendChild(svgEl("polygon", {
    points: `0,0 ${(Math.sin(wide) * len).toFixed(1)},${(-Math.cos(wide) * len).toFixed(1)} ${(Math.sin(wide2) * len).toFixed(1)},${(-Math.cos(wide2) * len).toFixed(1)}`,
    fill: "url(#rayGrad)",
    opacity: 0.14,
  }));
  rays.appendChild(svgEl("polygon", {
    points: pt1,
    fill: "url(#rayGrad)",
    opacity: (0.30 + (i % 3) * 0.08).toFixed(2),
  }));
}
tl.fromTo("#moon-holder", { attr: { transform: "translate(934,244)" } },
  { attr: { transform: "translate(934,260)" }, duration: TOTAL_DUR, ease: "sine.inOut" }, 0);
tl.to("#starfield", { opacity: 0.25, duration: 2.0, ease: "power2.out" }, 11.0);
tl.to("#starfield", { opacity: 0, duration: 2.4, ease: "power2.in" }, 19.9);
tl.to("#moon-holder", { opacity: 0.62, duration: 1.6, ease: "power2.out" }, 11.0);
tl.to("#moon-holder", { opacity: 0, duration: 1.2, ease: "power2.in" }, 19.9);

// dawn
tl.to("#dawn-system", { opacity: 1, duration: 2.0, ease: "power2.out" }, 19.9);
tl.fromTo("#sun-mover", { attr: { transform: "translate(540,1520)" } },
  { attr: { transform: "translate(540,1360)" }, duration: 2.3, ease: "power2.out" }, 19.9);
tl.to("#god-rays", { opacity: 0.34, duration: 1.6, ease: "power2.out" }, 20.4);
tl.to("#god-rays", { rotation: 24, svgOrigin: "0 0", duration: TOTAL_DUR - 19.9, ease: "none" }, 19.9);

const SKY_DAWN = ["#0C1836", "#23305A", "#4A3A52", "#B0675A", "#EFB372", "#E8A268"];
const SKY_GOLD = ["#101A38", "#2A3A60", "#6E5468", "#D08A66", "#F7C58C", "#F0B078"];
["sky0", "sky1", "sky2", "sky3", "sky4", "sky5"].forEach((id, i) => {
  tl.to("#" + id, { attr: { "stop-color": SKY_DAWN[i] }, duration: 2.3, ease: "power2.inOut" }, 19.9);
  tl.to("#" + id, { attr: { "stop-color": SKY_GOLD[i] }, duration: 1.8, ease: "power2.inOut" }, 28.6);
});
tl.to("#mtn-far", { attr: { fill: "#2A2030" }, duration: 2.3, ease: "power2.inOut" }, 19.9);
tl.to("#mtn-mid", { attr: { fill: "#150F18" }, duration: 2.3, ease: "power2.inOut" }, 19.9);
tl.to("#mtn-rim", { attr: { "stroke-opacity": 0.42 }, duration: 2.3 }, 19.9);
tl.to("#mtn-rim", { attr: { "stroke-opacity": 0.62 }, duration: 1.6 }, 28.6);

// sun lifts and swells for the gratitude beat
tl.to("#sun-mover", { attr: { transform: "translate(540,1300)" }, duration: 1.4, ease: "power2.inOut" }, 24.3);
tl.to("#sun-mover", { attr: { transform: "translate(540,1272)" }, duration: 1.2, ease: "power2.inOut" }, 28.6);
tl.to("#sun-disc", { attr: { r: 104 }, duration: 1.2, ease: "power2.out" }, 28.6);

// ---------------------------------------------------------------------------
// helpers
// ---------------------------------------------------------------------------
function snapBox(boxId, at, dur = 0.38) {
  const wrap = document.getElementById(boxId);
  if (!wrap) return;
  const rect = wrap.querySelector(".box-rect");
  const txt = wrap.querySelector(".ar-word-text");
  if (!rect) return;
  tl.set(rect, { strokeDashoffset: 100, fillOpacity: 0 }, 0);
  tl.to(rect, { strokeDashoffset: 0, fillOpacity: 1, duration: dur, ease: "power2.inOut" }, at);
  tl.to(txt, { color: "#FFF2D4", textShadow: "0 0 18px rgba(247,220,136,0.55)",
    duration: dur * 0.7, ease: "power2.out" }, at + 0.06);
  tl.fromTo(wrap, { scale: 1 }, { scale: 1.035, duration: 0.16, yoyo: true, repeat: 1,
    ease: "power2.out" }, at + 0.04);
}
function prepDraw(selector, at) {
  $$(selector).forEach((p) => {
    const len = typeof p.getTotalLength === "function" ? p.getTotalLength() + 4 : 400;
    tl.set(p, { strokeDasharray: len, strokeDashoffset: len }, at);
  });
}
function fadeText(sel, at, y = 16) {
  tl.fromTo(sel, { y: y, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }, at);
}

// header
fadeText("#brand", 0.12, 12);
BEATS.forEach((b, i) => {
  const sub = "#sub-" + b.n;
  fadeText(sub, b.start + 0.02, 10);
  tl.to(sub, { opacity: 0, y: -10, duration: 0.3, ease: "power2.in" }, b.end - 0.45);
});

// ---------------------------------------------------------------------------
// per-beat choreography
// ---------------------------------------------------------------------------
BEATS.forEach((b) => {
  const base = "#beat-" + b.n;
  tl.set(base, { autoAlpha: 1 }, b.start);
  tl.to(base, { opacity: 0, duration: 0.3, ease: "power2.in" }, b.end - 0.3);
  tl.set(base, { autoAlpha: 0 }, b.end);

  if (b.scene === "vessel") {
    prepDraw("#jar-outline", b.start);
    tl.to("#jar-outline", { strokeDashoffset: 0, duration: 1.0, ease: "power2.out" }, b.start + 0.12);
    tl.to("#jar-mist", { opacity: 0.16, duration: 0.9, ease: "power2.out" }, b.start + 0.35);
    const group = document.getElementById("jar-droplets");
    for (let i = 0; i < 26; i++) {
      const sx = 524 + (det(i, 7) - 0.5) * 84;
      const ex = 534 + (det(i, 8) - 0.5) * 34;
      const sy = 690 + det(i, 15) * 150;
      const size = 1.9 + det(i, 9) * 2.4;
      const dt = b.start + 0.55 + i * 0.21;
      const landAt = dt + 0.78;
      const prog = Math.max(0, Math.min(1, (landAt - b.fill_from) / (b.fill_to - b.fill_from)));
      const ey = Math.round((1444 - 210 * prog - 4) * 10) / 10;
      const drop = svgEl("circle", { cx: sx.toFixed(1), cy: sy.toFixed(1), r: size.toFixed(1),
        fill: i % 3 === 0 ? "#FFF6D8" : "#F7DC88", opacity: 0 });
      group.appendChild(drop);
      tl.fromTo(drop, { attr: { cx: sx, cy: sy }, opacity: 0 },
        { attr: { cx: ex, cy: ey }, opacity: 0.9, duration: 0.78, ease: "power1.in" }, dt);
      tl.to(drop, { opacity: 0, duration: 0.12 }, landAt - 0.02);
      if (i % 3 === 0) {
        const ripple = svgEl("ellipse", { cx: ex.toFixed(1), cy: ey, rx: 4, ry: 1.5,
          fill: "none", stroke: "#FFF2B2", "stroke-width": 1.2, opacity: 0 });
        group.appendChild(ripple);
        tl.fromTo(ripple, { attr: { rx: 4, ry: 1.5 }, opacity: 0.36 },
          { attr: { rx: 19, ry: 5 }, opacity: 0, duration: 0.5, ease: "power2.out" }, landAt - 0.02);
      }
    }
    tl.fromTo("#liquid-inner", { attr: { transform: "translate(0, 210)" } },
      { attr: { transform: "translate(0, 0)" }, duration: b.fill_to - b.fill_from, ease: "power1.inOut" },
      b.fill_from);
    tl.to("#liquid-wave", { attr: { d: "M380 1236 Q460 1226 540 1236 T700 1236 L700 1262 L380 1262 Z" },
      duration: 1.3, repeat: 6, yoyo: true, ease: "sine.inOut" }, b.fill_from + 0.1);
    tl.to("#jar-halo", { opacity: 1, scale: 1.05, svgOrigin: "540 1250", duration: 0.6,
      ease: "back.out(1.4)" }, b.halo);
    tl.to("#jar-halo", { opacity: 0.72, scale: 1, duration: 0.6, ease: "sine.out" }, b.halo + 0.55);
    const words = $$(base + " .ar-hero > span");
    words.forEach((w, i) => {
      tl.fromTo(w, { y: 16, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5,
        ease: "power3.out" }, b.start + 0.55 + i * 0.16);
    });
    fadeText("#source-b1", b.start + 2.35, 10);
    fadeText("#trans-b1", b.start + 3.95, 14);
    fadeText("#note-b1", b.start + 5.45, 12);
    snapBox("box-b1", b.box, 0.4);
  }

  if (b.scene === "bars") {
    tl.to("#bar-track", { opacity: 0.85, duration: 0.45, ease: "power2.out" }, b.baseline);
    fadeText("#text-b2", b.baseline + 0.05, 18);
    tl.fromTo("#bar-past", { opacity: 0 }, { opacity: 1, duration: 0.4 }, b.past);
    tl.fromTo("#bar-orb", { opacity: 0, attr: { transform: "translate(270, 1180) scale(0.25)" } },
      { opacity: 1, attr: { transform: "translate(270, 1180) scale(1)" },
        duration: 0.75, ease: "back.out(1.7)" }, b.future_from);
    $$(base + " text").forEach((t, i) => {
      tl.fromTo(t, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.45, ease: "power2.out" },
        b.past + 0.12 + i * 0.07);
    });
    snapBox("box-b2", b.box, 0.38);
  }

  if (b.scene === "witnesses") {
    tl.fromTo(base + " .wit-row", { y: 14, opacity: 0 },
      { y: 0, opacity: 0.26, stagger: 0.12, duration: 0.5, ease: "power2.out" }, b.start + 0.2);
    fadeText(".wit-source", b.start + 0.3, 10);
    b.rows.forEach((r, i) => {
      const row = "#wit-" + r.badge;
      const icon = "#wit-icon-" + r.badge;
      tl.to(row, { opacity: 1, duration: 0.3, ease: "power2.out" }, r.at);
      tl.to(icon, { opacity: 1, duration: 0.3, ease: "power2.out" }, r.at);
      tl.to(icon + " .icon-anim", { attr: { stroke: "#E9CE93" }, duration: 0.35 }, r.at);
      tl.to(icon + " .icon-aura", { opacity: 0.6, duration: 0.5, ease: "power2.out" }, r.at);
      tl.fromTo(icon + " .icon-anim", { attr: { "stroke-width": 2.6 } },
        { attr: { "stroke-width": 4.4 }, duration: 0.22, yoyo: true, repeat: 1,
          ease: "sine.inOut" }, r.at);
      snapBox("box-w" + r.badge + "a", r.at + 0.12, 0.34);
      tl.to(row + " .box-rect.blue", { attr: { "stroke-opacity": 1 }, duration: 0.35 }, r.sol);
      tl.to(row + " .box-rect.blue", { attr: { "stroke-opacity": 0.66 }, duration: 0.45 }, r.sol + 0.4);
      tl.fromTo("#map-" + r.badge, { y: 10, opacity: 0 },
        { y: 0, opacity: 1, duration: 0.42, ease: "power2.out" }, r.map);
    });
    tl.fromTo("#eq-left", { y: 14, opacity: 0, scale: 0.86 },
      { y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, b.eq_left);
    tl.fromTo("#eq-arrow", { x: -12, opacity: 0 },
      { x: 0, opacity: 1, duration: 0.4, ease: "power2.out" }, b.eq_arrow);
    tl.fromTo("#eq-right", { y: 14, opacity: 0, scale: 0.86 },
      { y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, b.eq_right);
    tl.to("#eq-left .eq-num, #eq-right .eq-num",
      { textShadow: "0 0 40px rgba(233,206,147,0.7)", duration: 0.5, yoyo: true, repeat: 1,
        ease: "sine.inOut" }, b.conclusion - 0.35);
    tl.fromTo("#conclusion", { y: 12, opacity: 0 },
      { y: 0, opacity: 1, duration: 0.5, ease: "power2.out" }, b.conclusion);
  }

  if (b.scene === "tree") {
    fadeText("#text-b4", b.start + 0.1, 18);
    tl.fromTo("#tree", { scaleY: 0.04, scaleX: 0.55, opacity: 0.25, svgOrigin: "540 1478" },
      { scaleY: 1, scaleX: 1, opacity: 1, duration: 1.15, ease: "power2.out" }, b.tree);
    tl.fromTo("#tree-limbs", { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "sine.out" },
      b.tree + 0.1);
    snapBox("box-b4", b.box, 0.4);
  }

  if (b.scene === "cloud") {
    fadeText("#text-b5", b.start + 0.15, 16);
    tl.fromTo("#cloud-a", { x: -180, opacity: 0 },
      { x: 0, opacity: 1, duration: 0.9, ease: "power2.out" }, b.cloud);
    tl.fromTo("#cloud-b", { x: 180, opacity: 0 },
      { x: 0, opacity: 0, duration: 0.9, ease: "power2.out" }, b.cloud + 0.06);
    tl.fromTo("#clouds", { scale: 0.90, svgOrigin: "356 1126" },
      { scale: 1, duration: 0.9, ease: "power2.out" }, b.cloud);
    const rg = document.getElementById("rain-streaks");
    for (let i = 0; i < 16; i++) {
      const rx = 232 + i * 13.2 + (i % 3) * 6;
      const ry = 1170 + (i % 4) * 26;
      const len = 16 + (i % 3) * 8;
      rg.appendChild(svgEl("line", { x1: rx, y1: ry, x2: rx - 9, y2: ry + len,
        stroke: "#BFD0E8", "stroke-width": 1.5, "stroke-linecap": "round", opacity: 0.34 }));
    }
    tl.to("#rain-streaks", { opacity: 1, duration: 0.3 }, b.rain);
    tl.fromTo("#rain-streaks", { attr: { transform: "translate(0,-24)" } },
      { attr: { transform: "translate(-22,210)" }, duration: 1.1, repeat: 2, ease: "none" },
      b.rain + 0.2);
    tl.to("#rain-streaks", { opacity: 0, duration: 0.3 }, b.part);
    tl.to("#cloud-a", { x: -300, opacity: 0, duration: 1.0, ease: "power2.inOut" }, b.part);
    tl.to("#cloud-b", { x: 300, opacity: 0, duration: 1.0, ease: "power2.inOut" }, b.part + 0.05);
    const fg = document.getElementById("wildflowers");
    const coords = [
      [175, 1470], [235, 1478], [310, 1462], [375, 1480], [445, 1494],
      [540, 1508], [635, 1490], [705, 1456], [775, 1478], [842, 1488], [895, 1462],
    ];
    coords.forEach(([fx, fy], i) => {
      const g = svgEl("g", { transform: `translate(${fx}, ${fy})` });
      const h = 34 + (i % 3) * 10;
      const lean = (i % 2 === 0 ? -1 : 1) * (6 + (i % 3) * 3);
      const stem = svgEl("path", { d: `M 0 18 Q ${(lean * 0.5).toFixed(1)} ${(-h * 0.4).toFixed(1)}, ${lean} ${-h}`,
        fill: "none", stroke: "#6F8C65", "stroke-width": 2.6, "stroke-linecap": "round" });
      const head = svgEl("g", { transform: `translate(${lean}, ${-h}) scale(0)` });
      for (let p = 0; p < 5; p++) {
        const ang = (p * 72 * Math.PI) / 180;
        head.appendChild(svgEl("circle", { cx: (Math.cos(ang) * 6.2).toFixed(1),
          cy: (Math.sin(ang) * 6.2).toFixed(1), r: 4.6,
          fill: i % 2 === 0 ? "#F7DC88" : "#FFF2B2" }));
      }
      head.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 3.4, fill: "#FFFDF5" }));
      g.appendChild(stem); g.appendChild(head); fg.appendChild(g);
      const len = typeof stem.getTotalLength === "function" ? stem.getTotalLength() + 4 : 60;
      tl.set(stem, { strokeDasharray: len, strokeDashoffset: len }, b.start);
      tl.to(stem, { strokeDashoffset: 0, duration: 0.45, ease: "power2.out" }, b.flower + i * 0.045);
      tl.fromTo(head, { attr: { transform: `translate(${lean}, ${-h}) scale(0)` } },
        { attr: { transform: `translate(${lean}, ${-h}) scale(1)` }, duration: 0.45,
          ease: "back.out(1.7)" }, b.flower + 0.28 + i * 0.045);
    });
    snapBox("box-b5", b.box, 0.4);
  }

  if (b.scene === "orbs") {
    fadeText("#text-b6", b.start + 0.1, 16);
    tl.fromTo("#heart", { opacity: 0, scale: 0.6, svgOrigin: "540 840" },
      { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, b.heart);
    tl.fromTo("#heart", { scale: 1.05, svgOrigin: "540 840" },
      { scale: 1, duration: 1.2, yoyo: true, repeat: 5, ease: "sine.inOut" }, b.heart + 0.5);

    const og = document.getElementById("sun-orbs");
    const GOLDEN = Math.PI * (3 - Math.sqrt(5));
    for (let i = 0; i < 64; i++) {
      const frac = (i + 0.5) / 64;
      const radius = Math.sqrt(frac) * 126;
      const angle = i * GOLDEN;
      const ox = Math.cos(angle) * radius;
      const oy = Math.sin(angle) * radius;
      const r = 12.4 + (1 - frac) * 2.6;
      const halo = svgEl("circle", { cx: "0", cy: "0", r: (r * 1.75).toFixed(1),
        fill: "#FFF6D8", opacity: 0 });
      const orb = svgEl("circle", { cx: "0", cy: "0", r: r.toFixed(1),
        fill: i % 4 === 0 ? "#FFFDF4" : "#FFF4CE", opacity: 0 });
      const g = svgEl("g", { transform: "translate(0, 0)" });
      g.appendChild(halo); g.appendChild(orb);
      og.appendChild(g);
      const wave = i < 5 ? 0 : i < 18 ? 1 : i < 38 ? 2 : 3;
      const ot = b.orbs + wave * 0.4 + (i % 10) * 0.028;
      tl.to(g, { attr: { transform: `translate(${ox.toFixed(1)}, ${oy.toFixed(1)})` },
        duration: 0.7, ease: "power2.out" }, ot);
      tl.to(orb, { opacity: 1, duration: 0.25 }, ot);
      tl.to(halo, { opacity: 0.16, duration: 0.4 }, ot + 0.05);
    }
    tl.fromTo("#count-16", { y: 10, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4 }, b.count16);
    tl.to("#count-16", { opacity: 0, duration: 0.35 }, b.count64);
    tl.fromTo("#count-64", { y: 10, opacity: 0, scale: 0.9 },
      { y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.5)" }, b.count64 + 0.1);
    snapBox("box-b6", b.box, 0.38);
    tl.to("#sun-disc", { attr: { r: 116 }, duration: 0.9, ease: "sine.inOut" }, b.cta - 0.2);
    tl.to("#sun-disc", { attr: { r: 104 }, duration: 1.1, ease: "sine.inOut" }, b.cta + 0.7);
    tl.fromTo("#cta", { y: 20, opacity: 0 },
      { y: 0, opacity: 1, duration: 0.55, ease: "back.out(1.4)" }, b.cta);
    tl.to("#cta", { scale: 1.025, duration: 0.4, yoyo: true, repeat: 1, ease: "sine.inOut" }, b.cta + 1.1);
  }
});

// ---------------------------------------------------------------------------
// outro
// ---------------------------------------------------------------------------
const OUTRO_BEAT = BEATS[BEATS.length - 1];
const OUTRO_START = OUTRO_BEAT.end;
tl.set("#outro", { autoAlpha: 1 }, OUTRO_START - 0.05);
tl.to("#outro", { opacity: 1, duration: 0.65, ease: "power2.out" }, OUTRO_START);
tl.to("#outro-veil", { opacity: 1, duration: 0.6 }, OUTRO_START);
tl.to("#brand", { y: -10, opacity: 0, duration: 0.45, ease: "power2.in" }, OUTRO_START);
prepDraw("#outro .badge-sq", OUTRO_START);
tl.fromTo("#outro-emblem", { scale: 0.9, opacity: 0 },
  { scale: 1, opacity: 1, duration: 0.5, ease: "power3.out" }, OUTRO_START + 0.18);
tl.to("#outro .badge-sq", { strokeDashoffset: 0, duration: 0.6, stagger: 0.1, ease: "power3.out" },
  OUTRO_START + 0.2);
tl.fromTo("#outro .outro-title", { y: 12, opacity: 0 },
  { y: 0, opacity: 1, duration: 0.5, ease: "power2.out" }, OUTRO_START + 0.62);
tl.fromTo("#outro .outro-ar", { y: 10, opacity: 0 },
  { y: 0, opacity: 1, duration: 0.45, ease: "power2.out" }, OUTRO_START + 0.76);
tl.to("#god-rays", { opacity: 0.18, duration: 1.2, ease: "sine.inOut" }, OUTRO_START + 0.3);
tl.to("#dawn-system", { opacity: 0, duration: 1.3, ease: "sine.inOut" }, OUTRO_START + 0.05);
tl.to("#outro", { opacity: 0, duration: 0.7, ease: "power2.in" }, TOTAL_DUR - 0.75);

// ---------------------------------------------------------------------------
// deterministic seek contract
// ---------------------------------------------------------------------------
window.__seek = (sec) => {
  const clamped = Math.max(0, Math.min(TOTAL_DUR, Number(sec) || 0));
  tl.seek(clamped, false);
};
window.__seek(0);
