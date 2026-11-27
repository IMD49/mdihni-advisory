/* Mdihni Advisory — progressive enhancement. No cookies, storage, trackers or network calls. */
(() => {
  'use strict';
  const root = document.documentElement;
  const nl = root.lang === 'nl';
  const t = (en, dutch) => (nl ? dutch : en);
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* Entry: wait briefly for the real fonts so headings do not swap mid-animation.
     No requestAnimationFrame here: background tabs pause it, and content must never stay hidden. */
  let started = false;
  const ready = () => { if (!started) { started = true; root.classList.add('ready'); } };
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => setTimeout(ready, 30), ready);
  setTimeout(ready, 600);

  /* Smooth wheel scrolling (Lenis, local copy). Touch keeps native scrolling; reduced motion keeps native too. */
  let lenis = null;
  if (!reduced.matches && typeof window.Lenis === 'function') {
    lenis = new window.Lenis({
      lerp: 0.11,            // easing per frame: smooth, but follows the wheel closely
      wheelMultiplier: 0.95,
      smoothWheel: true,
      syncTouch: false,
      autoRaf: true,
      anchors: { offset: -90 }
    });
    window.__lenis = lenis;
  }

  /* Header: solid once scrolled; slides away while reading down, returns when scrolling up. */
  const header = document.querySelector('.site-header');
  if (header) {
    let lastY = window.scrollY, ticking = false;
    const update = () => {
      const y = window.scrollY;
      header.classList.toggle('is-solid', y > 24);
      const menuOpen = document.body.classList.contains('menu-open');
      if (!menuOpen && Math.abs(y - lastY) > 6) header.classList.toggle('is-hidden', y > lastY && y > 320);
      if (y < 320) header.classList.remove('is-hidden');
      lastY = y; ticking = false;
    };
    window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    header.addEventListener('focusin', () => header.classList.remove('is-hidden'));
    update();
  }

  /* Mobile menu with focus containment and Escape. */
  const btn = document.querySelector('.menu-btn');
  const menu = document.getElementById('mobile-menu');
  if (btn && menu) {
    const outside = [document.querySelector('main'), document.querySelector('footer')];
    const setMenu = (open, restore) => {
      document.body.classList.toggle('menu-open', open);
      if (header) header.classList.remove('is-hidden');
      if (lenis) { if (open) lenis.stop(); else lenis.start(); }
      btn.setAttribute('aria-expanded', String(open));
      btn.setAttribute('aria-label', open ? t('Close menu', 'Menu sluiten') : t('Open menu', 'Menu openen'));
      menu.inert = !open;
      outside.forEach(el => { if (el) el.inert = open; });
      if (open) { const first = menu.querySelector('a'); if (first) first.focus({ preventScroll: true }); }
      else if (restore) btn.focus();
    };
    menu.inert = true;
    btn.addEventListener('click', () => setMenu(btn.getAttribute('aria-expanded') !== 'true'));
    menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setMenu(false)));
    document.addEventListener('keydown', e => {
      if (btn.getAttribute('aria-expanded') !== 'true') return;
      if (e.key === 'Escape') { setMenu(false, true); return; }
      if (e.key === 'Tab') {
        const stops = [btn, ...menu.querySelectorAll('a')];
        const first = stops[0], last = stops[stops.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    window.matchMedia('(min-width: 961px)').addEventListener('change', e => { if (e.matches) setMenu(false); });
  }

  /* Reveal sections as they enter. Staggered groups animate their children, never parent and child both. */
  const groups = [...document.querySelectorAll('[data-reveal]')];
  groups.forEach(g => { if (g.hasAttribute('data-stagger')) [...g.children].forEach((c, i) => c.style.setProperty('--d', Math.min(i * 0.09, 0.45) + 's')); });
  if (reduced.matches || !('IntersectionObserver' in window)) groups.forEach(g => g.classList.add('in'));
  else {
    const io = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) { entry.target.classList.add('in'); io.unobserve(entry.target); }
    }), { rootMargin: '0px 0px -10% 0px', threshold: 0.01 });
    groups.forEach(g => io.observe(g));
  }

  const year = document.getElementById('year');
  if (year) year.textContent = String(new Date().getFullYear());

  /* Contact: copy an address to the clipboard, with visible confirmation. */
  document.querySelectorAll('[data-copy]').forEach(button => {
    const state = document.getElementById(button.getAttribute('aria-describedby'));
    button.addEventListener('click', async () => {
      const value = button.getAttribute('data-copy');
      let ok = false;
      try { if (navigator.clipboard && window.isSecureContext) { await navigator.clipboard.writeText(value); ok = true; } } catch (err) { ok = false; }
      if (!ok) {
        const ta = document.createElement('textarea');
        ta.value = value; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select();
        try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
        ta.remove();
      }
      if (state) state.textContent = ok ? t('Copied: ', 'Gekopieerd: ') + value : t('Copying is not available here. Select the address to copy it.', 'Kopiëren lukt hier niet. Selecteer het adres om het te kopiëren.');
    });
  });

  /* Working capital calculator: runs locally, stores nothing. */
  const calc = document.getElementById('wc-form');
  if (calc) {
    const locale = nl ? 'nl-NL' : 'en-GB';
    const eur = new Intl.NumberFormat(locale, { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 });
    const days = new Intl.NumberFormat(locale, { maximumFractionDigits: 0 });
    const out = id => document.getElementById(id);
    const parse = value => {
      let s = String(value).trim().replace(/[€\s]/g, '');
      if (!s) return NaN;
      if (/^\d{1,3}([.,]\d{3})+$/.test(s)) s = s.replace(/[.,]/g, '');      // 1.250.000 or 1,250,000
      else if (/^\d+,\d{1,2}$/.test(s)) s = s.replace(',', '.');             // 1250,50
      return /^\d+(\.\d+)?$/.test(s) ? Number(s) : NaN;
    };
    const names = ['revenue', 'cogs', 'receivables', 'inventory', 'payables', 'target'];
    const run = () => {
      const v = {}; let bad = false;
      names.forEach(n => {
        const el = calc.elements[n]; const num = parse(el.value);
        const positive = n === 'revenue' || n === 'cogs';
        const invalid = !(num >= 0) || (positive && !(num > 0)) || (n === 'target' && num > 365);
        el.setAttribute('aria-invalid', invalid ? 'true' : 'false');
        const err = document.getElementById(n + '-error');
        if (err) err.textContent = !invalid ? '' : positive ? t('Enter an amount above zero.', 'Vul een bedrag boven nul in.')
          : n === 'target' ? t('Enter 0 to 365 days.', 'Vul 0 tot 365 dagen in.') : t('Enter an amount of zero or more.', 'Vul een bedrag van nul of meer in.');
        if (invalid) bad = true; v[n] = num;
      });
      const live = out('wc-live');
      if (bad) { live.textContent = t('Check the highlighted inputs to update the results.', 'Controleer de gemarkeerde velden om de uitkomst bij te werken.'); return; }
      const dso = v.receivables / v.revenue * 365;
      const dio = v.inventory / v.cogs * 365;
      const dpo = v.payables / v.cogs * 365;
      const ccc = dso + dio - dpo;
      const nwc = v.receivables + v.inventory - v.payables;
      const freed = v.revenue / 365 * v.target;
      out('r-dso').textContent = days.format(dso);
      out('r-dio').textContent = days.format(dio);
      out('r-dpo').textContent = days.format(dpo);
      out('r-ccc').textContent = days.format(ccc);
      out('r-nwc').textContent = eur.format(nwc);
      out('r-freed').textContent = eur.format(freed);
      out('r-days').textContent = days.format(v.target);
      const total = Math.max(dio + dso, dpo, 1);
      const pct = x => Math.max(0, Math.min(100, x / total * 100)) + '%';
      out('seg-inv').style.left = '0%'; out('seg-inv').style.width = pct(dio);
      out('seg-ar').style.left = pct(dio); out('seg-ar').style.width = pct(dso);
      out('seg-ap').style.left = '0%'; out('seg-ap').style.width = pct(dpo);
      live.textContent = t('Cash conversion cycle: ', 'Kasconversiecyclus: ') + days.format(ccc) + t(' days. Net working capital: ', ' dagen. Netto werkkapitaal: ') + eur.format(nwc) + '.';
    };
    calc.addEventListener('input', run);
    calc.addEventListener('submit', e => { e.preventDefault(); run(); });
    calc.addEventListener('reset', () => setTimeout(run, 0));
    run();
  }
})();
