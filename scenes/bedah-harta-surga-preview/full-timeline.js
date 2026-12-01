// Absolute timings follow the provisional Whisper alignment for the 46.61 s voiceover.
const beats=[
  {id:'#cover',start:0,end:3.96},
  {id:'#hadith',start:3.96,end:12.04},
  {id:'#assumption',start:12.04,end:20.12},
  {id:'#context',start:20.12,end:27.74},
  {id:'#giving',start:27.74,end:34.46},
  {id:'#trust',start:34.46,end:42.62},
  {id:'#close',start:42.62,end:46.61}
];
const tl=gsap.timeline({paused:true});
gsap.set('.frame',{autoAlpha:0});
for(const [i,b] of beats.entries()){
  const el=document.querySelector(b.id);
  const content=el.querySelectorAll('h2,.asset,.years,.quote-card,.question,.false-label,.giving-card,.trust-word,.comparison,.source');
  if(i===0){
    tl.set(el,{autoAlpha:1},0);
  }else{
    tl.set(el,{autoAlpha:1},b.start);
    tl.fromTo(content,{autoAlpha:0,y:22,filter:'blur(5px)'},{autoAlpha:1,y:0,filter:'blur(0px)',duration:.42,stagger:.12,ease:'power3.out',immediateRender:false},b.start);
  }
  tl.fromTo(el,{scale:1},{scale:1.025,duration:b.end-b.start,ease:'none',immediateRender:false},b.start);
  if(i<beats.length-1)tl.set(el,{autoAlpha:0},b.end);
}
window.__seek=(t)=>tl.pause(Math.max(0.0001,Math.min(t,46.60)),false);
window.__seek(0);
