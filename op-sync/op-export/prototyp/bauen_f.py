import re
import sys as _sys; _sys.path.insert(0,'/home/claude/build/f')
import library_views as _lib
import feedback_teil as _fb
import departure_teil as _dep
src = open('/home/claude/build/entwurf-e-cockpit-fahrplan.html', encoding='utf-8').read()
s = src.replace('Entwurf E: Cockpit mit Fahrplan', 'Entwurf F: Portal mit Stufe 0 und Coaching')

def ico(path):
    return ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2" aria-hidden="true">' + path + '</svg>')

I_ROUTE = ico('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>')
I_CHECK = ico('<path d="M9 11l3 3 8-8"/><path d="M20 12v8H4V4h11"/>')
I_CALC  = ico('<rect x="5" y="3" width="14" height="18"/><path d="M8 7h8M8 11h2M14 11h2M8 15h2M14 15h2"/>')
I_COACH = ico('<circle cx="9" cy="8" r="3.5"/><path d="M3 20c.6-3.6 3-5.5 6-5.5s5.4 1.9 6 5.5"/><path d="M15 4h6v5h-3l-2 2V9h-1z"/>')
I_PIN   = ico('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>')
I_BOOK  = ico('<path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4z"/><path d="M20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"/>')
I_SHIELD= ico('<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/>')

# ---------- Kasten "Your next step" auf der Uebersicht entfernt (Patrick 01.12.2026),
# die Nachfrage wandert zurueck in die Aufgabenliste "Today"
_alt = s[s.index('      <div class="focus">'):s.index('    </div>\n  </section>\n  <main class="main">')]
s = s.replace(_alt, '', 1)
s = s.replace('<div class="hi herogrid">', '<div class="hi">', 1)
s = s.replace('<div class="ch"><h2>Also on your list</h2><span>2 tasks</span></div>\n        <ul class="todo">',
              '''<div class="ch"><h2>Today</h2><span>3 tasks</span></div>
        <ul class="todo">
          <li><span class="box" aria-hidden="true"></span>
            <div><div class="t">Follow up with Beispiel Software AG</div><div class="d">Backend Developer (Java), Munich · applied 22 Sep, no answer yet</div>
              <div class="act"><a href="#">Write follow-up</a><a href="#">Got an answer</a></div></div>
            <span class="tag late">Since 1 Oct</span></li>''', 1)
# ---------- Verweise auf "Employer reviews" (Patrick 02.12.2026)
s = s.replace('<div class="job"><strong>Beispiel Logistik GmbH</strong><span>7 Oct · Hamburg</span></div>',
              '<div class="job"><strong>Beispiel Logistik GmbH</strong><span>7 Oct · Hamburg</span>'
              '<a class="prep" href="#" data-view="reviews">Prepare: reviews and interview questions</a></div>', 1)
s = s.replace('<li><a href="#">Preparing for a job interview in Germany</a><span>Guide</span></li>',
              '<li><a href="#">Preparing for a job interview in Germany</a><span>Guide</span></li>\n'
              '          <li><a href="#" data-view="reviews">Employer reviews: kununu and Glassdoor</a><span>Library</span></li>', 1)
# ---------- Seitenleiste
s = s.replace('<a class="nav on" href="#" aria-current="page">', '<a class="nav on" href="#" data-view="overview" aria-current="page">', 1)
s = s.replace('  <div class="grp">Get started</div>',
f'''  <div class="grp">Find your route</div>
  <a class="nav" href="#" data-view="route">{I_ROUTE}Your visa route</a>
  <a class="nav" href="#" data-view="checker">{I_CHECK}Visa Checker</a>
  <a class="nav" href="#" data-view="points">{I_CALC}Points calculator</a>
  <div class="grp">Get started</div>''', 1)
I_EURO = ico('<path d="M17 6.5A7 7 0 1 0 17 17.5"/><path d="M4 10h9M4 14h9"/>')
s = s.replace('  <div class="grp">Preparation</div>',
f'''  <a class="nav" href="#" data-view="netpay">{I_EURO}Salary and net pay</a>
  <div class="grp">Preparation</div>''', 1)
s = s.replace('  <div class="grp">Your account</div>',
f'''  <div class="grp">Library</div>
  <a class="nav" href="#" data-view="library">{I_BOOK}Guides and lists</a>
  <div class="grp">Personal support</div>
  <a class="nav" href="#" data-view="coaching">{I_COACH}1:1 Job coaching</a>
  <a class="nav" href="#">{I_SHIELD}Visa support</a>
  <div class="grp">Your account</div>''', 1)

