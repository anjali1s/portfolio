const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

// Mobile menu
const menu = document.getElementById('menu'), nav = document.getElementById('nav');
const setMenu = open => { nav.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); };
menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
nav.addEventListener('click', () => setMenu(false));
addEventListener('keydown', e => e.key === 'Escape' && setMenu(false));

// Scroll reveal
const io = new IntersectionObserver(list => list.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('show'); io.unobserve(e.target); }
}), { threshold: 0.05 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

// Typing line
const typed = document.getElementById('typed');
if (typed && !calm) {
  const words = typed.dataset.words.split('|');
  let w = 0, n = words[0].length, step = -1;
  const tick = () => {
    n += step;
    typed.textContent = words[w].slice(0, n);
    let wait = step < 0 ? 40 : 80;
    if (n === 0) { step = 1; w = (w + 1) % words.length; }
    else if (n === words[w].length) { step = -1; wait = 1800; }
    setTimeout(tick, wait);
  };
  setTimeout(tick, 1800);
}

// Notifications
document.querySelectorAll('.toast').forEach(t => {
  t.querySelector('button').addEventListener('click', () => t.remove());
  setTimeout(() => t.remove(), 6000);
});

// Contact form (the server validates again)
const form = document.getElementById('form');
if (form) {
  form.noValidate = true;
  const rules = {
    name: v => v.length < 2 ? 'Enter at least 2 characters.' : /^(?=.*\p{L})[\p{L}\p{M} .'’-]+$/u.test(v) ? '' : 'Use letters, spaces, apostrophes, dots or hyphens only.',
    email: v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? '' : 'Enter a valid email address.',
    phone: v => !v || (/^\+?[0-9 ()-]+$/.test(v) && /^\d{7,15}$/.test(v.replace(/\D/g, ''))) ? '' : 'Enter a valid phone number with 7 to 15 digits.',
    subject: v => v.length < 3 ? 'Enter at least 3 characters.' : '',
    message: v => v.length < 10 ? 'Enter at least 10 characters.' : v.length > 500 ? 'Keep it within 500 characters.' : ''
  };
  const check = field => {
    const value = field.value.trim();
    const error = !value && field.required ? 'This field is required.' : rules[field.name](value);
    document.getElementById(field.name + '-error').textContent = error;
    field.setAttribute('aria-invalid', Boolean(error));
    return !error;
  };
  const fields = Object.keys(rules).map(n => form.elements[n]);
  fields.forEach(f => f.addEventListener('input', () => {
    if (document.getElementById(f.name + '-error').textContent) check(f);
  }));
  const button = form.querySelector('[type=submit]');
  form.addEventListener('submit', e => {
    const bad = fields.filter(f => !check(f));
    if (bad.length) { e.preventDefault(); bad[0].focus(); }
    else { button.disabled = true; button.textContent = 'Sending…'; }
  });
  addEventListener('pageshow', () => { button.disabled = false; button.textContent = 'Send message'; });
}

// Background particle network
(() => {
  const canvas = document.createElement('canvas');
  canvas.id = 'bg';
  canvas.setAttribute('aria-hidden', 'true');
  document.body.prepend(canvas);
  const ctx = canvas.getContext('2d');
  let w, h, dots;
  const draw = () => {
    ctx.clearRect(0, 0, w, h);
    dots.forEach((d, i) => {
      if (!calm) {
        d.x = (d.x + d.vx + w) % w;
        d.y = (d.y + d.vy + h) % h;
      }
      ctx.fillStyle = i % 6 ? '#7fb0ffaa' : '#ffbd59';
      ctx.beginPath();
      ctx.arc(d.x, d.y, 1.8, 0, Math.PI * 2);
      ctx.fill();
      for (const o of dots.slice(i + 1)) {
        const gap = Math.hypot(d.x - o.x, d.y - o.y);
        if (gap < 130) {
          ctx.strokeStyle = `rgba(127,176,255,${0.25 * (1 - gap / 130)})`;
          ctx.beginPath();
          ctx.moveTo(d.x, d.y);
          ctx.lineTo(o.x, o.y);
          ctx.stroke();
        }
      }
    });
    if (!calm) requestAnimationFrame(draw);
  };
  const size = () => {
    w = canvas.width = innerWidth;
    h = canvas.height = innerHeight;
    dots = Array.from({ length: Math.min(90, Math.floor(w * h / 14000)) }, () => ({
      x: Math.random() * w, y: Math.random() * h,
      vx: (Math.random() - 0.5) * 0.5, vy: (Math.random() - 0.5) * 0.5
    }));
    if (calm) draw();
  };
  addEventListener('resize', size);
  size();
  if (!calm) draw();
})();
