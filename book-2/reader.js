const outline = document.querySelector('#outline');
const desktop = matchMedia('(min-width: 64rem)');
outline.open = desktop.matches;
desktop.addEventListener('change', e => { outline.open = e.matches; });
if (!outline.querySelector('a')) outline.hidden = true;
function sizeRegions() {
  for (const el of document.querySelectorAll('.scroll,pre,.formula')) {
    if (el.scrollWidth > el.clientWidth) {
      el.tabIndex = 0;
      el.setAttribute('role','group');
      const kind = el.matches('pre') ? 'Code or output' : el.matches('.scroll') ? 'Table' : 'Formula';
      el.setAttribute('aria-label',kind + ', scroll horizontally with arrow keys');
    } else {
      for (const name of ['tabindex','role','aria-label']) el.removeAttribute(name);
    }
  }
}
window.addEventListener('resize',sizeRegions);
document.addEventListener('toggle',sizeRegions,true);
document.fonts.ready.then(sizeRegions);
sizeRegions();