# ---------- Checkliste "Before you leave" (Patrick 15.12.2026)
I_PLANE = ico('<path d="M2 16l20-7-4 10-5-3-3 4v-5z"/>')
_fo = '<a class="nav" href="#"><svg'
_i = s.index('From offer to first day</a>')
_j = s.rindex(_fo, 0, _i)
s = s[:_j] + f'<a class="nav" href="#" data-view="departure">{I_PLANE}Before you leave</a>\n  ' + s[_j:]
s = s.replace('<li><a href="#">From offer to first day</a><span class="v">Checklist</span></li>',
  '<li><div class="iw"><a href="#" data-view="departure">Before you leave</a><div class="mini"><span style="width:0"></span></div></div><span class="v">0 of 25</span></li>\n'
  '              <li><a href="#">From offer to first day</a><span class="v">Checklist</span></li>', 1)

# ---------- Fahrplan: Stufe 0 davor
s = s.replace('<div class="ch"><h2>Your way to a job in Germany</h2><span>Stage 1 of 4</span></div>',
              '<div class="ch"><h2>Your way to a job in Germany</h2><span>Route found · now: Get started</span></div>')
s = s.replace('''        <div class="road">
          <div class="phase now">''', '''        <div class="road">
          <div class="phase done">
            <div class="dot"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.5" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg></div>
            <div class="pn">Stage 0 · Done</div>
            <h3>Find your route</h3>
            <p class="ps">Which visa fits you, and do you have the points?</p>
            <ul class="items">
              <li><a href="#" data-view="route">Route</a><span class="v ok">Opportunity Card</span></li>
              <li><a href="#" data-view="points">Points</a><span class="v ok">7 points</span></li>
            </ul>
          </div>
          <div class="phase now">''', 1)
for n in ('1','2','3','4'):
    pass

s = s.replace('''              <li><a href="#">Recruitment agencies</a><span class="v">List</span></li>''',
'''              <li><a href="#">Recruitment agencies</a><span class="v">List</span></li>
              <li><a href="#" data-view="netpay">Salary and net pay</a><span class="v">Calculator</span></li>''', 1)
# ---------- Übersicht: Visa-Kachel verlinken, Coaching-Hinweis nach den Bewerbungen
s = s.replace('<div class="ch"><h2>Visa route</h2><span>Opportunity Card</span></div>',
              '<div class="ch"><h2>Visa route</h2><a href="#" data-view="route">Opportunity Card</a></div>', 1)
s = s.replace('Not sure this is your route? Use the Visa Check on our website.',
              'Want to check another route? <a href="#" data-view="checker">Run the Visa Checker</a>.')
s = s.replace('''        <p class="limit">4 of 10 applications used on the Free plan.</p>
      </section>''', '''        <p class="limit">4 of 10 applications used on the Free plan.</p>
      </section>

      <section class="card c12 strip">
        <div><div class="k">Personal support</div>
        <p><strong>Your interview at Beispiel Logistik GmbH is on 7 Oct.</strong> Practise it in a video call with one of our coaches.</p></div>
        <a class="btn" href="#" data-view="coaching">Book job coaching</a>
      </section>''', 1)

# ---------- Ansichten
a = s.index('  <section class="hero">'); e = s.index('  </main>') + len('  </main>')
overview = s[a:e]

def head(kicker, h1, lead):
    return f'''  <section class="hero"><div class="hi">
      <div class="date">{kicker}</div>
      <h1>{h1}</h1>
      <p>{lead}</p>
    </div></section>'''

