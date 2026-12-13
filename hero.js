(() => {
  'use strict';
  const root = document.querySelector('.hero-right .show');
  if (!root || !root.animate || !window.IntersectionObserver) return;
  const $=q=>root.querySelector(q), all=q=>[...root.querySelectorAll(q)];
  const duration=14500, motion=matchMedia('(prefers-reduced-motion: reduce)');
  let pos=0, playing=!motion.matches, last=performance.now();
  const frames=[];
  function reveal(el,start,from,end=duration,exit='translateY(-15px)',to='none'){
   if(typeof el==='string')el=$(el);
   const a=el.animate([{opacity:0,transform:from,offset:0,easing:'cubic-bezier(.19,.85,.23,1)'},{opacity:1,transform:to,offset:530/(end-start)},{opacity:1,transform:to,offset:1-390/(end-start)},{opacity:0,transform:exit,offset:1}],{duration:end-start,delay:start,fill:'both'});
   a.pause();frames.push(a)
  }
  all('.note').forEach((el,i)=>reveal(el,i*1170-540,'translate(-55px,18px) scale(.8)',9100+i*95,'translateY('+(1-i)*90+'px) scale(.7)'));
  all('.album img').forEach((el,i)=>reveal(el,i*1170-540,'translateY(25px) scale(.85)'));
  reveal('.label',-600,'none',8990);
  reveal('.end',3450,'translateY(12px)');
  reveal('.waiting',4410,'translateY(12px)',9460);
  reveal('.load',4410,'translateY(12px)',9160);
  reveal('.paper',8870,'translate(-25px,30px) scale(.58) rotate(-8deg)',14450,'translateY(12px) scale(.98)','rotate(4deg)');
  reveal('.excel',9500,'translateY(30px) scale(.87)',14430);
  reveal('.time',10100,'translateY(16px) scale(.85)',14430);
  reveal('.done',9640,'translateY(15px)');
  const badges=all('.added'),steps=all('.steps button');
  const captions=[
   'Na budowie robisz zdjęcia i do każdego dopisujesz jedno zdanie.',
   'AI łączy zdjęcia z opisami i tworzy protokół PDF oraz listę usterek w Excelu.',
   'Sprawdzasz, czy wszystko jest w porządku. W razie potrzeby wprowadzasz drobne poprawki w edytowalnej wersji dokumentu.'
  ];
  const descriptions=captions.map(text=>{
   const span=document.createElement('span');
   span.textContent=text;
   $('#caption').append(span);
   return span;
  });
  let current=-1;
  function draw(){
   frames.forEach(a=>a.currentTime=pos);
   const fraction=Math.min(1,Math.max(0,(pos-680)/480));
   $(".album").style.gridTemplateColumns="1fr "+(.001+.644*fraction)+"fr";
   $('.load div').style.transform='scaleX('+Math.min(1,Math.max(0,(pos-4600)/3970))+')';
   $('.meter div').style.transform='scaleX('+pos/duration+')';
   $('.report').inert=pos<9500||pos>14000;
   const step=pos<4250?0:pos<9200?1:2;
   if(step!==current){
     current=step;
     descriptions.forEach((span,i)=>span.classList.toggle('active',i===step));
     $('.label').textContent=step===0?'ZDJĘCIA Z OBCHODU':'LISTA USTEREK';
     steps.forEach((b,i)=>b.setAttribute('aria-pressed',String(step===i)));
   }
   badges.forEach((added,i)=>{
     const f=Math.max(0,Math.min(1,(pos-4480-i*965)/370));
     added.style.opacity=f;
     added.style.transform='translateY('+((1-f)*6)+'px)';
     added.parentElement.style.transform='translateY('+((1-f)*1.5)+'cqw)';
   });
  }
  function setPlaying(v){
   playing=v;
   schedule();
   $('#pause').textContent=v?'Ⅱ':'▶';$('#pause').setAttribute('aria-label',v?'Wstrzymaj animację':'Wznów animację');
  }
  let frameId;
  let visible = true;
  function schedule(){
    cancelAnimationFrame(frameId);
    last=performance.now();
    if (playing && visible && !document.hidden) frameId=requestAnimationFrame(tick);
  }
  function tick(t){
    pos=(pos+Math.max(0,t-last))%duration;
    last=t;
    draw();
    frameId=requestAnimationFrame(tick);
  }
  steps.forEach((button,i)=>button.onclick=()=>{
    pos=[4050,7600,10850][i];setPlaying(false);draw();
  });
  $('#pause').onclick=()=>setPlaying(!playing);
  $('#repeat').onclick=()=>{pos=0;draw();setPlaying(true)};
  $('.report').onfocusin=()=>setPlaying(false);
  document.addEventListener('visibilitychange',schedule);
  new IntersectionObserver(([entry])=>{
    visible=entry.isIntersecting;
    schedule();
  }).observe(root);
  if(motion.matches) pos=10850;
  draw();
  root.classList.add('ready');
  setPlaying(playing);
})();
