# -*- coding: utf-8 -*-
"""Feedback-Funktion fuer Entwurf F (Prototyp).

- Button "Send feedback" unten in der Seitenleiste
- Hinweis "Missing something? Tell us" am Ende von Listen und Library-Seiten
- Seitenfenster mit Formular: Art, Nachricht, Kontakt erlaubt; aktuelle Seite automatisch
- Keine Datei-Uploads (keine heiklen Dokumente im Portal)
- Admin-Ansicht "Feedback" (Deutsch wie der Admin-Bereich) mit Status
Entschieden Patrick 01.12.2026.
"""

NAV = '''  <div class="grp">Help us improve</div>
  <button class="nav fbnav" type="button" data-feedback><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/><path d="M9 10h6"/></svg>Send feedback</button>
'''

MISS = ('<p class="miss">Missing something or found a mistake? '
        '<button type="button" class="linkbtn" data-feedback data-type="missing">Tell us</button></p>')

PANEL = '''<div class="fb-shade" id="fb-shade" hidden></div>
<aside class="fb-panel" id="fb-panel" role="dialog" aria-modal="true" aria-labelledby="fb-title" hidden>
  <div class="fb-head"><h2 id="fb-title">Send feedback</h2><button type="button" class="fb-x" data-fb-close aria-label="Close">&times;</button></div>
  <p class="small">Ideas, missing content or something that does not work: we read every message.</p>
  <fieldset class="fb-types"><legend>What is it about?</legend>
    <label><input type="radio" name="fb-type" value="Idea" checked><span>Idea</span></label>
    <label><input type="radio" name="fb-type" value="Missing content"><span>Missing content</span></label>
    <label><input type="radio" name="fb-type" value="Something is wrong"><span>Something is wrong</span></label>
    <label><input type="radio" name="fb-type" value="Other"><span>Other</span></label>
  </fieldset>
  <label class="fb-l" for="fb-msg">Your message</label>
  <textarea id="fb-msg" rows="6" maxlength="2000" placeholder="What would help you? What is missing or wrong?"></textarea>
  <p class="fb-err" id="fb-err" hidden>Please write a short message.</p>
  <label class="fb-c"><input type="checkbox" id="fb-contact"><span>You may contact me about this by email.</span></label>
  <p class="fb-page">Page: <span id="fb-page"></span></p>
  <p class="fb-note">Please do not include documents or personal data such as passport numbers. Your message is linked to your account. More in our privacy policy.</p>
  <div class="btnrow"><button type="button" class="btn" id="fb-send">Send</button><button type="button" class="btn2" data-fb-close>Cancel</button></div>
  <p class="fb-proto"><button type="button" class="linkbtn" data-view="adminfb" data-fb-close>Prototype: open admin inbox</button></p>
</aside>'''

ADMIN = '''  <section class="hero"><div class="hi">
      <div class="date">Admin-Bereich · nur für Onboard Germany</div>
      <h1>Feedback</h1>
      <p>Alle Rückmeldungen aus dem Portal, zusammen mit den Meldungen zu veralteten Job-Links. Die E-Mail-Adresse erscheint nur, wenn der Nutzer Rückfragen erlaubt hat. Die Benachrichtigung an Sie enthält nur Art und Link, keine Nachricht und keine Adresse.</p>
    </div></section>
  <main class="main"><div class="grid">
      <section class="card c12">
        <div class="adm-f">
          <label>Art <select id="af-type"><option value="">Alle</option><option>Idea</option><option>Missing content</option><option>Something is wrong</option><option>Other</option><option>Job link outdated</option></select></label>
          <label>Status <select id="af-status"><option value="">Alle</option><option>Neu</option><option>In Arbeit</option><option>Erledigt</option></select></label>
          <span id="af-count"></span>
        </div>
        <table class="adm-t"><thead><tr><th>Datum</th><th>Art</th><th>Nachricht</th><th>Seite</th><th>Nutzer</th><th>Rückfrage</th><th>Status</th></tr></thead><tbody id="af-rows"></tbody></table>
      </section>
  </div></main>'''

