(()=>{const still=matchMedia('(prefers-reduced-motion: reduce)').matches,lang=document.documentElement.lang;
// cards take turns in the middle
document.querySelectorAll('.deck').forEach(d=>{const im=[...d.querySelectorAll('img')];let k=0;if(!still)setInterval(()=>{if(document.hidden)return;k++;im.forEach((e,i)=>e.className='p'+((i+k*2)%3))},2600)});
// audience tabs
document.querySelectorAll('.svc2').forEach(s=>s.addEventListener('click',e=>{const b=e.target.closest('.aud button');if(!b)return;
s.querySelectorAll('.aud button').forEach(x=>x.setAttribute('aria-selected',x===b));s.querySelectorAll('.apanel').forEach(p=>p.hidden=p.dataset.a!==b.dataset.a)}));
// "something else": show the free field, and carry it into the request details before order.js reads them
document.querySelectorAll('select[name=service]').forEach(sel=>{const f=sel.form,box=f?.querySelector('label.other');if(!box)return;
const show=()=>box.hidden=sel.value!=='غير ذلك';sel.addEventListener('change',show);f.addEventListener('reset',()=>setTimeout(show));
f.addEventListener('submit',()=>{const v=box.querySelector('input').value.trim(),d=f.elements.details;if(sel.value==='غير ذلك'&&v&&d&&!d.value.startsWith(v))d.value=(v+'\n'+d.value).trim()},true)});
// banner and social links come from the control panel
fetch('/api/public').then(r=>r.ok?r.json():null).then(d=>{if(!d)return;
const so=d.social||{};document.querySelectorAll('[data-soc]').forEach(a=>{const k=a.dataset.soc,v=so[k];if(!v)return;
a.href=k==='email'?'mailto:'+v:v;if(k!=='email'){a.target='_blank';a.rel='noopener'}a.removeAttribute('aria-disabled');a.removeAttribute('title')});
const box=document.querySelector('.bnr'),list=d.banners||[];if(!box||!list.length)return;
const tr=box.querySelector('.bnr-track'),dots=document.querySelector('.bnr-dots'),rtl=document.documentElement.dir==='rtl';
for(const b of list){const s=document.createElement(b.link?'a':'div');s.className='bnr-slide';if(b.link)s.href=b.link;const i=new Image();i.src='/api/banner/'+b.id;i.alt=box.getAttribute('aria-label');s.append(i);tr.append(s)}
const n=tr.children.length;let at=0,t;
const go=i=>{at=(i+n)%n;tr.style.transform=`translateX(${(rtl?1:-1)*at*100}%)`;[...dots.children].forEach((x,k)=>x.setAttribute('aria-current',k===at));
[...tr.children].forEach((c,k)=>c.inert=k!==at);clearTimeout(t);if(!still)t=setTimeout(()=>go(at+1),5000)};
for(let k=0;k<n;k++){const x=document.createElement('button');x.type='button';x.setAttribute('aria-label',(k+1)+'/'+n);x.onclick=()=>go(k);dots.append(x)}
let sx=null;box.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});
box.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;sx=null;if(Math.abs(dx)>40)go(at+((dx>0)===rtl?1:-1))},{passive:true});
go(0)}).catch(()=>{});})();
