(()=>{const $=s=>document.querySelector(s);
const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[n,v]of Object.entries(a)){if(n==='class')e.className=v;else if(n.startsWith('on'))e[n]=v;else e.setAttribute(n,v)}e.append(...k.filter(x=>x!=null));return e};
const ST={new:'جديد',doing:'قيد العمل',done:'منجز',cancel:'ملغي'},CUR={YER:'ريال يمني',SAR:'ريال سعودي',USD:'دولار'};
let orders=[],setup=false;
const ERR={wrong:'كلمة السر غير صحيحة.',locked:'محاولات كثيرة. انتظر 15 دقيقة.',weak:'كلمة السر 10 أحرف على الأقل.',exists:'كلمة السر معيّنة من قبل.',fields:'تأكد من الحقول.',db:'قاعدة البيانات غير مربوطة.',code:'رمز الإعداد غير صحيح.',closed:'الإعداد مقفل. أضف SETUP_CODE في إعدادات الاستضافة.',auth:'انتهت الجلسة، ادخل من جديد.'};
const say=t=>{$('#msg').textContent=t||''};
async function api(path,method='GET',data){const r=await fetch('/api/'+path,{method,headers:data?{'content-type':'application/json'}:{},body:data?JSON.stringify(data):undefined});
 const j=await r.json().catch(()=>({error:'server'}));if(!r.ok){say(ERR[j.error]||'حدث خطأ، حاول مرة أخرى.');if(j.error==='auth')boot();throw j}return j}
async function boot(){const s=await api('admin/state');setup=!s.setup;$('#auth').hidden=s.authed;$('#panel').hidden=!s.authed;$('#logout').hidden=!s.authed;
 if(!s.authed){$('#authT').textContent=setup?'أول دخول: عيّن كلمة السر':'دخول المدير';$('#authGo').textContent=setup?'احفظ وادخل':'دخول';$('#authHint').textContent=setup?'اختر كلمة سر من 10 أحرف على الأقل.':'';$('#pw2wrap').hidden=$('#codewrap').hidden=!setup}else{loadOrders()}}
$('#auth').onsubmit=async e=>{e.preventDefault();say('');const p=$('#pw').value;if(setup&&p!==$('#pw2').value)return say('الكلمتان غير متطابقتين.');
 await api(setup?'admin/setup':'admin/login','POST',{password:p,...(setup&&{code:$('#code').value})});e.target.reset();boot()};
$('#logout').onclick=async()=>{await api('admin/logout','POST',{});say('');$('#orders').textContent='';boot()};
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>{document.querySelectorAll('.tabs button').forEach(x=>x.setAttribute('aria-pressed',x===b));['orders','orgs','works','texts','plans','cust','set'].forEach(t=>$('#t-'+t).hidden=t!==b.dataset.t);say('');if(b.dataset.t==='works'){loadWorks();loadAudio()}if(b.dataset.t==='set')loadSet();if(b.dataset.t==='texts')loadTexts();if(b.dataset.t==='plans')loadItems();if(b.dataset.t==='cust')loadCust()});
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
 const card=(vid,name,label,added)=>{const hidden=pub.hidden.includes(vid);const pic=vid.endsWith('.webp');return el('article',{class:hidden?'off':''},el('img',{src:pic?'/media/'+vid:'https://i.ytimg.com/vi/'+vid+'/mqdefault.jpg',alt:'',loading:'lazy'}),el('div',{},el('b',{},name),el('small',{},label+(hidden?' · مخفي':'')),
  el('a',{href:pic?'/media/'+vid:'https://youtu.be/'+vid,target:'_blank',rel:'noopener'},pic?'صورة':'فيديو')),
  added?el('button',{type:'button',class:'mini danger',onclick:async()=>{if(confirm('إزالة «'+name+'» من الموقع؟')){await api('admin/works','DELETE',{vid});loadWorks()}}},'إزالة')
  :el('button',{type:'button',class:'mini',onclick:async()=>{await api('admin/hidden','POST',{vid,hide:!hidden});loadWorks()}},hidden?'إظهار':'إخفاء'))};
 for(const w of pub.works)box.append(card(w.vid,w.name,w.label,true));
 doc.querySelectorAll('.real>a').forEach(a=>{const u=new URL(a.href);const vid=u.searchParams.get('v')||u.pathname.split('/').pop();box.append(card(vid,a.querySelector('b').textContent,a.querySelector('small').textContent,false))})}
