(() => {
  const S = window.SEGMENTS || [];
  const DUR = S.length ? S[S.length - 1].end : 100;
  window.__TOTAL_DUR = DUR;
  const stage = document.getElementById('stage');
  const IMG = '../../../assets/projects/binance-karyawan-hack/img/';
  const total = S.length;

  const nodes = S.map((s, i) => {
    const sc = document.createElement('section');
    sc.className = 'scene';
    sc.innerHTML = `
      <div class="poster-wrap">
        <img class="poster" src="${IMG}${s.img}" alt="">
        <div class="poster-scrim"></div>
        <div class="poster-grain"></div>
      </div>
      <div class="strip" style="background:${s.strip}">
        <span class="mk"></span><span>${s.kicker || 'BINANCE'}</span>
        <span class="pg">${String(i + 1).padStart(2, '0')} / ${total}</span>
      </div>
      <div class="copy">
        <div class="kicker"><span class="bar"></span><span>${s.eyebrow || 'REKONSTRUKSI'}</span></div>
        <div class="h">${s.h || ''}</div>
        ${s.sub ? `<div class="sub">${s.sub}</div>` : ''}
      </div>
      ${s.body ? `<div class="body">${s.body}</div>` : ''}
      ${s.lt ? `<div class="lower"><div class="redline"></div>
        <div class="lrow"><div class="lt">${s.lt}</div><div class="ls">${s.ls || ''}</div></div>
        <div class="lsub">${s.lsub || ''}</div></div>` : ''}
    `;
    stage.appendChild(sc);
    return sc;
  });

  const master = gsap.timeline({ paused: true });
  S.forEach((s, i) => {
    const sc = nodes[i];
    const dur = s.end - s.start;
    const poster = sc.querySelector('.poster');
    const h = sc.querySelector('.h');
    const sub = sc.querySelector('.sub');
    const body = sc.querySelector('.body');
    const strip = sc.querySelector('.strip');
    const lower = sc.querySelector('.lower');

    master.set(sc, { visibility: 'visible' }, s.start)
      .fromTo(sc, { opacity: 0 }, { opacity: 1, duration: 0.22, ease: 'none' }, s.start)
      .to(sc, { opacity: 0, duration: 0.22, ease: 'none' }, Math.max(s.start + 0.23, s.end - 0.22));

    // slow push-in on the poster (Ken Burns), matched to segment length
    master.fromTo(poster, { scale: 1.02, y: 0 },
      { scale: 1.10, y: -14, duration: dur + 0.4, ease: 'none' }, s.start);
    // strip drops in
    master.from(strip, { y: -60, opacity: 0, duration: 0.34, ease: 'power2.out' }, s.start);
    // headline rise
    if (h) master.from(h, { y: 46, opacity: 0, duration: 0.5, ease: 'power3.out' }, s.start + 0.12);
    if (sub) master.from(sub, { y: 26, opacity: 0, duration: 0.45, ease: 'power2.out' }, s.start + 0.34);
    if (body) master.from(body, { y: 22, opacity: 0, duration: 0.45 }, s.start + 0.42);
    if (lower) master.from(lower, { y: 90, duration: 0.45, ease: 'power2.out' }, s.start + 0.06);
  });

  master.progress(0);
  window.__seek = (t) => { master.pause(); master.seek(Math.max(0, Math.min(DUR, t))); };
  window.__play = () => { master.pause(); master.seek(0); master.play(); };
})();
