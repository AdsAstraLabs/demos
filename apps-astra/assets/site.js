(function () {
  // mobile menu
  var b = document.querySelector('.menu-btn'), m = document.getElementById('mnav');
  if (b && m) b.addEventListener('click', function () {
    var o = b.getAttribute('aria-expanded') === 'true';
    b.setAttribute('aria-expanded', String(!o)); b.setAttribute('aria-label', o ? 'Open menu' : 'Close menu');
    m.classList.toggle('open', !o);
  });

  // reveal on scroll
  var els = [].slice.call(document.querySelectorAll('.reveal'));
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add('is-in'); });
  // safety net: never leave content hidden
  setTimeout(function () { els.forEach(function (el) { el.classList.add('is-in'); }); }, 3500);

  // sticky phone CTA after the hero
  var s = document.querySelector('.sticky-cta');
  if (s) {
    var onS = function () {
      var nearEnd = window.innerHeight + window.scrollY > document.body.scrollHeight - 700;
      s.classList.toggle('show', window.scrollY > 520 && !nearEnd);
    };
    window.addEventListener('scroll', onS, { passive: true }); onS();
  }

  // fee calculator (old software's cost only)
  var c = document.getElementById('calc');
  if (c) {
    var g = function (id) { var v = parseFloat(document.getElementById(id).value); return isFinite(v) && v > 0 ? v : 0; };
    var out = document.getElementById('c-out');
    var run = function () {
      var y = g('c-sales') * g('c-pct') / 100 * 12 + g('c-plan') * 12;
      out.textContent = '$' + Math.round(y).toLocaleString('en-US');
    };
    c.addEventListener('input', run); run();
  }

  // demo request: posts to the site API (appsastra.com); falls back to a filled-in email if that fails
  var f = document.getElementById('demo-form');
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    var msg = document.getElementById('form-msg');
    var btn = f.querySelector('button[type=submit]');
    var d = {}; [].forEach.call(f.elements, function (el) { if (el.name) d[el.name] = (el.value || '').trim(); });
    if (!d.name || !d.business || !/^\S+@\S+\.\S+$/.test(d.email)) {
      msg.textContent = 'Please add your name, business name and a valid email.';
      (!d.name ? f.name : !d.business ? f.business : f.email).focus();
      return;
    }
    var mail = function () {
      var body = ['Name: ' + d.name, 'Business: ' + d.business, 'Website or Instagram: ' + d.website,
        'Email: ' + d.email, 'Phone: ' + (d.phone || ''), 'Books with now: ' + d.platform, '', 'What I wish it did:', d.notes, ''].join('\n');
      location.href = 'mailto:luke@adsastralabs.org?subject=' + encodeURIComponent('Free demo: ' + d.business) + '&body=' + encodeURIComponent(body);
      msg.textContent = 'Your email app should open with everything filled in. Just press send.';
    };
    var api = f.getAttribute('data-api');
    if (!api) return mail();
    btn.disabled = true; msg.textContent = 'Sending...';
    fetch(api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok && j.ok, j: j }; }); })
      .then(function (r) {
        if (!r.ok) throw new Error('send failed');
        f.reset(); btn.disabled = false;
        msg.textContent = 'Thanks ' + d.name.split(' ')[0] + '! We got your request and will be in touch by email soon.';
      })
      .catch(function () { btn.disabled = false; mail(); });
  });
})();
