// The copied pages retain their visual interactions. Form submissions are local-only.
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('form').forEach((form) => {
    if (form.id === 'sai-quote-form') return;
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      event.stopImmediatePropagation();
      if (!form.reportValidity()) return;

      const wrapper = form.closest('.w-form');
      const done = wrapper?.querySelector('.w-form-done');
      const fail = wrapper?.querySelector('.w-form-fail');
      form.style.display = 'none';
      if (fail) fail.style.display = 'none';
      if (done) {
        done.innerHTML = '<div role="status">This is a demo copy. Your details were not sent. Connect a form service before accepting real requests.</div>';
        done.style.display = 'block';
      } else {
        const message = document.createElement('div');
        message.setAttribute('role', 'status');
        message.textContent = 'This is a demo copy. Your details were not sent.';
        form.parentElement?.appendChild(message);
      }
    }, true);
  });
});
