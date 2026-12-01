// Check of the web-UI track of the labs: every frame of every lab is drawn, the pointer finds what it should click,
// nothing runs off the drawn window or the page, and the answer card opens at the last frame.
// Usage: NODE_PATH=<dir with playwright> node clicks_check.cjs /abs/path/deck.html /abs/out/dir [shots]
//   shots: "all", or a comma list such as 10:3,12:8,26:20 (lab:frame, frames count from 1). Create out/dir/clicks first.
const { chromium } = require('playwright');

const file = process.argv[2];
const outDir = process.argv[3];
const want = (process.argv[4] || '').split(',').filter(Boolean);
const wants = (lab, k) => want.includes('all') || want.includes(lab + ':' + k) || want.includes(String(parseInt(lab, 10)) + ':' + k);

// what is wrong with the frame now on screen in this lab
const inspect = id => {
  const lab = document.getElementById(id), out = [];
  const mock = lab.querySelector('.mock'), win = lab.querySelector('.m-win'), ptr = lab.querySelector('.m-ptr');
  const mr = mock.getBoundingClientRect();
  if (mock.hasAttribute('data-miss')) out.push('nothing on screen to click for "' + mock.getAttribute('data-miss') + '"');
  const hit = mock.querySelector('.m-hit'), see = mock.querySelector('.m-see');
  const cur = lab.querySelector('.clist li[aria-current="step"]');
  const kind = cur ? cur.className.replace(/\s*on\s*/, '').trim() : '?';
  if ((kind === 'k-click' || kind === 'k-type') && !hit) out.push('a ' + kind + ' frame with no target ringed');
  if (hit) {
    const r = hit.getBoundingClientRect();
    if (!r.width || !r.height) out.push('the target has no size (hidden?): ' + hit.getAttribute('data-hit'));
    if (r.left < mr.left - 1 || r.right > mr.right + 1 || r.top < mr.top - 1 || r.bottom > mr.bottom + 1) out.push('the target is outside the window: ' + hit.getAttribute('data-hit'));
    const pr = ptr.getBoundingClientRect();
    if (ptr.classList.contains('off')) out.push('the pointer is hidden on a click or type frame');
    else if (pr.left < r.left - 6 || pr.left > r.right + 2 || pr.top < r.top - 6 || pr.top > r.bottom + 2) out.push('the pointer is not on its target: ' + hit.getAttribute('data-hit'));
    // is the target covered by something else (a menu over it, a drawer)?
    const cx = pr.left + 3, cy = pr.top + 2;                                   // the tip of the pointer
    if (cy > 0 && cy < innerHeight && cx > 0 && cx < innerWidth) {
      const top = document.elementsFromPoint(cx, cy).filter(el => !el.classList.contains('m-ptr') && !el.closest('.m-ptr') && !el.classList.contains('m-ov'))[0];
      if (top && top !== hit && !hit.contains(top) && !top.contains(hit)) out.push('the target is covered by ' + top.tagName + '.' + top.className + ': ' + hit.getAttribute('data-hit'));
    }
  }
  if (kind === 'k-look' && !ptr.classList.contains('off')) out.push('the pointer shows on a read frame');
  win.querySelectorAll('*').forEach(el => {
    const st = getComputedStyle(el);
    if (st.display === 'none' || st.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) return;
    if (el.closest('.m-tabs') && !el.classList.contains('m-tabs')) return;       // tabs scroll sideways inside their strip
    if (r.right > mr.right + 1 || r.left < mr.left - 1) out.push(el.tagName + '.' + el.className + ' sticks out of the window by ' + Math.round(Math.max(r.right - mr.right, mr.left - r.left)) + 'px');
    if (r.bottom > mr.bottom + 1) out.push(el.tagName + '.' + el.className + ' runs below the window by ' + Math.round(r.bottom - mr.bottom) + 'px');
  });
  const doc = document.scrollingElement;
  if (doc.scrollWidth > doc.clientWidth + 1) out.push('the page scrolls sideways by ' + (doc.scrollWidth - doc.clientWidth) + 'px');
  const cap = lab.querySelector('.ccap');
  if (!cap.textContent.trim()) out.push('no caption');
  const lr = lab.getBoundingClientRect();
  lab.querySelectorAll('.cstage *').forEach(el => {
    if (el.closest('.mock')) return;
    const r = el.getBoundingClientRect();
    if (r.width && (r.right > lr.right + 1 || r.left < lr.left - 1)) out.push(el.tagName + '.' + el.className + ' sticks out of the lab');
  });
  return { out: [...new Set(out)], kind, h: mock.offsetHeight };
};

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const problems = [];
  for (const [name, viewport] of [['desktop', { width: 1512, height: 900 }], ['phone', { width: 390, height: 844 }]]) {
    const ctx = await browser.newContext({ viewport, deviceScaleFactor: name === 'phone' ? 2 : 1 });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
    page.on('pageerror', e => errors.push('pageerror: ' + e.message));
    await page.goto('file://' + file + '#labs');
    await page.waitForFunction(() => document.documentElement.getAttribute('data-ready') === '1');
    await page.evaluate(() => document.fonts.ready);
    // measure where the pointer lands, not where it is on the way; and let the check see through to what lies on top
    await page.addStyleTag({ content: '.m-ptr{transition:none!important}.m-ov{pointer-events:auto!important}' });
    const labs = await page.evaluate(() => [...document.querySelectorAll('.lab')].map(l => l.dataset.lab));
    let frames = 0, tallest = 0;
    // closed at the start: the terminal shows, the click track does not
    const start = await page.evaluate(() => [...document.querySelectorAll('.ctrack')].filter(c => getComputedStyle(c).display !== 'none').length);
    if (start) problems.push(name + ': ' + start + ' click tracks are open before anyone asked');
    for (const lab of labs) {
      const id = 'lab-' + lab;
      await page.evaluate(i => { const l = document.getElementById(i); l.querySelector('.trk[data-track="ui"]').click(); l.scrollIntoView({ block: 'start' }); }, id);
      const n = await page.evaluate(i => document.getElementById(i)._ui.count(), id);
      const state = await page.evaluate(i => { const l = document.getElementById(i); return { term: getComputedStyle(l.querySelector('.labterm')).display, card: getComputedStyle(l.querySelector('.stepcard')).display, shown: l.querySelectorAll('.clist li[data-f].on').length }; }, id);
      if (state.term !== 'none') problems.push(name + ' lab ' + lab + ': the terminal still shows on the web UI track');
      if (state.card !== 'none') problems.push(name + ' lab ' + lab + ': the answer card is open before the last frame');
      if (state.shown !== 1) problems.push(name + ' lab ' + lab + ': ' + state.shown + ' list items shown at the first frame');
      for (let k = 1; k <= n; k++) {
        if (k > 1) await page.evaluate(i => document.getElementById(i).querySelector('[data-c="next"]').click(), id);
        await page.waitForTimeout(wants(lab, k) ? 620 : 0);
        const res = await page.evaluate(inspect, id);
        frames++;
        tallest = Math.max(tallest, res.h);
        res.out.forEach(x => problems.push(name + ' lab ' + lab + ' frame ' + k + ' (' + res.kind + '): ' + x));
        if (wants(lab, k)) {
          const el = await page.$('#' + id + ' .cstage');
          await el.screenshot({ path: outDir + '/clicks/' + name + '-' + lab + '-' + String(k).padStart(2, '0') + '.png' });
        }
      }
      const end = await page.evaluate(i => { const l = document.getElementById(i); return { done: l.classList.contains('cdone'), card: getComputedStyle(l.querySelector('.stepcard')).display, next: l.querySelector('[data-c="next"]').disabled, shown: l.querySelectorAll('.clist li[data-f].on').length }; }, id);
      if (!end.done || end.card === 'none') problems.push(name + ' lab ' + lab + ': the answer card did not open at the last frame');
      if (!end.next) problems.push(name + ' lab ' + lab + ': Next is still live at the last frame');
      if (end.shown !== n) problems.push(name + ' lab ' + lab + ': the list shows ' + end.shown + ' of ' + n + ' moves at the end');
      // Back, a jump from the list, Restart, and the way back to the terminal
      const nav = await page.evaluate(i => {
        const l = document.getElementById(i), q = s => l.querySelector(s), out = [];
        const at = () => parseInt(q('.cprog').textContent, 10);
        q('[data-c="prev"]').click(); const a = at();
        l.querySelectorAll('.clist li[data-f]')[0].click(); const b = at();
        q('[data-c="reset"]').click(); const c = at(), card = getComputedStyle(q('.stepcard')).display;
        q('.trk[data-track="term"]').click();
        return { a, b, c, card, term: getComputedStyle(q('.labterm')).display, ui: getComputedStyle(q('.ctrack')).display };
      }, id);
      if (nav.a !== n - 1 || nav.b !== 1 || nav.c !== 1) problems.push(name + ' lab ' + lab + ': Back, list jump or Restart went to ' + [nav.a, nav.b, nav.c]);
      if (nav.card !== 'none') problems.push(name + ' lab ' + lab + ': Restart left the answer card open');
      if (nav.term === 'none' || nav.ui !== 'none') problems.push(name + ' lab ' + lab + ': the Terminal button did not bring the terminal back');
    }
    // Play runs by itself and stops at the end
    const played = await page.evaluate(async () => {
      const l = document.getElementById('lab-14');
      l.querySelector('.trk[data-track="ui"]').click();
      l.querySelector('[data-c="play"]').click();
      const first = l.querySelector('[data-c="play"]').textContent;
      await new Promise(r => setTimeout(r, 2600));
      const mid = parseInt(l.querySelector('.cprog').textContent, 10);
      l.querySelector('[data-c="play"]').click();
      return { first, mid, after: l.querySelector('[data-c="play"]').textContent };
    });
    if (played.first !== 'Pause' || played.mid < 2 || played.after !== 'Play') problems.push(name + ': Play did not run and pause: ' + JSON.stringify(played));
    // the switch for every lab, the link that opens a lab on its web UI track, and "show every step"
    const all = await page.evaluate(async () => {
      document.getElementById('labs-ui').click();
      const ui = [...document.querySelectorAll('.lab')].filter(l => l.dataset.track === 'ui').length;
      document.getElementById('labs-term').click();
      const term = [...document.querySelectorAll('.lab')].filter(l => l.dataset.track === 'term').length;
      location.hash = '#lab09ui';
      await new Promise(r => setTimeout(r, 120));
      const linked = document.getElementById('lab-09').dataset.track;
      document.getElementById('labs-open').click();
      const lists = [...document.querySelectorAll('.clist')].filter(c => getComputedStyle(c).display !== 'none').length;
      const moves = [...document.querySelectorAll('.clist li[data-f]')].filter(c => getComputedStyle(c).display !== 'none').length;
      const stages = [...document.querySelectorAll('.cstage')].filter(c => getComputedStyle(c).display !== 'none').length;
      const doc = document.scrollingElement, wide = doc.scrollWidth - doc.clientWidth;
      document.getElementById('labs-open').click();
      return { ui, term, linked, lists, moves, stages, total: document.querySelectorAll('.clist li[data-f]').length, wide };
    });
    if (all.ui !== labs.length || all.term !== labs.length) problems.push(name + ': the switch for every lab reached ' + all.ui + ' and ' + all.term + ' of ' + labs.length);
    if (all.linked !== 'ui') problems.push(name + ': #lab09ui did not open the web UI track');
    if (all.lists !== labs.length || all.moves !== all.total || all.stages !== 0) problems.push(name + ': "show every step" shows ' + all.lists + ' lists, ' + all.moves + ' of ' + all.total + ' moves, ' + all.stages + ' drawn windows');
    if (all.wide > 1) problems.push(name + ': with every step shown the page scrolls sideways by ' + all.wide + 'px');
    errors.forEach(x => problems.push(name + ': ' + x));
    console.log(name, JSON.stringify({ labs: labs.length, frames, tallest }));
    await ctx.close();
  }
  await browser.close();
  console.log(problems.length ? problems.length + ' problems\n' + problems.join('\n') : 'no problems');
  process.exit(problems.length ? 1 : 0);
})();