route = head('Find your route', 'Your visa route',
             'The route you saved from the Visa Checker. Everything in the portal, from your visa checklist to the tip on your CV, follows from it.') + '''
  <main class="main"><div class="grid">
      <section class="card c8 accent">
        <div class="ch"><h2>Opportunity Card, points route</h2><span class="tag ok2">Fits your answers</span></div>
        <p class="lead2">You are abroad, you do not have a job offer yet, and your degree is not recognised in Germany. For this situation the Opportunity Card on the points route fits. With 7 points you are above the minimum of six.</p>
        <h3 class="h3s">What is still open</h3>
        <ul class="openlist">
          <li>Language certificate</li>
          <li>Health insurance</li>
          <li>Evidence for the points you claim</li>
        </ul>
        <div class="btnrow"><a class="btn" href="#">Open visa checklist</a><a class="btn2" href="#" data-view="checker">Run the Visa Checker again</a><a class="btn2" href="#" data-view="departure">Visa granted? Before you leave</a></div>
        <p class="src">Saved on 28 Sep 2026 · General information, not legal advice. The competent authority decides. · Basis: § 20a, § 20b AufenthG</p>
      </section>
      <section class="card c4">
        <div class="ch"><h2>Your points</h2><a href="#" data-view="points">Details</a></div>
        <div class="bignum">7 <span>of at least 6</span></div>
        <p class="hint">A buffer above six helps, because the authority assesses your evidence and may count fewer points.</p>
        <div class="ch" style="margin-top:28px"><h2>Also possible</h2></div>
        <ul class="guides">
          <li><a href="#">Visa for recognition of your qualification</a><span>Route</span></li>
        </ul>
      </section>
      <section class="card c4">
        <div class="ch"><h2>On your CV</h2></div>
        <p class="small">Put your visa status in the CV header so employers know early when you can start. For you, for example:</p>
        <p class="example">Applying for an Opportunity Card (Chancenkarte)</p>
        <a class="more" href="#">CV checklist</a>
      </section>
      <section class="card c4">
        <div class="ch"><h2>German missions abroad</h2></div>
        <p class="small">You apply for your visa at the German embassy or consulate responsible for your place of residence. Find yours and its booking page.</p>
        <a class="more" href="#" data-view="missions">Find your mission</a>
      </section>
      <section class="card c4">
        <div class="ch"><h2>Want a second look?</h2></div>
        <p class="small">Our visa support looks at your documents for completeness and form before you apply.</p>
        <a class="more" href="#">Visa support</a>
      </section>
  </div></main>'''

checker = head('Find your route', 'Visa Checker',
               'A few questions about your plans and your situation. At the end you see the routes that fit your answers. In the portal, your result is saved as your visa route.') + '''
  <main class="main"><div class="grid">
      <section class="card c8 accent">
        <div class="stepbar"><span style="width:10%"></span></div>
        <div class="k2">Question 1</div>
        <h2 class="q">Who are you using the check for?</h2>
        <div class="opts">
          <button class="opt sel">For myself</button>
          <button class="opt">I want to join my family in Germany</button>
          <button class="opt">I am an employer</button>
        </div>
        <div class="btnrow"><button class="btn" data-toast="In the portal the next question appears here.">Next</button></div>
        <p class="src">The same check as on our website. General information, not legal advice. The competent authority decides.</p>
      </section>
      <section class="card c4">
        <div class="ch"><h2>Your last result</h2></div>
        <p class="small"><strong>Opportunity Card, points route</strong><br>Saved on 28 Sep 2026</p>
        <p class="hint">If you run the check again, you decide whether the new result replaces your visa route.</p>
      </section>
  </div></main>'''

points = head('Find your route', 'Points calculator',
              'For the Opportunity Card on the points route you need at least six points. Your result from 28 Sep 2026 is saved here. Change one answer and the calculator counts again.') + '''
  <main class="main"><div class="grid">
      <section class="card c8 accent">
        <div class="ch"><h2>Your result</h2><span class="tag ok2">Minimum reached</span></div>
        <div class="bignum">7 <span>points · at least 6 required</span></div>
        <div class="meter"><span style="width:70%"></span><i style="left:60%"></i></div>
        <dl class="facts">
          <div><dt>Language requirement</dt><dd>Met according to your answers (German A1 or English B2)</dd></div>
          <div><dt>Financial means</dt><dd>Not part of the points. Still needed for every Opportunity Card</dd></div>
        </dl>
        <div class="btnrow"><button class="btn" data-toast="In the portal the calculator opens with your saved answers.">Change an answer</button><a class="btn2" href="#" data-view="route">Back to your visa route</a></div>
        <p class="src">General information based on your answers. The competent authority assesses your evidence. · Basis: § 20a Abs. 3, § 20b AufenthG with the annex to the Act</p>
      </section>
      <section class="card c4">
        <div class="ch"><h2>Good to know</h2></div>
        <p class="small">Language is the factor you can most easily change yourself. Age and occupational group are fixed.</p>
        <p class="small">If the points table changes, we let you know in the portal.</p>
      </section>
  </div></main>'''

