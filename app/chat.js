(()=>{const L=__L__;
const lang=L[document.documentElement.lang]?document.documentElement.lang:'ar';
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
fetch('/api/public').then(r=>r.ok?r.json():null).then(d=>{if(!d?.assistant)return;
const u=d.ui||{},pick=(k,v)=>u['u.chat.'+lang+'.'+k]??v;
const[open,title,close,hello,chips,ph,send,order,wa,note,fail,rate]=L[lang].map((v,i)=>Array.isArray(v)?v.map((x,j)=>pick(i+'.'+j,x)):pick(i,v));
const b=el('button','botbtn','💬 '+open);b.type='button';
const dg=el('dialog','bot'),head=el('header'),x=el('button','x',close),log=el('div','log'),nav=el('nav'),form=el('form'),inp=el('input'),go=el('button','go',send);
dg.setAttribute('aria-label',title);x.type='button';head.append(el('b','',title),x);log.setAttribute('aria-live','polite');
const a1=el('a','',order);a1.href=lang==='ar'?'/order':'/lang/order-'+lang;const a2=el('a','',wa);a2.href='https://wa.me/967770976559';a2.target='_blank';a2.rel='noopener';nav.append(a1,a2);
inp.maxLength=500;inp.placeholder=ph;inp.setAttribute('aria-label',ph);form.append(inp,go);dg.append(head,log,nav,form,el('small','',note));const dock=document.querySelector('.dock');if(dock&&!dock.classList.contains('smart-dock')&&matchMedia('(max-width:759px)').matches){b.classList.add('indock');dock.append(b);document.body.append(dg)}else document.body.append(b,dg);
const hist=[];let busy=false;const say=(t,me)=>{const p=el('p',me?'me':'',t);p.dir='auto';log.append(p);log.scrollTop=log.scrollHeight;return p};
say(hello);const cw=el('div','chips');for(const c of chips){const k=el('button','',c);k.type='button';k.onclick=()=>ask(c);cw.append(k)}log.append(cw);
async function ask(q){q=q.trim();if(!q||busy)return;busy=true;cw.remove();say(q,true);inp.value='';hist.push({role:'user',content:q});const w=say('…');
try{const r=await fetch('/api/chat',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({lang,messages:hist.slice(-6)})});const j=await r.json();
if(!r.ok)throw j;w.textContent=j.reply;hist.push({role:'assistant',content:j.reply})}catch(e){w.textContent=e?.error==='rate'?rate:fail;hist.pop()}
log.scrollTop=log.scrollHeight;busy=false}
form.onsubmit=e=>{e.preventDefault();ask(inp.value)};b.onclick=()=>{dg.showModal();inp.blur()};x.onclick=()=>dg.close();dg.onclick=e=>{if(e.target===dg)dg.close()};
}).catch(()=>{});})();
