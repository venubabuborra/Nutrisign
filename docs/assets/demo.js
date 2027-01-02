/* Demo shell: screen list, deep links (#/screen) and the top bar shared by every page. */
(function () {
  const APP = [
    ['Demo paths', [
      ['path-1', '1 · Possible need', { start: 'gaps', path: 'need' }],
      ['path-2', '2 · No need found', { start: 'gaps', path: 'noneed' }],
      ['path-3', '3 · Not enough information', { start: 'gaps', path: 'missing' }],
      ['path-4', '4 · Allergy: product excluded', { start: 'matches', path: 'allergy' }],
      ['path-4b', '4 · Allergy not known: paused', { start: 'matches', path: 'unknown' }],
      ['path-5', '5 · Professional hold', { start: 'gaps', path: 'hold' }],
      ['path-6', '6 · Compare two products', { start: 'compare', path: 'need', picks: [1, 3] }],
      ['path-6b', '6 · No suitable product', { start: 'matches', path: 'nosuit' }],
      ['path-7', '7 · Consent refused', { start: 'consent' }],
      ['path-7b', '7 · Refuse to share with a brand', { start: 'product', sheet: 'lead' }],
      ['path-8', '8 · Reviewed safety rule (admin)', { href: 'admin.html#/rules' }]]],
    ['Get started', [
      ['welcome', 'Welcome'], ['elig', 'Age, country, language'], ['stopped', 'Not available yet'], ['otp', 'Sign in (OTP)'], ['consent', 'Consent'],
      ['general', 'General guidance (declined)'], ['profile', 'About you'], ['assess', 'Assessment']]],
    ['Results and products', [
      ['gaps', 'Today · protein and fibre'], ['matches', 'Discover · products'], ['product', 'Product detail'],
      ['product-lead', 'Contact the brand', { start: 'product', sheet: 'lead' }],
      ['compare', 'Compare products'], ['compare-mixed', 'Cannot be compared', { start: 'compare', picks: [1, 2] }]]],
    ['Safety and help', [
      ['review-hold', 'Review · answer missing', { start: 'review', path: 'unknown' }],
      ['review', 'Review · see a professional', { path: 'hold' }],
      ['review-stop', 'Review · stop', { start: 'review', path: 'stop' }],
      ['report', 'Report a side effect'], ['urgent', 'Urgent help']]],
    ['Account', [['progress', 'Progress'], ['me', 'You and privacy'], ['lab', 'Lab results (later phase)']]],
    ['Future concept · shop', [
      ['product-seller', 'Buy from seller', { start: 'product', sheet: 'seller' }],
      ['cart', 'Cart'], ['checkout', 'Checkout'], ['pay', 'Payment · UPI'],
      ['pay-card', 'Payment · card', { start: 'pay', method: 'credit' }],
      ['pay-nb', 'Payment · netbanking', { start: 'pay', method: 'nb' }],
      ['paying', 'Processing payment'], ['success', 'Order placed'], ['failed', 'Payment failed'],
      ['track', 'Track order'], ['orders', 'My orders']]]
  ];
  const ADMIN = [
    ['Console', [['signin', 'Sign in (MFA)'], ['overview', 'Overview']]],
    ['Catalogue', [['products', 'Products'], ['editor', 'Edit product'],
      ['editor-nutrition', 'Edit · serving and nutrition', { start: 'editor', tab: 'nutrition' }],
      ['editor-allergens', 'Edit · allergens', { start: 'editor', tab: 'allergens' }],
      ['editor-media', 'Edit · documents', { start: 'editor', tab: 'media' }],
      ['editor-evidence', 'Edit · evidence and claims', { start: 'editor', tab: 'claims' }],
      ['importer', 'Import dry run'], ['fields', 'Product fields'], ['review', 'Gate reviews'],
      ['gate', 'Gate review · one product'], ['gate-release', 'Gate review · release signatures', { start: 'gate', gp: 3, gs: 7 }], ['brands', 'Brands']]],
    ['Knowledge and rules', [['ingredients', 'Ingredients'], ['evidence', 'References and evidence'], ['needs', 'Need states and policies'],
      ['rules', 'Safety rules'], ['trace', 'Decision trace']]],
    ['Governance', [['leads', 'Leads'], ['feedback', 'Customer feedback'], ['incidents', 'Incidents'], ['audit', 'Audit log'], ['gateSetup', 'Gate setup']]],
    ['Users and access', [['users', 'Users'], ['user', 'One user'], ['roles', 'Roles and permissions'], ['userRoles', 'User roles'], ['access', 'Access history']]],
    ['Future concept', [['analytics', 'App analytics'], ['orders', 'Orders'], ['commerce', 'Sales funnel'], ['customers', 'Customer activity']]],
    ['Brand portal · Phase 2', [['brandHome', 'Brand dashboard'], ['brandLeads', 'Brand leads']]]
  ];

  function topbar(active) {
    const links = [['app.html', 'Mobile app', 'app'], ['admin.html', 'Admin web', 'admin']];
    const bar = document.createElement('header');
    bar.className = 'demo-bar';
    bar.innerHTML = '<a class="brand" href="app.html"><span class="logo"></span>Nutrisign <em>demo</em></a><nav>' +
      links.map(([href, label, key]) => '<a href="' + href + '"' + (key === active ? ' class="on" aria-current="page"' : '') + '>' + label + '</a>').join('') + '</nav>';
    document.body.prepend(bar);
    // Phone demo mode: a small floating button opens the page links and the screen list.
    const fab = document.createElement('button');
    fab.className = 'm-fab'; fab.type = 'button'; fab.setAttribute('aria-label', 'Demo menu');
    fab.innerHTML = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"></path></svg>';
    const sheet = document.createElement('div');
    sheet.className = 'm-sheet';
    sheet.innerHTML = '<div class="in" role="dialog" aria-label="Demo menu"><button class="close" type="button">Close</button><div class="links">' +
      links.map(([href, label, key]) => '<a href="' + href + '"' + (key === active ? ' class="on"' : '') + '>' + label + '</a>').join('') + '</div></div>';
    const close = () => sheet.removeAttribute('open');
    fab.onclick = () => sheet.setAttribute('open', '');
    sheet.onclick = (e) => { if (e.target === sheet || e.target.classList.contains('close')) close(); };
    document.body.append(fab, sheet);
    const picker = document.getElementById('picker');
    if (picker) {
      const lbl = document.createElement('label');
      lbl.style.cssText = 'display:flex;flex-direction:column;gap:6px;font-weight:700;font-size:13px;color:#56635D';
      lbl.textContent = 'Jump to screen';
      const sel = picker.cloneNode(false); sel.id = 'mpicker'; sel.style.display = 'block'; sel.className = '';
      lbl.append(sel); sheet.querySelector('.in').append(lbl);
      // mirror options once the prototype fills the main picker
      setTimeout(() => { sel.innerHTML = picker.innerHTML; sel.value = picker.value; }, 0);
      sel.onchange = () => { picker.value = sel.value; picker.onchange(); close(); };
      window.addEventListener('hashchange', () => { sel.value = picker.value; });
      new MutationObserver(() => { sel.value = picker.value; }).observe(picker, { attributes: true, childList: true, subtree: true });
    }
  }
  // Scale the 390x844 phone design to fill a real phone screen.
  function fitPhone() {
    const f = () => document.documentElement.style.setProperty('--fit', Math.min(window.innerWidth / 390, window.innerHeight / 844));
    f(); window.addEventListener('resize', f);
  }

  // A screen-list prototype page: sidebar of screens + the live component.
  function prototype({ file, groups, stateKey, defaultKey, mountEl, listEl, selectEl }) {
    const flat = [];
    groups.forEach(([, items]) => items.forEach((it) => flat.push(it)));
    const byKey = Object.fromEntries(flat.map((it) => [it[0], it]));
    let mountKey = null;

    listEl.innerHTML = groups.map(([g, items]) => '<div class="grp">' + g + '</div>' +
      items.map(([k, l, x]) => '<a href="' + (x && x.href || '#/' + k) + '" data-k="' + k + '">' + l + '</a>').join('')).join('');
    selectEl.innerHTML = groups.map(([g, items]) => '<optgroup label="' + g + '">' +
      items.map(([k, l]) => '<option value="' + k + '">' + l + '</option>').join('') + '</optgroup>').join('');
    selectEl.onchange = () => { const x = byKey[selectEl.value][2]; location.href = x && x.href || '#/' + selectEl.value; };

    function mark(k) {
      listEl.querySelectorAll('a').forEach((a) => a.classList.toggle('on', a.dataset.k === k));
      if (byKey[k]) { selectEl.value = k; const mp = document.getElementById('mpicker'); if (mp) mp.value = k; }
    }
    // Follow in-prototype clicks: keep the list and the URL on the current screen.
    function observe(state) {
      const cur = state[stateKey];
      if (!cur) return;
      let k = cur;
      const m = byKey[mountKey];
      if (m && m[2] && m[2].start === cur) k = mountKey; // still on a variant entry
      if (!byKey[k]) return;
      mark(k);
      if (location.hash !== '#/' + k) history.replaceState(null, '', '#/' + k);
    }
    function go() {
      const k = (location.hash.match(/^#\/(.+)$/) || [])[1];
      const key = byKey[k] && !(byKey[k][2] || {}).href ? k : defaultKey;
      if (key === mountKey) return;
      mountKey = key;
      const it = byKey[key];
      const props = Object.assign({ start: key }, it[2] || {}, { __observe: observe, key: key + ':' + Date.now() });
      DC.load(file).then((f) => DC.render(DC.h(f.Cls, props), mountEl));
      mark(key);
      window.scrollTo(0, 0);
    }
    window.addEventListener('hashchange', () => { mountKey = null; go(); });
    go();
  }

  window.Demo = { APP, ADMIN, topbar, prototype, fitPhone };
})();
