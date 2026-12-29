import m0 from './media/dress-ad.webp';
import m1 from './media/dress-raw.webp';
import m2 from './media/logo-light.webp';
import m3 from './media/perfume-raw.webp';
import m4 from './media/perfume.webp';
import m5 from './media/v-coffee.jpg';
import m6 from './media/v-coffee.mp4';
import m7 from './media/v-perfume.jpg';
import m8 from './media/v-perfume.mp4';
import m9 from './media/w-aqal-winter.webp';
import m10 from './media/w-arafat-ad.mp3';
import m11 from './media/w-arafat-men.webp';
import m12 from './media/w-arafat-sea.webp';
import m13 from './media/w-king-soon.webp';
import m14 from './media/w-monaseb.webp';
import m15 from './media/w-rasheed.webp';
import m16 from './media/w-shaibani.webp';
import m17 from './media/w-trend.webp';
export function start(){document.documentElement.classList.add("file-embed");
(()=>{
 const state={};
 let retireMotion=()=>{};
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 function bindMotion(){
  retireMotion();
  let observers=[],clean=[];
  const hero=document.querySelector('.agency-home .hero'),dock=document.querySelector('.home-dock');
  const animated=[];
  const motionOK=()=>!reduced.matches&&!navigator.connection?.saveData&&!(navigator.deviceMemory&&navigator.deviceMemory<=1);
  const animate=(el,frames,options)=>{
   if(!motionOK()||!el.animate)return;
   const a=el.animate(frames,{duration:540,easing:'cubic-bezier(.22,1,.36,1)',fill:'backwards',...options});
   animated.push(a);
  };
  const io=(fn,options)=>{if(!('IntersectionObserver' in window))return;const o=new IntersectionObserver(fn,options);observers.push(o);return o;};
  const watch=(node,type,fn,options)=>{node.addEventListener(type,fn,options);clean.push(()=>node.removeEventListener(type,fn,options));};
  retireMotion=()=>{observers.forEach(o=>o.disconnect());clean.forEach(f=>f());animated.forEach(a=>a.cancel());};
  watch(reduced,'change',()=>{if(reduced.matches){animated.forEach(a=>a.cancel());hero?.classList.remove('hero-enter');}});
  if(hero&&motionOK()){
   hero.classList.add('hero-enter');
   watch(hero,'animationend',e=>{if(e.animationName==='shimmer-sweep')hero.classList.remove('hero-enter');});
  }
  if(hero&&dock&&!document.documentElement.classList.contains('file-embed')&&'IntersectionObserver' in window){
   dock.classList.add('smart-dock');
   const update=()=>{
    const shown=hero.getBoundingClientRect().bottom<=0;
    dock.classList.toggle('past-hero',shown);dock.inert=!shown;
   };
   update();io(update,{threshold:0})?.observe(hero);
  }
  const hintSeen=new WeakSet();
  document.querySelectorAll('.try').forEach(f=>{
   const o=io(entries=>entries.forEach(e=>{
    if(!e.isIntersecting)return;
    const area=e.target;if(hintSeen.has(f))return;
    hintSeen.add(f);o.disconnect();
    if(area.contains(document.activeElement)||!motionOK())return;
    animate(area.querySelector('.grip'),[{transform:'translateX(0)'},{transform:'translateX(15px)',offset:.29},{transform:'translateX(-15px)',offset:.66},{transform:'translateX(0)'}],{duration:820,delay:110,fill:'none'});
   }),{threshold:.36});
   f.querySelectorAll('.cmp').forEach(n=>o?.observe(n));
  });
  if(motionOK()){
   const pending=new WeakMap();
   const reveal=io(entries=>{
    const batches=new Map();
    for(const e of entries){
     if(!e.isIntersecting||e.intersectionRect.width<e.boundingClientRect.width*.42||e.intersectionRect.height<e.boundingClientRect.height*.06)continue;
     const group=e.target.parentElement;
     if(!batches.has(group))batches.set(group,[]);batches.get(group).push(e.target);reveal.unobserve(e.target);
    }
    for(const [group,items] of batches){
     items.sort((a,b)=>[...group.children].indexOf(a)-[...group.children].indexOf(b));
     const now=performance.now(),prev=pending.get(group)||0;
     for(const [i,n] of items.entries()){
      const delay=Math.min(600,Math.max(0,prev-now)+i*120);
      animate(n,[{opacity:0,transform:'translateY(30px)'},{opacity:1,transform:'none'}],{delay});
      if(n.closest('.cards')){
       const image=n.querySelector('img');if(image)animate(image,[{transform:'scale(1.08)'},{transform:'scale(1)'}],{delay,duration:660});
      }
     }
     pending.set(group,now+Math.min(600,Math.max(0,prev-now)+items.length*120));
    }
   },{rootMargin:'0px 0px -15% 0px',threshold:[0,.08,.2,.4,.65]});
   document.querySelectorAll('.tiles>.tile,.reel>figure,.cards>figure').forEach(el=>reveal?.observe(el));
   const progress=io(entries=>entries.forEach(e=>{
    const n=e.target;if(!e.isIntersecting)return;
    const height=e.boundingClientRect.height;
    const current=Math.max(Number(n.dataset.lineProgress||0),Math.min(1,e.intersectionRect.height/Math.max(1,height)*1.4));
    n.dataset.lineProgress=current;n.style.setProperty('--line-fill',current);n.classList.add('is-lit');
   }),{threshold:[0,.15,.3,.45,.6,.72,1],rootMargin:'0px 0px -15% 0px'});
   document.querySelectorAll('.thread>li').forEach(li=>progress?.observe(li));
  }

 }

 window.closeMenus=()=>document.querySelectorAll('.menu[open]').forEach(m=>m.open=false);
 window.bind=()=>{
  const link=(f,text)=>'https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(text);
  const field=(k,v)=>v?k+': '+v:'';
  const lang=document.documentElement.lang;
  const sel=state[lang]??={};
  const pick=document.querySelector('.agency-home .pick');
  const form=document.querySelector('.agency-home .ask');
  const value=(f,n)=>f.querySelector('[name='+n+']')?.value.trim()||'';
  const compose=(f,extra=[])=>[f.dataset.hello, ...extra, field(f.dataset.products,sel.g),field(f.dataset.service,sel.n)].filter(Boolean).join('\n');
  const refresh=()=>{
   if(!pick)return;
   const preview=pick.querySelector('.preview');
   if(sel.g||sel.n){preview.textContent=compose(pick);preview.classList.add('on');}
   document.querySelectorAll('.pick-aware').forEach(a=>{
    if(form?.contains(a)){
     const text=[form.dataset.hello,field(form.dataset.shop,value(form,'shop')),field(form.dataset.products,value(form,'goods')||sel.g),field(form.dataset.city,value(form,'city')),field(form.dataset.service,sel.n),value(form,'msg')].filter(Boolean).join('\n');
     a.href=link(form,text);
    }else a.href=link(pick,compose(pick));
   });
  };
  document.querySelectorAll('video[autoplay]').forEach(v=>{v.muted=true;if(!matchMedia('(prefers-reduced-motion: reduce)').matches)v.play().catch(()=>{});else{v.removeAttribute('autoplay');v.pause();v.controls=true;}});
  document.querySelectorAll('.try').forEach(f=>f.querySelector('.swap').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
   f.querySelectorAll('.swap button').forEach(x=>x.setAttribute('aria-pressed',x===b));f.querySelectorAll('.pane').forEach((p,i)=>p.hidden=i!==+b.dataset.i);}));
  if(pick){
   pick.querySelectorAll('.chips button').forEach(b=>b.setAttribute('aria-pressed',b.textContent===sel[b.parentNode.dataset.k]));
   pick.addEventListener('click',e=>{const b=e.target.closest('.chips button');if(!b)return;const g=b.parentNode;g.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));sel[g.dataset.k]=b.textContent;refresh();});
   form?.addEventListener('input',refresh);refresh();
  }
  document.querySelectorAll('.cmp input').forEach(i=>i.addEventListener('input',()=>i.parentNode.style.setProperty('--x',i.value+'%')));
  document.querySelectorAll('.ask:not(.agency-home .ask)').forEach(f=>{
   const update=()=>{const text=[f.dataset.hello,field(f.dataset.products,value(f,'goods')),field(f.dataset.city,value(f,'city')),value(f,'msg')].filter(Boolean).join('\n');f.querySelector('.send').href=link(f,text);};
   f.addEventListener('input',update);update();
  });
  bindMotion();
 };
 document.addEventListener('pointerdown',e=>{
  if(e.pointerType==='mouse'||reduced.matches||navigator.connection?.saveData)return;
  const t=e.target.closest('.tile,.cards>figure');if(!t)return;t.classList.add('touched');const s=t.closest('section');s?.classList.add('section-touch');setTimeout(()=>{t.classList.remove('touched');s?.classList.remove('section-touch');},380);
 },{passive:true});
 document.addEventListener('click',e=>{if(e.target.closest('a[href$="#pick"]')){const p=document.querySelector('#pick .pick-panel');if(p)p.open=true;}const m=document.querySelector('.menu[open]');if(m&&!m.contains(e.target))m.open=false;});
 ['contextmenu','dragstart'].forEach(t=>document.addEventListener(t,e=>{if(e.target.closest('img,video,audio'))e.preventDefault();}));
 window.bind();
})();

