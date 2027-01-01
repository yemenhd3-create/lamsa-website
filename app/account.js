(()=>{const box=document.querySelector('#acc');if(!box)return;const M=JSON.parse(box.dataset.msg),$=s=>box.querySelector(s),out=$('#accOut'),lang=document.documentElement.lang;
const say=t=>{out.textContent=t||''};
async function api(path,data){const r=await fetch('/api/account/'+path,data?{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(data)}:{});const j=await r.json().catch(()=>({error:'fail'}));if(!r.ok)throw j;return j}
const show=d=>{$('#me').hidden=!d.authed;$('#loginF').hidden=d.authed;$('#regF').hidden=d.authed||d.signup===false;if(!d.authed)return;
 $('#hello').textContent=M.hello+' '+d.name;const ul=$('#my');ul.textContent='';
 if(!d.orders.length){const li=document.createElement('li');li.textContent=M.none;ul.append(li)}
 for(const o of d.orders){const li=document.createElement('li'),b=document.createElement('b'),p=document.createElement('p');
  b.textContent='#'+o.id+' · '+(M.services[o.service]||o.service);p.textContent=(M[o.status]||o.status)+' · '+new Date(o.created).toLocaleDateString(lang==='ar'?'ar-EG-u-nu-latn':lang);li.append(b,p);ul.append(li)}};
const load=()=>api('me').then(show).catch(()=>say(M.fail));
for(const[id,path]of[['#loginF','login'],['#regF','register']]){const f=$(id);f.onsubmit=async e=>{e.preventDefault();const b=f.querySelector('button');b.disabled=true;say(M.wait);
 try{await api(path,Object.fromEntries(new FormData(f)));f.reset();say('');await load()}catch(j){say(M[j?.error]||M.fail)}b.disabled=false}}
$('#bye').onclick=async()=>{await api('logout',{}).catch(()=>{});say('');load()};
$('#del').onclick=async()=>{if(!confirm(M.confirm))return;try{await api('delete',{});await load();say(M.deleted)}catch{say(M.fail)}};
load();})();
