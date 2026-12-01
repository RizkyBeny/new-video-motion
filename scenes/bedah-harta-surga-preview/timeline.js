// Four design samples at narrative anchor times. This is not the final animation.
const samples=[{id:'#cover',t:0},{id:'#hadith',t:10.5},{id:'#context',t:23},{id:'#close',t:43.7}];
window.__seek=(t)=>{
  const current=[...samples].reverse().find(s=>t>=s.t)||samples[0];
  gsap.set('.frame',{autoAlpha:0});
  gsap.set(current.id,{autoAlpha:1});
  gsap.set('#world',{scale:1, x:0, y:0});
};
window.__seek(0);
