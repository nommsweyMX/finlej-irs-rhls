// Check of the Labs view of the ECP deck: every lab runs to its answer card, typed commands are accepted or refused,
// the links between bites and labs work, and nothing runs off the page at desktop or phone width.
// Usage: NODE_PATH=<dir with playwright> node labs_check.cjs /abs/path/deck.html /abs/out/dir   (create out/dir/shots first)
const { chromium } = require('playwright');
const path = require('path');

const file = process.argv[2];
const outDir = process.argv[3];
const SHOTS = ['01', '03', '10', '15', '17', '26'];

async function open(browser, viewport) {
  const ctx = await browser.newContext({ viewport, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const errors = [];
  page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
  page.on('pageerror', e => errors.push('pageerror: ' + e.message));
  await page.goto('file://' + file + '#labs');
  await page.waitForFunction(() => document.documentElement.getAttribute('data-ready') === '1');
  await page.evaluate(() => document.fonts.ready);
  return { ctx, page, errors };
}

// things that stick out of a lab, or a page that scrolls sideways
const measure = () => {
  const out = [];
  const doc = document.scrollingElement;
  if (doc.scrollWidth > doc.clientWidth + 1) out.push('page scrolls sideways by ' + (doc.scrollWidth - doc.clientWidth) + 'px');
  document.querySelectorAll('.lab').forEach(lab => {
    const lr = lab.getBoundingClientRect();
    lab.querySelectorAll('*').forEach(el => {
      if (el.closest('.lout')) return;                      // output scrolls inside the terminal by design
      const st = getComputedStyle(el);
      if (st.display === 'none') return;
      const r = el.getBoundingClientRect();
      if (!r.width || !r.height) return;
      if (r.right > lr.right + 1 || r.left < lr.left - 1) out.push('lab ' + lab.dataset.lab + ': ' + el.tagName + '.' + el.className + ' sticks out by ' + Math.round(Math.max(r.right - lr.right, lr.left - r.left)) + 'px');
    });
    lab.querySelectorAll('.tbtn, .chip, .facet h5, .sc-step').forEach(el => {
      if (getComputedStyle(el).display !== 'none' && el.scrollWidth > el.clientWidth + 1) out.push('lab ' + lab.dataset.lab + ': text clipped in ' + el.className);
    });
  });
  return out;
};

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const problems = [];
  const note = (where, list) => list.forEach(x => problems.push(where + ': ' + x));

  for (const [name, viewport] of [['desktop', { width: 1512, height: 900 }], ['phone', { width: 390, height: 844 }]]) {
    const { ctx, page, errors } = await open(browser, viewport);
    const info = await page.evaluate(() => ({
      mode: !document.getElementById('labs').hidden,
      labs: document.querySelectorAll('.lab').length,
      steps: document.querySelectorAll('.lstep').length,
      shown: [...document.querySelectorAll('.lstep')].filter(s => getComputedStyle(s).display !== 'none').length,
      cards: [...document.querySelectorAll('.stepcard')].filter(s => getComputedStyle(s).display !== 'none').length,
      rail: document.querySelectorAll('#railnav .navitem').length,
    }));
    console.log(name, JSON.stringify(info));
    if (!info.mode) problems.push(name + ': #labs did not open the Labs view');
    if (info.shown || info.cards) problems.push(name + ': steps or cards are visible before anything ran');
    note(name + ' closed', await page.evaluate(measure));

    // run every lab one step at a time
    const ran = await page.evaluate(() => {
      const bad = [];
      document.querySelectorAll('.lab').forEach(lab => {
        const steps = lab.querySelectorAll('.lstep');
        const run = lab.querySelector('[data-act="run"]');
        for (let k = 0; k < steps.length; k++) {
          const act = steps[k].hasAttribute('data-act');
          const input = lab.querySelector('.entry input'), next = lab.querySelector('.nextact');
          if (act && (!input.hidden || next.hidden || !next.textContent)) bad.push(lab.dataset.lab + ' step ' + (k + 1) + ': an action step still offers the command line');
          if (!act && (input.hidden || !next.hidden)) bad.push(lab.dataset.lab + ' step ' + (k + 1) + ': a command step has no command line');
          run.click();
          if (getComputedStyle(steps[k]).display === 'none') bad.push(lab.dataset.lab + ' step ' + (k + 1) + ' did not appear');
          if (k + 1 < steps.length && getComputedStyle(steps[k + 1]).display !== 'none') bad.push(lab.dataset.lab + ' step ' + (k + 2) + ' appeared early');
        }
        if (!lab.classList.contains('done')) bad.push(lab.dataset.lab + ' did not finish');
        if (getComputedStyle(lab.querySelector('.stepcard')).display === 'none') bad.push(lab.dataset.lab + ' has no answer card after the last step');
        if (!lab.querySelector('.entry').hidden) bad.push(lab.dataset.lab + ' still shows the command line when done');
        if (lab.querySelector('.prog').textContent !== steps.length + ' / ' + steps.length) bad.push(lab.dataset.lab + ' progress reads ' + lab.querySelector('.prog').textContent);
      });
      return bad;
    });
    note(name + ' run', ran);
    await page.waitForTimeout(900);
    note(name + ' open', await page.evaluate(measure));
    for (const id of SHOTS) {
      const el = await page.$('#lab-' + id);
      await el.scrollIntoViewIfNeeded();
      await el.screenshot({ path: path.join(outDir, 'shots', `lab-${id}-${name}.png`) });
    }

    // reset, then the typed path on lab 7: a wrong command is refused, the right one runs, Show fills it in, Tab completes
    const typed = await page.evaluate(async () => {
      const bad = [];
      const lab = document.getElementById('lab-07');
      lab.querySelector('[data-act="reset"]').click();
      if (lab.classList.contains('done') || lab.querySelectorAll('.lstep.on').length) bad.push('reset left steps open');
      const input = lab.querySelector('.entry input');
      const enter = () => input.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true, cancelable: true }));
      input.value = 'rm -rf /'; enter();
      if (lab.querySelectorAll('.lstep.on').length) bad.push('a wrong command ran a step');
      if (lab.querySelector('.lmsg').hidden) bad.push('a wrong command got no message');
      input.value = '  oc   explain  pod '; enter();
      if (lab.querySelectorAll('.lstep.on').length !== 1) bad.push('the right command, with extra spaces, did not run');
      if (!lab.querySelector('.lmsg').hidden) bad.push('the refusal stayed after a good command');
      lab.querySelector('[data-act="show"]').click();
      if (input.value !== 'oc explain route') bad.push('Show filled in: ' + input.value);
      enter();
      input.value = 'oc ex';
      input.dispatchEvent(new KeyboardEvent('keydown', { key: 'Tab', bubbles: true, cancelable: true }));
      if (input.value !== 'oc explain pod.spec.containers.image') bad.push('Tab completed to: ' + input.value);
      enter();
      if (!lab.classList.contains('done')) bad.push('typing through lab 7 did not finish it');
      lab.querySelector('[data-act="reset"]').click();
      lab.querySelector('[data-act="all"]').click();
      if (!lab.classList.contains('done')) bad.push('Run all did not finish lab 7');
      // every step and answer at once, and back
      document.getElementById('labs-open').click();
      const all = [...document.querySelectorAll('.lstep, .stepcard')].every(s => getComputedStyle(s).display !== 'none');
      const noEntry = [...document.querySelectorAll('.entry')].every(s => getComputedStyle(s).display === 'none');
      if (!all || !noEntry) bad.push('“Show every step and answer” did not open everything: ' + all + ' ' + noEntry);
      return bad;
    });
    note(name + ' typing', typed);
    note(name + ' all open', await page.evaluate(measure));
    await page.evaluate(() => document.getElementById('labs-open').click());

    // links between the deck and the labs
    const links = await page.evaluate(async () => {
      const bad = [];
      const wait = () => new Promise(r => setTimeout(r, 80));
      const pills = document.querySelectorAll('.labpill').length, back = document.querySelectorAll('.lab-foot a').length, inBites = document.querySelectorAll('.lablink').length;
      if (pills !== 28 || back !== 28 || inBites !== 28) bad.push('links: ' + pills + ' pills, ' + back + ' back links, ' + inBites + ' in the Bites view');
      for (const n of ['07', '20', '28']) {
        location.hash = '#b' + n; await wait();
        const s = document.querySelector('.slide[data-active="true"]');
        if (document.getElementById('deck').hidden || !(' ' + s.getAttribute('data-bites') + ' ').includes(' ' + n + ' ')) bad.push('#b' + n + ' landed on: ' + s.dataset.title);
        if (!s.querySelector('.labpill[href="#lab' + n + '"]')) bad.push('no lab link on the slide for bite ' + n);
        location.hash = '#lab' + n; await wait(); await wait();
        const top = document.getElementById('lab-' + n).getBoundingClientRect().top;
        if (document.getElementById('labs').hidden || Math.abs(top) > 40) bad.push('#lab' + n + ' did not bring its lab to the top: ' + Math.round(top));
      }
      location.hash = '#b07'; await wait();
      document.dispatchEvent(new KeyboardEvent('keydown', { key: 'l', bubbles: true }));
      await wait();
      if (location.hash !== '#lab07' || document.getElementById('labs').hidden) bad.push('L on bite 7 went to ' + location.hash);
      return bad;
    });
    note(name + ' links', links);
    note(name, errors);
    await page.screenshot({ path: path.join(outDir, 'shots', `labs-top-${name}.png`) });
    await ctx.close();
  }
  await browser.close();
  console.log(problems.length ? problems.join('\n') : 'no problems');
  process.exit(problems.length ? 1 : 0);
})();
