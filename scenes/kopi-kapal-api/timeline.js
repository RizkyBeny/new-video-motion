// Full-Density Vox v2: 101 real-time word cues + continuous micro-motion + chaining
const tl = gsap.timeline({ defaults: { ease: "power3.out" } });
const capEl = document.getElementById("caption-band");
const wordCues = [{"t": 0.0, "words": ["Kenapa", "kopi", "legendaris"], "active": 0}, {"t": 0.74, "words": ["Kenapa", "kopi", "legendaris"], "active": 1}, {"t": 1.06, "words": ["Kenapa", "kopi", "legendaris"], "active": 2}, {"t": 1.52, "words": ["Indonesia", "pake", "logokapal"], "active": 0}, {"t": 2.18, "words": ["Indonesia", "pake", "logokapal"], "active": 1}, {"t": 3.14, "words": ["Indonesia", "pake", "logokapal"], "active": 2}, {"t": 3.8, "words": ["uap", "pelabuhan", "tahun"], "active": 0}, {"t": 4.04, "words": ["uap", "pelabuhan", "tahun"], "active": 1}, {"t": 4.52, "words": ["uap", "pelabuhan", "tahun"], "active": 2}, {"t": 4.98, "words": ["1927?", "Semua", "berawal"], "active": 0}, {"t": 8.06, "words": ["1927?", "Semua", "berawal"], "active": 1}, {"t": 8.48, "words": ["1927?", "Semua", "berawal"], "active": 2}, {"t": 9.04, "words": ["di", "pabean,", "suram"], "active": 0}, {"t": 9.16, "words": ["di", "pabean,", "suram"], "active": 1}, {"t": 9.98, "words": ["di", "pabean,", "suram"], "active": 2}, {"t": 10.24, "words": ["baya.", "Tiga", "bersaudara"], "active": 0}, {"t": 11.78, "words": ["baya.", "Tiga", "bersaudara"], "active": 1}, {"t": 12.06, "words": ["baya.", "Tiga", "bersaudara"], "active": 2}, {"t": 12.66, "words": ["mendirikan", "pabrik", "kopi"], "active": 0}, {"t": 13.16, "words": ["mendirikan", "pabrik", "kopi"], "active": 1}, {"t": 13.52, "words": ["mendirikan", "pabrik", "kopi"], "active": 2}, {"t": 13.78, "words": ["sederhana,", "bernama", "Hap"], "active": 0}, {"t": 14.92, "words": ["sederhana,", "bernama", "Hap"], "active": 1}, {"t": 15.36, "words": ["sederhana,", "bernama", "Hap"], "active": 2}, {"t": 15.98, "words": ["Hochan.", "Kopinya", "dijajakan"], "active": 0}, {"t": 17.58, "words": ["Hochan.", "Kopinya", "dijajakan"], "active": 1}, {"t": 18.18, "words": ["Hochan.", "Kopinya", "dijajakan"], "active": 2}, {"t": 18.74, "words": ["keliling", "kampung", "dan"], "active": 0}, {"t": 19.04, "words": ["keliling", "kampung", "dan"], "active": 1}, {"t": 19.56, "words": ["keliling", "kampung", "dan"], "active": 2}, {"t": 19.72, "words": ["pelabuhan", "tanjung", "perak"], "active": 0}, {"t": 20.22, "words": ["pelabuhan", "tanjung", "perak"], "active": 1}, {"t": 20.52, "words": ["pelabuhan", "tanjung", "perak"], "active": 2}, {"t": 20.86, "words": ["dengan", "speda", "ontel,"], "active": 0}, {"t": 21.2, "words": ["dengan", "speda", "ontel,"], "active": 1}, {"t": 21.6, "words": ["dengan", "speda", "ontel,"], "active": 2}, {"t": 22.46, "words": ["menyapap", "para", "pelout."], "active": 0}, {"t": 22.86, "words": ["menyapap", "para", "pelout."], "active": 1}, {"t": 23.06, "words": ["menyapap", "para", "pelout."], "active": 2}, {"t": 24.4, "words": ["Melihat", "kapal", "uap"], "active": 0}, {"t": 25.02, "words": ["Melihat", "kapal", "uap"], "active": 1}, {"t": 25.36, "words": ["Melihat", "kapal", "uap"], "active": 2}, {"t": 25.56, "words": ["megah", "yang", "jadi"], "active": 0}, {"t": 25.92, "words": ["megah", "yang", "jadi"], "active": 1}, {"t": 26.18, "words": ["megah", "yang", "jadi"], "active": 2}, {"t": 26.38, "words": ["symbol", "harapan", "dan"], "active": 0}, {"t": 26.66, "words": ["symbol", "harapan", "dan"], "active": 1}, {"t": 27.1, "words": ["symbol", "harapan", "dan"], "active": 2}, {"t": 27.32, "words": ["kemajuan?", "Sodomom", "memilih"], "active": 0}, {"t": 28.8, "words": ["kemajuan?", "Sodomom", "memilih"], "active": 1}, {"t": 29.34, "words": ["kemajuan?", "Sodomom", "memilih"], "active": 2}, {"t": 29.78, "words": ["kapal", "api", "sebagai"], "active": 0}, {"t": 30.08, "words": ["kapal", "api", "sebagai"], "active": 1}, {"t": 30.52, "words": ["kapal", "api", "sebagai"], "active": 2}, {"t": 30.96, "words": ["identitas", "baru.", "Uniknya,"], "active": 0}, {"t": 31.54, "words": ["identitas", "baru.", "Uniknya,"], "active": 1}, {"t": 32.56, "words": ["identitas", "baru.", "Uniknya,"], "active": 2}, {"t": 33.76, "words": ["pabrik", "induknya", "justru"], "active": 0}, {"t": 33.98, "words": ["pabrik", "induknya", "justru"], "active": 1}, {"t": 34.48, "words": ["pabrik", "induknya", "justru"], "active": 2}, {"t": 34.84, "words": ["bankrot", "di", "tahun"], "active": 0}, {"t": 35.26, "words": ["bankrot", "di", "tahun"], "active": 1}, {"t": 35.46, "words": ["bankrot", "di", "tahun"], "active": 2}, {"t": 35.7, "words": ["1980.", "Tapi", "kapal"], "active": 0}, {"t": 38.16, "words": ["1980.", "Tapi", "kapal"], "active": 1}, {"t": 39.04, "words": ["1980.", "Tapi", "kapal"], "active": 2}, {"t": 39.52, "words": ["api", "malah", "melesat,"], "active": 0}, {"t": 39.8, "words": ["api", "malah", "melesat,"], "active": 1}, {"t": 40.0, "words": ["api", "malah", "melesat,"], "active": 2}, {"t": 40.82, "words": ["lewat", "inovasi", "kemasan."], "active": 0}, {"t": 41.06, "words": ["lewat", "inovasi", "kemasan."], "active": 1}, {"t": 41.56, "words": ["lewat", "inovasi", "kemasan."], "active": 2}, {"t": 43.48, "words": ["Dari", "pelabuhan", "kecil,"], "active": 0}, {"t": 43.84, "words": ["Dari", "pelabuhan", "kecil,"], "active": 1}, {"t": 44.24, "words": ["Dari", "pelabuhan", "kecil,"], "active": 2}, {"t": 45.02, "words": ["tahun", "1985,", "mereka"], "active": 0}, {"t": 45.2, "words": ["tahun", "1985,", "mereka"], "active": 1}, {"t": 47.58, "words": ["tahun", "1985,", "mereka"], "active": 2}, {"t": 47.82, "words": ["menembus", "arah", "saudi,"], "active": 0}, {"t": 48.3, "words": ["menembus", "arah", "saudi,"], "active": 1}, {"t": 48.58, "words": ["menembus", "arah", "saudi,"], "active": 2}, {"t": 49.46, "words": ["lalu", "Hong", "Kong,"], "active": 0}, {"t": 49.66, "words": ["lalu", "Hong", "Kong,"], "active": 1}, {"t": 49.86, "words": ["lalu", "Hong", "Kong,"], "active": 2}, {"t": 50.54, "words": ["Malaysia,", "hingga", "Taiwan."], "active": 0}, {"t": 51.34, "words": ["Malaysia,", "hingga", "Taiwan."], "active": 1}, {"t": 51.58, "words": ["Malaysia,", "hingga", "Taiwan."], "active": 2}, {"t": 52.86, "words": ["Dari", "satu", "speda"], "active": 0}, {"t": 53.7, "words": ["Dari", "satu", "speda"], "active": 1}, {"t": 54.04, "words": ["Dari", "satu", "speda"], "active": 2}, {"t": 54.36, "words": ["ontel,", "lahir", "rasa"], "active": 0}, {"t": 55.22, "words": ["ontel,", "lahir", "rasa"], "active": 1}, {"t": 55.44, "words": ["ontel,", "lahir", "rasa"], "active": 2}, {"t": 55.66, "words": ["yang", "bertahan", "hampir"], "active": 0}, {"t": 55.84, "words": ["yang", "bertahan", "hampir"], "active": 1}, {"t": 56.28, "words": ["yang", "bertahan", "hampir"], "active": 2}, {"t": 56.76, "words": ["seabat.", "Kopi", "favoritmu"], "active": 0}, {"t": 58.02, "words": ["seabat.", "Kopi", "favoritmu"], "active": 1}, {"t": 58.34, "words": ["seabat.", "Kopi", "favoritmu"], "active": 2}, {"t": 58.84, "words": ["yang", "mana?"], "active": 0}, {"t": 58.94, "words": ["yang", "mana?"], "active": 1}];

