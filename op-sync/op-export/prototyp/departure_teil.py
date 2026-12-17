"""Checkliste "Before you leave" fuer Entwurf F (Patrick 15.12.2026).

Laenderneutral: gilt fuer jedes Herkunftsland. Aussagen zu Deutschland nur, wo eine
Projektquelle vorliegt (BMG laut leben/dossier-leben.md). Jeder Punkt hat eine feste ID
(Pflichtpunkt 2 im Portal-Stand), der Stand wird im Portal je ID gespeichert.

Bedingungen (cond): rent, job, kids, pet, car. Ohne cond gilt der Punkt fuer alle.
"""

# (ID, Zeitraum, Bedingung, Titel, Erklaerung, Link-Ziel oder None)
PHASEN = [
    ("p3m", "3 months before", 90),
    ("p1m", "1 month before", 30),
    ("p2w", "2 weeks before", 14),
    ("p1d", "Travel day", 0),
]

ITEMS = [
    # 3 Monate vorher
    ("dep_passport", "p3m", None, "Check your passport",
     "It should be valid well beyond your planned stay. Renewing it from Germany can take months.", None),
    ("dep_rent_notice", "p3m", "rent", "Give notice on your flat",
     "Check the notice period in your rental contract and send the notice in writing. Ask when the handover will be.", None),
    ("dep_job_notice", "p3m", "job", "Hand in your notice at work",
     "Check your notice period. Ask for a written employment reference, German employers and recognition offices often ask for one.", None),
    ("dep_documents", "p3m", None, "Collect your documents",
     "Degree certificates, transcripts, employment references, birth and marriage certificates. Check which ones need an apostille or legalisation and a certified translation.", "docs"),
    ("dep_health", "p3m", None, "See your doctor and dentist",
     "Have check-ups done at home. Bring your vaccination records and a doctor's letter in English for any regular medication.", None),
    ("dep_kids_school", "p3m", "kids", "Request school and childcare records",
     "Report cards, school certificates and vaccination records for each child. Schools and childcare centres in Germany may ask for them.", None),
    ("dep_pet", "p3m", "pet", "Check the entry rules for your pet",
     "Microchip, vaccinations and health certificates can take several months. Start early.", None),
    ("dep_car", "p3m", "car", "Decide about your car and driving licence",
     "Sell, store or ship your car. Bring your driving licence and check whether you need to convert it in Germany.", None),
    ("dep_housing_de", "p3m", None, "Arrange your first home in Germany",
     "A furnished flat for the first months makes the start easier. Ask the landlord for the landlord confirmation (Wohnungsgeberbestätigung), you need it to register.", "landlord"),
    # 1 Monat vorher
    ("dep_contracts", "p1m", None, "Cancel your contracts",
     "Internet, electricity, gas, water, TV and streaming, gym and memberships. Check notice periods and ask for written confirmation.", None),
    ("dep_phone", "p1m", None, "Keep your phone number, or move it",
     "Your bank and other services may send login codes by text message. Keep your number active until you have changed this everywhere.", None),
    ("dep_insurance_home", "p1m", None, "Review your insurance policies",
     "Find out which policies end when you move abroad and which you should cancel or keep.", None),
    ("dep_health_de", "p1m", None, "Arrange health insurance from day one",
     "You need cover from the day you arrive in Germany until your statutory or private health insurance starts.", "kv"),
    ("dep_bank", "p1m", None, "Talk to your bank",
     "Keep one account for final payments and your deposit. Check that cards and online banking work from abroad and what transfers cost.", None),
    ("dep_tax_home", "p1m", None, "Clarify taxes and pension at home",
     "Ask the tax office in your country whether you have to deregister as a resident or file a final return. Request a record of your pension contributions.", None),
    ("dep_mail", "p1m", None, "Arrange your post",
     "Set up mail forwarding and change your address with banks, insurers and authorities. A trusted person with a power of attorney can help with matters at home.", None),
    ("dep_belongings", "p1m", None, "Sell, store or ship your belongings",
     "Get quotes from moving companies early. Make a list of what you ship, you will need it for customs.", None),
    # 2 Wochen vorher
    ("dep_handover", "p2w", "rent", "Hand over your flat",
     "Clean, repair, take photos of every room and the meter readings, and sign a handover protocol. Tell the landlord which account to pay your deposit back to.", None),
    ("dep_meters", "p2w", None, "Final meter readings and bills",
     "Send the readings to your providers and check the final bills.", None),
    ("dep_deregister", "p2w", None, "Deregister at home, if required",
     "In many countries you deregister your address when you move abroad. Ask your local authority.", None),
    ("dep_copies", "p2w", None, "Make copies of everything",
     "Scan all documents and store them online. Keep a second set of paper copies separate from the originals.", None),
    ("dep_money", "p2w", None, "Prepare money for the first weeks",
     "Some euros in cash and a card that works in Germany. Opening a German bank account can take a few weeks.", None),
    # Reisetag
    ("dep_folder", "p1d", None, "Pack your document folder in your hand luggage",
     "Passport with visa, employment contract or job offer, degree originals and translations, insurance confirmation, address of your first home.", None),
    ("dep_meds", "p1d", None, "Medication in your hand luggage",
     "Enough for the first weeks, with the doctor's letter.", None),
    ("dep_arrival", "p1d", None, "Plan your arrival",
     "Address and route to your first home, a phone that works in Germany, and the contact of your landlord or employer.", None),
]

