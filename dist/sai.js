const header=document.querySelector('.site-header');
const progress=document.querySelector('.scroll-progress');
const navLinks=[...document.querySelectorAll('.desktop-nav a')];
const onScroll=()=>{header.classList.toggle('scrolled',scrollY>30);const max=document.documentElement.scrollHeight-innerHeight;progress.style.width=(max>0?scrollY/max*100:0)+'%';};
addEventListener('scroll',onScroll,{passive:true});onScroll();

const menuButton=document.querySelector('.menu-toggle');
const mobileNav=document.querySelector('.mobile-nav');
function closeMenu(){mobileNav.hidden=true;header.classList.remove('menu-open');menuButton.setAttribute('aria-expanded','false');menuButton.setAttribute('aria-label','Open menu');}
menuButton.addEventListener('click',()=>{const opening=mobileNav.hidden;mobileNav.hidden=!opening;header.classList.toggle('menu-open',opening);menuButton.setAttribute('aria-expanded',String(opening));menuButton.setAttribute('aria-label',opening?'Close menu':'Open menu');});
mobileNav.querySelectorAll('a').forEach(a=>a.addEventListener('click',closeMenu));
addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu();});

const reducedMotion=matchMedia('(prefers-reduced-motion: reduce)').matches;
const reveals=document.querySelectorAll('.reveal');
if('IntersectionObserver' in window&&!reducedMotion){const revealObserver=new IntersectionObserver((entries,observer)=>{entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('visible');observer.unobserve(entry.target);}})},{threshold:.1,rootMargin:'0px 0px 30px 0px'});reveals.forEach(item=>revealObserver.observe(item));}else reveals.forEach(item=>item.classList.add('visible'));
if('IntersectionObserver' in window){const navObserver=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting){navLinks.forEach(a=>a.classList.toggle('active',a.hash==='#'+entry.target.id));}})},{rootMargin:'-30% 0px -60% 0px'});document.querySelectorAll('main section[id]').forEach(section=>navObserver.observe(section));}

const slides=[...document.querySelectorAll('.hero-slide')];let slideIndex=0;let slideTimer;
function showSlide(index){slideIndex=(index+slides.length)%slides.length;slides.forEach((slide,i)=>slide.classList.toggle('active',i===slideIndex));document.querySelector('.slide-count').textContent=String(slideIndex+1).padStart(2,'0')+' / '+String(slides.length).padStart(2,'0');}
function autoSlides(){if(!reducedMotion){clearInterval(slideTimer);slideTimer=setInterval(()=>showSlide(slideIndex+1),7000);}}
document.querySelectorAll('[data-slide]').forEach(button=>button.addEventListener('click',()=>{showSlide(slideIndex+(button.dataset.slide==='next'?1:-1));autoSlides();}));autoSlides();

const filters=[...document.querySelectorAll('[data-filter]')];
const cards=[...document.querySelectorAll('.product-card')];
filters.forEach(button=>button.addEventListener('click',()=>{const category=button.dataset.filter;filters.forEach(item=>{const active=item===button;item.classList.toggle('active',active);item.setAttribute('aria-pressed',String(active));});cards.forEach(card=>{card.hidden=category!=='all'&&card.dataset.category!==category;});}));

const productInput=document.querySelector('[name="product"]');
function prefillProduct(name){productInput.value=name;document.querySelector('#contact').scrollIntoView({behavior:reducedMotion?'instant':'smooth'});setTimeout(()=>productInput.focus({preventScroll:true}),reducedMotion?0:550);}
document.querySelectorAll('[data-product]').forEach(button=>button.addEventListener('click',()=>prefillProduct(button.dataset.product)));
document.querySelectorAll('[data-family]').forEach(link=>link.addEventListener('click',()=>{productInput.value=link.dataset.family;}));

document.querySelector('#quote-form').addEventListener('submit',event=>{event.preventDefault();const form=event.currentTarget;if(!form.reportValidity())return;const fields=new FormData(form);const name=String(fields.get('name')).trim();const email=String(fields.get('email')).trim();const product=String(fields.get('product')).trim();const message=String(fields.get('message')).trim();const subject=encodeURIComponent('Machine enquiry: '+product);const body=encodeURIComponent('Name: '+name+'\nEmail: '+email+'\nProduct or process: '+product+'\n\n'+message);document.querySelector('.form-status').textContent='Your email app will open with this enquiry ready to send.';location.href='mailto:info@saiparadise.com?subject='+subject+'&body='+body;});
document.querySelector('#year').textContent=new Date().getFullYear();
