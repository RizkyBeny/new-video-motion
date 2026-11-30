const WORDS = [
  {w:"What",s:0.0,e:0.54},{w:"if",s:0.54,e:0.78},{w:"an",s:0.78,e:1.06},{w:"entire",s:1.06,e:1.38},
  {w:"civilization",s:1.38,e:2.18},{w:"vanished",s:2.18,e:2.74},{w:"beneath",s:2.74,e:3.24},{w:"the",s:3.24,e:3.44},
  {w:"ocean",s:3.44,e:3.76},{w:"and",s:4.16,e:4.26},{w:"nobody",s:4.26,e:4.74},{w:"ever",s:4.74,e:5.04},
  {w:"found",s:5.04,e:5.36},{w:"it?",s:5.36,e:5.72},{w:"That's",s:6.04,e:6.32},{w:"the",s:6.32,e:6.42},
  {w:"mystery",s:6.42,e:6.84},{w:"behind",s:6.84,e:7.32},{w:"Atlantis.",s:7.32,e:7.92},

  {w:"Plato",s:8.4,e:8.78},{w:"first",s:8.78,e:9.1},{w:"described",s:9.1,e:9.64},{w:"this",s:9.64,e:9.92},
  {w:"lost",s:9.92,e:10.18},{w:"kingdom",s:10.18,e:10.74},{w:"more",s:10.74,e:11.18},{w:"than",s:11.18,e:11.36},
  {w:"2,000",s:11.36,e:12.1},{w:"years",s:12.1,e:12.42},{w:"ago,",s:12.42,e:12.82},{w:"claiming",s:13.16,e:13.44},
  {w:"it",s:13.44,e:13.66},{w:"was",s:13.66,e:13.82},{w:"wealthy,",s:13.82,e:14.2},{w:"powerful,",s:14.58,e:15.0},
  {w:"and",s:15.38,e:15.46},{w:"far",s:15.46,e:15.76},{w:"ahead",s:15.76,e:16.14},{w:"of",s:16.14,e:16.28},
  {w:"its",s:16.28,e:16.44},{w:"time.",s:16.44,e:16.74},

  {w:"Then",s:17.22,e:17.36},{w:"disaster",s:17.36,e:17.68},{w:"struck,",s:17.68,e:18.28},{w:"earthquakes",s:18.68,e:19.0},
  {w:"and",s:19.0,e:19.46},{w:"floods",s:19.46,e:19.76},{w:"supposedly",s:19.76,e:20.54},{w:"swallowed",s:20.54,e:20.9},
  {w:"the",s:20.9,e:21.3},{w:"island",s:21.3,e:21.64},{w:"in",s:21.64,e:21.9},{w:"a",s:21.9,e:22.0},
  {w:"single",s:22.0,e:22.34},{w:"day",s:22.34,e:22.7},{w:"and",s:22.7,e:23.1},{w:"night.",s:23.1,e:23.44},

  {w:"Since",s:24.1,e:24.36},{w:"then,",s:24.36,e:24.74},{w:"explorers",s:24.74,e:25.7},{w:"have",s:25.7,e:25.84},
  {w:"searched",s:25.84,e:26.22},{w:"for",s:26.22,e:26.46},{w:"Atlantis",s:26.46,e:27.0},{w:"across",s:27.0,e:27.48},
  {w:"the",s:27.48,e:27.8},{w:"Mediterranean",s:27.8,e:28.36},{w:"and",s:28.36,e:28.96},{w:"beyond.",s:28.96,e:29.44},

  {w:"Ruins",s:30.18,e:30.42},{w:"have",s:30.42,e:30.6},{w:"been",s:30.6,e:30.78},{w:"suggested",s:30.78,e:31.34},
  {w:"as",s:31.34,e:31.72},{w:"evidence,",s:31.72,e:32.1},{w:"but",s:32.44,e:32.64},{w:"none",s:32.64,e:32.88},
  {w:"have",s:32.88,e:33.12},{w:"been",s:33.12,e:33.28},{w:"proven",s:33.28,e:33.6},{w:"to",s:33.6,e:33.84},
  {w:"belong",s:33.84,e:34.1},{w:"to",s:34.1,e:34.46},{w:"the",s:34.46,e:34.54},{w:"lost",s:34.54,e:34.82},
  {w:"kingdom.",s:34.82,e:35.28},

  {w:"Some",s:36.0,e:36.26},{w:"believe",s:36.26,e:36.64},{w:"Plato",s:36.64,e:37.08},{w:"invented",s:37.08,e:37.58},
  {w:"Atlantis",s:37.58,e:38.3},{w:"to",s:38.3,e:38.72},{w:"warn",s:38.72,e:39.0},{w:"about",s:39.0,e:39.38},
  {w:"human",s:39.38,e:39.72},{w:"greed",s:39.72,e:40.08},{w:"and",s:40.08,e:40.38},{w:"power.",s:40.38,e:40.78},

  {w:"Others",s:41.48,e:41.68},{w:"still",s:41.68,e:41.96},{w:"believe",s:41.96,e:42.28},{w:"the",s:42.28,e:42.54},
  {w:"real",s:42.54,e:42.8},{w:"city",s:42.8,e:43.12},{w:"may",s:43.12,e:43.44},{w:"be",s:43.44,e:43.6},
  {w:"waiting",s:43.6,e:43.9},{w:"underwater.",s:43.9,e:44.52}
];

