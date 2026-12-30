# additions on top of the approved pages: three more works, location line, YouTube link, honest privacy line
import re
NEW={ # lang: (clothing label, paint label, realty label, location, youtube, filter chips, privacy player note, close, open on youtube)
'ar':('محل ملابس · حملة سابقة','طلاء · حملة سابقة','عقارات · حملة سابقة','التربة، تعز، اليمن · ونخدم عن بُعد','يوتيوب',('الكل','ملابس','مطاعم وحلويات','مجالات أخرى'),'عند تشغيل إعلان داخل الموقع يُحمَّل المشغّل من يوتيوب وتنطبق سياسته.','إغلاق','فتح في يوتيوب'),
'en':('Clothing shop · Past campaign','Paint · Past campaign','Real estate · Past campaign','Al Turbah, Taiz, Yemen · Working remotely too','YouTube',('All','Clothing','Food & sweets','Other'),'Playing an ad on this site loads the YouTube player, and YouTube’s policy applies.','Close','Open on YouTube'),
'zh':('服装店 · 往期活动','涂料 · 往期活动','房地产 · 往期活动','也门塔伊兹省图尔巴 · 支持远程服务','YouTube',('全部','服装','餐饮甜品','其他'),'在本网站播放广告时会加载 YouTube 播放器，并适用 YouTube 的政策。','关闭','在 YouTube 打开'),
'tr':('Giyim mağazası · Geçmiş kampanya','Boya · Geçmiş kampanya','Emlak · Geçmiş kampanya','Al Turbah, Taiz, Yemen · Uzaktan da hizmet veriyoruz','YouTube',('Tümü','Giyim','Yemek ve tatlı','Diğer'),'Sitede bir reklam oynattığınızda YouTube oynatıcısı yüklenir ve YouTube politikası geçerli olur.','Kapat','YouTube’da aç'),
'es':('Tienda de ropa · Campaña anterior','Pintura · Campaña anterior','Inmobiliaria · Campaña anterior','Al Turbah, Taiz, Yemen · También a distancia','YouTube',('Todo','Ropa','Comida y dulces','Otros'),'Al reproducir un anuncio en el sitio se carga el reproductor de YouTube y se aplica su política.','Cerrar','Abrir en YouTube')}
YT='https://www.youtube.com/channel/UCCo4e9QV91vd6UV74Gv-HIg'
# the gallery shows Lamsa's design samples, labelled as samples, never as client work
CATS=('clothes','clothes','other','food','food','food')
SAMPLES={ # lang: (six names, card label, heading, note, FAQ answer)
'ar':(('ملابس','عبايات','عطور','بُن','حلويات','مطعم'),'نموذج تصميم','نماذج تصميم','نماذج تصميم توضيحية، وليست أعمالاً لعملاء.','صور «نماذج التصميم» توضيحية، وليست أعمالاً لعملاء.'),
'en':(('Clothing','Abayas','Perfume','Coffee','Sweets','Restaurant'),'Design sample','Design samples','Illustrative design samples, not client work.','The “Design samples” images are illustrative, not client work.'),
'zh':(('服装','长袍','香水','咖啡','甜品','餐厅'),'设计样例','设计样例','仅为设计样例，并非客户作品。','“设计样例”中的图片仅作演示，并非客户作品。'),
'tr':(('Giyim','Ferace','Parfüm','Kahve','Tatlı','Restoran'),'Tasarım örneği','Tasarım örnekleri','Temsili tasarım örnekleridir, müşteri işi değildir.','“Tasarım örnekleri” görselleri temsilidir, müşteri işi değildir.'),
'es':(('Ropa','Abayas','Perfume','Café','Dulces','Restaurante'),'Muestra de diseño','Muestras de diseño','Muestras de diseño ilustrativas, no son trabajos de clientes.','Las imágenes de «Muestras de diseño» son ilustrativas, no trabajos de clientes.')}
OLDHEAD={'ar':('من شغلنا','اضغط لمشاهدة الإعلان.'),'en':('Our work','Tap to watch.'),'zh':('我们的作品','点击观看。'),'tr':('İşlerimiz','İzlemek için dokunun.'),'es':('Nuestro trabajo','Toque para ver.')}
FAQ={'ar':'أعمال «من شغلنا» حقيقية. وما كُتب عليه «نموذج توضيحي» ليس لعميل.','en':'“Our work” is real. Anything marked “Illustrative sample” is not a client’s.','zh':'“我们的作品”是真实案例。标有“演示样例”的并非客户作品。','tr':'“İşlerimiz” gerçektir. “Tanıtım örneği” yazanlar müşteriye ait değildir.','es':'«Nuestro trabajo» es real. Lo marcado como «Ejemplo ilustrativo» no es de ningún cliente.'}
def samples(key,lang,body):
    names,label,head,note,answer=SAMPLES[lang]
    grid='<div class="real">'+''.join(f'<a class="port sample" data-cat="{c}" href="/media/s-{i}.webp" target="_blank" rel="noopener"><span class="shot"><img data-a="s-{i}.webp" width="600" height="750" alt="{label}: {n}" loading="lazy"></span><b>{n}</b><small>{label}</small></a>' for i,(n,c) in enumerate(zip(names,CATS),1))+'</div>'
    body,g=re.subn(r'<div class="real">.*?</a></div>',lambda m:grid,body,flags=re.S)
    body=re.sub(r'(<div class="phone slides">)(?:<img[^>]*>)+',lambda m:m[1]+''.join(f'<img data-a="s-{i}.webp" width="600" height="750" alt="{label}: {names[i-1]}">' for i in (2,4,5)),body)
    k=[0]
    def other(m): k[0]+=1; return f'data-a="s-{(k[0]-1)%6+1}.webp" width="600" height="750"'
    body=re.sub(r'data-a="w-[^"]*\.webp"(?: width="\d+" height="\d+")?',other,body)
    t,p=OLDHEAD[lang]
    if key=='index' or key.startswith('lang/'):
        assert g==1,key
        for a,b in ((f'<h2>{t}</h2><p class="matrix-prose">{p}</p>',f'<h2>{head}</h2><p class="matrix-prose">{note}</p>'),(f'<p class="tagline">{t}</p>',f'<p class="tagline">{head}</p>'),(FAQ[lang],answer)):
            assert a in body,(key,a); body=body.replace(a,b)
    if key=='work':
        a=f'<p class="kick">أعمال حقيقية</p><h2>{t}</h2><p>{p}</p>'; assert g==1 and a in body,key
        body=body.replace(a,f'<p class="kick">معرض</p><h2>{head}</h2><p>{note}</p>')
    assert FAQ[lang] not in body,key
    return body
