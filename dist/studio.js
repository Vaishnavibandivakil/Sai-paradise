document.addEventListener('DOMContentLoaded',()=>{
 const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
 const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const menu=$('.menu-toggle');menu.addEventListener('click',()=>{const open=$('.navigation nav').classList.toggle('open');menu.setAttribute('aria-expanded',open);menu.setAttribute('aria-label',open?'Close menu':'Open menu')});$$('.navigation nav a').forEach(a=>a.addEventListener('click',()=>{$('.navigation nav').classList.remove('open');menu.setAttribute('aria-expanded','false');menu.setAttribute('aria-label','Open menu')}));
 const enquiry=$('.enquiry-dialog'),machineDialog=$('.machine-dialog');let selectedMachine='';
 function openEnquiry(product=''){if(machineDialog.open)machineDialog.close();enquiry.querySelector('[name=product]').value=product;enquiry.showModal()}
 $$('[data-enquire]').forEach(b=>b.addEventListener('click',()=>openEnquiry(b.dataset.product||'')));
 const descriptions={'End Twisting Machine':'Twist prepared wire ends into a neat finish before the next assembly step.','Electrical Crimping EC-2000':'A dedicated crimping machine for fitting terminals to prepared wires on the production line.','Harness Tester CT-32':'Check completed harnesses for continuity before they move on from assembly.'};
 const categories={'End Twisting Machine':'WIRE PREPARATION','Electrical Crimping EC-2000':'TERMINAL CRIMPING','Harness Tester CT-32':'HARNESS TESTING'};
 $$('.machine-card').forEach(b=>b.addEventListener('click',()=>{selectedMachine=b.dataset.machine;machineDialog.querySelector('h2').textContent=selectedMachine;machineDialog.querySelector('.machine-dialog-description').textContent=descriptions[selectedMachine]||b.querySelector('p')?.textContent||'';machineDialog.querySelector('.machine-dialog-category').textContent=categories[selectedMachine]||'MACHINE OVERVIEW';const img=machineDialog.querySelector('img');img.src=b.querySelector('img').src;img.alt=selectedMachine;machineDialog.showModal()}));
 $('[data-dialog-enquire]').addEventListener('click',()=>openEnquiry(selectedMachine));
 $$('dialog').forEach(d=>{d.querySelector('.dialog-close').addEventListener('click',()=>d.close());d.addEventListener('click',e=>{if(e.target!==d)return;const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()})});
 enquiry.querySelector('form').addEventListener('submit',e=>{e.preventDefault();const form=e.target;if(!form.reportValidity())return;const d=new FormData(form),body=`Name: ${d.get('name')}\nEmail: ${d.get('email')}\nMachine/process: ${d.get('product')}\n\n${d.get('message')}`;location.href='mailto:info@saiparadise.com?subject='+encodeURIComponent('Machine enquiry: '+d.get('product'))+'&body='+encodeURIComponent(body);form.querySelector('.form-status').textContent='Your email application will open with your enquiry ready to send.'});
 const track=$('.machine-track');$$('[data-carousel]').forEach(b=>b.addEventListener('click',()=>track.scrollBy({left:Number(b.dataset.carousel)*(track.querySelector('.machine-card').offsetWidth+22),behavior:reduce?'instant':'smooth'})));
 $$('.process-list details').forEach(d=>d.addEventListener('toggle',()=>{if(d.open)$$('.process-list details').forEach(other=>{if(other!==d)other.open=false})}));
 const journey=$('.journey-section'),slides=$$('.journey-slide');let activeStep=-1;
 const journeyPath=$('.journey-path');let journeyBars=[];
 if(journeyPath){const field=document.createElement('div');field.className='journey-line-field';journeyBars=Array.from({length:37},(_,i)=>{const bar=document.createElement('span');const point=i/36,peak=Math.exp(-Math.pow((point-.49)/.27,2)),variation=.055*Math.sin(i*1.71)+.035*Math.cos(i*.79);bar.dataset.base=String(Math.max(.055,Math.min(.84,.08+.68*peak+variation)));bar.style.setProperty('--bar-opacity',String(Math.min(.92,.17+.43*peak+(i%6===0?.18:0))));return bar});field.replaceChildren(...journeyBars);journeyPath.replaceChildren(field)}
 function updateJourney(){
  if(!journey||reduce)return;
  const r=journey.getBoundingClientRect(),progress=Math.max(0,Math.min(1,-r.top/Math.max(1,journey.offsetHeight-innerHeight)));
  journey.style.setProperty('--journey-progress',progress);
  if(journeyPath){journeyPath.style.setProperty('--line-shift',`${-progress*8}%`);journeyBars.forEach((bar,i)=>{const pulse=.055*Math.sin(i*.74+progress*12);bar.style.setProperty('--bar-scale',String(Math.max(.05,Math.min(.9,Number(bar.dataset.base)+pulse)).toFixed(3)))})}
  const step=Math.min(slides.length-1,Math.floor(progress*slides.length));
  if(step===activeStep)return;activeStep=step;
  slides.forEach((el,i)=>{el.classList.toggle('active',i===step);el.setAttribute('aria-hidden',String(i!==step));el.inert=i!==step});
 }
 const engineering=$('.engineering-section');if(engineering){const observer=new IntersectionObserver(entries=>entries.forEach(e=>engineering.classList.toggle('in-view',e.isIntersecting)),{threshold:.15});observer.observe(engineering)}
 const feature=$('.feature-section'),stories=$$('.feature-story'),footage=$('.process-footage video'),mediaLabel=$('.feature-media-label');let mediaTarget=0;
 function seekFootage(){if(!footage||reduce||!Number.isFinite(footage.duration)||footage.seeking)return;const time=mediaTarget*Math.max(0,footage.duration-.1);if(Math.abs(footage.currentTime-time)>.12){footage.pause();footage.currentTime=time}}
 if(footage){footage.addEventListener('loadedmetadata',seekFootage);footage.addEventListener('seeked',seekFootage)}
 const capabilityRows=$$('.capability-row');
 function updateSections(){
  if(feature){const r=feature.getBoundingClientRect();if(r.bottom>0&&r.top<innerHeight){
   const progress=Math.max(0,Math.min(1,-r.top/Math.max(1,feature.offsetHeight-innerHeight)));
   feature.style.setProperty('--feature-progress',progress);feature.style.setProperty('--blueprint',reduce?0:Math.max(0,Math.min(1,(progress-.4)*2.5)));
   mediaTarget=progress;seekFootage();
   let nearest=0,distance=Infinity;stories.forEach((story,i)=>{const sr=story.getBoundingClientRect(),d=Math.abs(sr.top+sr.height*.5-innerHeight*.55);if(d<distance){distance=d;nearest=i}});
   stories.forEach((story,i)=>story.classList.toggle('active',reduce||i===nearest));
   mediaLabel.textContent=['01 / PREPARE','02 / CONNECT','03 / DEVELOP'][nearest];
  }}
  if(engineering){const r=engineering.getBoundingClientRect(),progress=Math.max(0,Math.min(1,(innerHeight-r.top)/(r.height+innerHeight)));engineering.style.setProperty('--panel-progress',reduce?1:Math.min(1,progress*2));engineering.style.setProperty('--wire-progress',progress);engineering.style.setProperty('--ambient-y',`${progress*100}%`)}
  let closest=null,distance=Infinity;capabilityRows.forEach(row=>{const r=row.getBoundingClientRect(),d=Math.abs(r.top+r.height*.5-innerHeight*.55);if(d<distance){closest=row;distance=d}});capabilityRows.forEach(row=>row.classList.toggle('active',row===closest));
 }
 if(!reduce&&'IntersectionObserver' in window){const io=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('visible');io.unobserve(e.target)}}),{threshold:.12});$$('.reveal').forEach(e=>io.observe(e))}else $$('.reveal').forEach(e=>e.classList.add('visible'));
 // A bounded image cache makes scroll scrubbing independent of video seeking.
 const hero=$('.hero'),canvas=$('.hero-canvas'),ctx=canvas.getContext('2d',{alpha:false}),poster=new Image(),cache=new Map(),inflight=new Map();
 let motion=null,config=null,mobile=innerWidth<650,generation=0,target=0,displayed=0,frame=0,raf=0,dpr=1,width=0,height=0,lastDraw=-1,lastTick=0;
 poster.src=innerWidth<650?'/static/frames/sai-runway/mobile/frame_0.jpg?v=bright-blue-2':'/static/frames/sai-runway/desktop/frame_0.jpg?v=bright-blue-2';poster.onload=()=>{if(lastDraw<0)draw(poster)};poster.onerror=()=>{canvas.style.backgroundImage="url('/sai-assets/images/runway-hero-start.png?v=bright-blue-2')"};
 function resize(){const nextMobile=innerWidth<650;if(config&&nextMobile!==mobile){mobile=nextMobile;motion=mobile?config.mobile:config.desktop;generation++;cache.clear();inflight.forEach(img=>{img.onload=null;img.onerror=null;img.src='data:,'});inflight.clear();poster.src=mobile?'/static/frames/sai-runway/mobile/frame_0.jpg?v=bright-blue-2':'/static/frames/sai-runway/desktop/frame_0.jpg?v=bright-blue-2'}const r=canvas.getBoundingClientRect();dpr=Math.min(devicePixelRatio||1,1.5);const nextWidth=Math.round(r.width*dpr),nextHeight=Math.round(r.height*dpr);if(width!==nextWidth||height!==nextHeight){width=nextWidth;height=nextHeight;canvas.width=width;canvas.height=height;lastDraw=-1}render();}
 function draw(img){if(!img?.naturalWidth)return;const iw=img.naturalWidth,ih=img.naturalHeight,s=Math.max(width/iw,height/ih);const w=iw*s,h=ih*s;const position=.5;const x=Math.max(width-w,Math.min(0,(width-w)*position));ctx.fillStyle='#111213';ctx.fillRect(0,0,width,height);ctx.drawImage(img,x,(height-h)*.5,w,h)}
 function imageFor(index){if(cache.has(index)){const im=cache.get(index);cache.delete(index);cache.set(index,im);return im}return null}
 function requestFrame(index,priority=false){
  if(!motion||index<0||index>=motion.count||cache.has(index)||inflight.has(index))return;
  const limit=mobile?5:9;
  if(inflight.size>=limit){
   if(!priority)return;
   const stale=[...inflight.keys()].sort((a,b)=>Math.abs(b-frame)-Math.abs(a-frame))[0];
   if(Math.abs(stale-frame)<=2)return;
   const old=inflight.get(stale);old.onload=null;old.onerror=null;old.src='data:,';inflight.delete(stale);
  }
  const requestGeneration=generation,img=new Image();
  img.decoding='async';img.fetchPriority=priority?'high':'low';inflight.set(index,img);
  img.onload=async()=>{
   try{await img.decode()}catch{}
   if(requestGeneration!==generation||inflight.get(index)!==img)return;
   inflight.delete(index);cache.set(index,img);
   while(cache.size>(mobile?32:48))cache.delete(cache.keys().next().value);
   if(Math.abs(index-frame)<=2)render();else pumpFrames();
  };
  img.onerror=()=>{if(inflight.get(index)===img){inflight.delete(index);pumpFrames()}};
  img.src=motion.template.replace('{index}',index);
 }
 function pumpFrames(){
  if(!motion||reduce)return;
  const end=motion.count-1,destination=Math.round(target*end),direction=destination>=frame?1:-1;
  const wanted=[frame];
  for(let i=1;i<=10;i++){wanted.push(frame+i*direction);if(i<=4)wanted.push(frame-i*direction)}
  wanted.push(destination);
  for(let i=11;i<=28;i++)wanted.push(frame+i*direction);
  for(let i=1;i<=5;i++)wanted.push(destination-i*direction);
  for(const index of new Set(wanted)){
   if(inflight.size>=(mobile?5:9))break;
   requestFrame(index);
  }
 }
 function render(){
  const p=Math.max(0,Math.min(1,displayed));hero.style.setProperty('--progress',`${p*100}%`);
  const pulse=(v,a,b)=>Math.min(Math.max(0,Math.min(1,(v-a)/.07)),Math.max(0,Math.min(1,(b-v)/.07)));
  $$('.hero-scroll-copy p').forEach((el,i)=>{const start=[.08,.38,.72][i],end=[.36,.69,1.1][i],enter=Math.max(0,Math.min(1,(p-start)/.07));el.style.opacity=String(pulse(p,start,end));el.style.transform=`translate(-50%,${Math.round((1-enter)*24)}px)`});
  $('.hero-frame').textContent=String(Math.round(p*99)+1).padStart(2,'0')+' — 100';
  if(!motion||reduce){draw(poster);return}
  frame=Math.min(motion.count-1,Math.round(p*(motion.count-1)));
  let drawn=frame,img=imageFor(frame);
  if(!img){
   requestFrame(frame,true);
   const direction=Math.sign(target-displayed)||Math.sign(frame-lastDraw)||1;
   for(let distance=1;distance<=(mobile?8:12)&&!img;distance++){
    for(const candidate of [frame-distance*direction,frame+distance*direction]){
     if(candidate<0||candidate>=motion.count)continue;
     if(lastDraw>=0&&(direction>0?candidate<lastDraw:candidate>lastDraw))continue;
     img=imageFor(candidate);if(img){drawn=candidate;break}
    }
   }
  }
  if(img&&drawn!==lastDraw){draw(img);lastDraw=drawn;canvas.dataset.renderedFrame=String(drawn)}
  pumpFrames();
 }
 function tick(now){
  raf=0;const elapsed=Math.min(64,now-(lastTick||now));lastTick=now;
  displayed+=(target-displayed)*(1-Math.exp(-elapsed/(mobile?145:125)));
  if(Math.abs(target-displayed)<.0005)displayed=target;
  render();
  if(displayed!==target)raf=requestAnimationFrame(tick);else lastTick=0;
 }
 function update(){$('.navigation').classList.toggle('scrolled',scrollY>innerHeight*.3);$('.navigation').classList.toggle('on-light',$$('.light-section').some(el=>{const r=el.getBoundingClientRect();return r.top<70&&r.bottom>70}));updateJourney();updateSections();const r=hero.getBoundingClientRect();target=Math.max(0,Math.min(1,-r.top/Math.max(1,hero.offsetHeight-innerHeight)));if(reduce)target=0;if(!raf){lastTick=0;raf=requestAnimationFrame(tick)}}
 fetch('/sai-assets/original-motion.json').then(r=>r.ok?r.json():null).then(m=>{if(m){config=m;motion=mobile?m.mobile:m.desktop;requestFrame(0,true);render()}}).catch(()=>{});
 addEventListener('scroll',update,{passive:true});addEventListener('resize',()=>{resize();update()});resize();update();
});
