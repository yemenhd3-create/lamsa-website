(()=>{const L={ar:['اسألنا','مساعد لمسة','إغلاق','أهلاً! أنا المساعد الآلي في لمسة. اسألني عن خدماتنا وطريقة الطلب.',['ما خدماتكم؟','كم الأسعار؟','كيف أطلب؟'],'اكتب سؤالك','إرسال','اطلب خدمة','واتساب','رد آلي قد يخطئ. لا تكتب معلومات حساسة.','تعذر الرد الآن. راسلنا على واتساب.','أسئلة كثيرة. راسلنا على واتساب.'],
en:['Ask us','Lamsa assistant','Close','Hi! I am Lamsa’s automated assistant. Ask about our services or how to order.',['What do you offer?','How much is it?','How do I order?'],'Type your question','Send','Request a service','WhatsApp','Automated replies can be wrong. Do not share sensitive details.','I cannot reply right now. Message us on WhatsApp.','Too many questions. Message us on WhatsApp.'],
zh:['咨询','Lamsa 助手','关闭','您好！我是 Lamsa 的自动助手，欢迎咨询服务和下单方式。',['你们提供什么服务？','价格多少？','怎么下单？'],'输入您的问题','发送','提交需求','WhatsApp','自动回复可能有误，请勿填写敏感信息。','暂时无法回复，请用 WhatsApp 联系我们。','提问过多，请用 WhatsApp 联系我们。'],
tr:['Bize sorun','Lamsa asistanı','Kapat','Merhaba! Lamsa’nın otomatik asistanıyım. Hizmetlerimizi veya nasıl sipariş vereceğinizi sorun.',['Hangi hizmetler var?','Fiyatlar nedir?','Nasıl sipariş veririm?'],'Sorunuzu yazın','Gönder','Hizmet iste','WhatsApp','Otomatik yanıtlar hatalı olabilir. Hassas bilgi yazmayın.','Şu an yanıt veremiyorum. WhatsApp’tan yazın.','Çok fazla soru. WhatsApp’tan yazın.'],
es:['Pregúntanos','Asistente de Lamsa','Cerrar','¡Hola! Soy el asistente automático de Lamsa. Pregunta por los servicios o cómo pedir.',['¿Qué ofrecen?','¿Cuánto cuesta?','¿Cómo pido?'],'Escribe tu pregunta','Enviar','Pedir servicio','WhatsApp','Las respuestas automáticas pueden fallar. No compartas datos sensibles.','No puedo responder ahora. Escríbenos por WhatsApp.','Demasiadas preguntas. Escríbenos por WhatsApp.']};
const lang=L[document.documentElement.lang]?document.documentElement.lang:'ar',[open,title,close,hello,chips,ph,send,order,wa,note,fail,rate]=L[lang];
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
fetch('/api/public').then(r=>r.ok?r.json():null).then(d=>{if(!d?.assistant)return;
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
