(()=>{const $=s=>document.querySelector(s);
const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[n,v]of Object.entries(a)){if(n==='class')e.className=v;else if(n.startsWith('on'))e[n]=v;else e.setAttribute(n,v)}e.append(...k.filter(x=>x!=null));return e};
const ST={new:'جديد',doing:'قيد العمل',done:'منجز',cancel:'ملغي'},CUR={YER:'ريال يمني',SAR:'ريال سعودي',USD:'دولار'};
let orders=[],setup=false;
const ERR={wrong:'كلمة السر غير صحيحة.',locked:'محاولات كثيرة. انتظر 15 دقيقة.',weak:'كلمة السر 10 أحرف على الأقل.',exists:'كلمة السر معيّنة من قبل.',fields:'تأكد من الحقول.',db:'قاعدة البيانات غير مربوطة.',auth:'انتهت الجلسة، ادخل من جديد.'};
const say=t=>{$('#msg').textContent=t||''};
async function api(path,method='GET',data){const r=await fetch('/api/'+path,{method,headers:data?{'content-type':'application/json'}:{},body:data?JSON.stringify(data):undefined});
 const j=await r.json().catch(()=>({error:'server'}));if(!r.ok){say(ERR[j.error]||'حدث خطأ، حاول مرة أخرى.');if(j.error==='auth')boot();throw j}return j}
async function boot(){const s=await api('admin/state');setup=!s.setup;$('#auth').hidden=s.authed;$('#panel').hidden=!s.authed;$('#logout').hidden=!s.authed;
 if(!s.authed){$('#authT').textContent=setup?'أول دخول: عيّن كلمة السر':'دخول المدير';$('#authGo').textContent=setup?'احفظ وادخل':'دخول';$('#authHint').textContent=setup?'اختر كلمة سر من 10 أحرف على الأقل.':'';$('#pw2wrap').hidden=!setup}else{loadOrders()}}
$('#auth').onsubmit=async e=>{e.preventDefault();say('');const p=$('#pw').value;if(setup&&p!==$('#pw2').value)return say('الكلمتان غير متطابقتين.');
 await api(setup?'admin/setup':'admin/login','POST',{password:p});e.target.reset();boot()};
$('#logout').onclick=async()=>{await api('admin/logout','POST',{});say('');$('#orders').textContent='';boot()};
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>{document.querySelectorAll('.tabs button').forEach(x=>x.setAttribute('aria-pressed',x===b));['orders','works','set'].forEach(t=>$('#t-'+t).hidden=t!==b.dataset.t);say('');if(b.dataset.t==='works')loadWorks();if(b.dataset.t==='set')loadSet()});
async function loadOrders(){orders=(await api('admin/orders')).orders;draw()}
const wa=p=>{let d=p.replace(/[٠-٩]/g,c=>'٠١٢٣٤٥٦٧٨٩'.indexOf(c)).replace(/\D/g,'').replace(/^00/,'');if(d.length===9&&d[0]==='7')d='967'+d;return 'https://wa.me/'+d};
function draw(){const f=$('#filter').value,st=$('#stats');st.textContent='';
 for(const k of['new','doing','done'])st.append(el('div',{},el('b',{},String(orders.filter(o=>o.status===k).length)),ST[k]));
 const due={};orders.filter(o=>o.status!=='cancel').forEach(o=>{const d=o.price-o.paid;if(d>0)due[o.currency]=(due[o.currency]||0)+d});
 st.append(el('div',{},el('b',{},Object.entries(due).map(([c,v])=>v.toLocaleString('en')+' '+CUR[c]).join(' + ')||'0'),'متبقٍّ للتحصيل'));
 const box=$('#orders');box.textContent='';const list=orders.filter(o=>!f||o.status===f);
 if(!list.length)box.append(el('p',{class:'empty'},'لا توجد طلبات بعد.'));
 for(const o of list){
  const sel=(opts,v)=>{const s=el('select');for(const[k,t]of Object.entries(opts))s.append(el('option',{value:k},t));s.value=v;return s};
  const status=sel(ST,o.status),cur=sel(CUR,o.currency),price=el('input',{type:'number',min:'0',value:o.price||'',inputmode:'decimal'}),paid=el('input',{type:'number',min:'0',value:o.paid||'',inputmode:'decimal'}),note=el('textarea',{rows:'2'});note.value=o.note;
  box.append(el('article',{class:'order s-'+o.status},
   el('h3',{},'#'+o.id+' · '+o.name),el('p',{class:'meta'},ST[o.status]+' · '+o.service+(o.business?' · '+o.business:'')+' · '+new Date(o.created).toLocaleString('ar-EG-u-nu-latn',{dateStyle:'medium',timeStyle:'short'})),
   o.details?el('p',{class:'det'},o.details):null,
   el('p',{},el('a',{href:wa(o.phone),target:'_blank',rel:'noopener',class:'walink'},'واتساب: '),el('bdi',{dir:'ltr'},o.phone)),
   el('div',{class:'grid'},el('label',{},'الحالة',status),el('label',{},'العملة',cur),el('label',{},'المبلغ المتفق',price),el('label',{},'المدفوع',paid)),
   el('label',{},'ملاحظتك',note),
   el('div',{class:'row'},el('button',{type:'button',class:'go',onclick:async()=>{await api('admin/orders','PATCH',{id:o.id,status:status.value,currency:cur.value,price:price.value,paid:paid.value,note:note.value});await loadOrders();say('تم حفظ الطلب #'+o.id)}},'حفظ'),
    el('button',{type:'button',class:'mini danger',onclick:async()=>{if(confirm('حذف الطلب #'+o.id+' نهائياً؟')){await api('admin/orders','DELETE',{id:o.id});loadOrders()}}},'حذف'))));
 }}
