// Companies and institutions tab. Records only: it never sends anything to anyone.
(()=>{const $=s=>document.querySelector(s);if(!$('#t-orgs'))return;
const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[n,v]of Object.entries(a)){if(n==='class')e.className=v;else if(n.startsWith('on'))e[n]=v;else e.setAttribute(n,v)}e.append(...k.filter(x=>x!=null));return e};
const ST={new:'طلب جديد من الموقع',candidate:'مرشحة للمراسلة',ready:'تنتظر موافقتك',approved:'وافقتَ، لم تُرسل',sent:'أُرسلت الرسالة',replied:'ردّوا',talks:'تفاوض',won:'اتفقنا',lost:'اعتذروا',stop:'لا تراسلهم'};
const KIND={company:'شركة',institution:'مؤسسة',ngo:'منظمة',university:'جامعة أو معهد',health:'صحة',shop:'محل',other:'أخرى'};
const CO={YE:'اليمن',SA:'السعودية',AE:'الإمارات',OM:'عُمان',QA:'قطر',KW:'الكويت',BH:'البحرين',TR:'تركيا',CN:'الصين',other:'بلد آخر'};
const CH={email:'بريد',whatsapp:'واتساب',visit:'زيارة',phone:'اتصال',site:'الموقع',other:'أخرى'},DIR={out:'أرسلنا',in:'ردّوا / كتبوا',note:'ملاحظة'};
let page=0,total=0,timer;
const say=t=>{$('#msg').textContent=t||''};
const today=()=>new Date().toLocaleDateString('en-CA');
async function api(path,method='GET',data){const r=await fetch('/api/'+path,{method,headers:data?{'content-type':'application/json'}:{},body:data?JSON.stringify(data):undefined});
 const j=await r.json().catch(()=>({}));if(!r.ok){say(j.error==='auth'?'انتهت الجلسة، حدّث الصفحة وادخل من جديد.':j.error==='fields'?'تأكد من الحقول (الاسم، وصيغة البريد).':'حدث خطأ، حاول مرة أخرى.');throw j}return j}
const sel=(opts,v,label)=>{const s=el('select',label?{'aria-label':label}:{});for(const[k,t]of Object.entries(opts))s.append(el('option',{value:k},t));s.value=v;return s};
$('#oStatus').append(...Object.entries({'':'كل الحالات',due:'حان وقت متابعتها',...ST}).map(([k,t])=>el('option',{value:k},t)));
$('#oCountry').append(...Object.entries({'':'كل البلدان',...CO}).map(([k,t])=>el('option',{value:k},t)));
function fields(o){const inp=(v,a={})=>{const i=el('input',a);i.value=v||'';return i},area=(v,rows,max)=>{const t=el('textarea',{rows,maxlength:max,dir:'auto'});t.value=v||'';return t};
 const f={name:inp(o.name,{maxlength:'150'}),kind:sel(KIND,o.kind||'company'),country:sel(CO,o.country||'YE'),status:sel(ST,o.status||'candidate'),contact:inp(o.contact,{maxlength:'80'}),email:inp(o.email,{type:'email',dir:'ltr',maxlength:'120'}),phone:inp(o.phone,{type:'tel',dir:'ltr',maxlength:'30'}),website:inp(o.website,{dir:'ltr',maxlength:'200'}),next:inp(o.next,{type:'date'}),idea:area(o.idea,'3','1500'),draft:area(o.draft,'6','3000')};
 const L=(t,x)=>el('label',{},t,x);
 return{f,node:el('div',{class:'box'},L('اسم الجهة',f.name),el('div',{class:'grid'},L('النوع',f.kind),L('البلد',f.country),L('الحالة',f.status),L('موعد المتابعة',f.next)),L('المسؤول',f.contact),L('البريد',f.email),L('واتساب',f.phone),L('موقعهم',f.website),L('فكرة الخطة المناسبة لهم',f.idea),L('الرسالة المقترحة لهم',f.draft)),
  values:()=>Object.fromEntries(Object.entries(f).map(([k,x])=>[k,x.value]))}}
const wa=p=>{let d=p.replace(/[٠-٩]/g,c=>'٠١٢٣٤٥٦٧٨٩'.indexOf(c)).replace(/\D/g,'').replace(/^00/,'');if(d.length===9&&d[0]==='7')d='967'+d;return 'https://wa.me/'+d};
function card(o){
 const body=el('div'),d=el('details',{},el('summary',{},'التفاصيل والمراسلات'),body);
 d.ontoggle=()=>{if(d.open&&!body.childNodes.length)open(o,body)};
 return el('article',{class:'order'+(o.status==='new'?' s-new':'')},el('h3',{},o.name),
  el('p',{class:'meta'},[ST[o.status],CO[o.country],KIND[o.kind],o.source==='site'?'من الموقع · LM-'+(1000+o.id):null,o.next?'المتابعة '+o.next:null].filter(Boolean).join(' · ')),
  o.contact||o.email||o.phone?el('p',{},o.contact?o.contact+' · ':'',o.email?el('a',{href:'mailto:'+o.email,class:'walink',dir:'ltr'},o.email):null,o.phone?' ':null,o.phone?el('a',{href:wa(o.phone),target:'_blank',rel:'noopener',class:'walink'},'واتساب'):null):null,d)}