CSS = """
.fbnav{width:100%;background:none;border:0;border-left:3px solid transparent;text-align:left;font:inherit;cursor:pointer}
.miss{font-size:14px;color:var(--grey);margin:22px 0 0;padding-top:14px;border-top:1px solid var(--line)}
.linkbtn{background:none;border:0;padding:0;font:500 inherit 'Inter',sans-serif;font-size:inherit;color:var(--navy);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.fb-shade{position:fixed;inset:0;background:rgba(10,31,68,.35);z-index:30}
.fb-panel{position:fixed;top:0;right:0;bottom:0;width:min(440px,100%);background:var(--cream);z-index:31;padding:26px 28px;overflow:auto;box-shadow:-8px 0 30px rgba(10,31,68,.15)}
.fb-head{display:flex;justify-content:space-between;align-items:center}
.fb-head h2{font-family:'Spectral',Georgia,serif;font-weight:700;font-size:24px;margin:0}
.fb-x{background:none;border:0;font-size:28px;line-height:1;cursor:pointer;color:var(--navy)}
.fb-types{border:0;padding:0;margin:16px 0 18px;display:flex;flex-wrap:wrap;gap:8px}
.fb-types legend{font-size:14px;font-weight:500;margin-bottom:8px;padding:0}
.fb-types label{cursor:pointer}.fb-types input{position:absolute;opacity:0}
.fb-types span{display:inline-block;border:1px solid var(--line2);background:#fff;padding:8px 12px;font-size:14px}
.fb-types input:checked+span{border-color:var(--navy);box-shadow:inset 0 -3px 0 var(--teal)}
.fb-types input:focus-visible+span{outline:2px solid var(--teal);outline-offset:2px}
.fb-l{display:block;font-size:14px;font-weight:500;margin-bottom:6px}
#fb-msg{width:100%;font:400 15px 'Inter',sans-serif;color:var(--navy);border:1px solid #8A93A3;padding:10px 12px;border-radius:0;resize:vertical}
.fb-err{color:#B42318;font-size:14px;margin:6px 0 0}
.fb-c{display:flex;gap:10px;align-items:flex-start;font-size:14px;margin:14px 0 0;cursor:pointer}
.fb-c input{margin-top:3px}
.fb-page{font-size:13px;color:var(--grey);margin:14px 0 4px}
.fb-note{font-size:13px;color:var(--grey);margin:0}
.fb-proto{font-size:12px;margin:22px 0 0;padding-top:12px;border-top:1px dashed var(--line2)}
.adm-f{display:flex;gap:18px;align-items:flex-end;flex-wrap:wrap;margin-bottom:16px;font-size:14px}
.adm-f label{display:flex;flex-direction:column;gap:4px;font-weight:500}
.adm-f select,.adm-t select{font:400 14px 'Inter',sans-serif;border:1px solid #8A93A3;padding:6px 8px;background:#fff;color:var(--navy)}
.adm-f #af-count{color:var(--grey);margin-left:auto}
.adm-t{width:100%;border-collapse:collapse;font-size:14px}
.adm-t th{font:600 11px 'Inter',sans-serif;letter-spacing:1.2px;text-transform:uppercase;text-align:left;padding:0 10px 10px 0;border-bottom:2px solid var(--teal)}
.adm-t td{padding:11px 10px 11px 0;border-bottom:1px solid var(--line);vertical-align:top}
.adm-t td.msg{max-width:380px}
.adm-t a.mail{display:block;font-size:13px;word-break:break-all;color:var(--navy)}
.adm-t a.reply{display:inline-block;margin-top:6px;font-weight:600;font-size:13px;background:var(--teal);color:var(--navy);text-decoration:none;padding:4px 10px}
.adm-t .nocontact{color:var(--grey);font-size:13px}
.adm-t tr.neu td:first-child{box-shadow:inset 3px 0 0 var(--teal);padding-left:8px}
"""