$('#addWork').onsubmit=async e=>{e.preventDefault();await api('admin/works','POST',Object.fromEntries(new FormData(e.target)));e.target.reset();say('أضيف العمل.');loadWorks()};
const auMsg=t=>{$('#auMsg').textContent=t||''};
const MIME={mp3:'audio/mpeg',m4a:'audio/mp4',wav:'audio/wav',ogg:'audio/ogg',opus:'audio/ogg',aac:'audio/aac'};
const audioData=f=>new Promise((ok,no)=>{const t=MIME[f.name.split('.').pop().toLowerCase()]||(f.type.startsWith('audio/')?f.type:'');
 if(!t){auMsg('هذا ليس ملفاً صوتياً.');return no()}if(f.size>1024*1024){auMsg('الملف أكبر من 1 ميجابايت. قصّره أو اضغطه.');return no()}
 const r=new FileReader();r.onload=()=>ok('data:'+t+';base64,'+String(r.result).split(',')[1]);r.onerror=no;r.readAsDataURL(f)});
const putAudio=async(method,body,done)=>{auMsg('جارٍ الحفظ…');try{await api('admin/audio',method,body);await loadAudio();auMsg(done)}catch{auMsg('تعذر الحفظ. جرّب مرة أخرى.')}};
async function loadAudio(){const d=await api('admin/audio');
 $('#audioList').replaceChildren(...d.audios.map(a=>{const name=el('input',{value:a.title,maxlength:'60','aria-label':'اسم الصوت'});
  const file=el('input',{type:'file',accept:'audio/*,.mp3,.m4a,.wav,.ogg',hidden:''});file.onchange=async()=>{if(file.files[0])putAudio('PATCH',{id:a.id,data:await audioData(file.files[0])},'تغير الملف.')};
  const ai=el('input',{type:'checkbox'});ai.checked=!!a.ai;ai.onchange=()=>putAudio('PATCH',{id:a.id,ai:ai.checked},'تم الحفظ.');
  const btn=(t,f,c='mini')=>el('button',{type:'button',class:c,onclick:f},t);
  return el('article',{class:'order'},el('h3',{},a.title+(a.hidden?' (مخفي)':'')),
   el('audio',{controls:'',preload:'none',src:a.src||'/api/audio/'+a.id+'?v='+a.v}),
   el('label',{},'الاسم',name),el('label',{class:'chk'},ai,' مولّد بالذكاء الاصطناعي'),
   el('div',{class:'row'},btn('حفظ الاسم',()=>putAudio('PATCH',{id:a.id,title:name.value.trim()},'تم حفظ الاسم.')),btn('تغيير الملف',()=>file.click()),
    btn(a.hidden?'إظهار':'إخفاء',()=>putAudio('PATCH',{id:a.id,hidden:!a.hidden},a.hidden?'ظهر في الموقع.':'أُخفي من الموقع.')),
    btn('حذف',()=>{if(confirm('حذف «'+a.title+'» نهائياً؟'))putAudio('DELETE',{id:a.id},'حُذف.')},'mini danger')),file)}))}
$('#addAudio').onsubmit=async e=>{e.preventDefault();const f=e.target;const data=await audioData(f.file.files[0]);await putAudio('POST',{title:f.elements.title.value.trim(),data,ai:f.ai.checked},'أضيف الصوت.');f.reset()};
const key8=k=>Uint8Array.from(atob(k.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));
const canPush=()=>'serviceWorker'in navigator&&'PushManager'in window&&'Notification'in window;
async function pushState(){if(!canPush()){$('#pushState').textContent='هذا المتصفح لا يدعم الإشعارات. افتح اللوحة في Chrome.';$('#pushOn').hidden=$('#pushTest').hidden=true;return}
 const r=await navigator.serviceWorker.getRegistration('/');const s=r&&await r.pushManager.getSubscription();$('#pushState').textContent=s?'الإشعارات مفعّلة على هذا الجهاز.':'غير مفعّلة على هذا الجهاز.';$('#pushOn').hidden=!!s}
