# additions on top of the approved pages: three more works, location line, YouTube link, honest privacy line
import re
NEW={ # lang: (clothing label, paint label, realty label, location, youtube, filter chips, privacy player note, close, open on youtube)
'ar':('محل ملابس · حملة سابقة','طلاء · حملة سابقة','عقارات · حملة سابقة','التربة، تعز، اليمن · ونخدم عن بُعد','يوتيوب',('الكل','ملابس','مطاعم وحلويات','مجالات أخرى'),'عند تشغيل إعلان داخل الموقع يُحمَّل المشغّل من يوتيوب وتنطبق سياسته.','إغلاق','فتح في يوتيوب'),
'en':('Clothing shop · Past campaign','Paint · Past campaign','Real estate · Past campaign','Al Turbah, Taiz, Yemen · Working remotely too','YouTube',('All','Clothing','Food & sweets','Other'),'Playing an ad on this site loads the YouTube player, and YouTube’s policy applies.','Close','Open on YouTube'),
'zh':('服装店 · 往期活动','涂料 · 往期活动','房地产 · 往期活动','也门塔伊兹省图尔巴 · 支持远程服务','YouTube',('全部','服装','餐饮甜品','其他'),'在本网站播放广告时会加载 YouTube 播放器，并适用 YouTube 的政策。','关闭','在 YouTube 打开'),
'tr':('Giyim mağazası · Geçmiş kampanya','Boya · Geçmiş kampanya','Emlak · Geçmiş kampanya','Al Turbah, Taiz, Yemen · Uzaktan da hizmet veriyoruz','YouTube',('Tümü','Giyim','Yemek ve tatlı','Diğer'),'Sitede bir reklam oynattığınızda YouTube oynatıcısı yüklenir ve YouTube politikası geçerli olur.','Kapat','YouTube’da aç'),
'es':('Tienda de ropa · Campaña anterior','Pintura · Campaña anterior','Inmobiliaria · Campaña anterior','Al Turbah, Taiz, Yemen · También a distancia','YouTube',('Todo','Ropa','Comida y dulces','Otros'),'Al reproducir un anuncio en el sitio se carga el reproductor de YouTube y se aplica su política.','Cerrar','Abrir en YouTube')}
YT='https://www.youtube.com/@lamsa-agency'
def work(cls,vid,short,img,name,label,cat,glyph):
    u=f'https://www.youtube.com/shorts/{vid}' if short else f'https://www.youtube.com/watch?v={vid}'
    return (f'<a class="{cls}" data-cat="{cat}" href="{u}" target="_blank" rel="noopener"><span class="shot"><img data-a="{img}" alt="{name}" loading="lazy">{glyph}</span></span><b lang="ar" dir="rtl">{name}</b><small>{label}</small></a>')
