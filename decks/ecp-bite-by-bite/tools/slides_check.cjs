// Render check for the Slides preview page written by build_slides.py --preview: overflow per slide, text that leaves its box, screenshots.
// Usage: NODE_PATH=<dir with playwright and sharp> node slides_check.cjs /abs/preview.html /abs/out/dir   (create out/dir/shots first)
const { chromium } = require('playwright'); const sharp = require('sharp'); const fs = require('fs'); const path = require('path');
const file = process.argv[2], outDir = process.argv[3]; const only = process.argv[4] ? process.argv[4].split(',').map(Number) : null;
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage(); const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto('file://' + file);
  await page.waitForFunction(() => document.documentElement.getAttribute('data-ready') === '1');
  await page.evaluate(() => document.fonts.ready);
  const report = await page.evaluate(() => [...document.querySelectorAll('body > section')].map((s, i) => {
    const sr = s.getBoundingClientRect(); const out = { i: i + 1, id: s.id, issues: [] };
    const limB = sr.top + 952, limR = sr.left + 1792; let maxB = 0;
    s.querySelectorAll('*').forEach(el => {
      if (el.closest('aside') || el.closest('svg') || el.tagName === 'X-CONNECTOR') return;
      const r = el.getBoundingClientRect(); if (!r.width && !r.height) return;
      if (r.bottom > maxB) maxB = r.bottom;
      if (r.right > limR + 1) out.issues.push('past right edge: ' + el.tagName + '.' + el.className + ' by ' + Math.round(r.right - limR));
      if (r.left < sr.left + 127) out.issues.push('past left edge: ' + el.tagName + '.' + el.className);
    });
    out.free = Math.round(limB - maxB);
    if (maxB > limB + 1) out.issues.push('OVER BOTTOM by ' + Math.round(maxB - limB) + 'px');
    s.querySelectorAll('.n, .fn, .lane, .zone, .cmd, .pill, .host').forEach(el => {
      if (el.scrollHeight > el.clientHeight + 2) out.issues.push('text taller than box: "' + el.textContent.trim().slice(0, 28) + '" by ' + (el.scrollHeight - el.clientHeight));
      if (el.scrollWidth > el.clientWidth + 2) out.issues.push('text wider than box: "' + el.textContent.trim().slice(0, 28) + '"');
    });
    s.querySelectorAll('.dg').forEach(h => { const hr = h.getBoundingClientRect();
      h.querySelectorAll(':scope > *').forEach(el => { if (el.tagName === 'X-CONNECTOR' || el.tagName === 'svg') return; const r = el.getBoundingClientRect();
        if (r.bottom > hr.bottom + 2 || r.right > hr.right + 2) out.issues.push('outside host: "' + el.textContent.trim().slice(0, 24) + '"'); });
      // pinned labels against boxes
      const boxes = [...h.querySelectorAll(':scope > .n, :scope > .lane')].map(b => b.getBoundingClientRect());
      h.querySelectorAll(':scope > .lab, :scope > .txt').forEach(l => { const r = l.getBoundingClientRect();
        boxes.forEach(b => { if (r.left < b.right - 2 && r.right > b.left + 2 && r.top < b.bottom - 2 && r.bottom > b.top + 2) out.issues.push('label on a box: "' + l.textContent.trim().slice(0, 24) + '"'); }); });
      out.count = h.querySelectorAll(':scope > *:not(svg)').length; if (out.count > 24) out.issues.push('host holds ' + out.count + ' pinned children');
    });
    out.els = s.querySelectorAll('*').length;
    if (out.els > 190) out.issues.push('elements ' + out.els);
    return out; }));
  console.log('slides', report.length, 'errors', errors.length, errors.slice(0, 3).join(' | '));
  for (const r of report) if (!only || only.includes(r.i)) console.log(String(r.i).padStart(2, '0'), ('free ' + r.free).padEnd(10), r.id.slice(0, 38).padEnd(38), r.issues.length ? '!! ' + [...new Set(r.issues)].slice(0, 5).join(' | ') : '');
  const secs = await page.$$('body > section');
  for (let i = 0; i < secs.length; i++) { if (only && !only.includes(i + 1)) continue; await secs[i].scrollIntoViewIfNeeded(); await page.waitForTimeout(30);
    await secs[i].screenshot({ path: path.join(outDir, 'shots', String(i + 1).padStart(2, '0') + '.png') }); }
  if (!only) { const tw = 885, th = 498, cols = 2, rows = 3, gap = 10, n = secs.length;
    for (let s = 0; s * cols * rows < n; s++) { const comps = [];
      for (let k = 0; k < cols * rows; k++) { const i = s * cols * rows + k + 1; if (i > n) break;
        comps.push({ input: await sharp(path.join(outDir, 'shots', String(i).padStart(2, '0') + '.png')).resize(tw, th).toBuffer(), left: gap + (k % cols) * (tw + gap), top: gap + Math.floor(k / cols) * (th + gap) }); }
      await sharp({ create: { width: cols * (tw + gap) + gap, height: rows * (th + gap) + gap, channels: 3, background: '#666' } }).composite(comps).png().toFile(path.join(outDir, 'sheet-' + String(s + 1).padStart(2, '0') + '.png')); } }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
