const BEATS = [{"id": "go_beat_1", "start": 0.0, "end": 5.5, "metaphor": "wallet_drain"}, {"id": "go_beat_2", "start": 5.5, "end": 12.358, "metaphor": "hands_ask"}, {"id": "go_beat_3", "start": 12.358, "end": 16.928, "metaphor": "phone_lock"}, {"id": "go_beat_4", "start": 16.928, "end": 24.628, "metaphor": "halal_scale"}, {"id": "go_beat_5", "start": 24.628, "end": 30.298, "metaphor": "burden_lift"}, {"id": "go_beat_6", "start": 30.298, "end": 37.93, "metaphor": "cukup_ripple"}];
const tl = gsap.timeline({ paused: true });
const totalDur = BEATS.length ? BEATS[BEATS.length - 1].end : 10;

// Deterministic ambient golden motes + breathing aura across entire duration
const motesEl = document.getElementById("ambient-motes");
if (motesEl) {
  for (let m = 0; m < 12; m++) {
    const dot = document.createElement("div");
    dot.className = "mote";
    const size = 3 + (m % 4) * 2;
    const xPos = 80 + ((m * 173) % 920);
    const yStart = 500 + ((m * 241) % 1100);
    dot.style.width = size + "px";
    dot.style.height = size + "px";
    dot.style.left = xPos + "px";
    dot.style.top = yStart + "px";
    motesEl.appendChild(dot);
    tl.fromTo(
      dot,
      { y: 0, opacity: 0.08 + (m % 3) * 0.08 },
      { y: -260 - (m % 4) * 60, opacity: 0.42, duration: totalDur, ease: "none" },
      0
    );
  }
}
const glowEl = document.querySelector(".ambient-glow");
if (glowEl) {
  const glowPulses = Math.max(2, Math.round(totalDur / 2.6));
  tl.to(glowEl, { scale: 1.14, opacity: 0.9, duration: totalDur / glowPulses, repeat: glowPulses - 1, yoyo: true, ease: "sine.inOut" }, 0);
}