JS = """
  /* Feedback */
  var FB = [
    {d:'29.11.2026', t:'Missing content', m:'Please add a list of companies in Bavaria that hire nurses.', p:'Companies', u:'Rahul M.', e:'rahul.m@example.com', c:true, s:'Neu'},
    {d:'28.11.2026', t:'Job link outdated', m:'Link leads to a closed position.', p:'Jobs for internationals', u:'Lena P.', e:'lena.p@example.com', c:false, s:'In Arbeit'},
    {d:'26.11.2026', t:'Idea', m:'A checklist for the first week after arrival would be great.', p:'From offer to first day', u:'Carlos D.', e:'carlos.d@example.com', c:true, s:'Erledigt'}
  ];
  function fbOpen(type){
    var vw = document.querySelector('.view:not([hidden])'), h = vw && vw.querySelector('h1');
    document.getElementById('fb-page').textContent = (!vw || vw.dataset.v==='overview' || !h) ? 'Overview' : h.textContent;
    var r = document.querySelector('input[name="fb-type"][value="'+(type==='missing'?'Missing content':'Idea')+'"]'); if(r) r.checked = true;
    document.getElementById('fb-err').hidden = true;
    document.getElementById('fb-shade').hidden = false; document.getElementById('fb-panel').hidden = false;
    setTimeout(function(){ document.getElementById('fb-msg').focus(); }, 30);
  }
  function fbClose(){ document.getElementById('fb-shade').hidden = true; document.getElementById('fb-panel').hidden = true; }
  function afRender(){
    var tb = document.getElementById('af-rows'); if(!tb) return;
    var ft = document.getElementById('af-type').value, fs = document.getElementById('af-status').value;
    var rows = FB.map(function(f,i){return [f,i];}).filter(function(x){ return (!ft||x[0].t===ft)&&(!fs||x[0].s===fs); });
    tb.innerHTML = rows.map(function(x){ var f=x[0];
      return '<tr class="'+(f.s==='Neu'?'neu':'')+'"><td>'+f.d+'</td><td>'+esc(f.t)+'</td><td class="msg">'+esc(f.m)+'</td><td>'+esc(f.p)+'</td><td>'+esc(f.u)+'</td><td>'+(f.c?'<a class="mail" href="mailto:'+esc(f.e)+'?subject='+encodeURIComponent('Your feedback to Onboard Germany')+'">'+esc(f.e)+'</a><a class="reply" href="mailto:'+esc(f.e)+'?subject='+encodeURIComponent('Your feedback to Onboard Germany')+'">Antworten</a>':'<span class="nocontact">nicht erlaubt</span>')+'</td><td><select data-af="'+x[1]+'"><option'+(f.s==='Neu'?' selected':'')+'>Neu</option><option'+(f.s==='In Arbeit'?' selected':'')+'>In Arbeit</option><option'+(f.s==='Erledigt'?' selected':'')+'>Erledigt</option></select></td></tr>'; }).join('');
    document.getElementById('af-count').textContent = rows.length + ' Einträge · ' + FB.filter(function(f){return f.s==='Neu';}).length + ' neu';
  }
  document.addEventListener('change', function(e){
    if(e.target.dataset && e.target.dataset.af!==undefined){ FB[+e.target.dataset.af].s = e.target.value; afRender(); }
    if(e.target.id==='af-type'||e.target.id==='af-status') afRender();
  });
  document.addEventListener('input', function(e){ if(e.target.id==='fb-msg' && e.target.value.trim()) document.getElementById('fb-err').hidden = true; });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape' && !document.getElementById('fb-panel').hidden) fbClose(); });
  document.addEventListener('click', function(e){
    var o = e.target.closest('[data-feedback]');
    if(o){ e.preventDefault(); e.stopPropagation(); fbOpen(o.dataset.type); return; }
    if(e.target.closest('[data-fb-close]') || e.target.id==='fb-shade'){ fbClose(); }
    if(e.target.id==='fb-send'){
      var m = document.getElementById('fb-msg').value.trim();
      if(!m){ document.getElementById('fb-err').hidden = false; return; }
      FB.unshift({d:'01.12.2026', t:document.querySelector('input[name="fb-type"]:checked').value, m:m,
                  p:document.getElementById('fb-page').textContent, u:'Amina R.', e:'amina.rahman@example.com', c:document.getElementById('fb-contact').checked, s:'Neu'});
      document.getElementById('fb-msg').value=''; document.getElementById('fb-contact').checked=false;
      fbClose(); afRender(); toast('Thank you. Your feedback has reached us.');
    }
  }, true);
  afRender();
"""
