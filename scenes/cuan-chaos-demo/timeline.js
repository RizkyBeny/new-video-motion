const WORD_CUES = [{"t": 0.0, "words": ["Tahun", "1972,", "Djajadi", "Djaja", "merilis", "Indomie."], "active": 2}];
const ACTS = [{"id": "#act_1", "start": 0.0, "end": 3.0}];
const subEl = document.getElementById("subtitle-pill");

function renderSubtitleAt(t) {
  if (!WORD_CUES.length) { subEl.style.display = "none"; return; }
  let current = WORD_CUES[0];
  for (let i = 0; i < WORD_CUES.length; i++) {
    if (WORD_CUES[i].t <= t) current = WORD_CUES[i];
    else break;
  }
  subEl.innerHTML = current.words
    .map((w, i) => `<span class="${i === current.active ? 'w-active' : 'w-inactive'}">${w}</span>`)
    .join("");
}

const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });

ACTS.forEach((act, idx) => {
  const el = document.querySelector(act.id);
  const rig = el.querySelector(".camera-rig");
  const badge = el.querySelector(".fig-badge");
  const pill = el.querySelector(".index-pill");
  const dur = Math.max(0.5, act.end - act.start);

  tl.set(el, { autoAlpha: 1 }, act.start);
  if (badge) tl.from(badge, { y: -40, opacity: 0, duration: 0.35 }, act.start);
  if (pill) tl.from(pill, { x: 40, opacity: 0, duration: 0.35 }, act.start + 0.05);

  if (rig) {
    const px = Number(rig.dataset.panx || 0);
    const py = Number(rig.dataset.pany || 0);
    const z = Number(rig.dataset.zoom || 1.04);
    tl.to(rig, { x: px, y: py, scale: z, duration: dur, ease: "none" }, act.start);
  }

  el.querySelectorAll(".clipping").forEach((c) => {
    const delay = Number(c.dataset.delay || 0.2);
    const fx = Number(c.dataset.fx || -60);
    const fy = Number(c.dataset.fy || 30);
    tl.from(c, { x: fx, y: fy, scale: 0.88, opacity: 0, duration: 0.45, ease: "back.out(1.4)" }, act.start + delay);
  });

  el.querySelectorAll(".ransom-tile").forEach((tile) => {
    const delay = Number(tile.dataset.delay || 0.45);
    tl.from(tile, { scale: 0.65, opacity: 0, duration: 0.3, ease: "back.out(1.8)" }, act.start + delay);
  });

  el.querySelectorAll(".dashed-arrow").forEach((p) => {
    const len = typeof p.getTotalLength === "function" ? p.getTotalLength() : 300;
    const delay = Number(p.dataset.delay || 0.6);
    tl.set(p, { strokeDasharray: "14 10", strokeDashoffset: len, opacity: 0.95 }, act.start);
    tl.to(p, { strokeDashoffset: 0, duration: 0.65, ease: "power2.out" }, act.start + delay);
  });

  if (idx < ACTS.length - 1) {
    tl.set(el, { autoAlpha: 0 }, act.end);
  }
});

window.__seek = (sec) => {
  tl.seek(sec, false);
  renderSubtitleAt(sec);
};
window.__seek(0);