coaching = head('Personal support', '1:1 Job coaching',
                'A video call with a coach who knows the German job market. You choose the topic, the coach and the time.') + '''
  <main class="main"><div class="grid">
      <section class="card c8 accent">
        <div class="ch"><h2>1. Choose a topic</h2></div>
        <div class="topics">
          <button class="topic sel"><strong>CV and cover letter</strong><span>Your documents against what German employers expect</span></button>
          <button class="topic"><strong>LinkedIn profile</strong><span>Headline, About section and how recruiters find you</span></button>
          <button class="topic"><strong>Job search strategy</strong><span>Where to look, which companies fit and how to follow up</span></button>
          <button class="topic"><strong>Interview practice</strong><span>A practice interview with feedback, in English or German</span></button>
        </div>

        <div class="ch" style="margin-top:36px"><h2>2. Choose your coach</h2></div>
        <div class="coaches">
          <button class="coach sel"><span class="av">PK</span><span><strong>Patrick Keller</strong><em>Founder, Onboard Germany</em><small>German, English · CV, job search strategy</small></span></button>
          <button class="coach"><span class="av">C2</span><span><strong>Coach name</strong><em>Example</em><small>Languages · focus topics</small></span></button>
          <button class="coach"><span class="av">C3</span><span><strong>Coach name</strong><em>Example</em><small>Languages · focus topics</small></span></button>
        </div>

        <div class="ch" style="margin-top:36px"><h2>3. Pick a time and pay</h2></div>
        <div class="embed">Booking calendar of the chosen coach<br><small>Embedded booking tool, payment via Stripe. Times are shown in your time zone.</small></div>
      </section>

      <section class="card c4">
        <div class="ch"><h2>Your sessions</h2></div>
        <p class="small">No session booked yet.</p>
        <div class="ch" style="margin-top:28px"><h2>Good to know</h2></div>
        <ul class="gtk">
          <li>The call takes place by video. You get the link with your booking confirmation.</li>
          <li>Send your CV as PDF with your booking, so your coach can prepare.</li>
          <li>Your coach does not pass your profile to employers. You apply yourself.</li>
          <li>Questions about your visa are covered by <a href="#">Visa support</a>, not by job coaching.</li>
          <li>With a Plus pass, part of the price is credited.</li>
        </ul>
      </section>
  </div></main>'''

netpay = head('Job search', 'Salary and net pay',
               'German job offers name the gross salary per year. This calculator gives you an estimate of what is left each month after tax and social security.') + '''
  <main class="main"><div class="grid">
      <section class="card c8 accent">
        <div class="ch"><h2>Your estimate</h2><span class="tag ok2">Estimate</span></div>
        <div class="calc">
          <label>Gross salary per year<span class="inp"><input id="np-gross" type="number" min="0" step="500" value="52000"><em>EUR</em></span></label>
          <label>Tax class<select id="np-class"><option value="1">I · single</option><option value="3">III · married, partner earns less</option><option value="4">IV · married, similar incomes</option><option value="5">V · married, partner in class III</option></select></label>
          <label>Church tax<select id="np-church"><option value="0">No</option><option value="1">Yes</option></select></label>
          <label>Children<select id="np-kids"><option value="0">No</option><option value="1">Yes</option></select></label>
        </div>
        <div class="npres">
          <div><div class="k2">Net per month</div><div class="bignum" id="np-month">-</div></div>
          <div><div class="k2">Net per year</div><div class="bignum sm" id="np-year">-</div></div>
        </div>
        <table class="nptab"><thead><tr><th></th><th>Per year</th><th>Per month</th></tr></thead><tbody id="np-rows"></tbody></table>
        <p class="src">Estimate with statutory health insurance and the average additional contribution. Your payslip can differ, for example because of your health insurer's own additional contribution or allowances. General information, not tax advice. We do not say which tax class suits you. · Prototype: calculated with 2025 values</p>
      </section>
      <section class="card c4">
        <div class="ch"><h2>Good to know</h2></div>
        <ul class="gtk">
          <li>State salary expectations as gross per year. That is how German employers compare offers.</li>
          <li>Tax classes III, IV and V only apply to married couples. Single people are in class I.</li>
        </ul>
        <div class="ch" style="margin-top:28px"><h2>Read next</h2></div>
        <ul class="guides">
          <li><a href="#">Salary guide: what to ask for</a><span>Guide</span></li>
        </ul>
      </section>
  </div></main>'''

