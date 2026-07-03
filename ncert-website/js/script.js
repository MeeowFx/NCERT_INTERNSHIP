// ===========================================================
// Mobile nav toggle
// ===========================================================
const navToggle = document.getElementById('navToggle');
const mainNav = document.getElementById('mainNav');

navToggle.addEventListener('click', () => {
  const isOpen = mainNav.classList.toggle('is-open');
  navToggle.setAttribute('aria-expanded', isOpen);
});

mainNav.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => {
    mainNav.classList.remove('is-open');
    navToggle.setAttribute('aria-expanded', 'false');
  });
});

// ===========================================================
// Department accordion
// ===========================================================
document.querySelectorAll('.dept-card__head').forEach(head => {
  head.addEventListener('click', () => {
    const card = head.closest('.dept-card');
    const body = card.querySelector('.dept-card__body');
    const isOpen = head.getAttribute('aria-expanded') === 'true';

    // close all others
    document.querySelectorAll('.dept-card__head').forEach(otherHead => {
      if (otherHead !== head) {
        otherHead.setAttribute('aria-expanded', 'false');
        otherHead.closest('.dept-card').querySelector('.dept-card__body').style.maxHeight = null;
      }
    });

    head.setAttribute('aria-expanded', String(!isOpen));
    body.style.maxHeight = isOpen ? null : body.scrollHeight + 'px';
  });
});

// open the first department card by default
const firstHead = document.querySelector('.dept-card__head');
if (firstHead) firstHead.click();

// ===========================================================
// Live status ticker — simulated SOC telemetry
// ===========================================================
const incidentCountEl = document.getElementById('incidentCount');
const lastScanEl = document.getElementById('lastScan');
const threatLevelEl = document.getElementById('threatLevel');

let incidentCount = 4812;
const threatLevels = [
  { label: 'GUARDED', cls: 'statusbar__value--alert' },
  { label: 'ELEVATED', cls: 'statusbar__value--alert' },
  { label: 'LOW', cls: 'statusbar__value--ok' }
];

function updateClock() {
  const now = new Date();
  const pad = n => String(n).padStart(2, '0');
  lastScanEl.textContent = `${pad(now.getHours())}:${pad(now.getMinutes())}:${pad(now.getSeconds())}`;
}
updateClock();
setInterval(updateClock, 1000);

setInterval(() => {
  incidentCount += Math.floor(Math.random() * 3);
  incidentCountEl.textContent = incidentCount.toLocaleString();
}, 4000);

setInterval(() => {
  const next = threatLevels[Math.floor(Math.random() * threatLevels.length)];
  threatLevelEl.textContent = next.label;
  threatLevelEl.className = 'statusbar__value ' + next.cls;
}, 15000);

// ===========================================================
// Contact form (front-end only — no backend wired up)
// ===========================================================
const contactForm = document.getElementById('contactForm');
const formNote = document.getElementById('formNote');

contactForm.addEventListener('submit', (e) => {
  e.preventDefault();
  formNote.textContent = 'Report received. An analyst will follow up shortly.';
  contactForm.reset();
});

// ===========================================================
// Header shadow on scroll
// ===========================================================
const header = document.getElementById('siteHeader');
window.addEventListener('scroll', () => {
  if (window.scrollY > 8) {
    header.style.boxShadow = '0 10px 30px -20px rgba(0,0,0,0.6)';
  } else {
    header.style.boxShadow = 'none';
  }
});
