# -*- coding: utf-8 -*-
"""Ansichten der Rubrik Library fuer Entwurf F (Prototyp, Englisch).

Rechtliche Aussagen belegt im Projektwissen:
  Reglementierte Berufe      § 3 Abs. 5 BQFG (Definition), § 8 BQFG (Kammern bei nicht
                             reglementierten Berufen), b2b/build_un_anerkennung.py (Beispiele)
  Merkblatt fuer Arbeitgeber § 39 AufenthG (Zustimmung der Bundesagentur, Auskuenfte),
                             § 81a AufenthG (beschleunigtes Fachkraefteverfahren),
                             § 31a AufenthV (Visumtermin binnen drei Wochen),
                             § 47 Abs. 1 Nr. 15 AufenthV (411 Euro),
                             § 4a Abs. 5 S. 3 Nr. 3 AufenthG (Mitteilung binnen vier Wochen)
Warnsignale: nur Praxishinweise, keine Rechtsaussage. Die Regeln zu Vermittlungsgebuehren
(§ 296 SGB III) werden erst ergaenzt, wenn das Gesetz als Rechtsquelle im Projekt liegt.
Glossar: Erklaerung der Begriffe als allgemeine Information; Sprachniveaus sind uebliche
Lesart, keine feste Zuordnung.
"""

GLOSSAR = [
    ("m/w/d", "Male, female, diverse. Job ads in Germany address all genders. It says nothing about the job itself."),
    ("Vollzeit / Teilzeit", "Full-time / part-time. Full-time usually means 35 to 40 hours a week."),
    ("unbefristet / befristet", "Permanent / fixed-term contract. A fixed-term contract ends on a set date."),
    ("Probezeit", "Trial period at the start of a job, often six months. During this time a shorter notice period applies."),
    ("Bruttojahresgehalt", "Gross annual salary, before tax and social security. In Germany salaries are discussed as gross per year."),
    ("Gehaltsvorstellung", "Your salary expectation. Give it as gross per year, for example 52,000 EUR."),
    ("13. Monatsgehalt / Weihnachtsgeld", "A thirteenth monthly salary or Christmas bonus. Not standard, it depends on the contract or collective agreement."),
    ("Tarifvertrag / tarifgebunden", "Collective agreement. If an employer is bound by one, pay groups, working hours and holidays follow it."),
    ("Vermögenswirksame Leistungen (VL)", "A monthly contribution from the employer towards a savings plan."),
    ("Betriebliche Altersvorsorge (bAV)", "Company pension scheme, often with a contribution from the employer."),
    ("Urlaubstage", "Paid holidays per year. Many contracts offer 25 to 30 days."),
    ("Mobiles Arbeiten / Homeoffice", "Remote work. The ad often says how many days per week are possible."),
    ("Quereinsteiger willkommen", "Career changers welcome. The employer also considers applicants from related fields."),
    ("wünschenswert / von Vorteil", "Desirable / an advantage. Not a must. Apply even if you do not meet this point."),
    ("Grundkenntnisse / gute Kenntnisse", "Basic knowledge / good knowledge. In German skills this usually means about A2 / B1 to B2."),
    ("fließend / verhandlungssicher", "Fluent / business fluent. In German skills this usually means about B2 to C1 / C1 and above."),
    ("frühestmöglicher Eintrittstermin", "Earliest possible start date. If you still need a visa, give a realistic date."),
    ("Kündigungsfrist", "Notice period, the time between giving notice and the last working day."),
    ("Arbeitszeugnis", "Written reference from an employer. In Germany it uses fixed, coded wording."),
    ("Anschreiben / Lebenslauf", "Cover letter / CV. A tabular CV (tabellarischer Lebenslauf) is the standard."),
]