async function open(o,body){
 const form=fields(o),log=el('div'),text=el('textarea',{rows:'3',maxlength:'3000',dir:'auto'}),dir=sel(DIR,'out','النوع'),ch=sel(CH,o.email?'email':'whatsapp','القناة');
 const history=async()=>{const{log:rows}=await api('admin/orglog?org='+o.id);log.replaceChildren(...rows.map(r=>el('div',{class:'olog '+r.dir},el('small',{},DIR[r.dir]+' · '+(CH[r.channel]||'')+' · '+new Date(r.at).toLocaleString('ar-EG-u-nu-latn',{dateStyle:'medium',timeStyle:'short'})),el('p',{dir:'auto'},r.text))))};
 body.append(el('h4',{},'سجل المراسلات'),log,el('label',{},'سجّل رسالة أو رداً',text),el('div',{class:'row'},dir,ch,el('button',{type:'button',class:'mini',onclick:async()=>{if(!text.value.trim())return say('اكتب النص أولاً.');const r=await api('admin/orglog','POST',{org:o.id,dir:dir.value,channel:ch.value,text:text.value});text.value='';form.f.status.value=r.status;say('سُجّلت.');history()}},'أضف للسجل')),
  el('h4',{},'بيانات الجهة'),form.node,el('div',{class:'row'},el('button',{type:'button',class:'go',onclick:async()=>{await api('admin/orgs','POST',{id:o.id,...form.values()});say('تم الحفظ.');load()}},'حفظ'),
   el('button',{type:'button',class:'mini danger',onclick:async()=>{if(confirm('حذف «'+o.name+'» وكل مراسلاتها نهائياً؟')){await api('admin/orgs','DELETE',{id:o.id});load()}}},'حذف')));
 await history()}
async function load(){
 const q=new URLSearchParams({status:$('#oStatus').value,country:$('#oCountry').value,q:$('#oFind').value.trim(),page,today:today()});
 const d=await api('admin/orgs?'+q);total=d.total;const s=d.stats;
 $('#oStats').replaceChildren(...[[s.status.new||0,'طلبات جديدة'],[s.due,'حان متابعتها'],[s.status.ready||0,'تنتظر موافقتك'],[s.contacted,'جهات راسلناها'],[s.answered,'ردّت على مراسلتنا'],[s.sentWeek,'رسائل آخر 7 أيام'],[s.newWeek,'طلبات الموقع آخر 7 أيام'],[s.status.won||0,'اتفقنا']].map(([n,t])=>el('div',{},el('b',{},String(n)),t)));
 $('#oBy').textContent=Object.entries(s.country).map(([k,n])=>(CO[k]||k)+': '+n).join(' · ');
 $('#oList').replaceChildren(...(d.orgs.length?d.orgs.map(card):[el('p',{class:'empty'},'لا توجد جهات هنا بعد.')]));
 $('#oPage').textContent=total?(page*30+1)+'–'+Math.min(total,page*30+30)+' من '+total:'';$('#oPrev').disabled=!page;$('#oNext').disabled=page*30+30>=total}
const first=()=>{page=0;load().catch(()=>{})};
document.querySelector('.tabs button[data-t=orgs]').addEventListener('click',first);
$('#oStatus').onchange=$('#oCountry').onchange=first;$('#oFind').oninput=()=>{clearTimeout(timer);timer=setTimeout(first,400)};
$('#oReload').onclick=()=>load().catch(()=>{});$('#oPrev').onclick=()=>{page--;load()};$('#oNext').onclick=()=>{page++;load()};
$('#oAdd').onclick=()=>{const box=$('#oNew');if(box.childNodes.length)return box.replaceChildren();const form=fields({});
 box.replaceChildren(form.node,el('div',{class:'row'},el('button',{type:'button',class:'go',onclick:async()=>{await api('admin/orgs','POST',form.values());box.replaceChildren();say('أضيفت الجهة.');first()}},'احفظ الجهة')))};
$('#logout').addEventListener('click',()=>{$('#oList').replaceChildren();$('#oNew').replaceChildren();$('#oStats').replaceChildren();$('#oBy').textContent=''});
$('#oCsv').onclick=async()=>{const{orgs}=await api('admin/orgs-export');const cols=['id','created','name','kind','country','contact','email','phone','website','source','status','next','idea'];
 const q=v=>{let s=String(v??'');if(/^[=+\-@\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
 const rows=[cols.join(',')].concat(orgs.map(o=>cols.map(c=>q(c==='created'?new Date(o[c]).toISOString():o[c])).join(',')));
 const a=el('a',{href:URL.createObjectURL(new Blob(['\ufeff'+rows.join('\n')],{type:'text/csv'})),download:'lamsa-organizations.csv'});document.body.append(a);a.click();a.remove()};
})();