const CUES = [];
for (let i = 0; i < WORDS.length; i += 3) {
  const chunk = WORDS.slice(i, i + 3);
  CUES.push({ start: chunk[0].s, end: chunk[chunk.length - 1].e + 0.12, words: chunk });
}

const captionBand = document.getElementById("caption-band");
function renderCaptionAt(t) {
  const cue = CUES.find(c => t >= c.start && t <= c.end);
  if (!cue) { captionBand.innerHTML = ""; return; }
  captionBand.innerHTML = cue.words.map(item => {
    const active = t >= item.s && t <= item.e + 0.08;
    return `<span class="${active ? 'w-active' : 'w-inactive'}">${item.w}</span>`;
  }).join("");
}

const tl = gsap.timeline({ paused: true });

// ACT 1: 0.00s - 8.43s
tl.set("#act1", { autoAlpha: 1 }, 0.0)
  .from("#act1 .torn-headline-strip", { y: -120, opacity: 0, duration: 0.45, ease: "power3.out" }, 0.0)
  .from("#act1 .temple-box", { scale: 0.9, y: 40, opacity: 0, duration: 0.6, ease: "power2.out" }, 1.2)
  .from("#act1 .waves-strip", { x: -120, opacity: 0, duration: 0.5, ease: "power2.out" }, 4.2)
  .from("#act1 .ruins-corner", { y: 120, opacity: 0, duration: 0.5, ease: "power2.out" }, 4.8)
  .from("#act1 .atlantis-tag", { scale: 0.7, opacity: 0, duration: 0.35, ease: "back.out(1.7)" }, 7.0)
  .set("#act1", { autoAlpha: 0 }, 8.43);

// ACT 2: 8.43s - 17.00s
tl.set("#act2", { autoAlpha: 1 }, 8.43)
  .from("#act2 .plato-bust", { y: 80, scale: 0.94, opacity: 0, duration: 0.55, ease: "power3.out" }, 8.43)
  .from("#act2 .act2-text-tl", { x: -80, opacity: 0, duration: 0.45, ease: "power2.out" }, 10.0)
  .from("#act2 .act2-map-tr", { x: 80, opacity: 0, duration: 0.45, ease: "power2.out" }, 10.0)
  .from("#act2 .act2-city-bottom", { y: 100, opacity: 0, duration: 0.45, ease: "power2.out" }, 10.2)
  .from("#act2 .years-tag", { scale: 0.6, opacity: 0, duration: 0.35, ease: "back.out(1.6)" }, 11.5)
  .from("#act2 .wealthy-chest", { x: -100, opacity: 0, duration: 0.4, ease: "power2.out" }, 13.2)
  .from("#act2 .powerful-king", { x: 100, opacity: 0, duration: 0.4, ease: "power2.out" }, 14.5)
  .from("#act2 .ahead-tag", { y: 60, opacity: 0, duration: 0.35, ease: "power2.out" }, 15.8)
  .set("#act2", { autoAlpha: 0 }, 17.0);

