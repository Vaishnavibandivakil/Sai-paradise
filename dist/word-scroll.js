document.addEventListener('DOMContentLoaded', () => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const nodes = [];
  const excluded = 'script, style, noscript, svg, math, textarea, select, option, code, pre, [contenteditable], .visually-hidden, .scroll-text-run';
  while (walker.nextNode()) {
    const node = walker.currentNode;
    if (!/[\p{L}\p{N}]/u.test(node.textContent) || node.parentElement?.closest(excluded)) continue;
    nodes.push(node);
  }

  let wordIndex = 0;
  for (const node of nodes) {
    const run = document.createElement('scroll-run');
    run.className = 'scroll-text-run';
    for (const part of node.textContent.match(/\s+|\S+/gu) || []) {
      if (/[\p{L}\p{N}]/u.test(part)) {
        if (wordIndex++ % 2 === 0) {
          const word = document.createElement('scroll-word');
          word.className = 'scroll-word';
          word.textContent = part;
          run.append(word);
          continue;
        }
      }
      run.append(document.createTextNode(part));
    }
    node.replaceWith(run);
  }

  let stopTimer;
  addEventListener('scroll', () => {
    document.body.classList.add('site-word-scrolling');
    clearTimeout(stopTimer);
    stopTimer = setTimeout(() => document.body.classList.remove('site-word-scrolling'), 220);
  }, { passive: true });
});