def apply(key,lang,body):
    if key.startswith('portfolio'): return body
    c,paint,realty,loc,yt,chips,note,close,openyt=NEW[lang]
    def grid(m):
        g=m.group(0)
        glyph=re.search(r'<span class="rplay">.*?</svg>',g,re.S).group(0)
        def cat(a):
            a=a.group(0); k='food' if ('w-shaibani' in a or 'w-rasheed' in a) else 'clothes'
            return a.replace('<a class=',f'<a data-cat="{k}" class=',1)
        g=re.sub(r'<a class="(?:port|land)".*?</a>',cat,g,flags=re.S)
        i=g.index('class="land"'); i=g.rindex('<a ',0,i)
        g=g[:i]+work('land','8I9XNqJkTIE',True,'w-shein.webp','شي إن التربة',c,'clothes',glyph)+g[i:]
        return g[:-6]+work('land','PFkHuGSu7qI',False,'w-silk.webp','طلاء SILK M.M',paint,'other',glyph)+work('land','QTKJj1tm7YA',False,'w-22may.webp','مكتب 22 مايو للعقارات',realty,'other',glyph)+'</div>'
    body,n=re.subn(r'<div class="real">.*?</a></div>',grid,body,flags=re.S)
    if n and key=='work':
        bar='<div class="wfilter" role="group">'+''.join(f'<button type="button" data-f="{f}" aria-pressed="{"true" if f=="all" else "false"}">{t}</button>' for f,t in zip(('all','clothes','food','other'),chips))+'</div>'
        body=body.replace('<div class="real">',bar+'<div class="real">',1)
    body=re.sub(r'(<a [^>]*href="https://www\.facebook\.com/61552070271795"[^>]*>[^<]*</a>)(</p>)',rf'\1 · <a class="more" href="{YT}" target="_blank" rel="noopener">{yt}</a>\2<p class="where">{loc}</p>',body)
    body=re.sub(r'(<dd><a class="more" href="https://www\.facebook[^>]*>[^<]*</a></dd>)',rf'\1<dt>{yt}</dt><dd><a class="more" href="{YT}" target="_blank" rel="noopener">@lamsa-agency</a></dd>',body)
    k=0
    body,k=re.subn(r'(id="privacy"><details><summary>[^<]*</summary><p[^>]*>[^<]*)(</p>)',lambda m:m[1]+' '+note+m[2],body)
    if key=='privacy':
        body,k=re.subn(r'(<p[^>]*>[^<]*ملفات تعريف[^<]*)(</p>)',lambda m:m[1]+' '+note+m[2],body)
        assert k==1,'privacy page'
    if key.startswith('lang/'): assert k==1,key
    body=body.replace('data-labels="player"','')
    return body+f'<dialog class="player" data-close="{close}" data-open="{openyt}"></dialog>'
CSS='''
.where{margin-top:4px;font-size:14px}
.ask .preview,.pick .preview{white-space:pre-line}
.wfilter{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 16px}
.wfilter button{min-height:44px;padding:6px 16px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--ink);font:inherit;font-size:14px;cursor:pointer}
.wfilter button[aria-pressed=true]{background:var(--acc);border-color:var(--acc);color:var(--on);font-weight:700}
.real>[hidden]{display:none!important}
dialog.player{margin:auto;border:1px solid var(--line);border-radius:18px;background:var(--card);color:var(--ink);padding:12px;width:min(92vw,880px);max-height:94vh}
dialog.player.tall{width:min(92vw,calc((94vh - 96px)*9/16 + 24px))}
dialog.player::backdrop{background:rgba(0,0,0,.85)}
dialog.player iframe{display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:10px;background:#000}
dialog.player.tall iframe{aspect-ratio:9/16}
dialog.player p{display:flex;justify-content:space-between;align-items:center;margin:8px 0 0;gap:12px}
dialog.player button,dialog.player a{min-height:44px;display:inline-flex;align-items:center;color:var(--ink);background:none;border:0;font:inherit;cursor:pointer;text-decoration:underline}
'''
JS='''
(()=>{const d=document.querySelector('dialog.player');
document.addEventListener('click',e=>{const f=e.target.closest('.wfilter button');if(f){f.parentNode.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b===f));document.querySelectorAll('.real>[data-cat]').forEach(a=>a.hidden=f.dataset.f!=='all'&&a.dataset.cat!==f.dataset.f);return;}
const a=e.target.closest('.real>a[href*="youtube.com/"]');if(!a||!d?.showModal||e.ctrlKey||e.metaKey)return;e.preventDefault();
const u=new URL(a.href),short=u.pathname.startsWith('/shorts/'),id=short?u.pathname.split('/')[2]:u.searchParams.get('v');
d.classList.toggle('tall',short);d.innerHTML='<iframe allow="autoplay; encrypted-media; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe><p><button type="button"></button><a target="_blank" rel="noopener"></a></p>';
const fr=d.querySelector('iframe');fr.title=a.querySelector('b').textContent;fr.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0';
d.querySelector('button').textContent=d.dataset.close;const l=d.querySelector('p a');l.textContent=d.dataset.open;l.href=a.href;
d.querySelector('button').onclick=()=>d.close();d.showModal();});
d?.addEventListener('click',e=>{if(e.target===d)d.close();});d?.addEventListener('close',()=>d.innerHTML='');})();
'''
