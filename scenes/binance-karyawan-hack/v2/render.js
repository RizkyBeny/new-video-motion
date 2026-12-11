/* Data-driven scene renderer: builds DOM from window.SEGMENTS, animates with GSAP. */
(() => {
  const stage = document.getElementById('stage');
  const IMG = '../../assets/projects/binance-karyawan-hack/img/';
  const el = (tag, cls, html) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  };
  const img = (file, style, cls = 'ph') => {
    const n = el('img', cls);
    n.src = IMG + file;
    n.style.cssText = style;
    return n;
  };

  function head(s) {
    const h = el('div', 'eyebrow');
    h.innerHTML = `<i></i><span>${s.eyebrow || 'BINANCE'}</span>`
      + (s.page ? `<span class="num">${s.page}</span>` : '');
    return h;
  }

  function tie(s, i, total) {
    const t = el('div', 'tie');
    t.innerHTML = `<span class="dot"></span><span>${s.tie || 'KASUS KEAMANAN KRIPTO'}</span>`
      + `<span class="pg">${String(i + 1).padStart(2, '0')} / ${String(total).padStart(2, '0')}</span>`;
    return t;
  }

  const BUILD = {
    hook(s) {
      const w = el('div', 'pad');
      w.appendChild(head(s));
      const num = el('div', 'kicker-num', s.num || '');
      num.style.cssText = `position:absolute;left:72px;top:${s.numTop || 250}px;font-size:${s.numSize || 300}px`;
      w.appendChild(num);
      const h = el('div', 'disp h2', s.headline || '');
      h.style.cssText = `position:absolute;left:72px;top:${s.headTop || 620}px;width:${s.headW || 560}px;font-size:${s.headSize || 96}px`;
      w.appendChild(h);
      if (s.body) {
        const b = el('div', 'body', s.body);
        b.style.cssText = `position:absolute;left:72px;top:${s.bodyTop || 940}px;width:${s.bodyW || 600}px`;
        w.appendChild(b);
      }
      if (s.img) w.appendChild(img(s.img, `left:${s.imgX || 640}px;top:${s.imgY || 700}px;width:${s.imgW || 380}px;height:${s.imgH || 520}px`, 'ph framed' + (s.color ? '' : ' duo')));
      if (s.img2) w.appendChild(img(s.img2, `left:${s.img2X || 520}px;top:${s.img2Y || 300}px;width:${s.img2W || 300}px;height:${s.img2H || 240}px`, 'ph framed duo'));
      w.appendChild(tie(s));
      s.$els = { num, h };
      return w;
    },

    stat(s) {
      const w = el('div', 'pad');
      w.appendChild(head(s));
      const n = el('div', 'kicker-num', s.num || '');
      n.style.cssText = `position:absolute;left:72px;top:${s.numTop || 320}px;font-size:${s.numSize || 260}px`;
      w.appendChild(n);
      const h = el('div', 'disp h2', s.headline || '');
      h.style.cssText = `position:absolute;left:72px;top:${s.headTop || 700}px;width:${s.headW || 820}px;font-size:${s.headSize || 84}px`;
      w.appendChild(h);
      const b = el('div', 'body', s.body || '');
      b.style.cssText = `position:absolute;left:72px;top:${s.bodyTop || 900}px;width:${s.bodyW || 820}px`;
      w.appendChild(b);
      if (s.img) w.appendChild(img(s.img, `left:${s.imgX || 620}px;top:${s.imgY || 1180}px;width:${s.imgW || 380}px;height:${s.imgH || 300}px`, 'ph framed duo'));
      w.appendChild(tie(s));
      s.$els = { num: n, h };
      return w;
    },

    chain(s) {
      const w = el('div', 'pad');
      w.appendChild(head(s));
      const h = el('div', 'disp h2', s.headline || '');
      h.style.cssText = `position:absolute;left:72px;top:${s.headTop || 210}px;width:${s.headW || 860}px;font-size:${s.headSize || 90}px`;
      w.appendChild(h);
      const c = el('div', 'chain');
      c.style.cssText = `left:72px;top:${s.chainTop || 560}px;width:${s.chainW || 720}px`;
      (s.nodes || []).forEach((n, i) => {
        const row = el('div', 'n');
        if (n.bad) row.style.cssText = 'border-color:var(--red);background:#FBEDEA';
        row.innerHTML = `<div style="flex:0 0 84px;height:84px">${n.icon || ''}</div>`
          + `<div><div class="t"${n.bad ? ' style="color:var(--red)"' : ''}>${n.title}</div>`
          + `<div class="d">${n.desc || ''}</div></div>`;
        c.appendChild(row);
        if (i < s.nodes.length - 1) {
          const a = el('div', 'a', '<svg viewBox="0 0 44 54" fill="none"><path d="M22 2v40M8 32l14 18 14-18" stroke="#141413" stroke-width="5" stroke-linecap="round"/></svg>');
          c.appendChild(a);
        }
      });
      w.appendChild(c);
      if (s.img) w.appendChild(img(s.img, `left:${s.imgX || 760}px;top:${s.imgY || 700}px;width:${s.imgW || 250}px;height:${s.imgH || 420}px`, 'ph framed duo'));
      w.appendChild(tie(s));
      s.$els = { h };
      return w;
    },

    split(s) {
      const w = el('div', 'pad');
      w.appendChild(head(s));
      const h = el('div', 'disp h2', s.headline || '');
      h.style.cssText = `position:absolute;left:72px;top:${s.headTop || 200}px;width:${s.headW || 900}px;font-size:${s.headSize || 88}px`;
      w.appendChild(h);
      const left = el('div', 'card');
      left.style.cssText = `position:absolute;left:72px;top:${s.cardTop || 560}px;width:${s.cardW || 440}px;height:${s.cardH || 420}px`;
      left.innerHTML = `${s.left.tag ? `<div class="tag ok">${s.left.tag}</div>` : ''}<div class="disp h3">${s.left.title}</div><div class="body" style="font-size:27px;margin-top:16px">${s.left.body || ''}</div>`;
      w.appendChild(left);
      const right = el('div', 'card');
      right.style.cssText = `position:absolute;left:${s.card2X || 552}px;top:${s.cardTop || 560}px;width:${s.cardW || 440}px;height:${s.cardH || 420}px;border-color:var(--red);background:#FBEDEA`;
      right.innerHTML = `${s.right.tag ? `<div class="tag bad">${s.right.tag}</div>` : ''}<div class="disp h3" style="color:var(--red)">${s.right.title}</div><div class="body" style="font-size:27px;margin-top:16px">${s.right.body || ''}</div>`;
      w.appendChild(right);
      if (s.img) w.appendChild(img(s.img, `left:${s.imgX || 700}px;top:${s.imgY || 1080}px;width:${s.imgW || 300}px;height:${s.imgH || 260}px`, 'ph framed duo'));
      w.appendChild(tie(s));
      s.$els = { h };
      return w;
    },

    timeline(s) {
      const w = el('div', 'pad');
      w.appendChild(head(s));
      const h = el('div', 'disp h2', s.headline || '');
      h.style.cssText = `position:absolute;left:72px;top:${s.headTop || 200}px;width:${s.headW || 880}px;font-size:${s.headSize || 86}px`;
      w.appendChild(h);
      const tl = el('div', 'tl');
      tl.style.cssText = `left:72px;top:${s.tlTop || 560}px;width:${s.tlW || 800}px`;
      const rail = el('div', 'rail');
      tl.appendChild(rail);
      (s.items || []).forEach(it => {
        const row = el('div', 'it' + (it.hot ? ' hot' : ''));
        row.innerHTML = `<div class="d"></div><div class="tt${it.hot ? ' red' : ''}">${it.time}</div>`
          + `<div class="tx">${it.text || ''}</div>`;
        tl.appendChild(row);
      });
      w.appendChild(tl);
      if (s.note) {
        const n = el('div', 'card');
        n.style.cssText = `position:absolute;left:72px;top:${s.noteTop || 1430}px;width:936px;border-color:var(--red);background:#FBEDEA;font-size:28px;line-height:1.45;font-weight:600;color:#7D1A0E`;
        n.textContent = s.note;
        w.appendChild(n);
      }
      w.appendChild(tie(s));
      s.$els = { h };
      return w;
    },

    quote(s) {
      const w = el('div', 'pad');
      w.appendChild(head(s));
      const h = el('div', 'disp h2', s.headline || '');
      h.style.cssText = `position:absolute;left:72px;top:${s.headTop || 200}px;width:${s.headW || 880}px;font-size:${s.headSize || 88}px`;
      w.appendChild(h);
      const q = el('div', 'quote');
      q.style.cssText = `left:72px;top:${s.qTop || 520}px;width:${s.qW || 900}px`;
      q.innerHTML = `<div class="qm">“</div><div class="qt">${s.quote}</div><div class="qw">${s.who || ''}</div>`;
      w.appendChild(q);
      if (s.img) w.appendChild(img(s.img, `left:${s.imgX || 700}px;top:${s.imgY || 1000}px;width:${s.imgW || 280}px;height:${s.imgH || 340}px`, 'ph framed duo'));
      w.appendChild(tie(s));
      s.$els = { h };
      return w;
    },

    photo(s) {
      const w = el('div', 'pad');
      if (s.img) w.appendChild(img(s.img, `left:0;top:0;width:1080px;height:${s.imgH || 1000}px`, 'ph'));
      if (s.scrim) {
        const sc = el('div');
        sc.style.cssText = `position:absolute;left:0;top:0;width:1080px;height:${s.imgH || 1000}px;background:linear-gradient(180deg,rgba(10,10,10,.15) 0%,rgba(10,10,10,.1) 45%,rgba(10,10,10,.78) 100%)`;
        w.appendChild(sc);
      }
      const h = el('div', 'disp h2', s.headline || '');
      h.style.cssText = `position:absolute;left:72px;top:${s.headTop || 760}px;width:${s.headW || 900}px;font-size:${s.headSize || 92}px;color:${s.headColor || '#FBF9F3'}`;
      w.appendChild(h);
      if (s.body) {
        const b = el('div', 'body', s.body);
        b.style.cssText = `position:absolute;left:72px;top:${s.bodyTop || 1000}px;width:${s.bodyW || 860}px;color:${s.bodyColor || '#EDEAE0'};font-size:30px`;
        w.appendChild(b);
      }
      w.appendChild(head(s));
      w.appendChild(tie(s));
      s.$els = { h };
      return w;
    },

    compare(s) {
      const w = el('div', 'pad');
      w.appendChild(head(s));
      const h = el('div', 'disp h2', s.headline || '');
      h.style.cssText = `position:absolute;left:72px;top:${s.headTop || 190}px;width:${s.headW || 900}px;font-size:${s.headSize || 84}px`;
      w.appendChild(h);
      (s.cards || []).forEach((c, i) => {
        const card = el('div', 'card');
        const top = (s.cardsTop || 520) + i * ((s.cardH || 380) + 40);
        card.style.cssText = `position:absolute;left:72px;top:${top}px;width:${s.cardW || 936}px;height:${s.cardH || 380}px`;
        card.innerHTML = `<div class="disp h3" style="font-size:60px">${c.title}</div><div class="body" style="font-size:27px;margin-top:12px">${c.body || ''}</div>`;
        w.appendChild(card);
      });
      w.appendChild(tie(s));
      s.$els = { h };
      return w;
    },

    closing(s) {
      const w = el('div', 'pad');
      w.appendChild(head(s));
      const h = el('div', 'disp h1', s.headline || '');
      h.style.cssText = `position:absolute;left:72px;top:${s.headTop || 250}px;width:${s.headW || 940}px;font-size:${s.headSize || 104}px`;
      w.appendChild(h);
      const b = el('div', 'block');
      b.style.cssText = `left:72px;top:${s.blockTop || 900}px;width:936px`;
      b.innerHTML = `<div class="bq">${s.blockQuote || ''}</div><div class="bs">${s.blockSub || ''}</div>`;
      w.appendChild(b);
      w.appendChild(tie(s));
      s.$els = { h };
      return w;
    },
  };

  const SEGMENTS = window.SEGMENTS || [];
  const DUR = SEGMENTS.length ? SEGMENTS[SEGMENTS.length - 1].end : 100;
  window.__TOTAL_DUR = DUR;
  stage.classList.add('grain');

  const master = gsap.timeline({ paused: true });

  SEGMENTS.forEach((s, i) => {
    const build = BUILD[s.type] || BUILD.stat;
    const node = build(s);
    node.classList.add('scene');
    node.id = 'sc' + i;
    stage.appendChild(node);

    const start = s.start;
    const end = s.end;
    const dur = end - start;
    master.set(node, { visibility: 'visible' }, start)
      .fromTo(node, { opacity: 0 }, { opacity: 1, duration: 0.28, ease: 'none' }, start)
      .to(node, { opacity: 0, duration: 0.28, ease: 'none' }, Math.max(start + 0.29, end - 0.28));

    // cheap intro motion per element class
    const kick = node.querySelector('.eyebrow');
    if (kick) master.from(kick, { y: 24, opacity: 0, duration: 0.4 }, start + 0.05);
    const bigNum = node.querySelector('.kicker-num');
    if (bigNum) master.from(bigNum, { scale: 0.86, opacity: 0, transformOrigin: 'left bottom', duration: 0.5, ease: 'power3.out' }, start + 0.12);
    const heads = node.querySelectorAll('.disp');
    heads.forEach((hEl, k) => master.from(hEl, { y: 40, opacity: 0, duration: 0.45, ease: 'power2.out' }, start + 0.18 + k * 0.06));
    const bodies = node.querySelectorAll('.body');
    bodies.forEach((bEl, k) => master.from(bEl, { y: 20, opacity: 0, duration: 0.4 }, start + 0.4 + k * 0.05));
    const cards = node.querySelectorAll('.card');
    cards.forEach((cEl, k) => master.from(cEl, { y: 40, opacity: 0, duration: 0.45 }, start + 0.3 + k * 0.12));
    const items = node.querySelectorAll('.it');
    items.forEach((it, k) => master.from(it, { x: -30, opacity: 0, duration: 0.4 }, start + 0.5 + k * (s.itemGap || 1.4)));
    const nodes = node.querySelectorAll('.chain .n');
    nodes.forEach((nEl, k) => master.from(nEl, { x: -40, opacity: 0, duration: 0.4 }, start + 0.45 + k * 1.1));
    const photos = node.querySelectorAll('img.ph');
    photos.forEach((pEl, k) => master.from(pEl, { x: 60, opacity: 0, duration: 0.6, ease: 'power2.out' }, start + 0.15 + k * 0.1));
    if (s.hold) master.to({}, { duration: s.hold }, start + dur - s.hold - 0.3);
  });

  master.progress(0);
  window.__seek = (t) => { master.pause(); master.seek(Math.max(0, Math.min(DUR, t))); };
  window.__play = () => { master.pause(); master.seek(0); master.play(); };
})();
