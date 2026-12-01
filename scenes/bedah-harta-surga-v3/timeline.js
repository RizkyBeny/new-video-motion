// Camera and one persistent collage world adapted from bang-motion's catalogue starter.
// VO timings are aligned to the observed Whisper timestamps; names are corrected visually.
const tl=gsap.timeline({paused:true});
const camera={x:540,y:960,z:1};
const rig=document.querySelector('#world');
function applyCam(){rig.style.transform=`translate(${540-camera.x*camera.z}px,${960-camera.y*camera.z}px) scale(${camera.z})`;}
const move=(at,x,y,z,dur,ease='power2.inOut')=>tl.to(camera,{x,y,z,duration:dur,ease,onUpdate:applyCam},at);
const fly=(id,t,dx,dy,dur=.65)=>tl.fromTo(id,{autoAlpha:0,x:dx,y:dy,scale:.88,filter:'blur(7px)'},{autoAlpha:1,x:0,y:0,scale:1,filter:'blur(0px)',duration:dur,ease:'power3.out',immediateRender:false},t);
const words=[...document.querySelectorAll('.word')];
for(const w of words){const t=Number(w.dataset.at);tl.fromTo(w,{autoAlpha:0,y:18,filter:'blur(8px)'},{autoAlpha:1,y:0,filter:'blur(0px)',duration:.27,ease:'power3.out',immediateRender:false},t);}
// The cover is legible at frame zero, then the camera looks towards the book.
tl.fromTo('#scale',{rotation:-2},{rotation:1.5,duration:3.5,ease:'sine.inOut',immediateRender:false},0);
tl.fromTo('#coins',{x:0,y:10},{x:35,y:-20,duration:3.6,ease:'sine.inOut',immediateRender:false},0);
move(.4,550,1000,1.06,1.5);move(2.25,570,1030,1.02,1.0);
tl.to('.cover-head',{autoAlpha:0,y:-20,duration:.22,ease:'power2.in'},3.38);
// Camera travels through adjacent spaces; no scene containers are hidden or faded.
move(3.58,1620,960,1,.68);fly('#hourglass',3.65,-45,80);
fly('#stat',9.9,35,20,.55);tl.set('#source1',{autoAlpha:1},10.5);
tl.fromTo('#hourglass',{rotation:-4},{rotation:3,duration:4.5,ease:'sine.inOut',immediateRender:false},5.8);
move(7.8,1655,1010,1.09,1.35);move(10.6,1620,960,1,1.0);
move(11.68,2700,960,1,.68);fly('#pouches',12.35,35,75);fly('#hero3',12.5,-30,45);move(15.2,2730,990,1.04,1.2);move(18.8,2700,960,1,1.0);
move(19.75,3780,960,1,.68);fly('#paper',20.25,-50,35);fly('#magnify',22.5,70,100);fly('#ledger',24.2,-60,60);
move(22.5,3820,1010,1.08,1.2);move(26.3,3780,960,1,1.0);
move(27.4,4860,960,1,.68);fly('#source2',28.0,-50,30);fly('#hero5',28.5,-40,50);fly('#charity',29.6,50,65);
fly('#moving-coin',31.7,-20,10,.3);tl.to('#moving-coin',{x:200,y:-45,scale:.7,duration:1.15,ease:'power1.inOut'},32.0);tl.to('#moving-coin',{autoAlpha:0,duration:.25},33.05);
move(31.5,4900,1030,1.1,1.25);move(33.4,4860,960,1,1.0);
move(34.1,5940,960,1,.68);fly('#hero6',34.5,-30,45);fly('#ledger2',35.3,-50,80);fly('#coins2',37.5,70,50);move(38.5,5960,995,1.04,1.2);move(41.4,5940,960,1,1.0);
move(42.25,7020,960,1,.68);fly('#hand2',42.7,55,40);move(44.0,7030,985,1.03,1.0);
const stage=document.querySelector('#stage');
function fitStage(){const s=Math.min(innerWidth/1080,innerHeight/1920);stage.style.transform=`translate(-50%,-50%) scale(${s})`;}
addEventListener('resize',fitStage);fitStage();
window.__seek=(t)=>{document.body.classList.add('rendering');tl.pause(Math.max(.0001,Math.min(t,46.60)),false);applyCam();};
window.__seek(0);document.body.classList.remove('rendering');
const voice=document.querySelector('#voice');
const play=document.querySelector('#play');
const status=document.querySelector('#preview-status');
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
play.addEventListener('click',()=>{
  if(!voice.paused){tl.pause();voice.pause();play.textContent='Putar preview';play.setAttribute('aria-pressed','false');return;}
  if(voice.currentTime>=46.59){voice.currentTime=0;window.__seek(0);document.body.classList.remove('rendering');}
  voice.play().then(()=>{if(!reduced.matches)tl.play();else status.textContent='Gerak dikurangi; transkrip tersedia di bawah.';play.textContent='Jeda preview';play.setAttribute('aria-pressed','true');}).catch(()=>{status.textContent='Audio tidak dapat diputar. Periksa file VO lalu coba lagi.';});
});
voice.addEventListener('ended',()=>{tl.pause();play.textContent='Putar ulang';play.setAttribute('aria-pressed','false');});