$('#pushOn').onclick=async()=>{try{if(await Notification.requestPermission()!=='granted')return say('لم يُسمح بالإشعارات من المتصفح.');
 const{key}=await api('admin/push');await navigator.serviceWorker.register('/sw.js');const r=await navigator.serviceWorker.ready;
 const s=await r.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:key8(key)});await api('admin/push','POST',{endpoint:s.endpoint});say('فُعّلت الإشعارات.');pushState()}catch(e){say('تعذر تفعيل الإشعارات على هذا الجهاز.')}};
$('#pushTest').onclick=async()=>{const j=await api('admin/push-test','POST',{});say(j.sent?'أُرسل إشعار تجريبي.':'لا يوجد جهاز مفعّل.')};
async function loadSet(){pushState().catch(()=>{});loadColors().catch(()=>{});const pub=await api('public');$('#noticeF').notice.value=pub.notice;$('#themeF').theme.value=pub.theme;const a=await api('admin/assistant');const f=$('#botF');f.on.checked=a.on;f.info.value=a.info;await loadBanners();const so=(await api('admin/social')).social,sf=$('#socialF');for(const i of sf.querySelectorAll('input'))i.value=so[i.name]||''}
$('#botF').onsubmit=async e=>{e.preventDefault();await api('admin/assistant','POST',{on:e.target.on.checked,info:e.target.info.value});say('تم حفظ إعدادات المساعد.')};
$('#themeF').onsubmit=async e=>{e.preventDefault();await api('admin/theme','POST',{theme:e.target.theme.value});say('تغير شكل الموقع. حدّث صفحة الموقع لتراه.')};
async function loadBanners(){const d=await api('admin/banners'),box=$('#bnList');box.textContent='';
for(const b of d.banners)box.append(el('div',{class:'row'},el('img',{src:'/api/banner/'+b.id,width:'120',alt:''}),el('span',{class:'meta'},b.link||'بدون رابط'),el('button',{type:'button',class:'mini',onclick:async()=>{if(!confirm('حذف هذا البنر؟'))return;await api('admin/banners','DELETE',{id:b.id});loadBanners()}},'حذف')))}
// the picture is shrunk on the phone before it is sent: 1200px wide at most
async function shrink(file){const img=await createImageBitmap(file);for(const[w,q]of[[1200,.82],[1200,.7],[1000,.65],[800,.6]]){const k=Math.min(1,w/img.width),c=el('canvas');c.width=Math.round(img.width*k);c.height=Math.round(img.height*k);c.getContext('2d').drawImage(img,0,0,c.width,c.height);
let u=c.toDataURL('image/webp',q);if(!u.startsWith('data:image/webp'))u=c.toDataURL('image/jpeg',q);if(u.length<=600000)return u}throw new Error('large')}
$('#bnAdd').onclick=async()=>{const f=$('#bnFile').files[0],msg=$('#bnMsg');if(!f){msg.textContent='اختر صورة أولاً.';return}msg.textContent='جارٍ الرفع…';
try{await api('admin/banners','POST',{data:await shrink(f),link:$('#bnLink').value.trim()});msg.textContent='أضيف البنر.';$('#bnFile').value='';$('#bnLink').value='';loadBanners()}catch(e){msg.textContent='تعذر الرفع. تأكد من الصورة والرابط، والحد 6 صور.'}};
$('#socialF').onsubmit=async e=>{e.preventDefault();const msg=$('#socialMsg');try{await api('admin/social','POST',Object.fromEntries(new FormData(e.target)));msg.textContent='تم الحفظ.'}catch{msg.textContent='تأكد من الروابط: تبدأ بـ https://'}};
$('#noticeF').onsubmit=async e=>{e.preventDefault();await api('admin/notice','POST',{notice:e.target.notice.value});say('تم الحفظ.')};
$('#passF').onsubmit=async e=>{e.preventDefault();await api('admin/password','POST',{current:e.target.current.value,next:e.target.next.value});e.target.reset();say('تغيرت كلمة السر.')};
const PAGE={index:'الرئيسية',work:'أعمالنا',services:'خدماتنا',about:'من نحن',contact:'تواصل',privacy:'الخصوصية',plans:'الباقات',account:'حسابي',chat:'نافذة المساعد',auto:'الرسائل التلقائية',order:'اطلب خدمة',companies:'للشركات',portfolio:'أعمالي'};
let allTexts=null,over={};
async function loadTexts(){if(!allTexts)allTexts=await(await fetch('/texts.json')).json();over=(await api('admin/texts')).texts;pages()}
function pages(){const s=$('#tPage'),cur=s.value;s.textContent='';const have=new Set(allTexts[$('#tLang').value].flatMap(x=>x.p));for(const[k,n]of Object.entries(PAGE))if(have.has(k))s.append(el('option',{value:k},n));if(have.has(cur))s.value=cur;drawTexts()}
function drawTexts(){const q=$('#tFind').value.trim().toLowerCase(),page=$('#tPage').value,box=$('#tList');box.textContent='';
 const list=allTexts[$('#tLang').value].filter(x=>q?((over[x.k]||x.t).toLowerCase().includes(q)||x.t.toLowerCase().includes(q)):x.p.includes(page)).slice(0,200);
 if(!list.length)box.append(el('p',{class:'empty'},'لا توجد نتائج.'));
 for(const x of list){const a=el('textarea',{rows:String(Math.min(5,Math.ceil(x.t.length/34)||1)),maxlength:'1000',dir:'auto'});a.value=over[x.k]??x.t;
  const save=async v=>{await api('admin/texts','POST',{k:x.k,v});if(v)over[x.k]=v;else delete over[x.k];drawTexts();say(v?'تم حفظ النص.':'رجع النص الأصلي.')};
  box.append(el('div',{class:'box'+(x.k in over?' edited':'')},el('label',{},(x.h?x.h+': ':'')+(x.t.length>60?x.t.slice(0,60)+'…':x.t),a),
   el('div',{class:'row'},el('button',{type:'button',class:'mini',onclick:()=>save(a.value.trim()===x.t?'':a.value.trim())},'حفظ'),x.k in over?el('button',{type:'button',class:'mini',onclick:()=>save('')},'الأصلي'):null)))}}
