(()=>{const L=__L__;
const lang=L[document.documentElement.lang]?document.documentElement.lang:'ar';
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
fetch('/api/public').then(r=>r.ok?r.json():null).then(d=>{if(!d?.assistant)return;
const u=d.ui||{},pick=(k,v)=>u['u.chat.'+lang+'.'+k]??v;
const[open,title,close,hello,chips,ph,send,order,wa,note,fail,rate]=L[lang].map((v,i)=>Array.isArray(v)?v.map((x,j)=>pick(i+'.'+j,x)):pick(i,v));
const b=el('button','botbtn');b.type='button';b.setAttribute('aria-label',open);
// the boy lives in an arch: in the bottom bar on phones, in the corner on wide screens. A few still poses;
// on every change he ducks behind the sill and comes back up
const POSE=n=>'/media/buddy-'+n+'.webp';for(const n of['welcome','idle','happy','thinking'])new Image().src=POSE(n);
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const MOOD={ar:['متصل، جاهز لخدمتك','أهلاً! عندك سؤال؟','يفكّر...','تفضّل، هذا الرد'],en:['Online, ready to help','Hi! Any question?','Thinking...','Here you go'],zh:['在线，随时为您服务','您好！有问题吗？','思考中…','回复好了'],tr:['Çevrim içi, hazır','Merhaba! Sorunuz?','Düşünüyor...','İşte cevabınız'],es:['En línea, para ayudarle','¡Hola! ¿Alguna duda?','Pensando...','Aquí tiene']}[lang];
const arch=()=>{const a=el('span','arch'),i=el('img','buddy');i.alt='';i.draggable=false;a.append(i);return a};
const boy=arch(),face=arch(),lbl=el('span','lbl'),sub=el('small'),mood=el('small');face.classList.add('face');
lbl.append(el('b','',open),sub);b.append(boy,lbl);
let timer,swap,step=0,now='';
const put=(n,m)=>{for(const a of[boy,face]){a.firstChild.src=POSE(n);a.dataset.pose=n;a.classList.remove('duck')}sub.textContent=mood.textContent=MOOD[m]};
const show=(n,m)=>{clearTimeout(swap);if(n===now)return void(sub.textContent=mood.textContent=MOOD[m]);const first=!now;now=n;if(first||still)return put(n,m);boy.classList.add('duck');face.classList.add('duck');swap=setTimeout(()=>put(n,m),140)};
const loop=[['welcome',1,5000],['idle',0,6000],['welcome',0,5000],['happy',0,1800]];
const rest=()=>{clearTimeout(timer);const[n,m,ms]=loop[step%loop.length];step++;show(n,m);if(!still)timer=setTimeout(rest,ms)};
const act=(n,m,ms)=>{clearTimeout(timer);show(n,m);if(ms)timer=setTimeout(()=>{step=1;rest()},ms)};
const dg=el('dialog','bot'),head=el('header'),x=el('button','x',close),log=el('div','log'),nav=el('nav'),form=el('form'),inp=el('input'),go=el('button','go',send);
dg.setAttribute('aria-label',title);x.type='button';const who=el('div','who');who.append(el('b','',title),mood);head.append(face,who,x);log.setAttribute('aria-live','polite');
const a1=el('a','',order);a1.href=lang==='ar'?'/order':'/lang/order-'+lang;const a2=el('a','',wa);a2.href='https://wa.me/967770976559';a2.target='_blank';a2.rel='noopener';nav.append(a1,a2);
inp.maxLength=500;inp.placeholder=ph;inp.setAttribute('aria-label',ph);form.append(inp,go);dg.append(head,log,nav,form,el('small','',note));document.body.append(b,dg);
const dock=document.querySelector('.dock'),wide=matchMedia('(min-width:760px)');
if(dock){const place=()=>{if(wide.matches){document.body.append(b);dock.classList.remove('has-buddy');document.body.classList.remove('has-buddy')}else{dock.prepend(b);dock.classList.add('has-buddy');document.body.classList.add('has-buddy')}};wide.addEventListener('change',place);place();
const w=dock.querySelector('.wa');if(w)w.setAttribute('aria-label',w.textContent.trim())}
rest();
// keyboard up: lift the sheet above it so the input stays in view
const vv=window.visualViewport;if(vv){const fit=()=>{const h=document.documentElement.clientHeight,kb=Math.max(0,h-vv.height-vv.offsetTop),up=dg.open&&kb>120;dg.classList.toggle('kb',up);dg.style.marginBottom=up?kb+'px':'';dg.style.maxHeight=up?Math.min(vv.height-8,h*.7)+'px':'';if(up)log.scrollTop=log.scrollHeight};vv.addEventListener('resize',fit);vv.addEventListener('scroll',fit);dg.addEventListener('close',fit)}
const grow=change=>{const a=dg.open&&!still?dg.offsetHeight:0;change();log.scrollTop=log.scrollHeight;const z=a&&dg.offsetHeight;if(z&&z!==a)dg.animate([{height:a+'px'},{height:z+'px'}],{duration:320,easing:'ease-out'})};
const hist=[];let busy=false;const say=(t,me)=>{const p=el('p',me?'me':'',t);p.dir='auto';grow(()=>log.append(p));return p};
say(hello);const cw=el('div','chips');for(const c of chips){const k=el('button','',c);k.type='button';k.onclick=()=>ask(c);cw.append(k)}log.append(cw);
async function ask(q){q=q.trim();if(!q||busy)return;busy=true;cw.remove();say(q,true);inp.value='';act('thinking',2);hist.push({role:'user',content:q});const w=say('…');
try{const r=await fetch('/api/chat',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({lang,messages:hist.slice(-6)})});const j=await r.json();
if(!r.ok)throw j;grow(()=>w.textContent=j.reply);hist.push({role:'assistant',content:j.reply});act('happy',3,3500)}catch(e){grow(()=>w.textContent=e?.error==='rate'?rate:fail);hist.pop();act('welcome',1,3000)}
log.scrollTop=log.scrollHeight;busy=false}
form.onsubmit=e=>{e.preventDefault();ask(inp.value)};let flyer;const land=()=>{flyer?.remove();flyer=null;face.style.visibility=boy.style.visibility=''};dg.addEventListener('close',land);
const fly=from=>{const to=face.getBoundingClientRect();if(!from.width||!to.width)return;flyer=boy.cloneNode(true);flyer.classList.remove('duck');flyer.classList.add('flyer');Object.assign(flyer.style,{left:from.left+'px',top:from.top+'px',width:from.width+'px',height:from.height+'px',visibility:''});dg.append(flyer);face.style.visibility=boy.style.visibility='hidden';
flyer.animate([{transform:'none'},{transform:`translate(${to.left-from.left}px,${to.top-from.top}px) scale(${to.width/from.width},${to.height/from.height})`}],{duration:520,easing:'cubic-bezier(.3,.7,.2,1)',fill:'forwards'}).finished.then(()=>{face.style.visibility='';flyer?.remove();flyer=null},()=>{})};
b.onclick=()=>{if(dg.open)return;if(!busy)act('welcome',1,3000);const from=boy.getBoundingClientRect();dg.showModal();inp.blur();if(!still)fly(from)};x.onclick=()=>dg.close();dg.onclick=e=>{if(e.target===dg)dg.close()};
}).catch(()=>{});})();