const A={"dress-ad.webp":m0,"dress-raw.webp":m1,"logo-light.webp":m2,"perfume-raw.webp":m3,"perfume.webp":m4,"v-coffee.jpg":m5,"v-coffee.mp4":m6,"v-perfume.jpg":m7,"v-perfume.mp4":m8,"w-aqal-winter.webp":m9,"w-arafat-ad.mp3":m10,"w-arafat-men.webp":m11,"w-arafat-sea.webp":m12,"w-king-soon.webp":m13,"w-monaseb.webp":m14,"w-rasheed.webp":m15,"w-shaibani.webp":m16,"w-trend.webp":m17},app=document.getElementById('app');let cur='index';
function show(key,hash){const t=document.querySelector('template[data-p="'+key+'"]');if(!t)return;cur=key;app.replaceChildren(t.content.cloneNode(true));
 document.documentElement.lang=t.dataset.lang;document.documentElement.dir=t.dataset.dir;app.closest("[dir]")?.setAttribute("dir",t.dataset.dir);app.querySelectorAll('[data-a]').forEach(i=>i.src=A[i.dataset.a]);app.querySelectorAll('[data-poster]').forEach(i=>i.poster=A[i.dataset.poster]);window.bind();
 const e=hash&&document.getElementById(hash);if(e){if(e.id==='pick')e.querySelector('details').open=true;e.scrollIntoView();}else if(hash!==null){app.scrollIntoView({behavior:'instant'});scrollTo({top:0,behavior:'instant'});}}
addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a)return;const h=a.getAttribute('href');if(h.startsWith('https:'))return;e.preventDefault();
 if(h.startsWith('#')){window.closeMenus();const target=document.getElementById(h.slice(1));if(target?.matches('#privacy,#pick'))target.querySelector('details').open=true;target?.scrollIntoView();return;}
 const [p,id]=h.split('#');show(new URL(p,'http://x/'+cur).pathname.slice(1).replace('.html',''),id||'');});
show('index',null);
}
