document.addEventListener('DOMContentLoaded',()=>{
 const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
 const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const menu=$('.menu-toggle');menu.addEventListener('click',()=>{const open=$('.navigation nav').classList.toggle('open');menu.setAttribute('aria-expanded',open);menu.setAttribute('aria-label',open?'Close menu':'Open menu')});$$('.navigation nav a').forEach(a=>a.addEventListener('click',()=>{$('.navigation nav').classList.remove('open');menu.setAttribute('aria-expanded','false');menu.setAttribute('aria-label','Open menu')}));
 const enquiry=$('.enquiry-dialog'),machineDialog=$('.machine-dialog');let selectedMachine='';
 function openEnquiry(product=''){if(machineDialog.open)machineDialog.close();enquiry.querySelector('[name=product]').value=product;enquiry.showModal()}
 $$('[data-enquire]').forEach(b=>b.addEventListener('click',()=>openEnquiry(b.dataset.product||'')));
 const descriptions={'End Twisting Machine':'Prepare wire ends for harness assembly with dedicated end twisting equipment. Share your wire dimensions and application to discuss machine suitability.','Electrical Crimping EC-2000':'Explore electrical crimping equipment for your connection work. Discuss your wire sizes, terminals and production requirements with our team.','Harness Tester CT-32':'Bring a dedicated continuity check into the final stage of wire harness production. Talk to our team about your harness testing requirements.','Sleeve Cutting SL-300':'Start with accurate sleeve preparation. Discuss the materials, dimensions and cutting process your application needs.'};
 $$('.machine-card').forEach(b=>b.addEventListener('click',()=>{selectedMachine=b.dataset.machine;machineDialog.querySelector('h2').textContent=selectedMachine;machineDialog.querySelector('p').textContent=descriptions[selectedMachine];const img=machineDialog.querySelector('img');img.src=b.querySelector('img').src;img.alt=selectedMachine;machineDialog.showModal()}));
 $('[data-dialog-enquire]').addEventListener('click',()=>openEnquiry(selectedMachine));
 $$('dialog').forEach(d=>{d.querySelector('.dialog-close').addEventListener('click',()=>d.close());d.addEventListener('click',e=>{if(e.target!==d)return;const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()})});
 enquiry.querySelector('form').addEventListener('submit',e=>{e.preventDefault();const form=e.target;if(!form.reportValidity())return;const d=new FormData(form),body=`Name: ${d.get('name')}\nEmail: ${d.get('email')}\nMachine/process: ${d.get('product')}\n\n${d.get('message')}`;location.href='mailto:info@saiparadise.com?subject='+encodeURIComponent('Machine enquiry: '+d.get('product'))+'&body='+encodeURIComponent(body);form.querySelector('.form-status').textContent='Your email application will open with your enquiry ready to send.'});
 const track=$('.machine-track');$$('[data-carousel]').forEach(b=>b.addEventListener('click',()=>track.scrollBy({left:Number(b.dataset.carousel)*(track.querySelector('.machine-card').offsetWidth+22),behavior:reduce?'instant':'smooth'})));
 $$('.process-list details').forEach(d=>d.addEventListener('toggle',()=>{if(d.open)$$('.process-list details').forEach(other=>{if(other!==d)other.open=false})}));
 const journey=$('.journey-section'),slides=$$('.journey-slide'),stepButtons=$$('.journey-steps button');let activeStep=-1;
 stepButtons.forEach(button=>button.addEventListener('click',()=>{if(!journey)return;const index=Number(button.dataset.step),top=journey.getBoundingClientRect().top+scrollY,range=Math.max(1,journey.offsetHeight-innerHeight);scrollTo({top:top+range*(index+.5)/slides.length,behavior:reduce?'instant':'smooth'})}));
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
  stepButtons.forEach((button,i)=>{button.classList.toggle('active',i===step);if(i===step)button.setAttribute('aria-current','step');else button.removeAttribute('aria-current')});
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
 function update(){const navigation=$('.navigation');navigation.classList.toggle('scrolled',scrollY>innerHeight*.3);navigation.classList.toggle('on-light',$$('.light-section').some(el=>{const r=el.getBoundingClientRect();return r.top<70&&r.bottom>70}));updateJourney();updateSections()}
 addEventListener('scroll',update,{passive:true});addEventListener('resize',update);update();
});
