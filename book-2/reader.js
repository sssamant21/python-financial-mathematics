const outline = document.querySelector('#outline');
const desktop = matchMedia('(min-width: 64rem)');
outline.open = desktop.matches;
desktop.addEventListener('change', e => { outline.open = e.matches; });
if (!outline.querySelector('a')) outline.hidden = true;
(() => {
  const selector = '.table-wrap,.scroll,.formula,.math-wrap,pre';
  const blocks = [...document.querySelectorAll(selector)];
  function refresh() {
    const wide = blocks.map(el => el.clientWidth > 0 && el.scrollWidth > el.clientWidth);
    blocks.forEach((el, i) => {
      if (wide[i]) {
        const kind = el.matches('pre') ? 'Code or output' :
          el.matches('.scroll,.table-wrap') ? 'Table' : 'Formula';
        el.tabIndex = 0;
        el.setAttribute('role', 'group');
        el.setAttribute('aria-label', kind + '. Scroll horizontally with the left and right arrow keys.');
      } else {
        for (const attr of ['tabindex','role','aria-label']) el.removeAttribute(attr);
      }
    });
  }
  let queued = false;
  function schedule() {
    if (!queued) requestAnimationFrame(() => { queued = false; refresh(); });
    queued = true;
  }
  window.addEventListener('resize',schedule);
  document.addEventListener('toggle',schedule,true);
  document.fonts.ready.then(refresh);
  document.fonts.addEventListener('loadingdone',schedule);
  const observer = new ResizeObserver(schedule);
  blocks.forEach(el => observer.observe(el));
  refresh();
})();