def work(cls,vid,short,img,name,label,cat,glyph):
    u=f'https://www.youtube.com/shorts/{vid}' if short else f'https://www.youtube.com/watch?v={vid}'
    return (f'<a class="{cls}" data-cat="{cat}" href="{u}" target="_blank" rel="noopener"><span class="shot"><img data-a="{img}" alt="{name}" loading="lazy">{glyph}</span></span><b lang="ar" dir="rtl">{name}</b><small>{label}</small></a>')
def apply(key,lang,body):
    if key.startswith('portfolio'): return body
    c,paint,realty,loc,yt,chips,note,close,openyt=NEW[lang]
    n=key=='work'
    body=samples(key,lang,body)
    if n and key=='work':
        bar='<div class="wfilter" role="group">'+''.join(f'<button type="button" data-f="{f}" aria-pressed="{"true" if f=="all" else "false"}">{t}</button>' for f,t in zip(('all','clothes','food','other'),chips))+'</div>'
        body=body.replace('<div class="real">',bar+'<div class="real">',1)
    body=re.sub(r'(<a [^>]*href="https://www\.facebook\.com/61552070271795"[^>]*>[^<]*</a>)(</p>)',rf'\1 · <a class="more" href="{YT}" target="_blank" rel="noopener">{yt}</a>\2<p class="where">{loc}</p>',body)
    body=re.sub(r'(<dd><a class="more" href="https://www\.facebook[^>]*>[^<]*</a></dd>)',rf'\1<dt>{yt}</dt><dd><a class="more" href="{YT}" target="_blank" rel="noopener">لمسة</a></dd>',body)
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
