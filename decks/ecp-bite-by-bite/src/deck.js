/* ECP, one bite at a time: deck behaviour. No dependencies, no network. */
(function(){
  'use strict';
  var root = document.documentElement;
  var W = 1180, H = 664;
  function $(id){ return document.getElementById(id); }
  function all(sel, el){ return Array.prototype.slice.call((el || document).querySelectorAll(sel)); }
  function load(key){ try { return JSON.parse(localStorage.getItem(key) || '{}') || {}; } catch(e){ return {}; } }
  function save(key, val){ try { localStorage.setItem(key, JSON.stringify(val)); } catch(e){} }
  function getS(key){ try { return localStorage.getItem(key); } catch(e){ return null; } }
  function setS(key, val){ try { localStorage.setItem(key, val); } catch(e){} }
  function pad(n){ return String(n).padStart(2, '0'); }
  function setHash(h){ try { history.replaceState(null, '', '#' + h); } catch(e){} }

  var stage = $('stage'), canvas = $('canvas');
  var slides = all('.slide', stage);
  var railnav = $('railnav'), railscroll = railnav.parentNode;
  var notes = $('notes'), notesText = $('notesText');
  var cur = 0, mode = 'deck';
  var mqSmall = window.matchMedia('(max-width: 900px)');
  var mqDark = window.matchMedia('(prefers-color-scheme: dark)');
  var mqCalm = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* On a small screen the slides stack into one column; on a wide one they share a scaled stage. */
  function stacked(){ return mqSmall.matches && document.fullscreenElement !== stage; }

  slides.forEach(function(s, n){
    var num = s.querySelector('.slidenum');
    if(num) num.textContent = pad(n + 1) + ' / ' + pad(slides.length);
  });

  /* ---------- rail ---------- */
  function navButton(label, text, onClick){
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'navitem';
    var n = document.createElement('span'); n.className = 'n'; n.textContent = label;
    var t = document.createElement('span'); t.className = 't'; t.textContent = text;
    b.appendChild(n); b.appendChild(t);
    b.addEventListener('click', onClick);
    return b;
  }
  function buildRail(){
    railnav.textContent = '';
    if(mode === 'deck'){
      railnav.setAttribute('aria-label', 'Slides');
      var lastGroup = null;
      slides.forEach(function(s, n){
        var g = s.dataset.group || '';
        if(g !== lastGroup){
          var h = document.createElement('div');
          h.className = 'railgroup eyebrow'; h.textContent = g; railnav.appendChild(h); lastGroup = g;
        }
        var b = navButton(s.dataset.bite ? 'B' + s.dataset.bite : pad(n + 1), s.dataset.title, function(){ go(n); });
        if(s.dataset.bite) b.className += ' isbite';
        b.setAttribute('data-i', n);
        railnav.appendChild(b);
      });
      markRail();
    } else if(mode === 'labs'){
      railnav.setAttribute('aria-label', 'Labs');
      all('#labs .pgroup').forEach(function(g){
        var h = document.createElement('div');
        h.className = 'railgroup eyebrow'; h.textContent = g.querySelector('h3').textContent; railnav.appendChild(h);
        all('.lab', g).forEach(function(l){
          var b = navButton('L' + l.getAttribute('data-lab'), l.querySelector('h4').textContent, function(){
            l.scrollIntoView({behavior: 'auto', block: 'start'});
            setHash('lab' + l.getAttribute('data-lab'));
          });
          b.className += ' isbite';
          railnav.appendChild(b);
        });
      });
      railscroll.scrollTop = 0;
    } else {
      railnav.setAttribute('aria-label', mode === 'bites' ? 'Stages' : 'Sections');
      var h2 = document.createElement('div');
      h2.className = 'railgroup eyebrow'; h2.textContent = mode === 'bites' ? 'Stages' : 'Sections'; railnav.appendChild(h2);
      all('#' + (mode === 'bites' ? 'bites' : 'inst') + ' .pgroup').forEach(function(g, n){
        railnav.appendChild(navButton(pad(n + 1), g.querySelector('h3').textContent, function(){
          g.scrollIntoView({behavior: mqCalm.matches ? 'auto' : 'smooth', block: 'start'});
        }));
      });
      railscroll.scrollTop = 0;
    }
  }
  function markRail(){
    all('.navitem', railnav).forEach(function(b){
      var on = String(cur) === b.getAttribute('data-i');
      b.setAttribute('aria-current', on ? 'true' : 'false');
      if(on){
        /* keep the current item in view inside the rail only; never scroll the page for it */
        var top = b.offsetTop, bottom = top + b.offsetHeight;
        if(top < railscroll.scrollTop + 30){ railscroll.scrollTop = Math.max(0, top - 60); }
        else if(bottom > railscroll.scrollTop + railscroll.clientHeight - 10){ railscroll.scrollTop = bottom - railscroll.clientHeight + 60; }
      }
    });
  }

  /* ---------- slides ---------- */
  function sync(){
    slides.forEach(function(s, n){ s.setAttribute('data-active', n === cur ? 'true' : 'false'); });
    notesText.textContent = slides[cur].dataset.notes || 'No notes for this slide.';
    $('clock').textContent = pad(cur + 1) + ' / ' + pad(slides.length);
    $('gfxbtn').hidden = !slides[cur].querySelector('.gfx svg');
    $('prev').disabled = cur === 0;
    $('next').disabled = cur === slides.length - 1;
    markRail();
  }
  function go(i, quiet){
    cur = Math.max(0, Math.min(slides.length - 1, i));
    sync();
    if(stacked() && mode === 'deck'){
      slides[cur].scrollIntoView({behavior: (quiet || mqCalm.matches) ? 'auto' : 'smooth', block: 'start'});
    }
    if(!quiet) setHash(String(cur + 1));
  }
  function fit(){
    if(stacked()){ canvas.style.transform = ''; canvas.style.left = ''; canvas.style.top = ''; return; }
    var s, l = 0, t = 0;
    if(document.fullscreenElement === stage){
      s = Math.min(window.innerWidth / W, window.innerHeight / H);
      l = (window.innerWidth - W * s) / 2; t = (window.innerHeight - H * s) / 2;
    } else { s = stage.clientWidth / W; }
    canvas.style.transform = 'scale(' + s + ')';
    canvas.style.left = l + 'px'; canvas.style.top = t + 'px';
  }
  window.addEventListener('resize', fit);
  document.addEventListener('fullscreenchange', fit);

  /* in the stacked layout, the slide nearest the top of the screen is the current one */
  var ticking = false;
  window.addEventListener('scroll', function(){
    if(mode !== 'deck' || !stacked() || ticking) return;
    ticking = true;
    requestAnimationFrame(function(){
      ticking = false;
      var best = cur;
      for(var n = 0; n < slides.length; n++){
        if(slides[n].getBoundingClientRect().bottom > 120){ best = n; break; }
      }
      if(best !== cur){ cur = best; sync(); }
    });
  }, {passive: true});

  $('prev').addEventListener('click', function(){ go(cur - 1); });
  $('next').addEventListener('click', function(){ go(cur + 1); });
  $('fs').addEventListener('click', function(){
    try {
      if(document.fullscreenElement){ document.exitFullscreen(); }
      else if(stage.requestFullscreen){ var p = stage.requestFullscreen(); if(p && p.catch) p.catch(function(){}); }
    } catch(e){}
  });
  if(!document.fullscreenEnabled || !stage.requestFullscreen){ $('fs').hidden = true; }

  /* ---------- show / tell, notes, theme ---------- */
  function setView(v){
    v = v === 'show' ? 'show' : 'tell';
    root.setAttribute('data-view', v);
    $('view-show').setAttribute('aria-pressed', String(v === 'show'));
    $('view-tell').setAttribute('aria-pressed', String(v === 'tell'));
    setS('ecp-deck-view', v);
  }
  $('view-show').addEventListener('click', function(){ setView('show'); });
  $('view-tell').addEventListener('click', function(){ setView('tell'); });
  function setNotes(on){
    notes.hidden = !on;
    root.setAttribute('data-notes', on ? 'on' : 'off');
    $('notesToggle').setAttribute('aria-pressed', String(on));
    setS('ecp-deck-notes', on ? '1' : '0');
  }
  $('notesToggle').addEventListener('click', function(){ setNotes(notes.hidden); });
  function theme(){
    var a = root.getAttribute('data-theme');
    return (a === 'dark' || a === 'light') ? a : (mqDark.matches ? 'dark' : 'light');
  }
  function paintTheme(){ $('themeToggle').textContent = theme() === 'dark' ? 'Light' : 'Dark'; }
  $('themeToggle').addEventListener('click', function(){
    var t = theme() === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', t); setS('ecp-deck-theme', t); paintTheme();
  });
  if(mqDark.addEventListener) mqDark.addEventListener('change', paintTheme);
  if(window.MutationObserver){ new MutationObserver(paintTheme).observe(root, {attributes: true, attributeFilter: ['data-theme']}); }

  /* ---------- views: deck, bites, labs, instructor ---------- */
  var MODES = ['deck', 'bites', 'labs', 'inst'];
  function setMode(m){
    mode = MODES.indexOf(m) > 0 ? m : 'deck';
    if(mode !== 'deck' && document.fullscreenElement){ try { document.exitFullscreen(); } catch(e){} }
    MODES.forEach(function(k){
      $(k).hidden = mode !== k;
      $('mode-' + k).setAttribute('aria-pressed', String(mode === k));
    });
    $('clock').hidden = mode !== 'deck';
    $('notesToggle').hidden = mode !== 'deck';
    buildRail();
    if(mode === 'deck'){ fit(); } else { window.scrollTo(0, 0); }
    if(mode === 'labs') all('.lab').forEach(function(l){ if(l._ui) l._ui.resize(); });
  }
  $('mode-deck').addEventListener('click', function(){ setMode('deck'); setHash(String(cur + 1)); });
  $('mode-bites').addEventListener('click', function(){ setMode('bites'); setHash('bites'); });
  $('mode-labs').addEventListener('click', function(){ setMode('labs'); setHash('labs'); });
  $('mode-inst').addEventListener('click', function(){ setMode('inst'); setHash('instructor'); });

  /* ---------- graphic popout ---------- */
  var popout = $('popout'), opener = null;
  function openGfx(){
    var svg = slides[cur].querySelector('.gfx svg');
    if(!svg) return;
    opener = document.activeElement;
    $('popout-title').textContent = slides[cur].dataset.title;
    var fig = $('popout-figure'); fig.textContent = ''; fig.appendChild(svg.cloneNode(true));
    popout.hidden = false; $('popout-close').focus();
  }
  function closeGfx(){ popout.hidden = true; if(opener && opener.focus) opener.focus(); }
  $('gfxbtn').addEventListener('click', openGfx);
  $('popout-close').addEventListener('click', closeGfx);
  popout.addEventListener('click', function(e){ if(e.target.getAttribute('data-close')) closeGfx(); });

  /* ---------- keyboard ---------- */
  document.addEventListener('keydown', function(e){
    var t = e.target;
    if(t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT')) return;
    if(e.metaKey || e.ctrlKey || e.altKey) return;
    if(!popout.hidden){ if(e.key === 'Escape' || e.key === 'g' || e.key === 'G'){ e.preventDefault(); closeGfx(); } return; }
    if(mode !== 'deck') return;
    if(e.key === 'ArrowRight' || e.key === 'PageDown' || (e.key === ' ' && !stacked() && t.tagName !== 'BUTTON')){ e.preventDefault(); go(cur + 1); }
    else if(e.key === 'ArrowLeft' || e.key === 'PageUp'){ e.preventDefault(); go(cur - 1); }
    else if(e.key === 'Home'){ e.preventDefault(); go(0); }
    else if(e.key === 'End'){ e.preventDefault(); go(slides.length - 1); }
    else if(e.key === 's' || e.key === 'S'){ setView(root.getAttribute('data-view') === 'show' ? 'tell' : 'show'); }
    else if(e.key === 'n' || e.key === 'N'){ setNotes(notes.hidden); }
    else if(e.key === 'g' || e.key === 'G'){ openGfx(); }
    else if((e.key === 'l' || e.key === 'L') && slides[cur].dataset.bite && $('lab-' + slides[cur].dataset.bite)){ location.hash = '#lab' + slides[cur].dataset.bite; }
    else if((e.key === 'f' || e.key === 'F') && !stacked()){ $('fs').click(); }
  });

  /* ---------- bite ticks: shared by the proof slides and the Bites view ---------- */
  var TICKS = 'ecp-deck-ticks', ticks = load(TICKS);
  var boxes = all('input[data-bite]');
  function paintTicks(){
    var ids = {}, total = 0, done = 0;
    boxes.forEach(function(b){
      var k = b.getAttribute('data-bite');
      b.checked = !!ticks[k]; ids[k] = true;
      var card = b.closest('.pbite'); if(card) card.classList.toggle('done', b.checked);
    });
    Object.keys(ids).forEach(function(k){ total++; if(ticks[k]) done++; });
    $('count').textContent = done + ' of ' + total + ' proved';
    $('fill').style.width = (total ? 100 * done / total : 0) + '%';
  }
  boxes.forEach(function(b){
    b.addEventListener('change', function(){ ticks[b.getAttribute('data-bite')] = b.checked; save(TICKS, ticks); paintTicks(); });
  });

  /* ---------- prep ticks ---------- */
  var PREP = 'ecp-deck-prep', prep = load(PREP);
  all('input[data-prep]').forEach(function(b){
    b.checked = !!prep[b.getAttribute('data-prep')];
    b.addEventListener('change', function(){ prep[b.getAttribute('data-prep')] = b.checked; save(PREP, prep); });
  });

  /* ---------- instructor answers: one field per card, shown on its slide and in the Instructor view ---------- */
  var ANS = 'ecp-deck-answers', answers = load(ANS);
  var fields = all('textarea[data-ans]');
  function has(k){ return Object.prototype.hasOwnProperty.call(answers, k); }
  function paintAnswers(){ fields.forEach(function(f){ var k = f.getAttribute('data-ans'); f.value = has(k) ? answers[k] : f.defaultValue; }); }
  fields.forEach(function(f){
    var k = f.getAttribute('data-ans');
    f.addEventListener('input', function(){
      answers[k] = f.value; save(ANS, answers);
      fields.forEach(function(o){ if(o !== f && o.getAttribute('data-ans') === k) o.value = f.value; });
    });
  });
  function answersText(){
    var out = ['# ECP, one bite at a time: instructor answers', '', 'Exported ' + new Date().toISOString().slice(0, 10), ''];
    all('#inst .icard').forEach(function(c){
      var f = c.querySelector('textarea');
      out.push('## ' + c.getAttribute('data-ref') + ': ' + c.querySelector('.q').textContent, '');
      out.push((f.value || '').trim() || '_Not answered yet._', '');
    });
    return out.join('\n');
  }
  var ansOut = $('ans-out');
  function showText(on){
    ansOut.hidden = !on;
    $('ans-show').setAttribute('aria-pressed', String(on));
    if(on){ ansOut.value = answersText(); ansOut.focus(); ansOut.select(); ansOut.scrollTop = 0; }
  }
  $('ans-show').addEventListener('click', function(){ showText(ansOut.hidden); });
  $('ans-copy').addEventListener('click', function(){
    var b = this, text = answersText();
    function done(ok){
      b.textContent = ok ? 'Copied' : 'Select the text below and copy it';
      if(!ok) showText(true);
      setTimeout(function(){ b.textContent = 'Copy all answers'; }, ok ? 1400 : 4000);
    }
    try {
      if(navigator.clipboard && navigator.clipboard.writeText){
        navigator.clipboard.writeText(text).then(function(){ done(true); }, function(){ done(false); });
      } else { done(false); }
    } catch(e){ done(false); }
  });
  var clearBtn = $('ans-clear'), armed = null;
  clearBtn.addEventListener('click', function(){
    if(!armed){
      clearBtn.textContent = 'Click again to clear';
      armed = setTimeout(function(){ armed = null; clearBtn.textContent = 'Clear answers'; }, 4000);
      return;
    }
    clearTimeout(armed); armed = null;
    answers = {}; save(ANS, answers); paintAnswers(); showText(false);
    clearBtn.textContent = 'Cleared';
    setTimeout(function(){ clearBtn.textContent = 'Clear answers'; }, 1400);
  });

  /* ---------- labs: each terminal reveals its steps one at a time, then the answer card ---------- */
  function norm(s){ return String(s).replace(/\s+/g, ' ').trim(); }
  all('.lab').forEach(function(lab){
    var steps = all('.lstep', lab), i = 0;
    var entry = lab.querySelector('.entry'), input = entry.querySelector('input');
    var prog = lab.querySelector('.prog'), msg = lab.querySelector('.lmsg'), nextact = lab.querySelector('.nextact');
    var ps1 = entry.querySelector('.ps1'), card = lab.querySelector('.stepcard');
    var bShow = entry.querySelector('[data-act="show"]'), bRun = entry.querySelector('[data-act="run"]');
    var bCopy = lab.querySelector('[data-act="copy"]');
    var typed = steps.filter(function(s){ return !s.hasAttribute('data-act'); });
    if(!typed.length) bCopy.hidden = true;
    function paint(){
      var done = i >= steps.length;
      prog.textContent = i + ' / ' + steps.length;
      lab.classList.toggle('done', done);
      entry.hidden = done;
      if(done) return;
      var act = steps[i].hasAttribute('data-act');
      input.hidden = act; bShow.hidden = act; nextact.hidden = !act;
      nextact.textContent = act ? steps[i].getAttribute('data-cmd') : '';
      ps1.textContent = act ? '\u2192' : '$';
      bRun.textContent = act ? 'Show what you see' : 'Run';
    }
    function say(text){ msg.textContent = text; msg.hidden = !text; }
    function run(quiet){
      if(i >= steps.length) return;
      say('');
      var s = steps[i];
      s.classList.add('on'); i++; input.value = '';
      paint();
      if(!quiet) (i >= steps.length ? card : s).scrollIntoView({behavior: 'auto', block: 'nearest'});
    }
    function reset(){
      steps.forEach(function(s){ s.classList.remove('on'); });
      i = 0; input.value = ''; say(''); paint();
    }
    function submit(){
      if(i >= steps.length) return;
      if(!input.value.trim() || norm(input.value) === norm(steps[i].getAttribute('data-cmd'))){ run(); return; }
      say('That is not the command for this step, and this terminal only runs the lab\u2019s own steps. Press Show to fill it in, or Run.');
      input.select();
    }
    lab.addEventListener('click', function(e){
      var b = e.target.closest ? e.target.closest('button[data-act]') : null;
      if(!b) return;
      var a = b.getAttribute('data-act');
      if(a === 'run'){ input.value = ''; run(); }
      else if(a === 'all'){ while(i < steps.length) run(true); card.scrollIntoView({behavior: 'auto', block: 'nearest'}); }
      else if(a === 'show'){ if(i < steps.length){ input.value = steps[i].getAttribute('data-cmd'); input.focus(); } }
      else if(a === 'reset'){ reset(); }
      else if(a === 'copy'){
        var text = typed.map(function(s){ return s.getAttribute('data-cmd'); }).join('\n');
        var flash = function(label){ b.textContent = label; setTimeout(function(){ b.textContent = 'Copy commands'; }, 1500); };
        try {
          if(navigator.clipboard && navigator.clipboard.writeText){
            navigator.clipboard.writeText(text).then(function(){ flash('Copied'); }, function(){ flash('Copy failed'); });
          } else { flash('Copy failed'); }
        } catch(err){ flash('Copy failed'); }
      }
    });
    input.addEventListener('keydown', function(e){
      if(e.key === 'Enter'){ e.preventDefault(); submit(); }
      else if(e.key === 'Tab' && !e.shiftKey && input.value.trim() && i < steps.length){
        e.preventDefault(); input.value = steps[i].getAttribute('data-cmd');
      }
    });
    paint();
  });
  /* ---------- labs, second track: the same steps in the web UI.
     Python wrote every screen (mockui.py). This swaps the pieces in, moves the pointer, and keeps the list in step. ---------- */
  var SHARED = null;
  try { SHARED = JSON.parse($('click-shared').textContent); } catch(e){ SHARED = null; }
  var PTR = '<svg viewBox="0 0 22 22" width="22" height="22"><path d="M3 2l14.5 7.6-6.3 1.9 3.9 6.6-2.5 1.5-3.9-6.6-4.6 4.6z" fill="#fff" stroke="#111" stroke-width="1.3" stroke-linejoin="round"/></svg>';
  function hitIn(root, key){
    if(!root || !key) return null;
    var els = root.querySelectorAll('[data-hit]');
    for(var n = 0; n < els.length; n++){ if(els[n].getAttribute('data-hit') === key) return els[n]; }
    return null;
  }
  function setTrack(lab, track){
    if(!lab.querySelector('.ctrack') || !SHARED) track = 'term';
    lab.setAttribute('data-track', track);
    all('.trk', lab).forEach(function(b){ b.setAttribute('aria-pressed', String(b.getAttribute('data-track') === track)); });
    if(lab._ui){ if(track === 'ui') lab._ui.open(); else lab._ui.stop(); }
  }
  all('.lab').forEach(function(lab){
    var box = lab.querySelector('.ctrack');
    if(!box || !SHARED) return;
    var raw = box.querySelector('script.cdata'), D = null;
    var stage = box.querySelector('.cstage'), chead = box.querySelector('.chead');
    var mock = box.querySelector('.mock'), win = mock.querySelector('.m-win'), ptr = mock.querySelector('.m-ptr');
    var url = mock.querySelector('.m-url'), tag = mock.querySelector('.m-tag');
    var cap = box.querySelector('.ccap'), cphase = box.querySelector('.cphase'), cprog = box.querySelector('.cprog');
    var bPrev = box.querySelector('[data-c="prev"]'), bNext = box.querySelector('[data-c="next"]'), bPlay = box.querySelector('[data-c="play"]');
    var items = all('.clist li[data-f]', box), phases = all('.cph', box);
    var i = 0, timer = null, sized = 0, opened = false;
    ptr.innerHTML = PTR;
    stage.setAttribute('tabindex', '0');
    function data(){
      if(!D){ try { D = JSON.parse(raw.textContent); } catch(e){ D = {parts: [], frames: []}; } }
      return D;
    }
    function part(k){ return k >= 0 ? (data().parts[k] || '') : ''; }
    /* draw one frame; returns the element the pointer belongs on, if there is one */
    function build(f){
      var page = '<div class="m-main">' + '<div class="m-head">' + part(f.hd) + '</div><div class="m-body">' + part(f.bd) + '</div></div>';
      var h;
      if(f.a === 'ocp'){
        page = '<div class="m-main">' + (f.pj ? '<div class="m-proj"><span data-hit="proj">Project: <b></b><i>▾</i></span></div>' : '')
          + '<div class="m-head">' + part(f.hd) + '</div><div class="m-body">' + part(f.bd) + '</div></div>';
        h = '<div class="m-mast">' + SHARED.mast + '</div><div class="m-app"><div class="m-nav" data-hit="navbox">' + (SHARED.nav[f.ro] || '') + '</div>' + page + '</div>';
      } else if(f.a === 'pd'){ h = '<div class="m-app pd">' + part(f.ch) + page + '</div>'; }
      else if(f.a === 'site'){ h = part(f.ch) + page; }
      else { h = '<div class="m-none">No click path for this step</div>'; }
      var ov = f.ov, dim = ov && (ov.k === 'modal' || ov.un >= 0);
      h += '<div class="m-ov' + (dim ? ' dim' : '') + '">' + (ov ? ((ov.un >= 0 ? part(ov.un) : '') + part(ov.p)) : '') + '</div>';
      win.style.minHeight = '';
      win.innerHTML = h;
      mock.classList.toggle('isnote', f.a === 'note');
      mock.classList.toggle('navhit', /^nav/.test(f.h));
      url.textContent = f.u || '';
      url.classList.remove('m-hit'); url.classList.remove('m-see');
      tag.textContent = f.ill ? 'Illustrative · labels not checked' : '';
      if(f.a === 'ocp'){
        var u = win.querySelector('.m-user u'); if(u) u.textContent = f.us || '';
        var pb = win.querySelector('.m-proj b'); if(pb) pb.textContent = f.pj;
        all('.m-ns', win).forEach(function(s){ s.classList.toggle('open', s.getAttribute('data-sec') === f.nv[0]); });
        var cur = hitIn(win.querySelector('.m-nav'), 'navi:' + f.nv[1]); if(cur) cur.classList.add('on');
      }
      /* a strip of tabs too long for a narrow window: keep the open tab in sight */
      all('.m-tabs', win).forEach(function(s){
        var on = s.querySelector('.on');
        if(on && s.scrollWidth > s.clientWidth + 2) s.scrollLeft += on.getBoundingClientRect().left - s.getBoundingClientRect().left - (s.clientWidth - on.offsetWidth) / 2;
      });
      var layer = win.querySelector('.m-ov'), menu = layer.querySelector('.m-menu'), modal = layer.querySelector('.m-modal'), need = 0;
      if(modal) need = modal.offsetTop + modal.offsetHeight + 18;
      if(menu && ov){
        var a = hitIn(layer, ov.at) || hitIn(mock, ov.at);
        if(a){
          var wr = win.getBoundingClientRect(), r = a.getBoundingClientRect();
          var left = r.left - wr.left, top = r.bottom - wr.top + 3, mw = menu.offsetWidth;
          if(left + mw > wr.width - 6) left = Math.max(6, r.right - wr.left - mw);
          menu.style.left = left + 'px'; menu.style.top = top + 'px';
          need = Math.max(need, top + menu.offsetHeight + 10);
        }
      }
      if(need > win.offsetHeight) win.style.minHeight = need + 'px';
      var t = f.h ? (hitIn(layer, f.h) || hitIn(mock, f.h)) : null;
      if(f.h && !t) mock.setAttribute('data-miss', f.h); else mock.removeAttribute('data-miss');
      if(t){
        /* a target inside a strip that scrolls sideways: bring it into the strip's view */
        for(var p = t.parentNode; p && p !== mock; p = p.parentNode){
          if(p.scrollWidth > p.clientWidth + 2){
            var pr = p.getBoundingClientRect(), tr = t.getBoundingClientRect();
            p.scrollLeft += (tr.left - pr.left) - (p.clientWidth - tr.width) / 2;
          }
        }
        t.classList.add(f.k === 'look' ? 'm-see' : 'm-hit');
      }
      return t;
    }
    function point(f, t, jump){
      if(!t || f.k === 'look' || f.k === 'note'){ ptr.classList.add('off'); ptr.classList.remove('tap'); return; }
      /* the tip goes just past the end of the words, so that it does not sit on what it points at */
      var mr = mock.getBoundingClientRect(), r = t.getBoundingClientRect(), x, y, tr = null;
      if(t.classList.contains('m-c') || t.classList.contains('m-r')){ x = r.left + 6; y = r.top + r.height / 2; }
      else {
        if(r.width >= 30 && document.createRange){ var range = document.createRange(); range.selectNodeContents(t); tr = range.getBoundingClientRect(); }
        if(tr && tr.width){ x = Math.min(tr.right + 4, r.right - 4); y = Math.min(tr.top + tr.height * .6, r.bottom - 3); }
        else { x = r.left + r.width / 2; y = r.top + r.height / 2; }
      }
      x -= mr.left; y -= mr.top;
      if(jump || ptr.classList.contains('off')){ ptr.style.transition = 'none'; }
      ptr.style.transform = 'translate(' + (x - 3) + 'px,' + (y - 2) + 'px)';
      ptr.classList.remove('tap'); void ptr.offsetWidth;
      ptr.style.transition = '';
      ptr.classList.remove('off');
      if(f.k === 'click') ptr.classList.add('tap');
    }
    function reveal(t){
      var r = (t || mock).getBoundingClientRect(), top = chead.getBoundingClientRect().bottom + 10, bottom = window.innerHeight - 14;
      if(r.bottom > bottom) window.scrollBy(0, Math.min(r.bottom - bottom + 24, r.top - top));
      else if(r.top < top) window.scrollBy(0, r.top - top - 24);
    }
    /* on a wide screen, hold the window at the height of its tallest frame so that stepping does not move the page */
    function size(){
      var w = mock.clientWidth;
      if(!w || w === sized) return;
      sized = w; mock.style.minHeight = ''; cap.style.minHeight = '';
      if(mqSmall.matches) return;
      var max = 0, tall = 0;
      data().frames.forEach(function(f, n){
        build(f); max = Math.max(max, mock.offsetHeight);
        cap.innerHTML = items[n] ? items[n].innerHTML : ''; tall = Math.max(tall, cap.offsetHeight);
      });
      mock.style.minHeight = max + 'px'; cap.style.minHeight = tall + 'px';
    }
    function draw(moved, jump){
      var fs = data().frames;
      if(!fs.length) return;
      i = Math.max(0, Math.min(fs.length - 1, i));
      var f = fs[i], t = build(f);
      point(f, t, jump);
      items.forEach(function(li, n){
        li.classList.toggle('on', n <= i);
        if(n === i) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current');
      });
      phases.forEach(function(ph){ ph.classList.toggle('on', !!ph.querySelector('li.on')); });
      cap.innerHTML = items[i] ? items[i].innerHTML : '';
      var ph = items[i] ? items[i].closest('.cph') : null, title = ph && ph.querySelector('.cpt'), cmd = ph && ph.querySelector(':scope > code');
      cphase.textContent = '';
      if(title){ var b = document.createElement('b'); b.textContent = title.textContent; cphase.appendChild(b); }
      if(cmd) cphase.appendChild(document.createTextNode('in place of  ' + cmd.textContent));
      cprog.textContent = (i + 1) + ' / ' + fs.length;
      bPrev.disabled = i === 0;
      bNext.disabled = i === fs.length - 1;
      if(i === fs.length - 1){ lab.classList.add('cdone'); stop(); }
      if(moved) reveal(t);
    }
    function stop(){
      if(timer){ clearInterval(timer); timer = null; }
      bPlay.setAttribute('aria-pressed', 'false'); bPlay.textContent = 'Play';
    }
    function play(){
      if(timer){ stop(); return; }
      if(i >= data().frames.length - 1) i = -1;
      bPlay.setAttribute('aria-pressed', 'true'); bPlay.textContent = 'Pause';
      step(1, true);
      timer = setInterval(function(){ step(1, true); }, 2300);
    }
    function step(d, auto){
      if(!auto) stop();
      i += d; draw(true);
    }
    box.addEventListener('click', function(e){
      var b = e.target.closest ? e.target.closest('button[data-c]') : null;
      if(b){
        var c = b.getAttribute('data-c');
        if(c === 'next') step(1); else if(c === 'prev') step(-1); else if(c === 'play') play();
        else if(c === 'reset'){ stop(); i = 0; lab.classList.remove('cdone'); draw(true, true); }
        return;
      }
      var li = e.target.closest ? e.target.closest('.clist li[data-f]') : null;
      if(li && root.getAttribute('data-labs') === 'live'){ stop(); i = parseInt(li.getAttribute('data-f'), 10) || 0; draw(false); stage.scrollIntoView({behavior: 'auto', block: 'nearest'}); }
    });
    stage.addEventListener('keydown', function(e){
      if(e.metaKey || e.ctrlKey || e.altKey) return;
      if(e.key === 'ArrowRight'){ e.preventDefault(); step(1); }
      else if(e.key === 'ArrowLeft'){ e.preventDefault(); step(-1); }
    });
    lab._ui = {
      open: function(){ if(!opened){ opened = true; } size(); draw(false, true); },
      stop: stop,
      resize: function(){ if(lab.getAttribute('data-track') === 'ui' && mock.clientWidth){ size(); draw(false, true); } },
      count: function(){ return data().frames.length; },
      go: function(n){ stop(); i = n; draw(false, true); }
    };
  });
  document.addEventListener('click', function(e){
    var b = e.target.closest ? e.target.closest('.trk') : null;
    if(b) setTrack(b.closest('.lab'), b.getAttribute('data-track'));
  });
  function setAllTracks(track){
    all('.lab').forEach(function(l){ setTrack(l, track); });
    $('labs-term').setAttribute('aria-pressed', String(track === 'term'));
    $('labs-ui').setAttribute('aria-pressed', String(track === 'ui'));
  }
  $('labs-term').addEventListener('click', function(){ setAllTracks('term'); });
  $('labs-ui').addEventListener('click', function(){ setAllTracks('ui'); });
  var resizeTimer = null;
  window.addEventListener('resize', function(){
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function(){ if(mode === 'labs') all('.lab').forEach(function(l){ if(l._ui) l._ui.resize(); }); }, 180);
  });
  function setLabs(open){
    root.setAttribute('data-labs', open ? 'open' : 'live');
    $('labs-open').setAttribute('aria-pressed', String(open));
    $('labs-open').textContent = open ? 'Back to step by step' : 'Show every step and answer';
  }
  $('labs-open').addEventListener('click', function(){ setLabs(root.getAttribute('data-labs') !== 'open'); });
  setLabs(false);

  /* ---------- start ---------- */
  var stored = getS('ecp-deck-theme');
  if(stored === 'dark' || stored === 'light') root.setAttribute('data-theme', stored);
  paintTheme();
  setView(getS('ecp-deck-view') === 'show' ? 'show' : 'tell');
  setNotes(getS('ecp-deck-notes') === '1');
  paintTicks();
  paintAnswers();
  function applyHash(){
    var h = location.hash || '', m;
    if(h === '#bites'){ setMode('bites'); return; }
    if(h === '#instructor'){ setMode('inst'); return; }
    if(h === '#labs'){ setMode('labs'); return; }
    if((m = /^#lab(\d+)(ui)?$/i.exec(h))){
      var lab = $('lab-' + pad(parseInt(m[1], 10)));
      setMode('labs');
      if(lab && m[2]) setTrack(lab, 'ui');
      if(lab) requestAnimationFrame(function(){ lab.scrollIntoView({behavior: 'auto', block: 'start'}); });
      return;
    }
    var was = mode, target = -1;
    setMode('deck');
    if((m = /^#(\d+)$/.exec(h))){ target = parseInt(m[1], 10) - 1; }
    else if((m = /^#b(\d+)$/i.exec(h))){
      var want = pad(parseInt(m[1], 10));
      target = 0;
      slides.forEach(function(s, n){ if((' ' + (s.getAttribute('data-bites') || '') + ' ').indexOf(' ' + want + ' ') >= 0) target = n; });
    }
    if(target < 0){ cur = 0; sync(); }
    else if(was !== 'deck' && stacked()){
      cur = Math.max(0, Math.min(slides.length - 1, target)); sync();
      window.scrollTo(0, window.scrollY);
      requestAnimationFrame(function(){ go(target, true); });
    } else { go(target, true); }
  }
  window.addEventListener('hashchange', applyHash);
  if(mqSmall.addEventListener) mqSmall.addEventListener('change', function(){ fit(); if(mode === 'deck') go(cur, true); });
  applyHash();
  fit();
  root.setAttribute('data-ready', '1');
})();
