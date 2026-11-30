const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
const capEl = document.getElementById("caption-band");

const wordCues = [
  {"t": 0.0, "words": ["Kenapa", "kopi", "legendaris"], "active": 0},
  {"t": 0.74, "words": ["Kenapa", "kopi", "legendaris"], "active": 1},
  {"t": 1.06, "words": ["Kenapa", "kopi", "legendaris"], "active": 2},
  {"t": 1.52, "words": ["Indonesia", "pakai", "logo"], "active": 0},
  {"t": 2.18, "words": ["Indonesia", "pakai", "logo"], "active": 1},
  {"t": 3.14, "words": ["Indonesia", "pakai", "logo"], "active": 2},
  {"t": 3.8, "words": ["kapal", "uap", "tahun"], "active": 0},
  {"t": 4.04, "words": ["kapal", "uap", "tahun"], "active": 1},
  {"t": 4.52, "words": ["kapal", "uap", "tahun"], "active": 2},
  {"t": 4.98, "words": ["1927?", "Semua", "berawal"], "active": 0},
  {"t": 8.06, "words": ["1927?", "Semua", "berawal"], "active": 1},
  {"t": 8.48, "words": ["1927?", "Semua", "berawal"], "active": 2},
  {"t": 9.04, "words": ["di", "Pabean,", "Surabaya."], "active": 0},
  {"t": 9.16, "words": ["di", "Pabean,", "Surabaya."], "active": 1},
  {"t": 9.98, "words": ["di", "Pabean,", "Surabaya."], "active": 2},
  {"t": 11.78, "words": ["Tiga", "bersaudara", "mendirikan"], "active": 0},
  {"t": 12.06, "words": ["Tiga", "bersaudara", "mendirikan"], "active": 1},
  {"t": 12.66, "words": ["Tiga", "bersaudara", "mendirikan"], "active": 2},
  {"t": 13.16, "words": ["pabrik", "kopi", "sederhana,"], "active": 0},
  {"t": 13.52, "words": ["pabrik", "kopi", "sederhana,"], "active": 1},
  {"t": 13.78, "words": ["pabrik", "kopi", "sederhana,"], "active": 2},
  {"t": 14.92, "words": ["bernama", "Hap", "Hoo"], "active": 0},
  {"t": 15.36, "words": ["bernama", "Hap", "Hoo"], "active": 1},
  {"t": 15.98, "words": ["bernama", "Hap", "Hoo"], "active": 2},
  {"t": 17.58, "words": ["Tjan.", "Kopinya", "dijajakan"], "active": 0},
  {"t": 18.18, "words": ["Tjan.", "Kopinya", "dijajakan"], "active": 1},
  {"t": 18.74, "words": ["keliling", "kampung", "dan"], "active": 0},
  {"t": 19.04, "words": ["keliling", "kampung", "dan"], "active": 1},
  {"t": 19.56, "words": ["keliling", "kampung", "dan"], "active": 2},
  {"t": 19.72, "words": ["Pelabuhan", "Tanjung", "Perak"], "active": 0},
  {"t": 20.22, "words": ["Pelabuhan", "Tanjung", "Perak"], "active": 1},
  {"t": 20.52, "words": ["Pelabuhan", "Tanjung", "Perak"], "active": 2},
  {"t": 20.86, "words": ["dengan", "sepeda", "onthel,"], "active": 0},
  {"t": 21.2, "words": ["dengan", "sepeda", "onthel,"], "active": 1},
  {"t": 21.6, "words": ["dengan", "sepeda", "onthel,"], "active": 2},
  {"t": 22.46, "words": ["menyapa", "para", "pelaut."], "active": 0},
  {"t": 22.86, "words": ["menyapa", "para", "pelaut."], "active": 1},
  {"t": 23.06, "words": ["menyapa", "para", "pelaut."], "active": 2},
  {"t": 24.4, "words": ["Melihat", "kapal", "uap"], "active": 0},
  {"t": 25.02, "words": ["Melihat", "kapal", "uap"], "active": 1},
  {"t": 25.36, "words": ["Melihat", "kapal", "uap"], "active": 2},
  {"t": 25.56, "words": ["megah", "yang", "jadi"], "active": 0},
  {"t": 25.92, "words": ["megah", "yang", "jadi"], "active": 1},
  {"t": 26.18, "words": ["megah", "yang", "jadi"], "active": 2},
  {"t": 26.38, "words": ["simbol", "harapan", "dan"], "active": 0},
  {"t": 26.66, "words": ["simbol", "harapan", "dan"], "active": 1},
  {"t": 27.1, "words": ["simbol", "harapan", "dan"], "active": 2},
  {"t": 27.32, "words": ["kemajuan,", "Soedomo", "memilih"], "active": 0},
  {"t": 28.8, "words": ["kemajuan,", "Soedomo", "memilih"], "active": 1},
  {"t": 29.34, "words": ["kemajuan,", "Soedomo", "memilih"], "active": 2},
  {"t": 29.78, "words": ["Kapal", "Api", "sebagai"], "active": 0},
  {"t": 30.08, "words": ["Kapal", "Api", "sebagai"], "active": 1},
  {"t": 30.52, "words": ["Kapal", "Api", "sebagai"], "active": 2},
  {"t": 30.96, "words": ["identitas", "baru.", "Uniknya,"], "active": 0},
  {"t": 31.54, "words": ["identitas", "baru.", "Uniknya,"], "active": 1},
  {"t": 32.56, "words": ["identitas", "baru.", "Uniknya,"], "active": 2},
  {"t": 33.76, "words": ["pabrik", "induknya", "justru"], "active": 0},
  {"t": 33.98, "words": ["pabrik", "induknya", "justru"], "active": 1},
  {"t": 34.48, "words": ["pabrik", "induknya", "justru"], "active": 2},
  {"t": 34.84, "words": ["bangkrut", "di", "tahun"], "active": 0},
  {"t": 35.26, "words": ["bangkrut", "di", "tahun"], "active": 1},
  {"t": 35.46, "words": ["bangkrut", "di", "tahun"], "active": 2},
  {"t": 35.7, "words": ["1980.", "Tapi", "Kapal"], "active": 0},
  {"t": 38.16, "words": ["1980.", "Tapi", "Kapal"], "active": 1},
  {"t": 39.04, "words": ["1980.", "Tapi", "Kapal"], "active": 2},
  {"t": 39.52, "words": ["Api", "malah", "melesat,"], "active": 0},
  {"t": 39.8, "words": ["Api", "malah", "melesat,"], "active": 1},
  {"t": 40.0, "words": ["Api", "malah", "melesat,"], "active": 2},
  {"t": 40.82, "words": ["lewat", "inovasi", "kemasan."], "active": 0},
  {"t": 41.06, "words": ["lewat", "inovasi", "kemasan."], "active": 1},
  {"t": 41.56, "words": ["lewat", "inovasi", "kemasan."], "active": 2},
  {"t": 43.48, "words": ["Dari", "pelabuhan", "kecil,"], "active": 0},
  {"t": 43.84, "words": ["Dari", "pelabuhan", "kecil,"], "active": 1},
  {"t": 44.24, "words": ["Dari", "pelabuhan", "kecil,"], "active": 2},
  {"t": 45.02, "words": ["tahun", "1985,", "mereka"], "active": 0},
  {"t": 45.2, "words": ["tahun", "1985,", "mereka"], "active": 1},
  {"t": 47.58, "words": ["tahun", "1985,", "mereka"], "active": 2},
  {"t": 47.82, "words": ["menembus", "Arab", "Saudi,"], "active": 0},
  {"t": 48.3, "words": ["menembus", "Arab", "Saudi,"], "active": 1},
  {"t": 48.58, "words": ["menembus", "Arab", "Saudi,"], "active": 2},
  {"t": 49.46, "words": ["lalu", "Hong", "Kong,"], "active": 0},
  {"t": 49.66, "words": ["lalu", "Hong", "Kong,"], "active": 1},
  {"t": 49.86, "words": ["lalu", "Hong", "Kong,"], "active": 2},
  {"t": 50.54, "words": ["Malaysia,", "hingga", "Taiwan."], "active": 0},
  {"t": 51.34, "words": ["Malaysia,", "hingga", "Taiwan."], "active": 1},
  {"t": 51.58, "words": ["Malaysia,", "hingga", "Taiwan."], "active": 2},
  {"t": 52.86, "words": ["Dari", "satu", "sepeda"], "active": 0},
  {"t": 53.7, "words": ["Dari", "satu", "sepeda"], "active": 1},
  {"t": 54.04, "words": ["Dari", "satu", "sepeda"], "active": 2},
  {"t": 54.36, "words": ["onthel,", "lahir", "rasa"], "active": 0},
  {"t": 55.22, "words": ["onthel,", "lahir", "rasa"], "active": 1},
  {"t": 55.44, "words": ["onthel,", "lahir", "rasa"], "active": 2},
  {"t": 55.66, "words": ["yang", "bertahan", "hampir"], "active": 0},
  {"t": 55.84, "words": ["yang", "bertahan", "hampir"], "active": 1},
  {"t": 56.28, "words": ["yang", "bertahan", "hampir"], "active": 2},
  {"t": 56.76, "words": ["seabad.", "Kopi", "favoritmu"], "active": 0},
  {"t": 58.02, "words": ["seabad.", "Kopi", "favoritmu"], "active": 1},
  {"t": 58.34, "words": ["seabad.", "Kopi", "favoritmu"], "active": 2},
  {"t": 58.84, "words": ["yang", "mana?"], "active": 0},
  {"t": 58.94, "words": ["yang", "mana?"], "active": 1}
];

