(()=>{fetch('/api/public').then(r=>r.ok?r.json():null).then(d=>{if(!d)return;
if(d.notice){const n=document.createElement('p');n.className='notice';n.dir='auto';n.textContent=d.notice;document.querySelector('header.top')?.after(n)}
const vid=a=>{const u=new URL(a.href);return u.searchParams.get('v')||u.pathname.split('/').pop()};
document.querySelectorAll('.real').forEach(g=>{const glyph=g.querySelector('.rplay');g.querySelectorAll(':scope>a').forEach(a=>{if(d.hidden.includes(vid(a)))a.remove()});
for(const w of d.works){if(d.hidden.includes(w.vid)||[...g.querySelectorAll(':scope>a')].some(x=>vid(x)===w.vid))continue;const a=document.createElement('a');a.className=w.short?'port':'land';a.dataset.cat=w.cat;a.href=w.short?'https://www.youtube.com/shorts/'+w.vid:'https://www.youtube.com/watch?v='+w.vid;a.target='_blank';a.rel='noopener';
const s=document.createElement('span');s.className='shot';const i=new Image();i.src='https://i.ytimg.com/vi/'+w.vid+'/hqdefault.jpg';i.alt=w.name;i.loading='lazy';s.append(i);if(glyph)s.append(glyph.cloneNode(true));
const b=document.createElement('b');b.textContent=w.name;b.lang='ar';b.dir='rtl';const sm=document.createElement('small');sm.textContent=w.label;a.append(s,b,sm);g.append(a)}
document.querySelector('.wfilter [aria-pressed=true]')?.click()});}).catch(()=>{});})();