function setWords(words, activeIdx) {
  if (!capEl) return;
  capEl.innerHTML = words
    .map((w, i) => `<span class="${i === activeIdx ? "w-active" : "w-inactive"}">${w}</span>`)
    .join("");
}
wordCues.forEach(c => tl.call(() => setWords(c.words, c.active), null, c.t));

const scenes = [
  { id: "#s1_hook", start: 0.00, mid: 4.04, end: 8.48 },
  { id: "#s2_1927", start: 8.48, mid: 13.52, end: 18.18 },
  { id: "#s3_onthel", start: 18.18, mid: 21.60, end: 25.56 },
  { id: "#s4_kapal_api", start: 25.56, mid: 27.32, end: 32.56 },
  { id: "#s5_irony", start: 32.56, mid: 40.00, end: 44.24 },
  { id: "#s6_global", start: 44.24, mid: 49.46, end: 53.70 },
  { id: "#s7_legacy", start: 53.70, mid: 56.28, end: 59.50 },
];

scenes.forEach((sc, idx) => {
  const el = document.querySelector(sc.id);
  const strip = el.querySelector(".torn-headline-strip");
  const primary = el.querySelector(".full-band-plate, .hero-portrait-tall, .band-top-plate");
  const secondary = el.querySelectorAll(".waves-band, .top-right-manuscript, .bottom-full-plate, .bottom-left-hero, .bottom-left-plate, .bottom-right-plate, .bottom-center-cup, .band-mid-ledger, .band-bottom-plate");
  const tags = el.querySelectorAll(".torn-label, .red-stamp");

  tl.set(el, { autoAlpha: 1 }, sc.start);
  if (idx > 0) tl.fromTo(el, { x: 160 }, { x: 0, duration: 0.45 }, sc.start);
  if (strip) tl.fromTo(strip, { y: -36, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "back.out(1.3)" }, sc.start);
  if (primary) {
    tl.fromTo(primary, { y: 50, opacity: 0, scale: 0.94 }, { y: 0, opacity: 1, scale: 1, duration: 0.6 }, sc.start + 0.08);
    tl.to(primary, { scale: 1.04, duration: 2.2, ease: "sine.inOut" }, sc.mid - 0.5);
  }
  if (secondary.length) {
    tl.fromTo(secondary, { y: 65, opacity: 0, scale: 0.92 }, { y: 0, opacity: 1, scale: 1, duration: 0.55, stagger: 0.35, ease: "back.out(1.2)" }, sc.start + 0.35);
  }
  if (tags.length) {
    tl.fromTo(tags, { scale: 1.2, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, stagger: 0.25, ease: "back.out(1.6)" }, sc.mid);
  }
  if (idx < scenes.length - 1) {
    tl.to(el, { x: -160, autoAlpha: 0, duration: 0.3, ease: "power2.in" }, sc.end - 0.28);
  }
});
