(()=>{const L=__L__;
const lang=L[document.documentElement.lang]?document.documentElement.lang:'ar';
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
fetch('/api/public').then(r=>r.ok?r.json():null).then(d=>{if(!d?.assistant)return;
const u=d.ui||{},pick=(k,v)=>u['u.chat.'+lang+'.'+k]??v;
const[open,title,close,hello,chips,ph,send,order,wa,note,fail,rate]=L[lang].map((v,i)=>Array.isArray(v)?v.map((x,j)=>pick(i+'.'+j,x)):pick(i,v));
const b=el('button','botbtn');b.type='button';b.setAttribute('aria-label',open);
// the boy stands whole: on the bottom bar on phones, in the corner on wide screens. A few still poses;
// a quick fade between them. There is one element for him: it moves between the bar and the chat window
const POSE=n=>'/media/buddy-'+n+'.webp';// weak connection or data saver: he stands still and no animation drawings are downloaded
const light=!!navigator.connection&&(navigator.connection.saveData||/2g|3g/.test(navigator.connection.effectiveType||''));
// extra drawings wait until the page itself has arrived
const later=fn=>{if(light)return;const go=()=>setTimeout(fn,3000);document.readyState==='complete'?go():addEventListener('load',go)};
new Image().src=POSE('welcome');later(()=>{for(const n of['happy','thinking'])new Image().src=POSE(n)});
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const MOOD={ar:['متصل، جاهز لخدمتك','أهلاً! عندك سؤال؟','يفكّر...','تفضّل، هذا الرد'],en:['Online, ready to help','Hi! Any question?','Thinking...','Here you go'],zh:['在线，随时为您服务','您好！有问题吗？','思考中…','回复好了'],tr:['Çevrim içi, hazır','Merhaba! Sorunuz?','Düşünüyor...','İşte cevabınız'],es:['En línea, para ayudarle','¡Hola! ¿Alguna duda?','Pensando...','Aquí tiene']}[lang];
const boy=el('span','stand'),pic=el('img','buddy'),slot=el('span','slot'),lbl=el('span','lbl'),sub=el('small'),mood=el('small');pic.alt='';pic.draggable=false;boy.append(pic);slot.append(boy);
lbl.append(el('b','',open),sub);b.append(slot,lbl);
// keep the assistant's words out of search snippets (Google honours data-nosnippet on span/div)
slot.setAttribute('data-nosnippet','');lbl.setAttribute('data-nosnippet','');
let timer,swap,step=0,now='';
const put=(n,m)=>{pic.src=POSE(n);boy.dataset.pose=n;boy.classList.remove('duck');sub.textContent=mood.textContent=MOOD[m]};
const show=(n,m)=>{clearTimeout(swap);if(n===now)return void(sub.textContent=mood.textContent=MOOD[m]);const first=!now;now=n;if(first||still)return put(n,m);boy.classList.add('duck');swap=setTimeout(()=>put(n,m),140)};
// at rest he stands, and every few seconds performs. The big acts are in mascot.js
const SHOW=['superflip','wave','magic','tornado','breakdance','birds'],NS='http://www.w3.org/2000/svg';if(!still)later(()=>{for(const n of['wave-body','wave-hand'])new Image().src=POSE(n);window.LamsaActs?.load('superflip')});
let turn=0,fx=null,moves=[];
const stop=()=>{for(const a of moves)a.cancel();moves=[];if(fx)fx.remove();fx=null;pic.style.visibility='';delete boy.dataset.trick};
const run=(e,frames,opt)=>moves.push(e.animate(frames,opt));
const box=()=>{fx=el('span','fx');fx.style.width=pic.offsetWidth+'px';fx.style.height=pic.offsetHeight+'px';boy.append(fx);return fx};
const svg=(tag,attrs,into)=>{const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(into)into.append(e);return e};
const up=()=>pic.offsetHeight||120;
const trick={
wave(){const d=box(),hand=el('img'),body=el('img');hand.src=POSE('wave-hand');body.src=POSE('wave-body');hand.alt=body.alt='';hand.className='hand';d.append(hand,body);
body.decode().catch(()=>{}).then(()=>{if(fx===d)pic.style.visibility='hidden'});
run(hand,[0,56,4,56,4,56,4,50,0].map(r=>({rotate:r+'deg'})),{duration:2400,easing:'ease-in-out'});
run(d,[{rotate:'0deg'},{rotate:'-3deg',offset:.15},{rotate:'-3deg',offset:.85},{rotate:'0deg'}],{duration:2400});return 2400},
tornado(){const d=box(),s=svg('svg',{viewBox:'0 0 100 160',class:'swirl',preserveAspectRatio:'none'},d);
[[150,13],[126,19],[101,26],[76,32],[51,39],[27,46]].forEach(([y,r],n)=>{const c=svg('ellipse',{cx:50,cy:y,rx:r,ry:r*.2+2,pathLength:100,'stroke-dasharray':'55 45'},s);run(c,[{strokeDashoffset:n*17},{strokeDashoffset:n*17-500}],{duration:1800,easing:'linear'})});
run(s,[{opacity:0},{opacity:1,offset:.15},{opacity:1,offset:.8},{opacity:0}],{duration:1800});
run(pic,[{transform:'perspective(500px) rotateY(0deg)'},{transform:'perspective(500px) rotateY(2160deg)'}],{duration:1600,delay:100,easing:'cubic-bezier(.45,.05,.55,.95)'});
run(boy,[{transform:'none'},{transform:'translateY(-14px)',offset:.3},{transform:'translateY(-14px) rotate(4deg)',offset:.6},{transform:'translateY(-8px) rotate(-4deg)',offset:.8},{transform:'none'}],{duration:1800});return 1800},
birds(){const d=box(),w=pic.offsetWidth,h=up(),T=1500;
for(let n=0;n<3;n++){const s=svg('svg',{viewBox:'0 0 32 24',class:'bird'},d);
svg('path',{d:'M6 14c0-5 5-8 10-7 3 .5 5 2 6 4l6 1-6 3c-2 4-6 6-10 5-4-.7-6-3-6-6z',class:'b'},s);svg('path',{d:'M8 13 1 9l2 8z',class:'t'},s);
const wing=svg('path',{d:'M11 13c1-6 5-10 9-10-1 5-3 9-7 11z',class:'w'},s);svg('circle',{cx:21,cy:10.5,r:1.3,class:'e'},s);
run(wing,[{transform:'scaleY(1)'},{transform:'scaleY(-.5)'},{transform:'scaleY(1)'}],{duration:220,iterations:20});
const f=[];for(let k=0;k<=24;k++){const q=k/24*2*Math.PI+n*2*Math.PI/3,x=Math.cos(q)*w*.5,y=Math.sin(q)*h*.09,near=(Math.sin(q)+1)/2,dir=Math.sin(q)>0?-1:1;
f.push({transform:`translate(${x}px,${y}px) scale(${dir*(.72+near*.4)},${.72+near*.4})`})}
run(s,f,{duration:T,iterations:3});run(s,[{opacity:0},{opacity:1,offset:.1},{opacity:1,offset:.9},{opacity:0}],{duration:T*3})}
run(pic,[0,-5,5,-5,5,0].map(r=>({transform:`rotate(${r}deg)`})),{duration:T*3,easing:'ease-in-out'});return T*3}};
const A=window.LamsaActs;let act_=null,asleep=false,idle;
const host=()=>boy.closest('dialog')||document.body;
const target=()=>document.querySelector('.dock .wa');
const perform_=name=>{if(!A)return Promise.resolve(false);act_=A.play(name,{pic,host:host(),target:name==='point'?target():null,shake:document.querySelector('.dock')});return act_.done};
const quit=()=>{if(act_){act_.stop();act_=null}};
const calm=()=>{clearTimeout(timer);stop();quit()};
const rest=()=>{calm();asleep=false;show('welcome',step%2);if(still)return;timer=setTimeout(perform,step++?4500:1600)};
const busyNow=()=>light||document.hidden||!pic.offsetHeight||document.querySelector('dialog[open]:not(.bot)');
const perform=()=>{if(busyNow())return void(timer=setTimeout(perform,2000));
// over the open chat only the tricks that stay on top of the window
const list=host()===document.body?SHOW:['wave','breakdance','birds','tornado'];const name=list[turn++%list.length];show('welcome',1);
timer=setTimeout(()=>{if(trick[name]){boy.dataset.trick=name;const ms=trick[name]();timer=setTimeout(rest,ms+60)}else{const me=()=>act_;const p=perform_(name),mine=me();p.then(()=>{if(act_===mine&&mine){act_=null;rest()}})}},220)};
const act=(n,m,ms)=>{calm();asleep=false;show(n,m);if(ms)timer=setTimeout(()=>{step=1;rest()},ms)};
// one-off acts: run, then back to standing
const once=name=>{calm();show('welcome',1);const p=perform_(name),mine=act_;p.then(()=>{if(act_===mine){act_=null;rest()}})};
// nobody touching the page for a while: he dozes off, and wakes with a start at the next touch or scroll
const stir=()=>{clearTimeout(idle);if(still)return;if(asleep){asleep=false;once('wake')}
idle=setTimeout(()=>{if(busyNow()||host()!==document.body)return stir();calm();asleep=true;perform_('sleep')},40000)};
for(const ev of['pointerdown','keydown','scroll','touchstart'])addEventListener(ev,stir,{passive:true});
// a scroll while he is in the air: the drawing is fixed to the screen, so he finishes where he stands
let cheered=false;addEventListener('scroll',()=>{if(still||cheered||host()!==document.body||asleep||busyNow())return;
if(scrollY>600&&innerHeight+scrollY>=document.documentElement.scrollHeight-260){cheered=true;once('point')}},{passive:true});
const dg=el('dialog','bot'),head=el('header'),x=el('button','x',close),log=el('div','log'),nav=el('nav'),form=el('form'),inp=el('input'),go=el('button','go',send);
dg.setAttribute('aria-label',title);x.type='button';const who=el('div','who');who.append(el('b','',title),mood);head.append(who,x);log.setAttribute('aria-live','polite');
const a1=el('a','',order);a1.href=lang==='ar'?'/order':'/lang/order-'+lang;const mailName={ar:'البريد الإلكتروني',en:'Email',zh:'电子邮件',tr:'E-posta',es:'Correo electrónico'}[lang];const a2=el('a','',mailName);a2.href='mailto:lamsa.ads.ye@gmail.com';nav.append(a1,a2);
inp.maxLength=500;inp.placeholder=ph;inp.setAttribute('aria-label',ph);form.append(inp,go);dg.append(head,log,nav,form,el('small','',note));const quiet=el('div');quiet.setAttribute('data-nosnippet','');quiet.append(dg);document.body.append(b,quiet);
const dock=document.querySelector('.dock'),wide=matchMedia('(min-width:760px)');
if(dock){const place=()=>{if(wide.matches){document.body.append(b);dock.classList.remove('has-buddy');document.body.classList.remove('has-buddy')}else{dock.prepend(b);dock.classList.add('has-buddy');document.body.classList.add('has-buddy')}};wide.addEventListener('change',place);place();
const w=dock.querySelector('.wa');if(w)w.setAttribute('aria-label',w.textContent.trim())}
rest();stir();
// keyboard up: lift the sheet above it so the input stays in view
const vv=window.visualViewport;if(vv){const fit=()=>{const h=document.documentElement.clientHeight,kb=Math.max(0,h-vv.height-vv.offsetTop),up=dg.open&&kb>120;dg.classList.toggle('kb',up);dg.style.marginBottom=up?kb+'px':'';dg.style.maxHeight=up?Math.min(vv.height-8,h*.7)+'px':'';if(up)log.scrollTop=log.scrollHeight};vv.addEventListener('resize',fit);vv.addEventListener('scroll',fit);dg.addEventListener('close',fit)}
const grow=change=>{const a=dg.open&&!still?dg.offsetHeight:0;change();log.scrollTop=log.scrollHeight;const z=a&&dg.offsetHeight;if(z&&z!==a)dg.animate([{height:a+'px'},{height:z+'px'}],{duration:320,easing:'ease-out'})};
const hist=[];let busy=false;const say=(t,me)=>{const p=el('p',me?'me':'',t);p.dir='auto';grow(()=>log.append(p));return p};
say(hello);const cw=el('div','chips');for(const c of chips){const k=el('button','',c);k.type='button';k.onclick=()=>ask(c);cw.append(k)}log.append(cw);
async function ask(q){q=q.trim();if(!q||busy)return;busy=true;cw.remove();say(q,true);inp.value='';act('thinking',2);hist.push({role:'user',content:q});const w=say('…');
try{const offerPath=location.pathname.startsWith('/offer-')?location.pathname:undefined;
const r=await fetch('/api/chat',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({lang,messages:hist.slice(-12),offerPath})});const j=await r.json();
if(!r.ok)throw j;grow(()=>w.textContent=j.reply);hist.push({role:'assistant',content:j.reply});act('happy',3,3500)}catch(e){grow(()=>w.textContent=(e?.error==='rate'?rate:fail));hist.pop();act('welcome',1,3000)}
log.scrollTop=log.scrollHeight;busy=false}
form.onsubmit=e=>{e.preventDefault();ask(inp.value)};// he jumps from where he was to where he now is
const hop=from=>{const to=pic.getBoundingClientRect();if(still||!from?.height||!to.height)return;const dx=from.left+from.width/2-to.left-to.width/2,dy=from.bottom-to.bottom,k=from.height/to.height;
pic.animate([{transform:`translate(${dx}px,${dy}px) scale(${k})`},{transform:`translate(${dx/2}px,${dy/2-36}px) scale(${(1+k)/2})`,offset:.55},{transform:'none'}],{duration:620,easing:'cubic-bezier(.35,.6,.3,1)'})};
let left;const leaving=()=>{left=pic.getBoundingClientRect()},shut=()=>{leaving();dg.close()};
dg.addEventListener('cancel',leaving);dg.addEventListener('close',()=>{stop();slot.append(boy);hop(left);left=null;if(!busy){clearTimeout(timer);step=1;rest()}});
b.onclick=()=>{if(dg.open)return;if(!busy)act('welcome',1,3000);const from=pic.getBoundingClientRect();dg.showModal();inp.blur();dg.append(boy);hop(from)};x.onclick=shut;dg.onclick=e=>{if(e.target===dg)shut()};
}).catch(()=>{});})();
