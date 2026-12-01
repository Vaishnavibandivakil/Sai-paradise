(() => {
  const nav = document.querySelector('.navigation');
  const panel = nav?.querySelector('nav');
  const toggle = nav?.querySelector('.menu-toggle');
  const backdrop = document.querySelector('.menu-backdrop');
  if (!nav || !panel || !toggle || !backdrop) return;

  const content = [document.querySelector('main'), document.querySelector('footer')].filter(Boolean);
  const mobile = matchMedia('(max-width: 1180px)');

  const sync = () => {
    const open = mobile.matches && panel.classList.contains('open');
    document.documentElement.classList.toggle('menu-open', open);
    document.body.classList.toggle('menu-open', open);
    content.forEach(element => { element.inert = open; });
  };

  const close = () => {
    if (!panel.classList.contains('open')) return;
    panel.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Open menu');
    sync();
  };

  new MutationObserver(sync).observe(panel, {attributes: true, attributeFilter: ['class']});
  backdrop.addEventListener('click', close);
  document.addEventListener('keydown', event => {
    if (!panel.classList.contains('open')) return;
    if (event.key === 'Escape') {
      close();
      toggle.focus();
    } else if (!panel.contains(document.activeElement) &&
      ['PageDown', 'PageUp', 'Home', 'End', 'ArrowUp', 'ArrowDown', ' '].includes(event.key)) {
      event.preventDefault();
    }
  });
  document.addEventListener('touchmove', event => {
    if (panel.classList.contains('open') && !panel.contains(event.target)) event.preventDefault();
  }, {passive: false});
  mobile.addEventListener('change', () => { if (!mobile.matches) close(); else sync(); });
  sync();
})();
