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
// icons move only while they are on screen
if('IntersectionObserver'in window){const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('m3on',e.isIntersecting)));document.querySelectorAll('img.m3').forEach(i=>io.observe(i))}
})();
