(() => {
  const loader = document.getElementById('page-loader');
  if (!loader) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    loader.remove();
    return;
  }

  const counter = loader.querySelector('[data-loader-count]');
  const bar = loader.querySelector('[data-loader-bar]');
  const started = performance.now();
  let ready = false;
  let finishStarted = 0;
  let finished = false;

  document.documentElement.classList.add('has-page-loader');
  const posterReady = new Promise(resolve => {
    const poster = new Image();
    poster.onload = resolve;
    poster.onerror = resolve;
    poster.src = innerWidth < 650
      ? '/static/frames/sai-runway/mobile/frame_0.jpg?v=bright-blue-2'
      : '/static/frames/sai-runway/desktop/frame_0.jpg?v=bright-blue-2';
  });
  Promise.allSettled([posterReady, document.fonts?.ready || Promise.resolve()])
    .then(() => { ready = true; });

  function removeLoader() {
    loader.remove();
    document.documentElement.classList.remove('has-page-loader');
  }

  function tick(now) {
    if (finished) return;
    const elapsed = now - started;
    let progress = Math.round(89 * (1 - Math.pow(1 - Math.min(1, elapsed / 3800), 2.2)));
    if (elapsed >= 3400 && (ready || elapsed >= 6200)) {
      if (!finishStarted) finishStarted = now;
      progress = Math.min(100, Math.round(89 + 11 * Math.min(1, (now - finishStarted) / 450)));
    }
    counter.textContent = String(progress).padStart(2, '0');
    bar.style.transform = `scaleX(${progress / 100})`;

    if (progress === 100) {
      finished = true;
      setTimeout(() => {
        loader.classList.add('is-exiting');
        setTimeout(removeLoader, 1300);
      }, 250);
    } else {
      requestAnimationFrame(tick);
    }
  }

  requestAnimationFrame(tick);
  addEventListener('pageshow', event => {
    if (event.persisted) removeLoader();
  });
})();
