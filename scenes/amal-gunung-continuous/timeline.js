const world = document.getElementById('world');
const subtitle = document.getElementById('subtitle-pill');
const voice = document.getElementById('voice');
const tl = gsap.timeline({paused:true});
const panel = document.querySelectorAll('.panel');
const starts = [0,4.12,16.48,26.1,36.56,44.82,52.62];

// One continuous editorial world: the camera follows the narrative left-to-right.
for (let i=1; i<starts.length; i++) {
  tl.to(world,{x:-1200*i,duration:.85,ease:'power2.inOut'},starts[i]-.35);
  tl.to('.narrative-thread span',{x:1200*i,duration:.85,ease:'power2.inOut'},starts[i]-.35);
}
tl.fromTo('.cover-tape',{rotation:-3.5,scale:1.06},{rotation:-1.5,scale:1,duration:.45,ease:'back.out(1.7)'},.05);
tl.fromTo('.underbar',{scaleX:0},{scaleX:1,duration:.45,ease:'power3.out'},.25);
tl.to('.cover-unit:first-child',{scale:1.11,y:-12,duration:.55,ease:'sine.inOut'},.9);
tl.to('.operator',{scale:1.22,duration:.25,yoyo:true,repeat:1,ease:'power2.out'},1.8);
tl.to('.cover-unit:last-child',{scale:1.12,y:-12,duration:.55,ease:'sine.inOut'},2.4);

panel.forEach((p,i)=>{
  if (!i) return;
  const t=starts[i];
  const tag=p.querySelector('.tag');
  const image=p.querySelector('.big-icon, .mountains');
  const note=p.querySelector('.statement, .note-card, .arrowline');
  const label=p.querySelector('.source, .labels-pair');
  tl.from(tag,{y:30,scale:.92,opacity:0,duration:.55,ease:'power3.out'},t);
  tl.from(image,{y:55,scale:.84,opacity:0,duration:.7,ease:'power3.out'},t+.2);
  if(note) tl.from(note,{y:30,opacity:0,duration:.5,ease:'power3.out'},t+1.1);
  if(label) tl.from(label,{y:15,opacity:0,duration:.45,ease:'power3.out'},t+1.7);
  tl.to(image,{y:-26,rotation:i%2?1.7:-1.7,scale:1.04,duration:Math.max(1, (starts[i+1]||60.37)-t-1),ease:'sine.inOut'},t+.8);
});
tl.from('.mountain-small',{scale:.1,opacity:0,duration:.65,ease:'back.out(1.3)'},9.8);
tl.from('.dust i',{y:65,scale:0,opacity:0,stagger:.1,duration:.55,ease:'power2.out'},13.7);
tl.to('.dust i',{y:-100,x:45,opacity:.12,stagger:.05,duration:2,ease:'sine.out'},14.4);
tl.from('.ruleline',{scaleX:0,duration:.8,ease:'power2.out'},23.2);
tl.from(panel[2].querySelectorAll('.sticker'),{scale:.3,y:30,opacity:0,stagger:1.3,duration:.45,ease:'back.out(1.5)'},20.2);
tl.from(panel[3].querySelectorAll('.sticker'),{scale:.3,y:30,opacity:0,stagger:1.4,duration:.45,ease:'back.out(1.5)'},28.4);
tl.from(panel[5].querySelectorAll('.sticker'),{scale:.3,y:30,opacity:0,stagger:.9,duration:.45,ease:'back.out(1.5)'},46.5);
tl.from('.deed-labels span',{y:25,opacity:0,stagger:.22,duration:.35,ease:'power3.out'},28.4);
tl.from(panel[4].querySelectorAll('.labels-pair span'),{scale:.8,opacity:0,stagger:.3,duration:.4,ease:'back.out(1.4)'},39.5);
tl.from(panel[6].querySelectorAll('.labels-pair span'),{y:20,opacity:0,stagger:.2,duration:.4,ease:'power2.out'},54.3);

function renderSubtitleAt(t){
  let current=WORD_CUES[0];
  for(const cue of WORD_CUES){if(cue.t<=t)current=cue;else break;}
  subtitle.innerHTML=current.words.map((w,i)=>`<span class="${i<=current.active?'w-spoken':'w-upcoming'}">${w}</span>`).join(' ');
}
window.__seek=(sec)=>{tl.seek(sec,false);renderSubtitleAt(sec)};
function fitStage(){const s=Math.min(innerWidth/1080,innerHeight/1920);document.getElementById('stage').style.transform=`translate(-50%,-50%) scale(${s})`}
addEventListener('resize',fitStage);fitStage();window.__seek(0);
let frame=0;
function tick(){if(voice.paused)return;window.__seek(voice.currentTime);frame=requestAnimationFrame(tick)}
voice.addEventListener('play',()=>{cancelAnimationFrame(frame);tick()});
voice.addEventListener('ended',()=>window.__seek(0));
function toggle(){if(voice.paused)voice.play().catch(()=>{});else voice.pause()}
document.addEventListener('click',toggle);
document.addEventListener('keydown',e=>{if(e.code==='Space'){e.preventDefault();toggle()}});