LINKS = {
    "docs": ('href="#" data-toast="Links to Documents and translations on onboard-germany.de."', "Documents and translations"),
    "kv": ('href="#" data-toast="Links to the health insurance guide on onboard-germany.de."', "Health insurance guide"),
    "landlord": ('href="#" data-toast="Links to Registering your address on onboard-germany.de."', "Registering your address"),
}

CONDS = [
    ("rent", "I rent my home"),
    ("job", "I am employed now"),
    ("kids", "Moving with children"),
    ("pet", "Moving with a pet"),
    ("car", "I have a car"),
]


def view(head):
    groups = []
    for pid, label, days in PHASEN:
        rows = []
        for iid, ph, cond, title, text, link in ITEMS:
            if ph != pid:
                continue
            extra = ""
            if link:
                attrs, ltxt = LINKS[link]
                extra = f'<a class="dl" {attrs}>{ltxt}</a>'
            c = f' data-cond="{cond}"' if cond else ""
            rows.append(
                f'<li class="di" data-id="{iid}"{c}><button class="dbox" aria-pressed="false" aria-label="Done: {title}"></button>'
                f'<div><div class="dt">{title}</div><div class="dd">{text}</div>{extra}</div></li>')
        groups.append(
            f'<section class="dgrp" data-days="{days}"><div class="dh"><h3>{label}</h3>'
            f'<span class="ddate"></span><span class="dcount"></span></div>'
            f'<ul class="dlist">{"".join(rows)}</ul></section>')

    chips = "".join(
        f'<button class="chip on" data-c="{k}" aria-pressed="true">{t}</button>' for k, t in CONDS)

    return head('Job found', 'Before you leave',
                'Everything to settle at home before you move to Germany, from your flat to your phone number. '
                'Enter your departure date and the list shows what is due when.') + f'''
  <main class="main"><div class="grid">
      <section class="card c8">
        <div class="dtop">
          <label class="dlab">Departure date<input type="date" id="dep-date" value="2027-03-01"></label>
          <div class="dprog"><span id="dep-done">0</span> of <span id="dep-all">0</span> done
            <div class="mini"><span id="dep-bar" style="width:0"></span></div></div>
        </div>
        <div class="k2">What applies to you</div>
        <div class="chips">{chips}</div>
        {"".join(groups)}
        <p class="src">General information. Notice periods, deregistration and tax rules depend on your country and your contracts.</p>
        __MISS__
      </section>
      <section class="card c4">
        <div class="ch"><h2>Good to know</h2></div>
        <ul class="gtk">
          <li>Opportunity Card holders: use this list once your visa is granted, even without a job yet.</li>
          <li>Your landlord in Germany must confirm your move-in within two weeks. With this confirmation you register your address, also within two weeks of moving in.</li>
          <li>Keep one bank account and your phone number at home until everything is settled.</li>
        </ul>
        <p class="src">Basis for registration: § 17 (1), § 19 (1) Federal Registration Act (BMG).</p>
        <a class="more" href="#" data-toast="Opens the checklist From offer to first day.">Next: From offer to first day</a>
      </section>
  </div></main>'''