$('#filter').onchange=draw;$('#reload').onclick=loadOrders;
$('#csv').onclick=()=>{const cols=['id','created','name','phone','business','service','details','status','price','paid','currency','note'];
 const q=v=>{let s=String(v??'');if(/^[=+\-@\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
 const rows=[cols.join(',')].concat(orders.map(o=>cols.map(c=>q(c==='created'?new Date(o[c]).toISOString():o[c])).join(',')));
 const a=el('a',{href:URL.createObjectURL(new Blob(['\ufeff'+rows.join('\n')],{type:'text/csv'})),download:'lamsa-orders.csv'});document.body.append(a);a.click();a.remove()};
async function loadWorks(){const pub=await api('public');const html=await(await fetch('/work')).text();const doc=new DOMParser().parseFromString(html,'text/html');
 const box=$('#works');box.textContent='';
 const card=(vid,name,label,added)=>{const hidden=pub.hidden.includes(vid);return el('article',{class:hidden?'off':''},el('img',{src:'https://i.ytimg.com/vi/'+vid+'/mqdefault.jpg',alt:'',loading:'lazy'}),el('div',{},el('b',{},name),el('small',{},label+(hidden?' · مخفي':'')),
  el('a',{href:'https://youtu.be/'+vid,target:'_blank',rel:'noopener'},'فيديو')),
  added?el('button',{type:'button',class:'mini danger',onclick:async()=>{if(confirm('إزالة «'+name+'» من الموقع؟')){await api('admin/works','DELETE',{vid});loadWorks()}}},'إزالة')
  :el('button',{type:'button',class:'mini',onclick:async()=>{await api('admin/hidden','POST',{vid,hide:!hidden});loadWorks()}},hidden?'إظهار':'إخفاء'))};
 for(const w of pub.works)box.append(card(w.vid,w.name,w.label,true));
 doc.querySelectorAll('.real>a').forEach(a=>{const u=new URL(a.href);const vid=u.searchParams.get('v')||u.pathname.split('/').pop();box.append(card(vid,a.querySelector('b').textContent,a.querySelector('small').textContent,false))})}
$('#addWork').onsubmit=async e=>{e.preventDefault();await api('admin/works','POST',Object.fromEntries(new FormData(e.target)));e.target.reset();say('أضيف العمل.');loadWorks()};
const key8=k=>Uint8Array.from(atob(k.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));
const canPush=()=>'serviceWorker'in navigator&&'PushManager'in window&&'Notification'in window;
async function pushState(){if(!canPush()){$('#pushState').textContent='هذا المتصفح لا يدعم الإشعارات. افتح اللوحة في Chrome.';$('#pushOn').hidden=$('#pushTest').hidden=true;return}
 const r=await navigator.serviceWorker.getRegistration('/');const s=r&&await r.pushManager.getSubscription();$('#pushState').textContent=s?'الإشعارات مفعّلة على هذا الجهاز.':'غير مفعّلة على هذا الجهاز.';$('#pushOn').hidden=!!s}
$('#pushOn').onclick=async()=>{try{if(await Notification.requestPermission()!=='granted')return say('لم يُسمح بالإشعارات من المتصفح.');
 const{key}=await api('admin/push');await navigator.serviceWorker.register('/sw.js');const r=await navigator.serviceWorker.ready;
 const s=await r.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:key8(key)});await api('admin/push','POST',{endpoint:s.endpoint});say('فُعّلت الإشعارات.');pushState()}catch(e){say('تعذر تفعيل الإشعارات على هذا الجهاز.')}};
$('#pushTest').onclick=async()=>{const j=await api('admin/push-test','POST',{});say(j.sent?'أُرسل إشعار تجريبي.':'لا يوجد جهاز مفعّل.')};
async function loadSet(){pushState().catch(()=>{});const pub=await api('public');$('#noticeF').notice.value=pub.notice;$('#themeF').theme.value=pub.theme;const a=await api('admin/assistant');const f=$('#botF');f.on.checked=a.on;f.info.value=a.info}
$('#botF').onsubmit=async e=>{e.preventDefault();await api('admin/assistant','POST',{on:e.target.on.checked,info:e.target.info.value});say('تم حفظ إعدادات المساعد.')};
$('#themeF').onsubmit=async e=>{e.preventDefault();await api('admin/theme','POST',{theme:e.target.theme.value});say('تغير شكل الموقع. حدّث صفحة الموقع لتراه.')};
$('#noticeF').onsubmit=async e=>{e.preventDefault();await api('admin/notice','POST',{notice:e.target.notice.value});say('تم الحفظ.')};
$('#passF').onsubmit=async e=>{e.preventDefault();await api('admin/password','POST',{current:e.target.current.value,next:e.target.next.value});e.target.reset();say('تغيرت كلمة السر.')};
boot().catch(()=>say('تعذر الاتصال بالخادم.'));})();