def views(head):
    from feedback_teil import MISS
    glos_rows = "".join(
        f'<div class="gl"><dt>{de}</dt><dd>{en}</dd></div>' for de, en in GLOSSAR)

    library = head('Library', 'Library',
                   'Background knowledge for your job search and your move. Use it whenever you need it.') + '''
  <main class="main"><div class="grid">
      <section class="card c8">
        <ul class="libl">
          <li><a href="#" data-view="glossary">Job ad glossary</a><span>German terms in job ads, explained in English</span></li>
          <li><a href="#" data-view="employersheet">Information sheet for employers</a><span>A one-page overview you can send with your application</span></li>
          <li><a href="#" data-view="reviews">Employer reviews: kununu and Glassdoor</a><span>What they show and how to use them in your job search</span></li>
          <li><a href="#" data-view="redflags">Warning signs: fake jobs and agencies</a><span>How to recognise offers you should not trust</span></li>
          <li><a href="#" data-view="regulated">Regulated professions</a><span>When you need recognition before you may work</span></li>
          <li><a href="#" data-view="missions">German missions abroad</a><span>Embassies and consulates by country</span></li>
        </ul>
        '''+MISS+'''
      </section>
  </div></main>'''

    glossary = head('Library', 'Job ad glossary',
                    'German job ads use terms that are not always clear. Here they are in English. Search for a term or browse the list.') + f'''
  <main class="main"><div class="grid">
      <section class="card c8">
        <label class="msearch"><span class="sr">Search term</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
          <input id="g-q" type="search" placeholder="Search, e.g. Probezeit or salary" autocomplete="off">
        </label>
        <dl class="glos" id="g-list">{glos_rows}</dl>
        <p class="mempty" id="g-empty" hidden>No term found.</p>
        '''+MISS+'''
      </section>
      <section class="card c4">
        <div class="ch"><h2>Good to know</h2></div>
        <ul class="gtk">
          <li>Requirements in German job ads are often a wish list. If you meet most of them, apply.</li>
          <li>Language levels in ads are not standardised. The ranges shown here are the usual reading.</li>
        </ul>
        <a class="more" href="#" data-view="netpay">Salary and net pay calculator</a>
      </section>
  </div></main>'''

    employersheet = head('Library', 'Information sheet for employers',
                         'Many employers have never hired someone from outside the EU and overestimate the effort. Send this one-page overview with your application. Your name and visa route are filled in from your profile.') + '''
  <main class="main"><div class="grid">
      <section class="card c8">
        <div class="sheet">
          <div class="sh-k">For employers</div>
          <h2 class="sh-h">Hiring Amina Rahman from outside the EU: what it involves for you</h2>
          <dl class="sh-who">
            <div><dt>Applicant</dt><dd>Amina Rahman</dd></div>
            <div><dt>Visa route</dt><dd>Opportunity Card (applying)</dd></div>
            <div><dt>Earliest start</dt><dd>to be agreed</dd></div>
          </dl>
          <ol class="sh-steps">
            <li><strong>Job offer or contract.</strong> You make a job offer or sign an employment contract. The applicant then applies for the visa at the German mission abroad.</li>
            <li><strong>Qualification.</strong> The foreign qualification is assessed, for example a degree by its comparability or vocational training by its equivalence. Regulated professions such as nursing also need a licence to practise.</li>
            <li><strong>Federal Employment Agency.</strong> Where its approval is required, it may ask you for details of the position, such as salary and working hours.</li>
            <li><strong>Faster, if you wish.</strong> With the accelerated procedure for skilled workers you apply at your local foreigners authority on behalf of the applicant. The fee is 411 EUR. After the authority's pre-approval, the German mission offers a visa appointment within three weeks.</li>
            <li><strong>After the start.</strong> If the employment ends early, you inform the foreigners authority within four weeks.</li>
          </ol>
          <p class="sh-src">General information, not legal advice. Basis: § 4a (5), § 39 and § 81a German Residence Act, § 31a and § 47 (1) No. 15 Residence Ordinance.</p>
          <p class="sh-foot">Prepared with Onboard Germany · onboard-germany.de</p>
        </div>
        <div class="btnrow"><button class="btn" data-toast="In the portal a PDF with your details is created here.">Download as PDF</button></div>
      </section>
      <section class="card c4">
        <div class="ch"><h2>How to use it</h2></div>
        <ul class="gtk">
          <li>Add it as a second PDF to your application, or attach it to your follow-up email.</li>
          <li>Check your visa route first. The sheet takes it from <a href="#" data-view="route">Your visa route</a>.</li>
          <li>The sheet is general information. It does not replace advice for the employer.</li>
        </ul>
      </section>
  </div></main>'''

    redflags = head('Library', 'Warning signs: fake jobs and agencies',
                    'Most employers and agencies are genuine. Some offers, however, are made to take your money or your data. These signs help you recognise them.') + '''
  <main class="main"><div class="grid">
      <section class="card c8">
        <h3 class="h3s">Be careful if</h3>
        <ul class="flags">
          <li><strong>You are asked to pay before you have a job.</strong> For example for a job guarantee, a visa guarantee, training or equipment.</li>
          <li><strong>Someone promises a job or a visa for sure.</strong> Only the competent authority decides on a visa.</li>
          <li><strong>You get an offer without a real interview.</strong> Serious employers want to talk to you first.</li>
          <li><strong>Contact runs only through messenger apps or private email addresses.</strong> No company address, no website, no imprint.</li>
          <li><strong>The salary is far above the usual level</strong> for the role and your experience.</li>
          <li><strong>You are pressured to decide quickly</strong> or to keep the offer secret.</li>
          <li><strong>The contract differs from what was promised</strong>, or you get it in a language you do not understand.</li>
          <li><strong>You are asked for your passport, bank details or copies of documents</strong> before there is a contract.</li>
        </ul>
        <h3 class="h3s" style="margin-top:28px">How to check</h3>
        <ul class="flags plain">
          <li>Look for the company's website and its imprint (Impressum) with address and register number.</li>
          <li>Search the company name together with words like "scam" or "fraud".</li>
          <li>Ask for the job offer and the contract in writing before you pay or travel.</li>
        </ul>
        '''+MISS+'''
      </section>
      <section class="card c4">
        <div class="ch"><h2>Related</h2></div>
        <ul class="guides">
          <li><a href="#">Recruitment agencies</a><span>List</span></li>
          <li><a href="#" data-view="glossary">Job ad glossary</a><span>Library</span></li>
        </ul>
      </section>
  </div></main>'''

    regulated = head('Library', 'Regulated professions',
                     'In some professions you may only work in Germany once your qualification has been recognised. These are called regulated professions.') + '''
  <main class="main"><div class="grid">
      <section class="card c8">
        <h3 class="h3s">What it means</h3>
        <p class="small">A profession is regulated if the law ties starting or practising it to a specific qualification. This also covers protected job titles that only people with that qualification may use.</p>
        <div class="two">
          <div><div class="k2">Not regulated</div><p class="small"><strong>You may work without recognition.</strong> For a visa as a skilled worker with vocational training, the equivalence of your qualification is still assessed. Examples: many trades and jobs in industry, retail and hospitality.</p></div>
          <div><div class="k2">Regulated</div><p class="small"><strong>You need recognition to work at all.</strong> This applies regardless of your residence permit, also if you already live in Germany. Examples: nursing, medicine, physiotherapy and other health professions.</p></div>
        </div>
        <h3 class="h3s" style="margin-top:26px">Who decides</h3>
        <p class="small">Not the foreigners authority and not your employer. For many non-regulated professions a chamber decides, for example the Chamber of Industry and Commerce or the Chamber of Crafts. For regulated professions it is the authority responsible for the licence to practise. Which one depends on your profession and the federal state.</p>
        <div class="btnrow"><a class="btn" href="#">Recognition of your qualification</a><a class="btn2" href="#">Official recognition finder</a></div>
        <p class="src">General information. Basis: § 3 (5) and § 8 Professional Qualifications Assessment Act (BQFG).</p>
        '''+MISS+'''
      </section>
      <section class="card c4">
        <div class="ch"><h2>Good to know</h2></div>
        <ul class="gtk">
          <li>Partial recognition can count for points on the Opportunity Card.</li>
          <li>Documents for recognition usually have to be translated into German.</li>
        </ul>
        <a class="more" href="#">Translation request</a>
      </section>
  </div></main>'''

    reviews = head('Library', 'Employer reviews: kununu and Glassdoor',
                   'On these two platforms employees rate their employers. Before you apply or go to an interview, they help you get a picture of a company from the inside.') + '''
  <main class="main"><div class="grid">
      <section class="card c8">
        <div class="two" style="border-top:0;padding-top:0;margin-top:0">
          <div><div class="k2">kununu</div>
            <p class="small"><strong>The largest employer review platform in Germany, Austria and Switzerland.</strong> Current and former employees rate companies anonymously, for example on working atmosphere, management, career opportunities and salary. Most reviews are in German. Your browser can translate them.</p></div>
          <div><div class="k2">Glassdoor</div>
            <p class="small"><strong>An international platform, often with reviews in English.</strong> Besides ratings it shows salaries, benefits and questions candidates were asked in interviews. To read everything, you may need to create an account or share a review yourself.</p></div>
        </div>
        <h3 class="h3s" style="margin-top:26px">What you find there</h3>
        <ul class="flags plain">
          <li><strong>Ratings and reviews</strong> of working atmosphere, management, work-life balance and career opportunities</li>
          <li><strong>Salary information</strong> from employees, by role</li>
          <li><strong>Interview experiences</strong>, mostly on Glassdoor: how the process went and which questions were asked</li>
          <li><strong>The company's own profile.</strong> Texts and pictures there are written by the employer, not by employees.</li>
        </ul>
        <h3 class="h3s" style="margin-top:26px">How to use them in your job search</h3>
        <ul class="flags plain">
          <li><strong>Read several recent reviews</strong>, not just the overall score. A pattern that comes up again and again says more than one angry comment.</li>
          <li><strong>Look for points that matter to you as an international,</strong> such as language at work, onboarding, openness to people from abroad, and support with the move.</li>
          <li><strong>Use salary data as a rough guide</strong> for your salary expectation, together with the <a href="#" data-view="netpay">net pay calculator</a>.</li>
          <li><strong>Prepare for interviews</strong> with the questions others were asked.</li>
          <li><strong>Check how the employer replies</strong> to criticism. Factual answers are a good sign.</li>
        </ul>
        <h3 class="h3s" style="margin-top:26px">Keep in mind</h3>
        <p class="small">Reviews are anonymous and personal. Unhappy former employees often write more than satisfied ones. Small companies have few reviews or none at all, which says nothing about them. Use the platforms as one source among several, alongside the job ad, the company website and your own conversations.</p>
        '''+MISS+'''
      </section>
      <section class="card c4">
        <div class="ch"><h2>In the company list</h2></div>
        <p class="small">For each company in our list you find direct links to its kununu and Glassdoor profile, where one exists.</p>
        <a class="more" href="#">Companies</a>
        <div class="ch" style="margin-top:28px"><h2>Related</h2></div>
        <ul class="guides">
          <li><a href="#" data-view="glossary">Job ad glossary</a><span>Library</span></li>
          <li><a href="#" data-view="redflags">Warning signs</a><span>Library</span></li>
        </ul>
      </section>
  </div></main>'''

    return {"library": library, "glossary": glossary, "employersheet": employersheet,
            "redflags": redflags, "regulated": regulated, "reviews": reviews}