$('#tLang').onchange=pages;$('#tPage').onchange=()=>{$('#tFind').value='';drawTexts()};$('#tFind').oninput=drawTexts;
const L2=['en','zh','tr','es'];
async function loadItems(){const d=await api('admin/items');
 const row=(kind,o,title,sub,f)=>el('article',{class:'order'},el('h3',{},title),el('p',{class:'meta'},sub),el('div',{class:'row'},
  el('button',{type:'button',class:'mini',onclick:()=>{f.reset();const set=(n,v)=>{if(f[n])f[n][f[n].type==='checkbox'?'checked':'value']=v};set('id',o.id);
   if(kind==='plan'){for(const l of['ar',...L2]){set('name_'+l,o.name[l]||'');set('features_'+l,o.features[l]||'')}for(const n of['price','currency','show','visible'])set(n,o[n])}else for(const n of['method','holder','number','note','visible'])set(n,o[n]);f.scrollIntoView()}},'تعديل'),
  el('button',{type:'button',class:'mini danger',onclick:async()=>{if(confirm('حذف «'+title+'»؟')){await api('admin/items','DELETE',{id:o.id});loadItems()}}},'حذف')));
 $('#planList').replaceChildren(...d.plans.map(o=>row('plan',o,o.name.ar,(o.visible?'ظاهرة':'مخفية')+' · '+(o.price?o.price+' '+CUR[o.currency]+(o.show?'':' (السعر مخفي)'):'بلا سعر'),$('#planF'))));
 $('#payList').replaceChildren(...d.pays.map(o=>row('pay',o,o.method,(o.visible?'ظاهرة':'مخفية')+(o.number?' · '+o.number:''),$('#payF'))))}
