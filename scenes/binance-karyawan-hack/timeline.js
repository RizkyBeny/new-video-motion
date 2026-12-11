(() => {
  const DUR = 109.61;
  window.__TOTAL_DUR = DUR;

  const figs = Array.from(document.querySelectorAll('.fig'));
  function showOnly(id) {
    figs.forEach(f => {
      const on = f.id === id;
      f.classList.toggle('active', on);
      f.style.visibility = on ? 'visible' : 'hidden';
    });
  }

  // helper: build a fig timeline with enter/exit
  function figWindow(id, start, end, build) {
    const tl = gsap.timeline({ defaults: { ease: 'power2.out' } });
    const el = document.getElementById(id);
    const dur = end - start;
    tl.set(el, { autoAlpha: 0 }, 0);
    tl.call(() => showOnly(id), null, 0);
    tl.to(el, { autoAlpha: 1, duration: 0.35 }, 0.01);
    build(tl, dur);
    tl.to(el, { autoAlpha: 0, duration: 0.35 }, Math.max(0.35, dur - 0.35));
    return { tl, start };
  }

  const master = gsap.timeline({ paused: true });

  // FIG 1: 0 - 11.18
  master.add(figWindow('fig1', 0, 11.2, (tl, d) => {
    tl.from('#fig1 .kicker', { y: 30, opacity: 0, duration: 0.5 }, 0.1);
    tl.from('#fig1 .label', { y: 20, opacity: 0, duration: 0.4 }, 0.3);
    tl.from('#fig1-num', { y: 60, opacity: 0, duration: 0.7, ease: 'power3.out' }, 0.5);
    tl.from('#fig1-rule', { scaleX: 0, duration: 0.6, ease: 'power2.inOut' }, 1.1);
    tl.from('#fig1-line', { y: 40, opacity: 0, duration: 0.6 }, 1.4);
    tl.from('#fig1-photo', { x: 120, opacity: 0, rotation: 8, duration: 0.8 }, 0.6);
    tl.from('#fig1-photo2', { x: 80, opacity: 0, rotation: -10, duration: 0.7 }, 1.4);
    tl.from('#fig1-logo', { y: 30, opacity: 0, duration: 0.5 }, 1.2);
    // second beat: "bukan laptopnya..."
    tl.from('#fig1-sub', { y: 30, opacity: 0, duration: 0.6 }, 5.2);
    tl.to('#fig1-stamp', { opacity: 1, scale: 1, duration: 0.35, ease: 'back.out(1.6)' }, 8.2);
    tl.fromTo('#fig1-stamp', { scale: 1.6 }, { scale: 1, duration: 0.35, ease: 'back.out(1.6)' }, 8.2);
  }).tl, 0);

  // FIG 2: 11.2 - 24.6
  master.add(figWindow('fig2', 11.2, 24.6, (tl) => {
    tl.from('#fig2 .kicker', { y: 30, opacity: 0, duration: 0.5 }, 0.1);
    tl.from('#fig2-title', { y: 50, opacity: 0, duration: 0.7 }, 0.3);
    tl.from('#fig2-photo', { x: 100, opacity: 0, rotation: 10, duration: 0.7 }, 0.6);
    tl.from('#node1', { x: -60, opacity: 0, duration: 0.6 }, 1.4);
    tl.from('#arr1', { opacity: 0, scaleY: 0, transformOrigin: 'top center', duration: 0.35 }, 3.2);
    tl.from('#node2', { x: -60, opacity: 0, duration: 0.6 }, 3.6);
    tl.from('#arr2', { opacity: 0, scaleY: 0, transformOrigin: 'top center', duration: 0.35 }, 6.0);
    tl.from('#node3', { x: -60, opacity: 0, duration: 0.6 }, 6.5);
    tl.fromTo('#node3 .node-box', { boxShadow: '0 0 0 rgba(217,58,43,0)' },
      { boxShadow: '0 0 0 10px rgba(217,58,43,0.12)', duration: 0.5, yoyo: true, repeat: 1 }, 7.5);
  }).tl, 11.2);

  // FIG 3: 24.6 - 37.3
  master.add(figWindow('fig3', 24.6, 37.3, (tl) => {
    tl.from('#fig3 .kicker', { y: 30, opacity: 0, duration: 0.5 }, 0.1);
    tl.from('#fig3-title', { y: 50, opacity: 0, duration: 0.7 }, 0.3);
    tl.from('#card-key', { y: 60, opacity: 0, duration: 0.6 }, 2.0);
    tl.from('#card-signer', { y: 60, opacity: 0, duration: 0.6 }, 5.5);
    tl.from('#card-signer .status', { scale: 1.4, opacity: 0, duration: 0.35, ease: 'back.out(1.6)' }, 7.0);
  }).tl, 24.6);

  // FIG 4: 37.3 - 43.2
  master.add(figWindow('fig4', 37.3, 43.2, (tl) => {
    tl.from('#fig4 .kicker', { y: 30, opacity: 0, duration: 0.4 }, 0.1);
    tl.from('#fig4-title', { y: 50, opacity: 0, duration: 0.6 }, 0.2);
    tl.from('#a1', { x: -40, opacity: 0, duration: 0.5 }, 0.8);
    tl.from('.equals', { scale: 0.5, opacity: 0, duration: 0.4 }, 1.4);
    tl.from('#a2', { x: 40, opacity: 0, duration: 0.5 }, 1.6);
  }).tl, 37.3);

  // FIG 5: 43.2 - 56.7
  master.add(figWindow('fig5', 43.2, 56.7, (tl) => {
    tl.from('#fig5 .kicker', { y: 30, opacity: 0, duration: 0.5 }, 0.1);
    tl.from('#fig5-title', { y: 50, opacity: 0, duration: 0.7 }, 0.3);
    tl.from('#fig5-sub', { y: 20, opacity: 0, duration: 0.5 }, 3.0);
    tl.from('#fig5-photo', { x: 100, opacity: 0, rotation: -8, duration: 0.7 }, 0.8);
    tl.from('#wallet-card', { y: 60, opacity: 0, duration: 0.6 }, 4.0);
    tl.from('#amt-num', { scale: 0.7, opacity: 0, duration: 0.6, ease: 'back.out(1.4)' }, 5.0);
    tl.fromTo('#bar-fill', { width: '100%' }, { width: '2%', duration: 2.2, ease: 'power2.in' }, 8.5);
    tl.from('#drain-text', { y: 20, opacity: 0, duration: 0.5 }, 9.0);
    tl.to('#bar-pct', { duration: 2.2, ease: 'power2.in',
      onUpdate: function() { const v = Math.round(100 - 98 * this.progress()); document.getElementById('bar-pct').textContent = v + '%'; }
    }, 8.5);
  }).tl, 43.2);

  // FIG 6: 56.7 - 71.7
  master.add(figWindow('fig6', 56.7, 71.7, (tl) => {
    tl.from('#fig6 .kicker', { y: 30, opacity: 0, duration: 0.5 }, 0.1);
    tl.from('#fig6-title', { y: 50, opacity: 0, duration: 0.7 }, 0.3);
    tl.from('#tl1', { x: -40, opacity: 0, duration: 0.6 }, 1.0);
    tl.from('#tl2', { x: -40, opacity: 0, duration: 0.6 }, 4.5);
    tl.from('#tl3', { x: -40, opacity: 0, duration: 0.6 }, 9.5);
    tl.from('#fig6-note', { y: 30, opacity: 0, duration: 0.6 }, 11.5);
  }).tl, 56.7);

  // FIG 7: 71.7 - 95.7
  master.add(figWindow('fig7', 71.7, 95.7, (tl) => {
    tl.from('#fig7 .kicker', { y: 30, opacity: 0, duration: 0.5 }, 0.1);
    tl.from('#fig7-title', { y: 50, opacity: 0, duration: 0.7 }, 0.3);
    tl.from('#quote-card', { y: 50, opacity: 0, duration: 0.7 }, 1.5);
    tl.from('#pat1', { y: 50, opacity: 0, duration: 0.6 }, 12.0);
    tl.from('#pat2', { y: 50, opacity: 0, duration: 0.6 }, 14.5);
    tl.from('#same-line', { y: 20, opacity: 0, duration: 0.6 }, 18.0);
  }).tl, 71.7);

  // FIG 8: 95.7 - 109.7
  master.add(figWindow('fig8', 95.7, 109.7, (tl) => {
    tl.from('#fig8 .kicker', { y: 30, opacity: 0, duration: 0.5 }, 0.1);
    tl.from('#fig8-q1', { y: 50, opacity: 0, duration: 0.7 }, 0.4);
    tl.from('#fig8-sub', { y: 30, opacity: 0, duration: 0.6 }, 3.0);
    tl.from('#fig8-final', { y: 60, opacity: 0, duration: 0.8 }, 7.0);
  }).tl, 95.7);

  // initial state
  showOnly('fig1');
  master.progress(0);

  window.__seek = (t) => {
    const clamped = Math.max(0, Math.min(DUR, t));
    master.pause();
    master.seek(clamped);
  };
  window.__playFrom = (t) => {
    master.pause();
    master.seek(Math.max(0, Math.min(DUR, t)));
    master.play();
  };
})();
