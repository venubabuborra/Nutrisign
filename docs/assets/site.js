/* Page list and address handling for the consumer website wireframe (website.html). */
(function () {
  const GROUPS = [
    ['Public pages', [['home', 'Home'], ['how', 'How it works'], ['checks', 'How we check products'], ['learn', 'Learn: food guides'], ['guide-protein-foods', 'Food guide (article)'],
      ['stories', 'Customer feedback'], ['about', 'About us'], ['brands', 'For brands'], ['apps', 'Get the app'], ['faq', 'Help and FAQ'], ['contact', 'Contact us'], ['sitemap', 'Site map'], ['notfound', 'Page not found']]],
    ['Policies', [['privacy', 'Privacy policy'], ['terms', 'Terms of use'], ['cookies', 'Cookie policy'], ['disclaimer', 'Health disclaimer'], ['refunds', 'Refunds and cancellations'], ['shipping', 'Delivery policy'],
      ['grievance', 'Raise a concern'], ['deletion', 'Delete your account'], ['accessibility', 'Accessibility']]],
    ['Get started', [['elig', 'Age, country, language'], ['stopped', 'Not available yet'], ['otp', 'Sign in (OTP)'], ['gate', 'Sign in needed'], ['consent', 'Consent'], ['general', 'General guidance (declined)'], ['profile', 'About you'], ['assess', 'Assessment']]],
    ['Results and products', [['gaps', 'My results: possible need', { path: 'need' }], ['gaps-noneed', 'My results: no need found', { start: 'gaps', path: 'noneed' }], ['gaps-missing', 'My results: not enough information', { start: 'gaps', path: 'missing' }],
      ['gaps-hold', 'My results: professional hold', { start: 'gaps', path: 'hold' }], ['matches', 'Products to consider'], ['matches-allergy', 'Products: allergy excluded', { start: 'matches', path: 'allergy' }],
      ['matches-unknown', 'Products: paused', { start: 'matches', path: 'unknown' }], ['matches-none', 'Products: none suitable', { start: 'matches', path: 'nosuit' }],
      ['product', 'Product detail'], ['product-lead', 'Contact the brand', { start: 'product', sheet: 'lead' }], ['compare', 'Compare products'], ['compare-mixed', 'Cannot be compared', { start: 'compare', picks: [1, 2] }]]],
    ['Safety and help', [['review', 'Review: see a professional', { path: 'hold' }], ['review-hold', 'Review: answer missing', { start: 'review', path: 'unknown' }], ['review-stop', 'Review: stop', { start: 'review', path: 'stop' }], ['report', 'Report a side effect'], ['urgent', 'Urgent help']]],
    ['Account', [['me', 'Account and privacy'], ['progress', 'Progress'], ['myfeedback', 'My feedback and its status'], ['feedback', 'Share feedback'], ['lab', 'Lab results (later phase)']]],
    ['Future concept: shop', [['product-seller', 'Buy from seller', { start: 'product', sheet: 'seller' }], ['cart', 'Cart'], ['checkout', 'Checkout'], ['pay', 'Payment: UPI'], ['pay-card', 'Payment: card', { start: 'pay', method: 'credit' }], ['pay-nb', 'Payment: netbanking', { start: 'pay', method: 'nb' }],
      ['paying', 'Processing payment'], ['success', 'Order placed'], ['failed', 'Payment failed'], ['orders', 'My orders'], ['track', 'Track order'], ['refund', 'Ask for a refund'], ['rate', 'Rate a product you bought']]]
  ];
  const byKey = {};
  GROUPS.forEach(([, items]) => items.forEach((it) => { byKey[it[0]] = it; }));
  const keyNow = () => (location.hash.match(/^#\/?(.+)$/) || [])[1] || 'home';
  const known = (k) => byKey[k] || /^guide-/.test(k);

  function start({ mountEl, listEl, selectEl }) {
    let inst = null, mounted = '', shown = '';
    listEl.innerHTML = GROUPS.map(([g, items]) => '<div class="grp">' + g + '</div>' + items.map(([k, l]) => '<a href="#' + k + '" data-k="' + k + '">' + l + '</a>').join('')).join('');
    selectEl.innerHTML = GROUPS.map(([g, items]) => '<optgroup label="' + g + '">' + items.map(([k, l]) => '<option value="' + k + '">' + l + '</option>').join('') + '</optgroup>').join('');
    function mark(k) {
      listEl.querySelectorAll('a').forEach((a) => a.classList.toggle('on', a.dataset.k === k));
      if (byKey[k]) { selectEl.value = k; const m = document.getElementById('mpicker'); if (m) m.value = k; document.title = 'Nutrisign · ' + byKey[k][1]; }
    }
    function url(k, push) { try { if (keyNow() !== k) history[push ? 'pushState' : 'replaceState'](null, '', '#' + k); } catch (e) { /* framed preview */ } }
    // Buttons change the screen inside the page; keep the address, title and scroll position in step.
    function observe(state) {
      const cur = state.screen || mounted;
      const m = byKey[mounted];
      const k = m && m[2] && m[2].start === cur ? mounted : cur;
      if (k === shown) return;
      const first = !shown; shown = k;
      mark(k); url(k, !first); window.scrollTo(0, 0);
    }
    // Opens a page on its own, signed in with sample answers where the page needs them.
    function open(k) {
      mounted = known(k) ? k : 'notfound'; shown = '';
      const x = (byKey[mounted] || [])[2] || {};
      const props = Object.assign({ start: mounted }, x, { __observe: observe, __inst: (i) => { inst = i; }, key: mounted + ':' + Date.now() });
      return DC.load('WebSite').then((f) => DC.render(DC.h(f.Cls, props), mountEl));
    }
    listEl.onclick = (e) => { const a = e.target.closest('a'); if (!a) return; e.preventDefault(); url(a.dataset.k, true); open(a.dataset.k); };
    selectEl.onchange = () => { url(selectEl.value, true); open(selectEl.value); };
    // Ordinary links and the browser's Back button keep the visitor's answers and sign-in.
    window.addEventListener('hashchange', () => {
      const k = keyNow();
      if (k === shown) return;
      if (!inst || (byKey[k] && byKey[k][2] && byKey[k][2].start)) return open(k);
      inst.setState({ screen: known(k) ? k : 'notfound', sheet: '', menu: false });
    });
    open(keyNow());
  }
  window.Site = { GROUPS, start };
})();
