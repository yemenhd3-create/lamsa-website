(()=>{const f=document.querySelector('#order');if(!f)return;const out=document.querySelector('#orderOut'),M=JSON.parse(f.dataset.msg),lang=document.documentElement.lang;
if(new URLSearchParams(location.search).get('type')==='company')f.service.value='شركة: تسويق بالعربية';
f.addEventListener('submit',async e=>{e.preventDefault();const b=f.querySelector('button');b.disabled=true;out.textContent=M.wait;
const d=Object.fromEntries(new FormData(f));
if(lang!=='ar')d.details=((d.details||'')+'\n(لغة العميل: '+lang+')').trim();
try{const r=await fetch('/api/orders',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)});const j=await r.json();
if(!r.ok)throw j;out.textContent=M.ok.replace('{id}',j.id??'');f.reset();}
catch(j){out.textContent=M[j?.error]||M.fail;}
b.disabled=false;});})();