CSS = """
.dtop{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:22px}
.dlab{display:flex;flex-direction:column;gap:6px;font-size:14px;font-weight:500}
.dlab input{font:400 16px 'Inter',sans-serif;color:var(--navy);border:1px solid #8A93A3;background:#fff;padding:10px 12px;min-height:44px;border-radius:0}
.dprog{font-size:14px;min-width:220px}.dprog span{font-weight:600}
.dprog .mini{margin-top:8px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 26px}
.chip{font:400 14px 'Inter',sans-serif;color:var(--navy);background:var(--cream);border:1px solid var(--line2);padding:8px 12px;min-height:40px;cursor:pointer}
.chip.on{border-color:var(--navy);background:var(--teal-soft)}
.dgrp{margin-top:8px}
.dh{display:flex;align-items:baseline;gap:14px;border-bottom:2px solid var(--teal);padding-bottom:8px}
.dh h3{font-family:'Spectral',Georgia,serif;font-weight:700;font-size:20px;margin:0}
.ddate{font-size:14px;color:var(--grey)}.dcount{margin-left:auto;font-size:14px;color:var(--grey)}
.dlist{list-style:none;margin:0 0 26px;padding:0}
.di{display:grid;grid-template-columns:28px 1fr;gap:14px;padding:14px 0;border-bottom:1px solid var(--line)}
.di[hidden]{display:none}
.dbox{width:22px;height:22px;border:2px solid var(--line2);background:var(--cream);margin-top:2px;padding:0;cursor:pointer}
.di.done .dbox{background:var(--teal);border-color:var(--teal)}
.di.done .dt{text-decoration:line-through;color:var(--grey)}
.dt{font-weight:600;font-size:16px}.dd{font-size:15px;margin-top:3px}
.dl{display:inline-block;margin-top:6px;font-size:14px;font-weight:500;color:var(--navy);text-underline-offset:3px}
"""

JS = """
  function depFmt(d){ return d.toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}); }
  function depUpdate(){
    var inp=document.getElementById('dep-date'); if(!inp) return;
    var off={}; document.querySelectorAll('.chip').forEach(function(c){ off[c.dataset.c] = !c.classList.contains('on'); });
    var all=0, done=0, base = inp.value ? new Date(inp.value+'T12:00:00') : null;
    document.querySelectorAll('.dgrp').forEach(function(g){
      var n=0, d=0;
      g.querySelectorAll('.di').forEach(function(li){
        var hide = li.dataset.cond && off[li.dataset.cond]; li.hidden = !!hide;
        if(!hide){ n++; if(li.classList.contains('done')) d++; }
      });
      g.hidden = n===0; all+=n; done+=d;
      g.querySelector('.dcount').textContent = d+' of '+n;
      var days=+g.dataset.days;
      if(base){ var x=new Date(base); x.setDate(x.getDate()-days);
        g.querySelector('.ddate').textContent = days ? 'by '+depFmt(x) : depFmt(x); }
    });
    document.getElementById('dep-all').textContent=all;
    document.getElementById('dep-done').textContent=done;
    document.getElementById('dep-bar').style.width = all ? Math.round(done/all*100)+'%' : '0';
  }
  document.addEventListener('click', function(e){
    var b=e.target.closest('.dbox');
    if(b){ var li=b.closest('.di'); li.classList.toggle('done'); b.setAttribute('aria-pressed', li.classList.contains('done')); depUpdate(); return; }
    var c=e.target.closest('.chip');
    if(c){ c.classList.toggle('on'); c.setAttribute('aria-pressed', c.classList.contains('on')); depUpdate(); }
  });
  document.addEventListener('input', function(e){ if(e.target.id==='dep-date') depUpdate(); });
  depUpdate();
"""