BEATS.forEach((b, idx) => {
  const el = document.getElementById(b.id);
  const t0 = b.start;
  const dur = Math.max(2.0, b.end - t0);
  const wrap = el.querySelector(".metaphor-wrap");
  tl.set(el, { autoAlpha: 1 }, t0);
  if (idx > 0) {
    tl.to(document.getElementById(BEATS[idx - 1].id), { autoAlpha: 0, duration: 0.25 }, t0);
  }

  // Expressive metaphor stage entrance + continuous subtle floating
  tl.fromTo(wrap, { scale: 0.9, opacity: 0, y: 18 }, { scale: 1, opacity: 1, y: 0, duration: 0.55, ease: "back.out(1.4)" }, t0);
  const floatCycles = Math.max(2, Math.round(dur / 1.4));
  tl.to(wrap, { y: -9, duration: (dur - 0.55) / floatCycles, repeat: floatCycles - 1, yoyo: true, ease: "sine.inOut" }, t0 + 0.55);

  // Bold kinetic typography entrance + highlight pulse
  tl.fromTo(el.querySelector(".hero-line"), { opacity: 0, y: 26, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.48, ease: "power3.out" }, t0 + 0.12);
  tl.fromTo(el.querySelector(".sub-line"), { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.48, ease: "power3.out" }, t0 + 0.42);
  const goldWord = el.querySelector(".sub-line .gold");
  if (goldWord) {
    tl.fromTo(goldWord, { scale: 0.92 }, { scale: 1.07, duration: 0.45, yoyo: true, repeat: 1, ease: "sine.inOut" }, t0 + 0.95);
  }

  if (b.metaphor === "bloom_flower") {
    tl.to(el.querySelector(".cloud-group"), { opacity: 1, duration: 0.45 }, t0 + 0.1);
    tl.fromTo(el.querySelector(".stem"), { scaleY: 0, transformOrigin: "bottom" }, { scaleY: 1, duration: 0.7, ease: "power2.out" }, t0 + 0.6);
    tl.fromTo(el.querySelector(".bloom-head"), { scale: 0 }, { scale: 1, duration: 0.55, ease: "back.out(2.0)" }, t0 + 1.35);
    tl.to(el.querySelector(".bloom-head"), { rotation: 6, svgOrigin: "300 185", duration: Math.max(1.0, (dur - 1.9) / 2), repeat: 1, yoyo: true, ease: "sine.inOut" }, t0 + 1.9);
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
    tl.to(el.querySelector(".orbit-ring"), { rotation: 360, svgOrigin: "300 235", duration: dur, ease: "none" }, t0 + 0.2);
  } else if (b.metaphor === "wallet_drain") {
    const wb = el.querySelector(".wallet-body");
    tl.fromTo(wb, { scale: 0.85, opacity: 0, svgOrigin: "300 284" }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.6)" }, t0 + 0.1);
    tl.to(wb, { rotation: -4, svgOrigin: "300 284", duration: 0.55, repeat: Math.max(2, Math.floor(dur / 0.7)), yoyo: true, ease: "sine.inOut" }, t0 + 0.5);
    const coins = el.querySelectorAll(".coin");
    const waves = Math.max(2, Math.floor((dur - 0.6) / 1.4));
    for (let w = 0; w < waves; w++) {
      coins.forEach((c, k) => {
        const ct = t0 + 0.35 + w * 1.35 + k * 0.35;
        if (ct < b.end - 0.5) {
          tl.fromTo(c, { y: 42, opacity: 0, scale: 0.8 }, { y: -58, opacity: 0.95, scale: 1.15, duration: 0.55, ease: "power2.out" }, ct);
          tl.to(c, { y: -95, opacity: 0, duration: 0.45, ease: "power1.in" }, ct + 0.55);
        }
      });
    }
  } else if (b.metaphor === "hands_ask") {
    const beam = el.querySelector(".ask-beam");
    tl.fromTo(beam, { opacity: 0, scaleY: 0.6, transformOrigin: "bottom" }, { opacity: 0.24, scaleY: 1, duration: 0.7, ease: "power2.out" }, t0 + 0.25);
    tl.to(beam, { opacity: 0.12, duration: 1.1, repeat: Math.max(1, Math.floor((dur - 1.0) / 1.2)), yoyo: true, ease: "sine.inOut" }, t0 + 0.95);
    tl.fromTo(el.querySelector(".palm-l"), { x: -24, y: 10, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.55, ease: "power3.out" }, t0 + 0.2);
    tl.fromTo(el.querySelector(".palm-r"), { x: 24, y: 10, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.55, ease: "power3.out" }, t0 + 0.2);
    tl.to([el.querySelector(".palm-l"), el.querySelector(".palm-r")], { y: -6, duration: 1.1, repeat: Math.max(1, Math.floor((dur - 0.8) / 1.2)), yoyo: true, ease: "sine.inOut" }, t0 + 0.8);
  } else if (b.metaphor === "phone_lock") {
    tl.fromTo(el.querySelector(".phone-group"), { opacity: 1, y: 0, scale: 1 }, { opacity: 0.28, y: 26, scale: 0.94, duration: 0.95, ease: "power2.inOut" }, t0 + 0.45);
    const moon = el.querySelector(".dawn-crescent");
    tl.fromTo(moon, { scale: 0.4, opacity: 0, svgOrigin: "365 160" }, { scale: 1.05, opacity: 1, duration: 0.65, ease: "back.out(1.8)" }, t0 + 0.35);
    tl.to(moon, { rotation: 8, svgOrigin: "365 160", duration: 1.2, repeat: Math.max(1, Math.floor((dur - 1.0) / 1.2)), yoyo: true, ease: "sine.inOut" }, t0 + 1.0);
  } else if (b.metaphor === "halal_scale") {
    const beam = el.querySelector(".scale-beam");
    tl.fromTo(beam, { rotation: -16, svgOrigin: "300 185" }, { rotation: 0, duration: 1.25, ease: "elastic.out(1, 0.45)" }, t0 + 0.25);
    tl.to(beam, { rotation: 2.2, svgOrigin: "300 185", duration: 1.4, repeat: Math.max(1, Math.floor((dur - 1.6) / 1.4)), yoyo: true, ease: "sine.inOut" }, t0 + 1.55);
  } else if (b.metaphor === "burden_lift") {
    const blocks = [el.querySelector(".b3"), el.querySelector(".b2"), el.querySelector(".b1")];
    blocks.forEach((bk, k) => {
      const bt = t0 + 0.45 + k * 0.75;
      tl.to(bk, { y: -48, x: (k % 2 === 0 ? -14 : 14), opacity: 0, duration: 0.75, ease: "power2.out" }, bt);
    });
    tl.to(el.querySelector(".lift-orb"), { y: -42, scale: 1.22, svgOrigin: "300 220", duration: Math.max(2.0, dur - 0.6), ease: "sine.out" }, t0 + 0.45);
  } else if (b.metaphor === "cukup_ripple") {
    const rips = el.querySelectorAll(".rip");
    const waveCount = Math.max(2, Math.floor((dur - 0.3) / 1.5));
    for (let w = 0; w < waveCount; w++) {
      rips.forEach((rp, k) => {
        const rt = t0 + 0.2 + w * 1.45 + k * 0.35;
        if (rt < b.end - 0.4) {
          tl.fromTo(rp, { scale: 0.35, opacity: 0.9, svgOrigin: "300 242" }, { scale: 1.45, opacity: 0.08, duration: 1.35, ease: "power2.out" }, rt);
        }
      });
    }
  }
});

window.__seek = (sec) => { tl.seek(sec, false); };
window.__seek(0);
