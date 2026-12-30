(()=>{
// service list: opens only on a tap of its button, never captures the page scroll
document.querySelectorAll('select[data-pick]').forEach(sel=>{
  const label=sel.closest('label'); if(!label)return;
  const box=document.createElement('div'); box.className='pk';
  const name=label.firstElementChild&&label.firstElementChild!==sel?label.firstElementChild:null;
  const btn=document.createElement('button'); btn.type='button'; btn.className='pkb'; btn.setAttribute('aria-expanded','false');
  const list=document.createElement('div'); list.className='pkl'; list.hidden=true;
  const open=v=>{list.hidden=!v;btn.setAttribute('aria-expanded',String(v))};
  const paint=()=>{const o=sel.options[sel.selectedIndex];btn.textContent=sel.value?o.text:sel.dataset.pick;[...list.children].forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.v===sel.value)))};
  [...sel.options].filter(o=>o.value).forEach(o=>{const b=document.createElement('button');b.type='button';b.dataset.v=o.value;b.textContent=o.text;
    b.addEventListener('click',()=>{sel.value=o.value;sel.dispatchEvent(new Event('input',{bubbles:true}));sel.dispatchEvent(new Event('change',{bubbles:true}));open(false);paint();btn.focus({preventScroll:true})});list.append(b)});
  btn.addEventListener('click',()=>open(list.hidden));
  // a <div> instead of the <label>, so touching the caption cannot open anything
  const wrap=document.createElement('div'); wrap.className=label.className; wrap.classList.add('pkw'); if(name){wrap.append(name);btn.setAttribute('aria-label',name.textContent)}
  box.append(sel,btn,list); wrap.append(box); label.replaceWith(wrap);
  sel.addEventListener('change',paint); sel.addEventListener('invalid',e=>{e.preventDefault();open(true);btn.scrollIntoView({block:'center'})});
  sel.form&&sel.form.addEventListener('reset',()=>setTimeout(paint)); paint();
});
// a link to something inside a closed section opens it first
const openFor=()=>{const t=location.hash.length>1&&document.getElementById(location.hash.slice(1));const d=t&&t.closest('details.fold');if(d){d.open=true;t.scrollIntoView()}};
addEventListener('hashchange',openFor);openFor();
// voices come from the control panel
const vb=document.querySelector('.voices');
if(vb)fetch('/api/public').then(r=>r.json()).then(d=>{if(!d.audios||!d.audios.length)return;const own=JSON.parse(vb.dataset.own),seed={'w-lamsa-ad.mp3':'صوت مروان','w-ai-male.mp3':'صوت رجل','w-ai-female.mp3':'صوت امرأة'};
  for(const a of d.audios){const f=(a.src||'').split('/').pop(),mine=/^صوت مروان( [١٢])?$/.exec(a.title),name=mine?own['w-lamsa-ad.mp3']+(mine[1]||''):a.title===seed[f]?own[f]:a.title;
    const p=document.createElement('p'),b=document.createElement('b'),au=document.createElement('audio');b.textContent=name;b.dir='auto';p.append(b);
    if(a.ai){const s=document.createElement('small');s.textContent=' · '+vb.dataset.ai;p.append(s)}
    au.controls=true;au.preload='none';au.setAttribute('controlslist','nodownload');au.setAttribute('aria-label',name);
    // relative to the page, like the other media
    au.src=a.src||'/api/audio/'+a.id+'?v='+a.v;au.addEventListener('play',()=>document.querySelectorAll('audio').forEach(x=>x!==au&&x.pause()));vb.append(p,au)}
  vb.closest('section').hidden=false;if(location.hash==='#audio')vb.scrollIntoView()}).catch(()=>{});
// a section's videos load and play only while it is open
document.querySelectorAll('details.fold').forEach(d=>d.addEventListener('toggle',()=>d.querySelectorAll('video[muted]').forEach(v=>{if(!d.open)return v.pause();v.muted=true;if(matchMedia('(prefers-reduced-motion: reduce)').matches)v.controls=true;else v.play().catch(()=>{})})));
// icons move only while they are on screen
if('IntersectionObserver'in window){const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('m3on',e.isIntersecting)));document.querySelectorAll('.m3').forEach(i=>io.observe(i))}
})();
