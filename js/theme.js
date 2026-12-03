document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.getElementById('theme-toggle');
  if (!toggle) return;

  const setIcon = () => {
    const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    toggle.textContent = isDark ? '☀' : '☾';
    toggle.setAttribute('aria-label', isDark ? 'Switch to light theme' : 'Switch to dark theme');
  };

  toggle.addEventListener('click', () => {
    const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    if (isDark) {
      document.documentElement.removeAttribute('data-theme');
      localStorage.setItem('mythos-theme', 'light');
    } else {
      document.documentElement.setAttribute('data-theme', 'dark');
      localStorage.setItem('mythos-theme', 'dark');
    }
    setIcon();
  });

  setIcon();
});

// Mobile menu: the header nav links are hidden on narrow screens, so add a
// menu button that opens them as a drop-down panel. Built from the page's own
// nav links, so every page gets it without per-page markup.
document.addEventListener('DOMContentLoaded', () => {
  const header = document.querySelector('header');
  const nav = header && header.querySelector('nav');
  const themeBtn = document.getElementById('theme-toggle');
  if (!nav || !themeBtn) return;

  const panel = document.createElement('div');
  panel.className = 'mobile-menu';
  panel.id = 'mobile-menu';
  nav.querySelectorAll('a').forEach((a) => panel.appendChild(a.cloneNode(true)));
  header.appendChild(panel);

  const btn = document.createElement('button');
  btn.className = 'theme-toggle menu-toggle';
  btn.type = 'button';
  btn.textContent = '☰';
  btn.setAttribute('aria-label', 'Open menu');
  btn.setAttribute('aria-controls', 'mobile-menu');
  btn.setAttribute('aria-expanded', 'false');
  nav.insertBefore(btn, themeBtn);

  const setOpen = (open) => {
    header.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    btn.textContent = open ? '✕' : '☰';
  };
  btn.addEventListener('click', () => setOpen(!header.classList.contains('menu-open')));
  panel.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setOpen(false); });
  document.addEventListener('click', (e) => { if (!header.contains(e.target)) setOpen(false); });
});