missions = head('Find your route', 'German missions abroad',
                'You apply for your visa at the German embassy or consulate responsible for your place of residence. Search by country or city.') + '''
  <main class="main"><div class="grid">
      <section class="card c8">
        <label class="msearch"><span class="sr">Search country or city</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
          <input id="m-q" type="search" placeholder="Country or city, e.g. Brazil or Recife" autocomplete="off">
        </label>
        <p class="mcount" id="m-count"></p>
        <div id="m-list" class="mlist"></div>
        ''' + _fb.MISS + '''
      </section>
      <section class="card c4">
        <div class="ch"><h2>Good to know</h2></div>
        <ul class="gtk">
          <li>The mission responsible for you depends on where you live, not on your nationality.</li>
          <li>In countries with several missions, each one covers its own region. The mission website shows which.</li>
          <li>Visa appointments are booked through the mission website.</li>
        </ul>
        <p class="src">Source: Federal Foreign Office (Auswärtiges Amt). The links lead to the mission websites.</p>
      </section>
  </div></main>'''

LIB = _lib.views(head)
views = (f'<div class="view" data-v="overview">\n{overview}\n</div>\n'
         f'<div class="view" data-v="route" hidden>\n{route}\n</div>\n'
         f'<div class="view" data-v="checker" hidden>\n{checker}\n</div>\n'
         f'<div class="view" data-v="points" hidden>\n{points}\n</div>\n'
         f'<div class="view" data-v="coaching" hidden>\n{coaching}\n</div>\n'
         f'<div class="view" data-v="netpay" hidden>\n{netpay}\n</div>\n'
         f'<div class="view" data-v="missions" hidden>\n{missions}\n</div>\n'
         f'<div class="view" data-v="departure" hidden>\n{_dep.view(head).replace("__MISS__", _fb.MISS)}\n</div>\n'
         + ''.join(f'<div class="view" data-v="{k}" hidden>\n{v}\n</div>\n' for k, v in LIB.items())
         + f'<div class="view" data-v="adminfb" hidden>\n{_fb.ADMIN}\n</div>\n'
         + _fb.PANEL +
         '<div class="toast" id="toast" hidden></div>')
s = s[:a] + views + s[e:]

_i = s.index('</nav>')
s = s[:_i] + _fb.NAV + s[_i:]

