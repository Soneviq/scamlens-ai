const menu = document.querySelector('#menu');
const nav = document.querySelector('#navigation');
function toggleMenu(open) {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
}
menu.addEventListener('click', () => {
  const opening = !nav.classList.contains('open');
  toggleMenu(opening);
  if (opening) nav.querySelector('a').focus();
});
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && nav.classList.contains('open')) {
    toggleMenu(false);
    menu.focus();
  }
});
document.addEventListener('click', (event) => {
  if (!menu.contains(event.target)) toggleMenu(false);
});
document.addEventListener('focusin', (event) => {
  if (!nav.contains(event.target) && event.target !== menu) toggleMenu(false);
});

const sections = [...nav.querySelectorAll('a[href^="#"]')];
function setCurrentSection() {
  const atEnd = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
  const current = atEnd
    ? sections.at(-1)
    : sections.findLast((link) => document.querySelector(link.hash).getBoundingClientRect().top <= 110);
  for (const link of sections) {
    if (link === current) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
}
if (sections.length) {
  setCurrentSection();
  window.addEventListener('scroll', setCurrentSection, { passive: true });
  window.addEventListener('resize', setCurrentSection);
}
const sample = document.querySelector('.sample');
document.querySelector('.scan-again')?.addEventListener('click', () => {
  sample.classList.remove('replay');
  void sample.offsetWidth;
  sample.classList.add('replay');
});
