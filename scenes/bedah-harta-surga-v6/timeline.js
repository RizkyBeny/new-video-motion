// Deterministic GSAP timeline; time is driven by voice during preview and by __seek during export.
const tl=gsap.timeline({paused:true});
const reveal=(target,time,from={},duration=.6)=>tl.fromTo(target,{autoAlpha:0,y:45,...from},{autoAlpha:1,y:0,x:0,scale:1,rotation:0,duration,ease:'power3.out',immediateRender:false},time);
const shows=[['#shot1',0,3.9],['#shot2',3.9,11.9],['#shot3',11.9,20.0],['#shot4',20,27.6],['#shot5',27.6,34.35],['#shot6',34.35,42.5],['#shot7',42.5,46.61]];
for(const [id,start,end] of shows){tl.set(id,{autoAlpha:1},start);if(end<46.61)tl.set(id,{autoAlpha:0},end)}
tl.fromTo('#shadow',{x:-90},{x:80,duration:46.6,ease:'none',immediateRender:false},0);
// Hook: the camera approaches a person whose wealth is already visible.
tl.fromTo('#shot1 .hero',{y:100,scale:.87},{y:0,scale:1.06,duration:2.8,ease:'power2.out',immediateRender:false},0);
tl.fromTo('#shot1 .disc',{scale:.2,rotation:-20},{scale:1,rotation:0,duration:1,ease:'back.out(1.25)',immediateRender:false},0);
reveal('#shot1 .covertext span',0,{y:20},.35);reveal('#shot1 .covertext strong',.45,{y:60,scale:.94},.55);reveal('#shot1 .covertext small',2.15,{y:20},.4);
tl.fromTo('.ring1',{autoAlpha:0,scale:.4},{autoAlpha:.9,scale:1.3,duration:.8,ease:'power2.out',immediateRender:false},1.4).to('.ring1',{autoAlpha:0,scale:1.7,duration:.35},2.1);
// The book opens, then the hourglass takes its place and sand falls.
reveal('#shot2 .book',3.9,{x:-100,rotation:-8,scale:.8},.65);
reveal('#shot2 .linecopy span',5.64,{y:30},.4);reveal('#shot2 .linecopy b',8.1,{y:25},.5);
tl.to('#shot2 .book',{x:-270,rotation:-9,scale:.75,autoAlpha:0,duration:.7,ease:'power2.inOut'},5.05);
reveal('#shot2 .disc',5.3,{scale:.25},.65);reveal('#shot2 .clock',5.35,{y:120,scale:.8},.75);
tl.fromTo('#topSand',{scaleY:1},{scaleY:.22,duration:4.0,ease:'none',immediateRender:false},6.2);tl.fromTo('#bottomSand',{scaleY:.05},{scaleY:1,duration:4.0,ease:'none',immediateRender:false},6.2);tl.to('#stream',{autoAlpha:0,duration:.2},10.2);reveal('#shot2 .stat',10.36,{y:50,scale:.65},.6);reveal('#shot2 .source',4.45,{y:10},.3);
// Comparison changes the focus from one man to the other, then interrupts the binary verdict.
reveal('#shot3 .disc',11.95,{scale:.35},.7);reveal('#shot3 .pair',12,{y:110,scale:.8},.9);reveal('#shot3 .qcopy span',12.04,{y:30},.4);reveal('#shot3 .qcopy strong',13.65,{y:40},.5);reveal('#shot3 .question',14.2,{y:-60,scale:.5,rotation:-18},.55);reveal('#shot3 .qcopy b',16,{y:30},.4);reveal('#shot3 .answer',17.98,{x:-90,y:0,scale:.9},.45);
tl.to('#shot3 .pair',{scale:1.12,x:-40,duration:2.5,ease:'sine.inOut'},14.0);tl.to('#shot3 .pair',{scale:1.04,x:25,duration:2,ease:'sine.inOut'},16.6);
// Reveal a ledger and sweep the lens across it rather than using a static icon.
reveal('#shot4 .disc',20.05,{scale:.5},.65);reveal('#shot4 .ledger',20.1,{x:-140,y:90,rotation:-8,scale:.82},.85);reveal('#shot4 .brief span',20.12,{y:30},.45);reveal('#shot4 .brief strong',22.1,{y:35},.5);reveal('#shot4 .brief b',25.15,{y:20},.5);reveal('#shot4 .lens',22.0,{x:140,y:-100,scale:.75},.65);tl.to('#shot4 .lens',{x:-250,y:200,rotation:-12,duration:3.4,ease:'sine.inOut'},22.7);tl.fromTo('#shot4 .underline',{scaleX:0},{scaleX:1,duration:.65,ease:'power2.out',immediateRender:false},25.35);
// Use the matched open-hand source with separately animated fingertip and coin.
reveal('#shot5 .disc',27.65,{scale:.4},.6);reveal('#shot5 .brief span',27.74,{y:20},.4);reveal('#shot5 .brief strong:nth-of-type(1)',29.55,{y:30},.45);reveal('#shot5 .brief strong:nth-of-type(2)',31.8,{y:30},.45);reveal('#shot5 .brief b',32.8,{y:20},.4);reveal('#shot5 .source',29,{y:10},.3);
reveal('#shot5 .giving-hand',28.2,{x:-180,y:20},.8);reveal('#shot5 .finger',28.2,{x:-180,y:20},.8);reveal('#shot5 .giving-coin',28.7,{scale:.5,y:10},.45);reveal('#shot5 .charity',29.5,{x:120,y:60,scale:.85},.75);
tl.to('#shot5 .giving-coin',{x:170,y:70,rotation:160,scale:.75,duration:1.1,ease:'power2.in'},31.95);tl.to('#shot5 .giving-coin',{autoAlpha:0,duration:.16},33.0);tl.to('#shot5 .charity',{y:12,duration:.12,yoyo:true,repeat:1,ease:'power1.out'},33.08);
// Return to the original subject and connect wealth to responsibility.
reveal('#shot6 .disc',34.38,{scale:.35},.65);reveal('#shot6 .recap-hero',34.5,{x:-110,y:60,scale:.85},.8);reveal('#shot6 .recap-ledger',35.25,{x:140,y:45,rotation:8,scale:.8},.8);reveal('#shot6 .brief span',34.46,{y:20},.45);reveal('#shot6 .brief strong:nth-of-type(1)',38.3,{y:35},.5);reveal('#shot6 .brief strong:nth-of-type(2)',39.35,{y:35},.5);reveal('#shot6 .brief b',40.65,{y:25},.45);
tl.to('#shot6 .recap-ledger',{rotation:-4,scale:1.1,duration:2.5,ease:'sine.inOut'},37.3);
reveal('#shot7 .disc',42.52,{scale:.65},.55);reveal('#shot7 .end-hero',42.52,{y:55,scale:.92},.6);reveal('#shot7 .brief span',42.62,{y:20},.4);reveal('#shot7 .brief strong:nth-of-type(1)',43.5,{y:25},.4);reveal('#shot7 .brief strong:nth-of-type(2)',44.0,{y:25},.4);
tl.fromTo('.branch-a',{strokeDasharray:500,strokeDashoffset:500},{strokeDashoffset:0,duration:.75,ease:'power2.out',immediateRender:false},44.2);tl.fromTo('.branch-b',{strokeDasharray:500,strokeDashoffset:500},{strokeDashoffset:0,duration:.75,ease:'power2.out',immediateRender:false},45.0);reveal('#shot7 .labels span:first-child',44.45,{y:20},.35);reveal('#shot7 .labels span:last-child',45.25,{y:20},.35);
// Treat each word as a short visual beat while preserving emphasis and line breaks.
function animateWords(selector,start){
  const el=document.querySelector(selector);if(!el)return;
  const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);const nodes=[];
  while(walker.nextNode())nodes.push(walker.currentNode);
  for(const node of nodes){const frag=document.createDocumentFragment();for(const part of node.nodeValue.split(/(\s+)/)){if(!part)continue;if(/^\s+$/.test(part)){frag.append(document.createTextNode(part));continue}const span=document.createElement('span');span.className='motion-word';span.textContent=part;frag.append(span)}node.replaceWith(frag)}
  tl.fromTo(el.querySelectorAll('.motion-word'),{autoAlpha:0,y:28,filter:'blur(6px)'},{autoAlpha:1,y:0,filter:'blur(0px)',duration:.42,stagger:.085,ease:'power3.out',immediateRender:false},start);
}
for(const [selector,time] of [['#shot1 .covertext strong',.45],['#shot2 .linecopy b',8.1],['#shot3 .qcopy strong',13.65],['#shot4 .brief strong',22.1],['#shot5 .brief strong:nth-of-type(1)',29.55],['#shot5 .brief strong:nth-of-type(2)',31.8],['#shot6 .brief strong:nth-of-type(1)',38.3],['#shot6 .brief strong:nth-of-type(2)',39.35],['#shot7 .brief strong:nth-of-type(1)',43.5],['#shot7 .brief strong:nth-of-type(2)',44]])animateWords(selector,time);
tl.to('#shot2 .clock',{rotation:4,duration:.7,repeat:6,yoyo:true,ease:'sine.inOut'},5.95);
const count={value:0};tl.to(count,{value:500,duration:.85,ease:'power2.out',onUpdate:()=>document.querySelector('.stat strong').textContent=Math.round(count.value)},10.36);
const stage=document.querySelector('#stage'),voice=document.querySelector('#voice'),play=document.querySelector('#play'),status=document.querySelector('#status');
function fit(){stage.style.transform=`translate(-50%,-50%) scale(${Math.min(innerWidth/1080,innerHeight/1920)})`}addEventListener('resize',fit);fit();
window.__seek=t=>{document.body.classList.add('rendering');tl.pause(Math.max(.0001,Math.min(t,46.6)),false)};window.__seek(0);document.body.classList.remove('rendering');
play.addEventListener('click',()=>{if(!voice.paused){voice.pause();tl.pause();play.textContent='Putar preview';play.setAttribute('aria-pressed','false');return}if(voice.currentTime>=46.59)voice.currentTime=0;voice.play().then(()=>{if(matchMedia('(prefers-reduced-motion: reduce)').matches){tl.pause();status.textContent='Preview tanpa gerak; narasi tetap diputar.';reducedFrame()}else tl.seek(voice.currentTime).play();play.textContent='Jeda preview';play.setAttribute('aria-pressed','true')}).catch(()=>{status.textContent='Audio gagal diputar. Muat ulang halaman lalu pilih Putar preview.'})});voice.addEventListener('ended',()=>{tl.pause();play.textContent='Putar ulang';play.setAttribute('aria-pressed','false')});

function reducedFrame(){if(voice.paused||!matchMedia("(prefers-reduced-motion: reduce)").matches)return;const beat=shows.find(([,a,b])=>voice.currentTime>=a&&voice.currentTime<b);if(beat)tl.pause(beat[2]-.1,false);requestAnimationFrame(reducedFrame)}