function renderCaptionAt(t) {
  let current = wordCues[0];
  for (let i = 0; i < wordCues.length; i++) {
    if (wordCues[i].t <= t) current = wordCues[i];
    else break;
  }
  capEl.innerHTML = current.words
    .map((w, i) => `<span class="${i === current.active ? 'w-active' : 'w-inactive'}">${w}</span>`)
    .join("");
}

const scenes = [
  { id: "#act1", start: 0.00, end: 8.48 },
  { id: "#act2", start: 8.48, end: 18.18 },
  { id: "#act3", start: 18.18, end: 25.56 },
  { id: "#act4", start: 25.56, end: 32.56 },
  { id: "#act5", start: 32.56, end: 44.24 },
  { id: "#act6", start: 44.24, end: 53.70 },
  { id: "#act7", start: 53.70, end: 59.50 },
];

scenes.forEach((sc, idx) => {
  const el = document.querySelector(sc.id);
  const strip = el.querySelector(".torn-headline-strip");
  const imgs = el.querySelectorAll(".plate-frame, .band-img");
  const cards = el.querySelectorAll(".archival-card, .torn-label");

  tl.set(el, { autoAlpha: 1 }, sc.start);
  if (strip) tl.from(strip, { y: -50, opacity: 0, duration: 0.4, ease: "back.out(1.3)" }, sc.start);
  if (imgs.length) tl.from(imgs, { y: 60, opacity: 0, scale: 0.94, duration: 0.55, stagger: 0.25 }, sc.start + 0.1);
  if (cards.length) tl.from(cards, { y: 40, opacity: 0, duration: 0.45, stagger: 0.25 }, sc.start + 0.35);
  if (idx < scenes.length - 1) tl.set(el, { autoAlpha: 0 }, sc.end);
});

window.__seek = (sec) => {
  tl.seek(sec, false);
  renderCaptionAt(sec);
};
window.__seek(0);
