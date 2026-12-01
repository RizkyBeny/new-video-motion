// One shared stage; objects carry the story from beat to beat.
const tl=gsap.timeline({paused:true});
const set=(id,vars,t)=>tl.set(id,vars,t);
const enter=(id,t,from={y:65,scale:.92},dur=.65)=>tl.fromTo(id,{autoAlpha:0,...from},{autoAlpha:1,x:0,y:0,scale:1,rotation:0,duration:dur,ease:'power3.out',immediateRender:false},t);
const exit=(id,t,to={y:-35})=>tl.to(id,{autoAlpha:0,...to,duration:.35,ease:'power2.in'},t);
for(const w of document.querySelectorAll('.word'))tl.fromTo(w,{autoAlpha:0,y:15,filter:'blur(5px)'},{autoAlpha:1,y:0,filter:'blur(0px)',duration:.3,ease:'power3.out',immediateRender:false},Number(w.dataset.at));
const switches=[["#t1",0,3.7],["#t2",3.88,11.85],["#t3",12.0,19.9],["#t4",20.02,27.5],["#t5",27.65,34.22],["#t6",34.38,42.4],["#t7",42.52,46.61]];
for(const [id,start,end] of switches){set(id,{autoAlpha:1},start);if(end<46.6)exit(id,end,{y:-18});}
// COVER: figure holds wealth; the same book and coin carry into the next beat.
tl.fromTo('#hero',{scale:.97},{scale:1.03,duration:3.3,ease:'sine.inOut',immediateRender:false},0);
tl.to('#coin',{x:-200,y:70,rotation:-30,duration:1.5,ease:'power2.inOut'},1.1);
tl.to('#book',{x:180,y:-120,scale:1.18,duration:1.1,ease:'power2.inOut'},3.1);exit('#hero',3.5,{x:-70});exit('#coin',3.55,{y:60});
// The existing book leads to the source and hourglass; sand moves independently.
enter('#source1',4.4,{y:15},.45);exit('#book',4.75,{x:-100});enter('#hour',5.1,{x:110,y:30,scale:.85},.8);
tl.fromTo('#sandTop',{scaleY:1},{scaleY:.2,duration:4.1,ease:'none',immediateRender:false},6.1);
tl.fromTo('#sandBottom',{scaleY:.1},{scaleY:1,duration:4.1,ease:'none',immediateRender:false},6.1);
tl.fromTo('#sandStream',{autoAlpha:1},{autoAlpha:0,duration:.3,immediateRender:false},10.1);
enter('#number',10.32,{y:30,scale:.8},.45);exit('#hour',11.55,{x:-80});exit('#number',11.55,{y:-25});exit('#source1',11.5,{y:-15});
// Compare two pouches; a visual question is resolved by the VO, not a verdict.
enter('#bags',12.35,{y:95,scale:.86},.8);tl.to('#bags',{rotation:2,x:35,duration:1.2,ease:'sine.inOut'},14.0);tl.to('#bags',{rotation:-1,x:-15,duration:1.1,ease:'sine.inOut'},16.0);exit('#bags',19.65,{x:-70});
// Context: lens traverses the ledger, then the ledger remains for the recap.
enter('#ledger',20.25,{x:-90,y:30,scale:.91},.8);enter('#lens',22.15,{x:60,y:20,scale:.7},.6);tl.to('#lens',{x:-230,y:180,duration:2.6,ease:'sine.inOut'},22.9);tl.to('#ledger',{x:-120,y:110,scale:.82,duration:.8,ease:'power2.inOut'},26.7);exit('#lens',27.05,{x:50});exit('#ledger',27.4,{x:-100});
// Close-up: coin visibly leaves the hand and reaches the collection box.
enter('#hand',28.1,{x:-170,y:20,scale:1},.8);enter('#box',29.3,{x:150,y:35,scale:.88},.8);
set('#coin',{x:-410,y:-220,scale:.65,autoAlpha:1,rotation:0},31.55);tl.to('#coin',{x:70,y:-305,rotation:200,scale:.45,duration:1.35,ease:'power1.inOut'},31.65);tl.to('#coin',{y:-220,scale:.25,autoAlpha:0,duration:.45,ease:'power2.in'},33.0);exit('#hand',33.8,{x:-120});exit('#box',33.85,{x:100});exit('#source2',33.85,{y:-10});enter('#source2',28.9,{y:10},.45);
// Recap connects to the same figure and ledger; finale draws two paths.
tl.fromTo('#hero',{autoAlpha:0,x:-280,y:30,scale:.78},{autoAlpha:1,x:-220,y:0,scale:.8,duration:.8,ease:'power3.out',immediateRender:false},34.55);tl.fromTo('#ledger',{autoAlpha:0,x:280,y:25,scale:.75},{autoAlpha:1,x:220,y:0,scale:.8,duration:.8,ease:'power3.out',immediateRender:false},35.2);
exit('#ledger',41.95,{x:120});tl.to('#hero',{x:0,scale:.95,duration:1.0,ease:'power2.inOut'},42.0);enter('#paths',43.8,{scale:.96},.65);enter('#ends',44.2,{y:15},.5);
// Very slow background drift; timeline remains deterministic for seeking and export.
tl.fromTo('#paper',{scale:1.03,x:0},{scale:1.07,x:-15,duration:46.6,ease:'none',immediateRender:false},0);
const stage=document.querySelector('#stage'),voice=document.querySelector('#voice'),play=document.querySelector('#play'),status=document.querySelector('#status');
function fit(){stage.style.transform=`translate(-50%,-50%) scale(${Math.min(innerWidth/1080,innerHeight/1920)})`;}addEventListener('resize',fit);fit();
window.__seek=t=>{document.body.classList.add('rendering');tl.pause(Math.max(.0001,Math.min(t,46.6)),false)};window.__seek(0);document.body.classList.remove('rendering');
play.addEventListener('click',()=>{if(!voice.paused){voice.pause();tl.pause();play.textContent='Putar preview';play.setAttribute('aria-pressed','false');return;}if(voice.currentTime>=46.59){voice.currentTime=0;window.__seek(0);document.body.classList.remove('rendering');}voice.play().then(()=>{if(!matchMedia('(prefers-reduced-motion: reduce)').matches)tl.play();else status.textContent='Gerak dikurangi.';play.textContent='Jeda preview';play.setAttribute('aria-pressed','true')}).catch(()=>{status.textContent='Audio gagal diputar.'})});
voice.addEventListener('ended',()=>{tl.pause();play.textContent='Putar ulang';play.setAttribute('aria-pressed','false')});
