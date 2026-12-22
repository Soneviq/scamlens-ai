import { scenarios } from './scenarios.js';

const demo = document.querySelector('.workbench');
const find = (selector) => demo.querySelector(selector);
const reveal = find('#reveal');
const analysis = find('#analysis');
const picker = find('#picker');
const message = find('#message');
const visited = new Set();
const labels = {
  risk: 'Suspicious',
  clear: 'No obvious warning signs',
  verify: 'Further verification needed',
};
const explanations = [
  ['noticed', 'What we noticed'],
  ['reason', 'Why it matters'],
  ['action', 'What you can do next'],
  ['uncertainty', 'What remains uncertain'],
];

let current = 0;
let timer;
const buttons = scenarios.map(({ title }, index) => {
  const button = document.createElement('button');
  const number = document.createElement('span');
  button.append(number, document.createTextNode(title));
  button.addEventListener('click', () => select(index, picker.offsetWidth > 0));
  find('#examples').append(button);
  find('#progress').append(document.createElement('span'));
  return button;
});

function updateProgress() {
  find('#count').textContent = visited.size + ' of ' + scenarios.length + ' reviewed';
  buttons.forEach((button, index) => {
    const done = visited.has(index);
    button.classList.toggle('done', done);
    button.setAttribute('aria-pressed', String(current === index));
    if (done) button.setAttribute('aria-label', '✓ ' + scenarios[index].title + ', reviewed');
    else button.removeAttribute('aria-label');
    button.firstChild.textContent = done ? '✓' : index + 1;
    find('#progress').children[index].classList.toggle('done', done);
  });
}

function renderText(highlight) {
  const parts = scenarios[current].message.split('*');
  find('#text').replaceChildren(
    ...parts.map((part, index) => {
      if (!highlight || index % 2 === 0) return part;
      const mark = document.createElement('mark');
      mark.textContent = part;
      return mark;
    }),
  );
}

function select(index, focus = false) {
  clearTimeout(timer);
  current = index;
  picker.setAttribute('aria-expanded', 'false');
  updateProgress();
  const item = scenarios[current];
  find('#number').textContent = 'Example ' + (current + 1) + ' of ' + scenarios.length;
  find('#scenario').textContent = item.title;
  find('#from').textContent = item.sender;
  message.classList.remove('scanning');
  renderText(false);
  analysis.hidden = true;
  find('fieldset').hidden = false;
  demo.querySelectorAll('input').forEach((input) => (input.checked = false));
  reveal.hidden = false;
  reveal.disabled = true;
  reveal.querySelector('span').textContent = 'Reveal Analysis';
  find('#status').textContent = item.title + ' selected';
  if (focus) find('#scenario').focus();
}

function showAnalysis() {
  const item = scenarios[current];
  message.classList.remove('scanning');
  visited.add(current);
  updateProgress();
  renderText(true);
  reveal.hidden = true;
  analysis.className = item.assessment;
  analysis.hidden = false;
  find('#verdict').textContent = labels[item.assessment];
  find('dl').replaceChildren();
  for (const [key, label] of explanations) {
    const term = document.createElement('dt');
    term.textContent = label;
    const detail = document.createElement('dd');
    detail.textContent = item[key];
    find('dl').append(term, detail);
  }
  find('#status').textContent = 'Walkthrough ready. ' + find('#count').textContent;
  find('#verdict').focus({ preventScroll: true });
  message.scrollIntoView({ block: 'start' });
}

// The choice only unlocks the button. The assessment never reads the answer.
find('fieldset').addEventListener('change', () => (reveal.disabled = false));
reveal.addEventListener('click', () => {
  reveal.disabled = true;
  find('fieldset').hidden = true;
  find('input:checked').checked = false;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    showAnalysis();
    return;
  }
  message.classList.add('scanning');
  find('#status').textContent = reveal.querySelector('span').textContent = 'Illustrating scan…';
  timer = setTimeout(showAnalysis, 900);
});
picker.addEventListener('click', () => {
  picker.setAttribute('aria-expanded', String(picker.getAttribute('aria-expanded') !== 'true'));
});
window.addEventListener('pagehide', () => {
  visited.clear();
  select(0);
});
find('.reset').addEventListener('click', () => {
  visited.clear();
  select(0, true);
});
find('#next').addEventListener('click', () => {
  let index = (current + 1) % scenarios.length;
  while (visited.size < scenarios.length && visited.has(index)) {
    index = (index + 1) % scenarios.length;
  }
  select(index, true);
});
demo.hidden = false;
select(0);
