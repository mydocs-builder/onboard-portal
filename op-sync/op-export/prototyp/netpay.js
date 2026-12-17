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
  function npUpdate(){
    var g=document.getElementById('np-gross'); if(!g) return;
    var r=rechne(Math.max(0,+g.value||0), +document.getElementById('np-class').value,
                 document.getElementById('np-church').value==='1', document.getElementById('np-kids').value==='1');
    var rows=[['Gross salary',r.brutto,'gross'],['Wage tax',-r.lst],['Solidarity surcharge',-r.soli],['Church tax',-r.kist],
              ['Health insurance',-r.kv],['Long-term care insurance',-r.pv],['Pension insurance',-r.rv],['Unemployment insurance',-r.av],['Net salary',r.netto,'tot']];
    document.getElementById('np-rows').innerHTML = rows.map(function(x){
      return '<tr class="'+(x[2]||'')+'"><td>'+x[0]+'</td><td>'+fmt.format(x[1])+'</td><td>'+fmt.format(x[1]/12)+'</td></tr>';}).join('');
    document.getElementById('np-month').textContent = fmt.format(r.netto/12);
    document.getElementById('np-year').textContent = fmt.format(r.netto);
  }
  document.addEventListener('input', function(e){ if(e.target.closest('.calc')) npUpdate(); });
  npUpdate();
  window.__rechne = rechne;
