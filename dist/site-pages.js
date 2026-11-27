(() => {
  const nav = document.querySelector('.navigation');
  if (!nav) return;
  const menu = nav.querySelector('.menu-toggle');
  const links = nav.querySelector('nav');
  const path = location.pathname.replace(/\/+$/, '') || '/';
  nav.querySelectorAll('nav a').forEach(link => {
    const target = new URL(link.href).pathname.replace(/\/+$/, '') || '/';
    if (target === path) link.setAttribute('aria-current', 'page');
    link.addEventListener('click', () => {
      links.classList.remove('open');
      menu.setAttribute('aria-expanded', 'false');
      menu.setAttribute('aria-label', 'Open menu');
    });
  });
  menu.addEventListener('click', () => {
    const open = links.classList.toggle('open');
    menu.setAttribute('aria-expanded', String(open));
    menu.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && links.classList.contains('open')) {
      links.classList.remove('open');
      menu.setAttribute('aria-expanded', 'false');
      menu.focus();
    }
  });
  document.addEventListener('click', event => {
    if (!nav.contains(event.target) && links.classList.contains('open')) {
      links.classList.remove('open');
      menu.setAttribute('aria-expanded', 'false');
    }
  });
  const lightSections = [...document.querySelectorAll('.light-section, .clients-gallery')];
  const updateNav = () => {
    const middle = nav.getBoundingClientRect().top + nav.offsetHeight / 2;
    nav.classList.toggle('on-light', lightSections.some(section => {
      const box = section.getBoundingClientRect();
      return box.top <= middle && box.bottom >= middle;
    }));
  };
  addEventListener('scroll', updateNav, {passive: true});
  addEventListener('resize', updateNav);
  updateNav();
  const reveals = document.querySelectorAll('.reveal-page');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, {rootMargin: '0px 0px -7% 0px', threshold: .06});
    reveals.forEach(item => observer.observe(item));
  } else reveals.forEach(item => item.classList.add('is-visible'));

  const form = document.querySelector('#contact-form');
  if (form) {
    const product = new URLSearchParams(location.search).get('product');
    if (product) form.elements.product.value = product;
    form.addEventListener('submit', event => {
      event.preventDefault();
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      const name = String(data.get('name') || '').trim();
      const selected = String(data.get('product') || '').trim();
      const subject = selected ? `Machine enquiry: ${selected}` : 'Machine enquiry from website';
      const body = [
        `Name: ${name}`,
        `Email: ${String(data.get('email') || '').trim()}`,
        `Company: ${String(data.get('company') || '').trim()}`,
        `Product or process: ${selected}`,
        '', 'Requirement:', String(data.get('message') || '').trim()
      ].join('\n');
      location.href = `mailto:info@saiparadise.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      form.querySelector('.contact-form-note').textContent = 'Your email app should open with the enquiry ready to send.';
    });
  }
})();