css = '''
/* Entwurf F */
.road{grid-template-columns:repeat(5,minmax(0,1fr))}
.road::after{left:12px;width:calc(20% - 12px)}
.phase.done .dot{background:var(--navy);border-color:var(--navy);display:flex;align-items:center;justify-content:center}
.items .v.ok{color:var(--navy);font-weight:500}
.ch a{white-space:nowrap}
.job .prep{display:block;margin-top:6px;font-size:13px;font-weight:500;color:var(--navy);text-underline-offset:3px}
.strip{display:flex;align-items:center;justify-content:space-between;gap:24px;border-left:4px solid var(--teal);padding:20px 28px}
.strip .k,.k2{font:600 12px 'Inter',sans-serif;letter-spacing:1.5px;text-transform:uppercase;color:var(--grey);margin-bottom:4px}
.strip p{margin:0;font-size:16px}.strip strong{font-weight:600}
a.btn{display:inline-flex;align-items:center;text-decoration:none;color:var(--navy);white-space:nowrap}
a.btn2{display:inline-flex;align-items:center;text-decoration:none;color:var(--navy)}
.btnrow{display:flex;gap:0;flex-wrap:wrap;margin-top:24px}
.tag.ok2{background:var(--teal-soft);border-color:var(--teal);color:var(--navy)}
.lead2{font-size:17px;margin:0 0 22px;max-width:680px}
.h3s{font:600 12px 'Inter',sans-serif;letter-spacing:1.5px;text-transform:uppercase;margin:0 0 8px}
.openlist{margin:0;padding:0;list-style:none;border-top:1px solid var(--line)}
.openlist li{padding:11px 0 11px 22px;border-bottom:1px solid var(--line);position:relative;font-size:15px}
.openlist li::before{content:"";position:absolute;left:0;top:18px;width:9px;height:9px;border:2px solid var(--line2)}
.src{font-size:13px;color:var(--grey);margin:22px 0 0}
.bignum{font-family:'Spectral',Georgia,serif;font-weight:700;font-size:52px;line-height:1}
.bignum span{font:400 15px 'Inter',sans-serif;color:var(--grey);margin-left:6px}
.small{font-size:15px;margin:0 0 12px}
.example{font-size:15px;font-weight:500;background:var(--sand);padding:10px 14px;margin:0 0 14px}
.more{font-weight:500;font-size:15px;text-underline-offset:3px}
.stepbar{height:4px;background:var(--line);margin-bottom:22px}.stepbar span{display:block;height:4px;background:var(--teal)}
.q{font-family:'Spectral',Georgia,serif;font-weight:700;font-size:26px;margin:4px 0 20px}
.opts{display:flex;flex-direction:column;gap:10px;max-width:560px}
.opt{text-align:left;background:var(--cream);border:1px solid var(--line2);padding:14px 16px;font:400 16px 'Inter',sans-serif}
.opt.sel,.topic.sel,.coach.sel{border-color:var(--navy);box-shadow:inset 4px 0 0 var(--teal)}
.meter{position:relative;height:8px;background:var(--line);margin:22px 0 26px;max-width:560px}
.meter span{display:block;height:8px;background:var(--teal)}
.meter i{position:absolute;top:-5px;width:2px;height:18px;background:var(--navy)}
.facts{margin:0;border-top:1px solid var(--line);max-width:680px}
.facts div{display:grid;grid-template-columns:200px 1fr;gap:16px;padding:12px 0;border-bottom:1px solid var(--line);font-size:15px}
.facts dt{font-weight:500}.facts dd{margin:0}
.topics{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.topic{text-align:left;background:var(--cream);border:1px solid var(--line2);padding:14px 16px;font-family:inherit;display:flex;flex-direction:column;gap:4px}
.topic strong{font-weight:600;font-size:16px}.topic span{font-size:14px;color:var(--grey);font-weight:300}
.coaches{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.coach{display:flex;gap:12px;align-items:flex-start;text-align:left;background:var(--cream);border:1px solid var(--line2);padding:14px;font-family:inherit}
.coach .av{flex:0 0 44px;height:44px;display:flex;align-items:center;justify-content:center;background:var(--teal-soft);font-weight:600}
.coach strong{display:block;font-weight:600;font-size:15px}.coach em{display:block;font-style:normal;font-size:13px;color:var(--grey)}
.coach small{display:block;font-size:13px;margin-top:4px;font-weight:300}
.embed{border:1px dashed var(--line2);background:var(--sand);padding:44px 20px;text-align:center;font-weight:500}
.embed small{font-weight:300;color:var(--grey);font-size:14px}
.consent{display:flex;gap:12px;align-items:flex-start;margin-top:18px;font-size:14px;cursor:pointer}
.consent .box{flex:0 0 20px;height:20px;margin-top:1px}
.consent.on .box{background:var(--teal);border-color:var(--teal)}
.gtk{margin:0;padding:0 0 0 18px;font-size:14px}.gtk li{margin-bottom:10px}
.calc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 20px;max-width:680px}
.calc label{display:flex;flex-direction:column;gap:6px;font-size:14px;font-weight:500}
.calc input,.calc select{font:400 16px 'Inter',sans-serif;color:var(--navy);border:1px solid #8A93A3;background:#fff;padding:10px 12px;min-height:44px;border-radius:0;width:100%}
.calc .inp{display:flex;align-items:center;gap:8px}.calc .inp em{font-style:normal;color:var(--grey)}
.npres{display:flex;gap:48px;margin:30px 0 18px;flex-wrap:wrap}
.bignum.sm{font-size:34px}
.nptab{width:100%;max-width:680px;border-collapse:collapse;font-size:15px}
.nptab th{font:600 12px 'Inter',sans-serif;letter-spacing:1.3px;text-transform:uppercase;text-align:right;padding:0 0 10px;border-bottom:2px solid var(--teal)}
.nptab th:first-child{text-align:left}
.nptab td{padding:9px 0;border-bottom:1px solid var(--line);text-align:right;font-variant-numeric:tabular-nums}
.nptab td:first-child{text-align:left}
.nptab tr.tot td{font-weight:600;border-bottom:0;padding-top:12px}
.nptab tr.gross td{font-weight:500}
@media (max-width:700px){.calc{grid-template-columns:1fr}}
.msearch{display:flex;align-items:center;gap:10px;border:1px solid #8A93A3;background:#fff;padding:0 14px;min-height:50px;color:var(--grey)}
.msearch input{flex:1;border:0;outline:0;font:400 17px 'Inter',sans-serif;color:var(--navy);background:transparent;min-height:46px}
.msearch:focus-within{outline:2px solid var(--teal);outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.mcount{font-size:14px;color:var(--grey);margin:14px 0 6px}
.mlist .mc{display:grid;grid-template-columns:220px minmax(0,1fr);gap:16px;padding:14px 0;border-top:1px solid var(--line)}
.mlist .mc:first-child{border-top:0}
.mlist .cn{font-weight:600;font-size:16px}.mlist .cn small{display:block;font-weight:300;font-size:13px;color:var(--grey)}
.mlist ul{list-style:none;margin:0;padding:0}.mlist li{display:flex;justify-content:space-between;gap:12px;padding:2px 0 6px;font-size:15px}
.mlist li span{color:var(--grey);font-size:14px}.mlist li a{font-weight:500;text-underline-offset:3px;white-space:nowrap}
.mempty{padding:20px 0;color:var(--grey)}
@media (max-width:700px){.mlist .mc{grid-template-columns:1fr;gap:4px}}
.toast{position:fixed;bottom:24px;left:50%;transform:translateX(-50%);background:var(--navy);color:#fff;padding:12px 18px;font-size:14px;z-index:20}
@media (max-width:1100px){.road{grid-template-columns:1fr 1fr}.topics,.coaches{grid-template-columns:1fr}.strip{flex-direction:column;align-items:flex-start}}
</style>'''
# Tuerkiser Streifen oben an Karten und am naechsten Schritt entfernt (Patrick 01.12.2026)
s = s.replace('.card.accent{border-top:4px solid var(--teal)}', '.card.accent{}')
s = s.replace('border-top:4px solid var(--teal);padding:24px 28px 26px}', 'padding:24px 28px 26px}')
assert s.count('</style>') == 1
css = css.replace('</style>', _lib.CSS + _fb.CSS + _dep.CSS + '</style>')
s = s.replace('</style>', css)