for(const[id,kind]of[['#planF','plan'],['#payF','pay']]){const f=$(id);f.onreset=()=>{f.id_=0;f.querySelector('[name=id]').value=''};
 f.onsubmit=async e=>{e.preventDefault();const v=n=>f.querySelector('[name='+n+']');let data;
  if(kind==='plan')data={name:Object.fromEntries(['ar',...L2].map(l=>[l,v('name_'+l).value])),features:Object.fromEntries(['ar',...L2].map(l=>[l,v('features_'+l).value])),price:v('price').value,currency:v('currency').value,show:v('show').checked,visible:v('visible').checked};
  else data={method:v('method').value,holder:v('holder').value,number:v('number').value,note:v('note').value,visible:v('visible').checked};
  await api('admin/items','POST',{kind,id:Number(v('id').value)||0,data});f.reset();say('تم الحفظ.');loadItems()}}
const DEF={dark:{bg:'#0c0a09',card:'#161210',ink:'#f7f2ec',acc:'#f29a38',btn:'#f29a38'},cream:{bg:'#f5efe6',card:'#fcf9f4',ink:'#211711',acc:'#825918',btn:'#211711'}};
let colors={};
const lum=c=>{const[r,g,b]=[1,3,5].map(i=>{const x=parseInt(c.slice(i,i+2),16)/255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*r+.7152*g+.0722*b};
const ratio=(a,b)=>{const x=lum(a),y=lum(b);return(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
function contrast(){const f=$('#colorF');const bad=ratio(f.ink.value,f.bg.value)<4.5||ratio(f.ink.value,f.card.value)<4.5||ratio(f.acc.value,f.bg.value)<3;$('#contrast').textContent=bad?'تنبيه: قد تصعب قراءة النص بهذه الألوان.':''}
function fill(){const f=$('#colorF'),t=f.theme.value;for(const[k,v]of Object.entries({...DEF[t],...colors[t]}))f[k].value=v;contrast()}
async function loadColors(){colors=(await api('admin/colors')).colors;fill()}
$('#colorF').theme.onchange=fill;$('#colorF').oninput=contrast;
$('#colorF').onsubmit=async e=>{e.preventDefault();const f=e.target,t=f.theme.value;const c=Object.fromEntries(Object.keys(DEF[t]).filter(k=>f[k].value!==DEF[t][k]).map(k=>[k,f[k].value]));await api('admin/colors','POST',{theme:t,colors:c});say('تم حفظ الألوان.');loadColors()};
$('#colorReset').onclick=async()=>{await api('admin/colors','POST',{theme:$('#colorF').theme.value,colors:null});say('رجعت الألوان الأصلية.');loadColors()};
async function loadCust(){const d=await api('admin/customers');$('#signup').checked=d.signup;
 $('#custList').replaceChildren(...(d.customers.length?d.customers.map(c=>{const pw=el('input',{type:'text',minlength:'8',maxlength:'128',autocomplete:'off',dir:'ltr'});
  return el('article',{class:'order'},el('h3',{},c.name),el('p',{class:'meta'},'الطلبات: '+c.orders+' · سجّل في '+new Date(c.created).toLocaleDateString('ar-EG-u-nu-latn')),
   el('p',{},el('a',{href:wa(c.phone),target:'_blank',rel:'noopener',class:'walink'},'واتساب: '),el('bdi',{dir:'ltr'},'+'+c.phone)),
   el('label',{},'كلمة سر جديدة له (8 أحرف على الأقل)',pw),
   el('div',{class:'row'},el('button',{type:'button',class:'mini',onclick:async()=>{await api('admin/customers','POST',{id:c.id,password:pw.value});pw.value='';say('تغيرت كلمة سر العميل.')}},'غيّر كلمة السر'),
    el('button',{type:'button',class:'mini danger',onclick:async()=>{if(confirm('حذف حساب «'+c.name+'»؟ طلباته تبقى عندك.')){await api('admin/customers','DELETE',{id:c.id});loadCust()}}},'حذف الحساب')))}):[el('p',{class:'empty'},'لا توجد حسابات بعد.')]))}
$('#signup').onchange=async e=>{await api('admin/signup','POST',{on:e.target.checked});say(e.target.checked?'التسجيل مفتوح.':'التسجيل متوقف.')};
boot().catch(()=>say('تعذر الاتصال بالخادم.'));})();
