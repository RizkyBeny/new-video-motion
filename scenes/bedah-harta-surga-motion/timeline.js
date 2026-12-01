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
move(.4,560,1050,1.12,1.5);move(2.25,610,1120,1.04,1.2);
// Camera travels through adjacent spaces; no scene containers are hidden or faded.
move(3.45,1620,960,1,1.0);fly('#hourglass',5.1,-45,80);
fly('#stat',9.9,35,20,.55);tl.set('#source1',{autoAlpha:1},10.5);
tl.fromTo('#hourglass',{rotation:-4},{rotation:3,duration:4.5,ease:'sine.inOut',immediateRender:false},5.8);
move(7.8,1655,1010,1.09,1.35);move(10.6,1620,960,1,1.0);
move(11.6,2700,960,1,1.0);fly('#pouches',13.1,35,75);move(15.2,2750,1040,1.08,1.2);move(18.8,2700,960,1,1.0);
move(19.65,3780,960,1,1.05);fly('#paper',20.8,-50,35);fly('#magnify',22.5,70,100);fly('#ledger',24.2,-60,60);
move(22.5,3820,1010,1.08,1.2);move(26.3,3780,960,1,1.0);
move(27.3,4860,960,1,1.0);fly('#source2',28.6,-50,30);fly('#charity',30.0,-65,90);fly('#givinghand',31.4,100,40);
move(31.5,4900,1030,1.1,1.25);move(33.4,4860,960,1,1.0);
move(34.0,5940,960,1,1.0);fly('#ledger2',35.5,-50,80);fly('#coins2',37.5,70,50);move(38.5,5965,1020,1.08,1.2);move(41.4,5940,960,1,1.0);
move(42.15,7020,960,1,1.0);fly('#hand2',43.1,100,60);move(44.0,7045,1000,1.06,1.0);
window.__seek=(t)=>{tl.pause(Math.max(.0001,Math.min(t,46.60)),false);applyCam();};
window.__seek(0);
const voice=document.querySelector('#voice');
document.querySelector('#stage').addEventListener('click',()=>{
  if(!tl.paused()){tl.pause();voice.pause();return;}
  if(tl.time()>=46.59)window.__seek(0);
  voice.currentTime=tl.time();
  voice.play().then(()=>tl.play()).catch(()=>{});
});
voice.addEventListener('ended',()=>tl.pause());
