import examples from './examples.js';

const copy = {
  en: {
    title: 'Payment verification experiment | ScamLens AI',
    languages: 'Language',
    options: 'Fictional example',
    phase: 'Research experiment · V13',
    headline: 'Verify before you pay.',
    premise: 'Expecting a delivery or refund? Check the payment request separately.',
    expected: 'What you expect',
    fiction: 'Fictional message',
    unknown: 'What remains unverified',
    show: 'Show one way to check',
    hide: 'Hide verification step',
    verify: 'Check independently',
    limits:
      'Simulated walkthrough with fixed examples. No AI, sender check or payment takes place. Your choices stay on this page.',
  },
  el: {
    title: 'Πείραμα επαλήθευσης πληρωμής | ScamLens AI',
    languages: 'Γλώσσα',
    options: 'Φανταστικό παράδειγμα',
    phase: 'Ερευνητικό πείραμα · V13',
    headline: 'Έλεγξε πριν πληρώσεις.',
    premise:
      'Ακόμη κι αν περιμένεις κάτι, μπορεί να σου ζητήσουν μια απρόσμενη πληρωμή. Κάνε μια παύση πριν στείλεις χρήματα.',
    expected: 'Τι περιμένεις',
    fiction: 'Φανταστικό μήνυμα',
    unknown: 'Τι μένει ανεπιβεβαίωτο',
    show: 'Δες έναν τρόπο ελέγχου',
    hide: 'Απόκρυψη βήματος',
    verify: 'Ανεξάρτητος έλεγχος',
    limits:
      'Προσομοίωση με προκαθορισμένα παραδείγματα. Δεν γίνεται ανάλυση με τεχνητή νοημοσύνη, έλεγχος αποστολέα ή πληρωμή. Οι επιλογές σου μένουν στη σελίδα.',
  },
};

const element = (id) => document.getElementById(id);
const switches = document.querySelectorAll('#languages button');
const options = document.querySelectorAll('#options button');
let language = 'en';
let selected = 0;

function toggleStep(open) {
  element('step').hidden = !open;
  element('show').setAttribute('aria-expanded', String(open));
  element('show').querySelector('span').textContent = copy[language][open ? 'hide' : 'show'];
}

function render() {
  const ui = copy[language];
  document.documentElement.lang = language;
  document.title = ui.title;
  for (const id of ['languages', 'options']) element(id).setAttribute('aria-label', ui[id]);
  for (const id of ['phase', 'headline', 'premise', 'expected', 'fiction', 'limits'])
    element(id).textContent = ui[id];
  for (const id of ['unknown', 'verify']) element(id).querySelector('span').textContent = ui[id];
  switches.forEach((button) => button.setAttribute('aria-pressed', String(button.lang === language)));
  options.forEach((button, i) => {
    button.setAttribute('aria-pressed', String(i === selected));
    button.querySelector('span').textContent = examples[i][language].name;
  });
  const fields = ['context', 'sender', 'opening', 'request', 'gap', 'action'];
  fields.forEach((id) => (element(id).textContent = examples[selected][language][id]));
  toggleStep(!element('step').hidden);
}

switches.forEach((button) =>
  button.addEventListener('click', () => {
    language = button.lang;
    render();
  }),
);
options.forEach((button, i) =>
  button.addEventListener('click', () => {
    selected = i;
    toggleStep(false);
    render();
  }),
);
element('show').addEventListener('click', () => toggleStep(element('step').hidden));
render();