js = '''<script>
(function(){
  function show(v){
    document.querySelectorAll('.view').forEach(function(el){el.hidden = el.dataset.v !== v;});
    document.querySelectorAll('.side .nav').forEach(function(n){
      var p = {reviews:'library',glossary:'library',employersheet:'library',redflags:'library',regulated:'library',missions:'library'}[v] || v;
      var on = n.dataset.view === p; n.classList.toggle('on', on);
      if(on) n.setAttribute('aria-current','page'); else n.removeAttribute('aria-current');
    });
    window.scrollTo(0,0);
  }
  var t;
  function toast(msg){var el=document.getElementById('toast');el.textContent=msg;el.hidden=false;clearTimeout(t);t=setTimeout(function(){el.hidden=true;},2600);}
  /* Brutto-Netto-Schaetzer, Stufe A.
     PROTOTYP: Werte 2025 als Platzhalter. Vor der Umsetzung durch den Programmablaufplan
     des BMF (XML) und die Sozialversicherungswerte des Abrechnungsjahres ersetzen und
     gegen die externe Pruefschnittstelle des BMF testen. */
  var W = {
    gfb: 12096, z2: 17443, z3: 68480, z4: 277825,
    wk: 1230, sa: 36,
    soliFrei: 19950, soliSatz: 0.055, soliMild: 0.119,
    kist: 0.09,
    bbgKv: 66150, bbgRv: 96600,
    kv: 0.073, kvZus: 0.0125, pv: 0.018, pvKinderlos: 0.006, rv: 0.093, av: 0.013
  };
  function tarif(x){
    x = Math.floor(x);
    if(x <= W.gfb) return 0;
    if(x <= W.z2){ var y=(x-W.gfb)/10000; return Math.floor((932.30*y+1400)*y); }
    if(x <= W.z3){ var z=(x-W.z2)/10000; return Math.floor((176.64*z+2397)*z+1015.13); }
    if(x <= W.z4) return Math.floor(0.42*x-10911.92);
    return Math.floor(0.45*x-19246.67);
  }
  function rechne(brutto, kl, kirche, kinder){
    var bKv=Math.min(brutto,W.bbgKv), bRv=Math.min(brutto,W.bbgRv);
    var kv=bKv*(W.kv+W.kvZus), pv=bKv*(W.pv+(kinder?0:W.pvKinderlos)), rv=bRv*W.rv, av=bRv*W.av;
    var vorsorge = rv + kv + pv;   /* vereinfachte Vorsorgepauschale */
    var zve = Math.max(0, brutto - W.wk - W.sa - vorsorge);
    var lst;
    if(kl===3) lst = 2*tarif(zve/2);
    else if(kl===5) lst = Math.max(2*(tarif(zve*1.25)-tarif(zve*0.75)), Math.floor(zve*0.14));
    else lst = tarif(zve);
    var frei = kl===3 ? 2*W.soliFrei : W.soliFrei;
    var soli = lst<=frei ? 0 : Math.min(lst*W.soliSatz, (lst-frei)*W.soliMild);
    var kist = kirche ? lst*W.kist : 0;
    var netto = brutto - lst - soli - kist - kv - pv - rv - av;
    return {brutto:brutto,lst:lst,soli:soli,kist:kist,kv:kv,pv:pv,rv:rv,av:av,netto:netto};
  }
  var fmt = new Intl.NumberFormat('en-GB',{style:'currency',currency:'EUR',maximumFractionDigits:0});
  function f(v){ return Math.round(v)===0 ? fmt.format(0) : fmt.format(v); }
  function npUpdate(){
    var g=document.getElementById('np-gross'); if(!g) return;
    var r=rechne(Math.max(0,+g.value||0), +document.getElementById('np-class').value,
                 document.getElementById('np-church').value==='1', document.getElementById('np-kids').value==='1');
    var rows=[['Gross salary',r.brutto,'gross'],['Wage tax',-r.lst],['Solidarity surcharge',-r.soli],['Church tax',-r.kist],
              ['Health insurance',-r.kv],['Long-term care insurance',-r.pv],['Pension insurance',-r.rv],['Unemployment insurance',-r.av],['Net salary',r.netto,'tot']];
    document.getElementById('np-rows').innerHTML = rows.map(function(x){
      return '<tr class="'+(x[2]||'')+'"><td>'+x[0]+'</td><td>'+f(x[1])+'</td><td>'+f(x[1]/12)+'</td></tr>';}).join('');
    document.getElementById('np-month').textContent = fmt.format(r.netto/12);
    document.getElementById('np-year').textContent = fmt.format(r.netto);
  }
  document.addEventListener('input', function(e){ if(e.target.closest('.calc')) npUpdate(); });
  npUpdate();
  window.__rechne = rechne;
  /* Auslandsvertretungen: Daten aus auslandsvertretungen_parsen.py */
  var MISSIONS = __MISSIONS__;
  function norm(t){ return (t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase(); }
  function esc(t){ return String(t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];}); }
  function mRender(){
    var q = norm((document.getElementById('m-q')||{}).value || '').trim();
    var out = [], n = 0;
    MISSIONS.forEach(function(c){
      var landHit = !q || norm(c.en).indexOf(q)>=0 || norm(c.de).indexOf(q)>=0;
      var ms = c.missions.filter(function(m){ return landHit || norm(m.city).indexOf(q)>=0 || norm(m.city_de).indexOf(q)>=0; });
      if(!ms.length) return;
      n += ms.length;
      out.push('<div class="mc"><div class="cn">'+esc(c.en)+(c.de!==c.en?'<small>'+esc(c.de)+'</small>':'')+'</div><ul>'+
        ms.map(function(m){ return '<li><span>'+esc(m.type)+' '+esc(m.city)+'</span><a href="'+esc(m.url)+'" target="_blank" rel="noopener">Website</a></li>'; }).join('')+'</ul></div>');
    });
    var list=document.getElementById('m-list'); if(!list) return;
    list.innerHTML = out.length ? out.join('') : '<p class="mempty">No mission found. Try the English or German name of the country.</p>';
    document.getElementById('m-count').textContent = n + (n===1?' mission':' missions') + (q? ' found' : ' in the list');
  }
  document.addEventListener('input', function(e){ if(e.target.id==='m-q') mRender(); });
  mRender();
  document.addEventListener('click', function(e){
    var a = e.target.closest('[data-view]');
    if(a){e.preventDefault(); show(a.dataset.view); return;}
    var b = e.target.closest('[data-toast]');
    if(b){e.preventDefault(); toast(b.dataset.toast); return;}
    var o = e.target.closest('.opt,.topic,.coach');
    if(o){o.parentNode.querySelectorAll('.sel').forEach(function(x){x.classList.remove('sel');}); o.classList.add('sel'); return;}
    var c = e.target.closest('.consent');
    if(c){c.classList.toggle('on'); return;}
    var l = e.target.closest('a[href="#"]');
    if(l){e.preventDefault(); toast('In the prototype, Overview, Find your route, Salary and net pay, Library, Before you leave and 1:1 Job coaching are clickable.');}
  });
})();
</script>
</body>'''
js = js.replace("  document.addEventListener('click', function(e){", _lib.JS + _fb.JS + _dep.JS + "  document.addEventListener('click', function(e){", 1)
s = s.replace('</body>', js, 1)
import json as _json
s = s.replace('__MISSIONS__', _json.dumps(_json.load(open('/home/claude/build/f/auslandsvertretungen.json', encoding='utf-8')), ensure_ascii=False))
open('/home/claude/build/entwurf-f-portal-stufe0-coaching.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
