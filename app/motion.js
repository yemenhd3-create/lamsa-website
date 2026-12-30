(()=>{const still=matchMedia('(prefers-reduced-motion: reduce)').matches,has='IntersectionObserver' in window;
// bottom form: a WhatsApp message built from what the visitor typed and chose
const f=document.querySelector('.order2 form');
if(f){const a=f.querySelector('#waNow');const upd=()=>{const s=f.service,label=s.value?s.options[s.selectedIndex].text:'';
 const picks=[...document.querySelectorAll('.pick [aria-pressed=true]')].map(b=>b.textContent);
 const t=[JSON.parse(f.dataset.msg).hi.split(/[،,，]/)[0],f.elements.name.value,f.business.value,label,...picks,f.details.value].filter(Boolean).join('\n');
 a.href='https://wa.me/967770976559?text='+encodeURIComponent(t)};
 f.addEventListener('input',upd);a.addEventListener('click',upd);upd();}
// scroll story: the step being read lights up, the others fade, the picture cross-fades
const story=document.querySelector('.story2');
if(story&&has){story.classList.add('live');const li=[...story.querySelectorAll('li')],sc=[...story.querySelectorAll('.scene')],n=story.querySelector('.scount em');
 const set=i=>{li.forEach((e,k)=>e.classList.toggle('on',k===i));sc.forEach((e,k)=>e.classList.toggle('on',k===i));n.textContent=String(i+1).padStart(2,'0')};
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)set(li.indexOf(e.target))}),{rootMargin:'-55% 0px -35% 0px'});
 li.forEach((e,i)=>{io.observe(e);e.addEventListener('click',()=>set(i))});}
// gentle fade-in for blocks below the first screen; nothing is hidden without this script
// keep the floating assistant button off the stage circle while it is on screen
const ring=document.querySelector('.cycle');if(ring&&has)new IntersectionObserver(es=>{const on=es[es.length-1].isIntersecting;document.body.classList.toggle('atcycle',on);ring.classList.toggle('idle',!on)}).observe(ring);
if(still||!has)return;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting||e.boundingClientRect.top<0){e.target.classList.add('in');io.unobserve(e.target)}}));
document.querySelectorAll('main section:not(.hero)>:is(h1,h2,h3,p,.icon-box,.kick,.try,.pick-panel,.cmp,.ofrm,.row),.real>a,.acc details,.olist li,.cases>article,.fwrap>div').forEach(e=>{
 if(e.getBoundingClientRect().top>innerHeight*.92){e.classList.add('rv');io.observe(e)}});
})();
