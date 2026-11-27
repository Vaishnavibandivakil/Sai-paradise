document.addEventListener('DOMContentLoaded', () => {
  const form = document.querySelector('#sai-quote-form');
  if (!form) return;
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const product = String(data.get('product') || '').trim();
    const subject = encodeURIComponent('Machine enquiry: ' + product);
    const body = encodeURIComponent(
      'Name: ' + String(data.get('name') || '').trim() + '\n' +
      'Email: ' + String(data.get('email') || '').trim() + '\n' +
      'Product or process: ' + product + '\n\n' +
      String(data.get('message') || '').trim()
    );
    form.querySelector('.sai-form-status').textContent = 'Your email application will open with the enquiry ready to send.';
    location.href = 'mailto:info@saiparadise.com?subject=' + subject + '&body=' + body;
  });

  const stages = {
    cut: {index:'01 / 04',title:'SLEEVE CUTTING<br>SL-300',description:'Start with accurate sleeve preparation. A dependable cut sets up every connection that follows.',image:'/sai-assets/images/gallery/01-1.jpg',alt:'Sleeve Cutting SL-300 machine',product:'Sleeve Cutting SL-300'},
    twist: {index:'02 / 04',title:'END TWISTING<br>MACHINE',description:'Prepare wire ends for dependable harness assembly with a dedicated twisting machine.',image:'/sai-assets/images/shop/p1.jpg',alt:'End Twisting Machine',product:'End Twisting Machine'},
    crimp: {index:'03 / 04',title:'ELECTRICAL CRIMPING<br>EC-2000',description:'Choose a crimping machine that fits the connection work your line needs to perform.',image:'/sai-assets/images/gallery/c1-1.jpg',alt:'Electrical Crimping EC-2000 machine',product:'Electrical Crimping EC-2000'},
    test: {index:'04 / 04',title:'HARNESS TESTER<br>CT-32',description:'Check assembled harnesses with dedicated continuity testing equipment.',image:'/sai-assets/images/gallery/h1-1.jpg',alt:'Harness Tester CT-32 machine',product:'Harness Tester CT-32'}
  };
  const tabs = [...document.querySelectorAll('.sai-process-tabs button')];
  const panel = document.querySelector('#process-panel');
  let currentStage = 'cut';
  let switchTimer;
  function selectStage(stageName, focus=false) {
    const stage = stages[stageName];
    if (!stage || !panel) return;
    currentStage = stageName;
    tabs.forEach(tab => {const selected=tab.dataset.process===stageName;tab.setAttribute('aria-selected',String(selected));tab.tabIndex=selected?0:-1;if(selected&&focus)tab.focus();});
    panel.setAttribute('aria-labelledby','process-tab-'+stageName);
    const visual=panel.querySelector('.sai-process-visual');
    visual.classList.add('is-changing');
    clearTimeout(switchTimer);
    switchTimer=setTimeout(() => {
      panel.querySelector('.sai-process-index').textContent=stage.index;
      panel.querySelector('h3').innerHTML=stage.title;
      panel.querySelector('.sai-process-copy>p').textContent=stage.description;
      const image=panel.querySelector('img');image.src=stage.image;image.alt=stage.alt;
      visual.classList.remove('is-changing');
    },150);
  }
  tabs.forEach((tab,index) => {
    tab.addEventListener('click',() => selectStage(tab.dataset.process));
    tab.addEventListener('keydown',event => {if(event.key!=='ArrowLeft'&&event.key!=='ArrowRight')return;event.preventDefault();const next=(index+(event.key==='ArrowRight'?1:-1)+tabs.length)%tabs.length;selectStage(tabs[next].dataset.process,true);});
  });
  panel?.querySelector('.sai-process-cta')?.addEventListener('click',() => {
    form.querySelector('[name="product"]').value=stages[currentStage].product;
    document.querySelector('a[apply="open"]')?.click();
  });
  const revealItems=document.querySelectorAll('.sai-reveal');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const observer=new IntersectionObserver((entries,watcher) => entries.forEach(entry => {if(entry.isIntersecting){entry.target.classList.add('visible');watcher.unobserve(entry.target);}}),{threshold:.12});
    revealItems.forEach(item=>observer.observe(item));
  } else revealItems.forEach(item=>item.classList.add('visible'));
});
