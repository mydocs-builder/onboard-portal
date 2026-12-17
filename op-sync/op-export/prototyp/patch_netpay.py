p='bauen_f.py';s=open(p).read()
old='''        <label class="consent"><span class="box"></span><span>Let my coach see my checklists and my application tracker before the call. You can switch this off at any time.</span></label>
'''
assert old in s; s=s.replace(old,'')
old="""s = s.replace('  <div class="grp">Your account</div>',"""
new="""I_EURO = ico('<path d="M17 6.5A7 7 0 1 0 17 17.5"/><path d="M4 10h9M4 14h9"/>')
s = s.replace('  <div class="grp">Preparation</div>',
f'''  <a class="nav" href="#" data-view="netpay">{I_EURO}Salary and net pay</a>
  <div class="grp">Preparation</div>''', 1)
s = s.replace('  <div class="grp">Your account</div>',"""
assert old in s; s=s.replace(old,new,1)
s=s.replace("# ---------- Übersicht: Visa-Kachel verlinken","""s = s.replace('''              <li><a href="#">Recruitment agencies</a><span class="v">List</span></li>''',
'''              <li><a href="#">Recruitment agencies</a><span class="v">List</span></li>
              <li><a href="#" data-view="netpay">Salary and net pay</a><span class="v">Calculator</span></li>''', 1)
# ---------- Übersicht: Visa-Kachel verlinken""",1)
NETPAY = open('netpay_view.txt').read()
old="views = (f'<div class=\"view\" data-v=\"overview\">"
assert old in s; s=s.replace(old, NETPAY + "\nviews = (f'<div class=\"view\" data-v=\"overview\">",1)
old="""         f'<div class="view" data-v="coaching" hidden>\\n{coaching}\\n</div>\\n'"""
assert old in s
s=s.replace(old, old+"""
         f'<div class="view" data-v="netpay" hidden>\\n{netpay}\\n</div>\\n'""",1)
CSS=open('netpay.css').read()
s=s.replace(".toast{position:fixed", CSS+".toast{position:fixed",1)
JS=open('netpay.js').read()
old="  document.addEventListener('click', function(e){"
assert old in s; s=s.replace(old, JS+old,1)
s=s.replace("Overview, Find your route and 1:1 Job coaching are clickable.","Overview, Find your route, Salary and net pay and 1:1 Job coaching are clickable.")
open(p,'w').write(s)
print('patched')