// ACT 3: 17.00s - 23.93s
tl.set("#act3", { autoAlpha: 1 }, 17.0)
  .from("#act3 .earthquakes-top", { y: -180, opacity: 0, duration: 0.5, ease: "power3.out" }, 17.0)
  .from("#act3 .swallowed-waves", { scale: 0.94, opacity: 0, duration: 0.5, ease: "power2.out" }, 19.5)
  .from("#act3 .sinking-temple", { y: 180, opacity: 0, duration: 0.5, ease: "power2.out" }, 21.5)
  .from("#act3 .day-night-tag", { scale: 0.7, opacity: 0, duration: 0.35, ease: "back.out(1.6)" }, 22.0)
  .set("#act3", { autoAlpha: 0 }, 23.93);

// ACT 4: 23.93s - 29.43s
tl.set("#act4", { autoAlpha: 1 }, 23.93)
  .from("#act4 .crumpled-top", { y: -120, opacity: 0, duration: 0.45, ease: "power2.out" }, 23.93)
  .from("#act4 .explorer-cutout", { x: -120, opacity: 0, duration: 0.5, ease: "power3.out" }, 24.0)
  .from("#act4 .underwater-dome", { scale: 0.75, opacity: 0, duration: 0.5, ease: "back.out(1.4)" }, 25.8)
  .from("#act4 .med-map", { y: -100, opacity: 0, duration: 0.45, ease: "power2.out" }, 27.2)
  .from("#act4 .compass-cutout", { scale: 0.7, rotation: -20, opacity: 0, duration: 0.45, ease: "power2.out" }, 27.4)
  .from("#act4 .search-tag", { y: 40, opacity: 0, duration: 0.3, ease: "power2.out" }, 27.6)
  .set("#act4", { autoAlpha: 0 }, 29.43);

// ACT 5: 29.43s - 36.07s
tl.set("#act5", { autoAlpha: 1 }, 29.43)
  .from("#act5 .ruins-bottom", { y: 150, opacity: 0, duration: 0.5, ease: "power3.out" }, 29.43)
  .from("#act5 .no-proof-tag", { scale: 0.65, opacity: 0, duration: 0.35, ease: "back.out(1.7)" }, 31.2)
  .from("#act5 .ruins-mid", { x: -100, opacity: 0, duration: 0.45, ease: "power2.out" }, 32.5)
  .from("#act5 .ruins-top", { y: -150, opacity: 0, duration: 0.45, ease: "power2.out" }, 34.0)
  .set("#act5", { autoAlpha: 0 }, 36.07);

// ACT 6: 36.07s - 41.67s
tl.set("#act6", { autoAlpha: 1 }, 36.07)
  .from("#act6 .plato-tl", { x: -100, opacity: 0, duration: 0.45, ease: "power3.out" }, 36.07)
  .from("#act6 .greek-manuscript", { x: 100, opacity: 0, duration: 0.45, ease: "power2.out" }, 36.2)
  .from("#act6 .warning-waves", { y: 120, opacity: 0, duration: 0.45, ease: "power2.out" }, 38.0)
  .from("#act6 .power-king", { x: -100, opacity: 0, duration: 0.4, ease: "power2.out" }, 39.5)
  .from("#act6 .greed-treasure", { x: 100, opacity: 0, duration: 0.4, ease: "power2.out" }, 39.5)
  .set("#act6", { autoAlpha: 0 }, 41.67);

// ACT 7: 41.67s - 51.63s
tl.set("#act7", { autoAlpha: 1 }, 41.67)
  .from("#act7 .finale-compass", { scale: 0.85, opacity: 0, duration: 0.45, ease: "power2.out" }, 41.67)
  .from("#act7 .finale-underwater", { y: 160, opacity: 0, duration: 0.6, ease: "power3.out" }, 41.67)
  .from("#act7 .still-possible-tag", { scale: 0.75, opacity: 0, duration: 0.4, ease: "back.out(1.6)" }, 48.07)
  .to("#fade-black", { opacity: 1, duration: 0.8, ease: "power1.inOut" }, 50.8);

window.__seek = (sec) => {
  tl.seek(sec, false);
  renderCaptionAt(sec);
};
window.__seek(0);
