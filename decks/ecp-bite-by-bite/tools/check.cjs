// Render check for the ECP deck: per-slide overflow and diagram checks, screenshots and contact sheets.
// Usage: NODE_PATH=<dir with playwright and sharp> node check.cjs /abs/path/deck.html /abs/out/dir   (create out/dir/shots first)
const { chromium } = require('playwright');
const sharp = require('sharp');
const fs = require('fs');
const path = require('path');

const file = process.argv[2];
const outDir = process.argv[3];
const only = process.argv[4] ? process.argv[4].split(',').map(Number) : null;

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const ctx = await browser.newContext({ viewport: { width: 1512, height: 900 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const errors = [];
  page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
  page.on('pageerror', e => errors.push('pageerror: ' + e.message));
  await page.goto('file://' + file);
  await page.waitForFunction(() => document.documentElement.getAttribute('data-ready') === '1');
  await page.evaluate(() => document.fonts.ready);
  const fonts = await page.evaluate(() => ['Red Hat Display', 'Red Hat Text', 'Red Hat Mono'].map(f => f + ':' + document.fonts.check('16px "' + f + '"')));
  const n = await page.evaluate(() => document.querySelectorAll('.slide').length);
  const report = [];
  for (let i = 1; i <= n; i++) {
    if (only && !only.includes(i)) continue;
    await page.evaluate(i => { location.hash = '#' + i; }, i);
    await page.waitForTimeout(60);
    const m = await page.evaluate(() => {
      const s = document.querySelector('.slide[data-active="true"]');
      const sr = s.getBoundingClientRect();
      const body = s.querySelector('.slide-body');
      const out = { title: s.dataset.title, cls: s.className.replace('slide', '').trim(), issues: [] };
      const limB = sr.bottom - 30, limR = sr.right - 50, limL = sr.left + 50;
      let maxB = 0, maxR = 0, worst = '';
      s.querySelectorAll('.slide-body *, .slide > *:not(.rule):not(.slidenum):not(.snotes)').forEach(el => {
        if (el.closest('svg') && el.tagName !== 'svg') return;
        const st = getComputedStyle(el);
        if (st.display === 'none' || st.position === 'absolute') return;
        const r = el.getBoundingClientRect();
        if (!r.width || !r.height) return;
        if (r.bottom > maxB) { maxB = r.bottom; if (r.bottom > limB) worst = el.tagName + '.' + (el.className.baseVal ?? el.className); }
        if (r.right > maxR) maxR = r.right;
        if (r.right > limR + 1 || r.left < limL - 1) out.issues.push('x-overflow ' + el.tagName + '.' + (el.className.baseVal ?? el.className) + ' ' + Math.round(r.left - sr.left) + '..' + Math.round(r.right - sr.left));
        if (el.scrollWidth > el.clientWidth + 2 && st.overflowX !== 'visible' && el.tagName !== 'TEXTAREA') out.issues.push('clipped-x ' + el.tagName + '.' + el.className);
      });
      out.free = Math.round(limB - maxB);
      if (maxB > limB + 0.5) out.issues.push('y-overflow by ' + Math.round(maxB - limB) + 'px at ' + worst);
      s.querySelectorAll('.gfx svg').forEach(g => {
        const r = g.getBoundingClientRect(); const vb = g.viewBox.baseVal;
        const sc = Math.min(r.width / vb.width, r.height / vb.height);
        // text that leaves the viewBox
        let bad = 0;
        g.querySelectorAll('text').forEach(t => { const b = t.getBBox(); if (b.x < -1 || b.y < -1 || b.x + b.width > vb.width + 1 || b.y + b.height > vb.height + 1) bad++; });
        // text against text, and text against the box it starts in (all in viewBox units)
        const texts = [...g.querySelectorAll('text')].map(t => ({ b: t.getBBox(), s: t.textContent }));
        const rects = [...g.querySelectorAll('rect')].map(r => r.getBBox());
        let hit = [];
        for (let a = 0; a < texts.length; a++) for (let c = a + 1; c < texts.length; c++) {
          const A = texts[a].b, B = texts[c].b;
          const w = Math.min(A.x + A.width, B.x + B.width) - Math.max(A.x, B.x);
          const h = Math.min(A.y + A.height, B.y + B.height) - Math.max(A.y, B.y);
          if (w > 3 && h > 7) hit.push('overlap "' + texts[a].s.slice(0, 18) + '"/"' + texts[c].s.slice(0, 18) + '"');
        }
        for (const t of texts) {
          const cx = t.b.x + Math.min(6, t.b.width / 2), cy = t.b.y + t.b.height / 2;
          const inside = rects.filter(r => cx >= r.x && cx <= r.x + r.width && cy >= r.y && cy <= r.y + r.height)
                              .sort((p, q) => p.width * p.height - q.width * q.height)[0];
          if (inside && (t.b.x + t.b.width > inside.x + inside.width - 3 || t.b.x < inside.x + 3 || t.b.y + t.b.height > inside.y + inside.height - 1 || t.b.y < inside.y + 1))
            hit.push('spills "' + t.s.slice(0, 24) + '"');
        }
        if (hit.length) out.issues.push(...hit.slice(0, 5));
        out.gfx = "svg " + vb.width + "x" + vb.height + " scale " + sc.toFixed(2) + (bad ? " TEXT-OUTSIDE:" + bad : "");
        if (sc < 0.86) out.issues.push('graphic shrunk to ' + sc.toFixed(2));
      });
      return out;
    });
    report.push({ i, ...m });
    const el = await page.$('#stage');
    await el.screenshot({ path: path.join(outDir, 'shots', String(i).padStart(2, '0') + '.png') });
  }
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 1));
  console.log('fonts', fonts.join(' '), '| slides', n, '| errors', errors.length);
  errors.slice(0, 10).forEach(e => console.log('  ' + e));
  for (const r of report) {
    console.log(String(r.i).padStart(2, '0'), ('free ' + r.free).padEnd(9), (r.gfx || '').padEnd(34), r.title.slice(0, 34).padEnd(34), r.issues.length ? '!! ' + [...new Set(r.issues)].slice(0, 4).join(' | ') : '');
  }
  // contact sheets: 2 x 3 at 0.75
  if (!only) {
    const tw = 885, th = 498, cols = 2, rows = 3, gap = 10;
    for (let s = 0; s * cols * rows < n; s++) {
      const comps = [];
      for (let k = 0; k < cols * rows; k++) {
        const i = s * cols * rows + k + 1; if (i > n) break;
        const buf = await sharp(path.join(outDir, 'shots', String(i).padStart(2, '0') + '.png')).resize(tw, th).toBuffer();
        comps.push({ input: buf, left: gap + (k % cols) * (tw + gap), top: gap + Math.floor(k / cols) * (th + gap) });
      }
      await sharp({ create: { width: cols * (tw + gap) + gap, height: rows * (th + gap) + gap, channels: 3, background: '#888' } })
        .composite(comps).png().toFile(path.join(outDir, 'sheet-' + String(s + 1).padStart(2, '0') + '.png'));
    }
  }
  if (!only) {
    // dark palette through the OS preference, plus the Show view
    const dctx = await browser.newContext({ viewport: { width: 1512, height: 900 }, colorScheme: 'dark' });
    const dp = await dctx.newPage();
    await dp.goto('file://' + file);
    await dp.waitForFunction(() => document.documentElement.getAttribute('data-ready') === '1');
    const dshots = [];
    for (const [i, show] of [[4, false], [13, true], [20, false], [47, false]]) {
      await dp.evaluate(i => { location.hash = '#' + i; }, i);
      if (show) await dp.click('#view-show'); 
      await dp.waitForTimeout(80);
      dshots.push(await (await dp.$('#stage')).screenshot());
      if (show) await dp.click('#view-tell');
    }
    const comps = [];
    for (let k = 0; k < dshots.length; k++) comps.push({ input: await sharp(dshots[k]).resize(885, 498).toBuffer(), left: 10 + (k % 2) * 895, top: 10 + Math.floor(k / 2) * 508 });
    await sharp({ create: { width: 1800, height: 1026, channels: 3, background: '#888' } }).composite(comps).png().toFile(path.join(outDir, 'dark.png'));
    await dctx.close();

    // phone: stacked layout
    const pctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const pp = await pctx.newPage();
    const perr = [];
    pp.on('pageerror', e => perr.push(e.message));
    await pp.goto('file://' + file);
    await pp.waitForFunction(() => document.documentElement.getAttribute('data-ready') === '1');
    const pm = await pp.evaluate(() => {
      const wide = [];
      document.querySelectorAll('#deck .slide').forEach((s, n) => { if (s.scrollWidth > s.clientWidth + 1) wide.push(n + 1); });
      return { docW: document.documentElement.scrollWidth, vw: innerWidth, total: Math.round(document.documentElement.scrollHeight), wideSlides: wide };
    });
    console.log('phone', JSON.stringify(pm), 'errors', perr.length);
    const pshots = [];
    pshots.push(await pp.screenshot());
    for (const i of [13, 14, 44]) {
      await pp.evaluate(i => { location.hash = '#' + i; }, i);
      await pp.waitForTimeout(150);
      pshots.push(await pp.screenshot());
    }
    await pp.click('#notesToggle'); await pp.waitForTimeout(80);
    await pp.evaluate(() => { location.hash = '#bites'; }); await pp.waitForTimeout(120);
    const bw = await pp.evaluate(() => document.documentElement.scrollWidth);
    await pp.evaluate(() => window.scrollTo(0, 620)); await pp.waitForTimeout(60);
    pshots.push(await pp.screenshot());
    await pp.evaluate(() => { location.hash = '#instructor'; }); await pp.waitForTimeout(120);
    const iw = await pp.evaluate(() => document.documentElement.scrollWidth);
    await pp.evaluate(() => window.scrollTo(0, 520)); await pp.waitForTimeout(60);
    pshots.push(await pp.screenshot());
    console.log('phone widths: bites', bw, 'instructor', iw);
    const pc = [];
    for (let k = 0; k < pshots.length; k++) pc.push({ input: await sharp(pshots[k]).resize(390, 844).toBuffer(), left: 10 + (k % 3) * 400, top: 10 + Math.floor(k / 3) * 854 });
    await sharp({ create: { width: 1210, height: 1718, channels: 3, background: '#888' } }).composite(pc).png().toFile(path.join(outDir, 'phone.png'));
    await pctx.close();
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
