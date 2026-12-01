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
    if((m = /^#lab(\d+)$/i.exec(h))){
      var lab = $('lab-' + pad(parseInt(m[1], 10)));
      setMode('labs');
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
