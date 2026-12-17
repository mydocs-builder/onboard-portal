import re, sys
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
helmet = s[s.index('<helmet>')+8 : s.index('</helmet>')]
body = s[s.index('</helmet>')+9 : s.index('</x-dc>')]
m = re.search(r'<script type="text/x-dc"[^>]*>(.*)</script>', s, re.S)
logic = m.group(1)
body = re.sub(r'\s*hint-placeholder-[a-z]+="[^"]*"', '', body)
body = re.sub(r'<sc-for\b', '<template data-sc="for"', body).replace('</sc-for>', '</template>')
body = re.sub(r'<sc-if\b', '<template data-sc="if"', body).replace('</sc-if>', '</template>')
body = re.sub(r'\son([A-Z][a-zA-Z]*)=', lambda m: ' data-on-' + m.group(1).lower() + '=', body)
runtime = r'''
(function(){
const get=(sc,p)=>{p=p.trim();if(p==='true')return true;if(p==='false')return false;if(p==='null')return null;
  let v=sc;for(const k of p.split('.')){if(v==null)return undefined;v=v[k];}return v;};
const RE=/\{\{([^}]+)\}\}/g;
const single=t=>{const m=t.match(/^\{\{([^}]+)\}\}$/);return m?m[1]:null;};
const interp=(t,sc)=>t.replace(RE,(_,p)=>{const v=get(sc,p);return v==null||v===false?'':String(v);});
function build(node,sc,parent){
  for(const n of node.childNodes){
    if(n.nodeType===3){parent.appendChild(document.createTextNode(n.data.indexOf('{{')<0?n.data:interp(n.data,sc)));continue;}
    if(n.nodeType!==1)continue;
    if(n.tagName==='TEMPLATE'&&n.dataset.sc){
      if(n.dataset.sc==='if'){if(get(sc,single(n.getAttribute('value')))) build(n.content,sc,parent);}
      else{const list=get(sc,single(n.getAttribute('list')))||[];const as=n.getAttribute('as');
        list.forEach((it,i)=>{const s2=Object.create(sc);s2[as]=it;s2.index=i;build(n.content,s2,parent);});}
      continue;}
    const el=document.createElement(n.tagName.toLowerCase());el._h={};let val;
    for(const a of n.attributes){
      if(a.name.startsWith('data-on-')){const f=get(sc,single(a.value));if(typeof f==='function')el._h[a.name.slice(8)]=f;continue;}
      if(a.name==='value'&&/^(INPUT|SELECT|TEXTAREA)$/.test(n.tagName)){const p=single(a.value);val=p?get(sc,p):a.value;continue;}
      const p=single(a.value);
      if(p&&!a.name.startsWith('aria-')){const v=get(sc,p);if(v==null||v===false)continue;el.setAttribute(a.name,v===true?'':String(v));continue;}
      el.setAttribute(a.name,a.value.indexOf('{{')<0?a.value:interp(a.value,sc));}
    build(n.tagName==='TEMPLATE'?n.content:n,sc,el);
    if(val!==undefined)el._v=val==null?'':String(val);
    parent.appendChild(el);}
}
function dispatch(e){
  let el=e.target;const t=e.type==='input'?'change':e.type;
  while(el&&el!==document){if(el._h&&el._h[t]){if(t==='click'&&el.tagName==='A'&&(!el.getAttribute('href')||el.getAttribute('href')==='#'))e.preventDefault();el._h[t](e);return;}if(t==='change')return;el=el.parentNode;}
}
function morph(a,b){
  if(a.nodeType!==b.nodeType||a.nodeName!==b.nodeName){a.replaceWith(b);fresh(b);return;}
  if(a.nodeType===3){if(a.data!==b.data)a.data=b.data;return;}
  for(const at of [...a.attributes])if(!b.hasAttribute(at.name))a.removeAttribute(at.name);
  for(const at of b.attributes)if(a.getAttribute(at.name)!==at.value)a.setAttribute(at.name,at.value);
  a._h=b._h;
  const ac=[...a.childNodes],bc=[...b.childNodes];
  for(let i=0;i<bc.length;i++){if(i<ac.length)morph(ac[i],bc[i]);else{a.appendChild(bc[i]);fresh(bc[i]);}}
  for(let i=bc.length;i<ac.length;i++)ac[i].remove();
  if(b._v!==undefined)setVal(a,b._v);
}
function fresh(n){if(n.nodeType!==1)return;if(n._v!==undefined)setVal(n,n._v);applyVals(n);}
function setVal(el,v){if(el.value!==v)el.value=v;}
function applyVals(root){root.querySelectorAll('input,select,textarea').forEach(el=>{if(el._v!==undefined)setVal(el,el._v);});}
window.DCLogic=class{constructor(p){this.props=p||{};this.state={};}
  setState(o){Object.assign(this.state,typeof o==='function'?o(this.state):o);if(!this._q){this._q=true;Promise.resolve().then(()=>{this._q=false;render();});}}};
let inst,root,tpl;
function render(){const f=document.createElement('div');build(tpl.content,inst.renderVals(),f);
  if(!root.firstChild){while(f.firstChild)root.appendChild(f.firstChild);applyVals(root);}else{f._h={};morph(root,(()=>{const r=document.createElement('div');r.id=root.id;while(f.firstChild)r.appendChild(f.firstChild);return r;})());}}
window.__dcStart=function(C){tpl=document.getElementById('dc-tpl');root=document.getElementById('dc-root');
  ['click','input'].forEach(t=>root.addEventListener(t,dispatch));
  inst=new C({});render();};
})();
'''
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Onboard Germany candidate portal - Prototyp</title>
{helmet}
</head>
<body>
<div id="dc-root"></div>
<template id="dc-tpl">{body}</template>
<script>{runtime}</script>
<script>{logic}
window.__dcStart(Component);
</script>
</body>
</html>
'''
open(out, 'w', encoding='utf-8').write(html)
print(len(html))
