(()=>{const f=document.querySelector('#b2b');if(!f)return;const out=document.querySelector('#b2bOut'),wa=document.querySelector('#b2bWa'),M=JSON.parse(f.dataset.msg),lang=document.documentElement.lang;
const line=(t,c='p')=>{const e=document.createElement(c);e.textContent=t;return e};
f.addEventListener('submit',async e=>{e.preventDefault();const b=f.querySelector('button');const d=Object.fromEntries(new FormData(f));d.lang=lang;
if(!d.email.trim()&&!d.phone.trim()){out.replaceChildren(line(M.fields));f.email.focus();return}
b.disabled=true;wa.hidden=true;out.replaceChildren(line(M.wait));
try{const r=await fetch('/api/b2b',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)});const j=await r.json();if(!r.ok)throw j;
const box=document.createElement('div');box.className='receipt';const ref=line(j.ref||'','b');ref.dir='ltr';
box.append(line(M.ok),ref,line(d.name+' · '+new Date(j.at||Date.now()).toLocaleString(lang==='ar'?'ar-EG-u-nu-latn':lang,{dateStyle:'medium',timeStyle:'short'})),line(M.keep));
out.replaceChildren(box);f.reset();wa.href='https://wa.me/967770976559?text='+encodeURIComponent(M.hi+' '+(j.ref||'')+'\n'+d.name);wa.hidden=false;box.scrollIntoView({block:'center'});}
catch(j){out.replaceChildren(line(M[j?.error]||M.fail));wa.href='https://wa.me/967770976559';wa.hidden=false;}
b.disabled=false;});})();