CSS = """
.libl{list-style:none;margin:0;padding:0}
.libl li{display:grid;grid-template-columns:minmax(0,320px) 1fr;gap:16px;padding:14px 0;border-top:1px solid var(--line);font-size:15px}
.libl li:first-child{border-top:0;padding-top:0}
.libl a{font-weight:600;text-decoration:none}.libl a:hover{text-decoration:underline;text-underline-offset:3px}
.libl span{color:var(--grey)}
.glos{margin:18px 0 0}
.glos .gl{display:grid;grid-template-columns:240px 1fr;gap:16px;padding:12px 0;border-top:1px solid var(--line);font-size:15px}
.glos dt{font-weight:600}.glos dd{margin:0}
.sheet{border:1px solid var(--line2);background:#fff;padding:30px 34px;max-width:700px}
.sh-k{font:600 11px 'Inter',sans-serif;letter-spacing:1.5px;text-transform:uppercase;color:var(--grey)}
.sh-h{font-family:'Spectral',Georgia,serif;font-weight:700;font-size:24px;line-height:1.25;margin:6px 0 16px}
.sh-who{margin:0 0 16px;border-top:1px solid var(--line)}
.sh-who div{display:grid;grid-template-columns:140px 1fr;padding:7px 0;border-bottom:1px solid var(--line);font-size:14px}
.sh-who dt{color:var(--grey)}.sh-who dd{margin:0;font-weight:500}
.sh-steps{margin:0;padding-left:20px;font-size:14.5px}.sh-steps li{margin-bottom:9px}
.sh-src{font-size:12px;color:var(--grey);margin:16px 0 4px}.sh-foot{font-size:12px;margin:0;font-weight:500}
.flags{margin:0;padding:0;list-style:none}
.flags li{padding:10px 0 10px 26px;border-top:1px solid var(--line);position:relative;font-size:15px}
.flags li:first-child{border-top:0}
.flags li::before{content:"!";position:absolute;left:0;top:10px;width:16px;height:16px;border:1.5px solid var(--navy);border-radius:50%;font:700 11px/14px 'Inter',sans-serif;text-align:center}
.flags.plain li::before{content:"";border:0;border-radius:0;width:8px;height:8px;top:18px;background:var(--teal)}
.flags strong{font-weight:600}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin:18px 0 0;border-top:1px solid var(--line);padding-top:16px}
@media (max-width:800px){.libl li,.glos .gl,.two{grid-template-columns:1fr;gap:4px}}
"""

JS = """
  document.addEventListener('input', function(e){
    if(e.target.id!=='g-q') return;
    var q = norm(e.target.value).trim(), hit = 0;
    document.querySelectorAll('#g-list .gl').forEach(function(r){
      var on = !q || norm(r.textContent).indexOf(q)>=0; r.hidden = !on; if(on) hit++;
    });
    document.getElementById('g-empty').hidden = hit>0;
  });
"""
