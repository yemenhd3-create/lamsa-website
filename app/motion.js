(()=>{const still=matchMedia('(prefers-reduced-motion: reduce)').matches,has='IntersectionObserver' in window;
// scroll story: the step being read lights up, the others fade, the picture cross-fades
const story=document.querySelector('.story2');
if(story&&has){story.classList.add('live');const li=[...story.querySelectorAll('li')],sc=[...story.querySelectorAll('.scene')],n=story.querySelector('.scount em');
 const set=i=>{li.forEach((e,k)=>e.classList.toggle('on',k===i));sc.forEach((e,k)=>e.classList.toggle('on',k===i));n.textContent=String(i+1).padStart(2,'0')};
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)set(li.indexOf(e.target))}),{rootMargin:'-55% 0px -35% 0px'});
 li.forEach((e,i)=>{io.observe(e);e.addEventListener('click',()=>set(i))});}
// gentle fade-in for blocks below the first screen; nothing is hidden without this script
// pause the stage circle while it is off screen
const ring=document.querySelector('.cycle');if(ring&&has)new IntersectionObserver(es=>{const on=es[es.length-1].isIntersecting;ring.classList.toggle('idle',!on)}).observe(ring);
if(still||!has)return;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting||e.boundingClientRect.top<0){e.target.classList.add('in');io.unobserve(e.target)}}));
document.querySelectorAll('main section:not(.hero)>:is(h1,h2,h3,p,.icon-box,.kick,.try,.pick-panel,.cmp,.ofrm,.row),.real>a,.acc details,.olist li,.cases>article,.fwrap>div').forEach(e=>{
 if(e.getBoundingClientRect().top>innerHeight*.92){e.classList.add('rv');io.observe(e)}});
})();
