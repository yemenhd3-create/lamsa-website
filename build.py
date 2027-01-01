import re,shutil,os,html,sys,json
import extra
from PIL import Image
SRC=os.environ.get('SRC','src'); BASE=os.environ.get('BASE','https://lamsa-ads.pages.dev')
h=open('templates.html').read(); out='dist'
shutil.rmtree(out,ignore_errors=True); os.makedirs(out+'/media')
shutil.copytree(SRC+'/fonts',out+'/fonts')
for f in os.listdir(SRC+'/media'):
    if f.startswith('w-') and f.endswith('.webp'): continue  # old client designs stay out of the site
    shutil.copy(f'{SRC}/media/{f}',f'{out}/media/{f}')
css=open(SRC+'/site.css').read()+'''
/* standalone site: keep the fixed dock clear of the footer, and keep long labels whole */
@media(max-width:759px){body:has(.dock){padding-bottom:calc(84px + env(safe-area-inset-bottom))}
.dock .btn{overflow-wrap:normal;text-align:center;justify-content:center;font-size:14px}.dock .btn:not(.wa){flex:0 1 auto;max-width:40%}.dock .btn.wa{flex:1 1 0}}
'''
open(out+'/site.css','w').write(css+extra.CSS)
js=open(SRC+'/site.js').read()
a=js.index('(()=>{'); b=js.index('window.bind();\n})();')+len('window.bind();\n})();')
js=js[a:b]+'''
(()=>{const openFor=id=>{const t=id?document.getElementById(id):null;if(t?.matches('#privacy,#pick')){const d=t.querySelector('details');if(d)d.open=true;}return t;};
addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a){window.closeMenus();openFor(a.getAttribute('href').slice(1));}});
const boot=()=>{const t=openFor(location.hash.slice(1));if(t)t.scrollIntoView();};boot();addEventListener('hashchange',boot);})();
'''
open(out+'/site.js','w').write(js+extra.JS)
# icons and share card from the approved logo
logo=Image.open(SRC+'/media/logo-light.webp').convert('RGBA'); bg=(12,10,9,255)
def card(w,hh,frac,path):
    c=Image.new('RGBA',(w,hh),bg); lw=int(w*frac); lh=int(logo.height*lw/logo.width)
    c.alpha_composite(logo.resize((lw,lh),Image.LANCZOS),((w-lw)//2,(hh-lh)//2)); c.convert('RGB').save(path)
card(1200,630,.55,out+'/og.png'); card(180,180,.86,out+'/icon.png')
def text(s): return html.unescape(re.sub(r'<[^>]+>','',s)).strip()
pages=re.findall(r'<template data-p="([^"]+)" data-lang="(\w+)" data-dir="(\w+)">(.*?)</template>',h,re.S)
titles={'index':'لمسة | وكالة تسويق محلية برؤية عالمية','work':'أعمالنا | لمسة','services':'خدماتنا | لمسة','about':'من نحن | لمسة','contact':'تواصل معنا | لمسة','privacy':'الخصوصية | لمسة','portfolio/index':'Marwan Ahmed | Portfolio','portfolio/zh':'Marwan Ahmed | 作品集','lang/en':'Lamsa | Local marketing agency','lang/zh':'Lamsa | 营销机构','lang/tr':'Lamsa | Yerel pazarlama ajansı','lang/es':'Lamsa | Agencia de marketing local'}
desc={'ar':'خطة تناسب بضاعتك، وإعلان يلفت زبونك. لمسة، وكالة تسويق محلية برؤية عالمية.','en':'Lamsa, a local marketing agency with a global vision: designs, video, voice ads and publishing plans.','zh':'Lamsa，立足本地的营销机构，放眼全球。','tr':'Lamsa, küresel vizyonlu yerel pazarlama ajansı.','es':'Lamsa, agencia de marketing local con visión global.'}
urls=[]
for key,lang,dr,body in pages:
    p='../' if '/' in key else ''
    # the pill repeated the header line word for word
    body,n=re.subn(r'<p class="pill">[^<]*</p>','',body)
    body=extra.apply(key,lang,body)
    body=re.sub(r'data-a="([^"]+)"',lambda m:f'src="{p}media/{m[1]}"',body)
    body=re.sub(r'data-poster="([^"]+)"',lambda m:f'poster="{p}media/{m[1]}"',body)
    path='' if key=='index' else ('portfolio/' if key=='portfolio/index' else key)
    url=f'{BASE}/{path}'; urls.append(url)
    t=html.escape(titles[key]); d=html.escape(desc[lang])
    ld=json.dumps({"@context":"https://schema.org","@type":"ProfessionalService","name":"لمسة","alternateName":"Lamsa","url":BASE+"/","image":BASE+"/og.png","logo":BASE+"/icon.png","address":{"@type":"PostalAddress","addressLocality":"التربة","addressRegion":"تعز","addressCountry":"YE"},"sameAs":["https://www.facebook.com/61552070271795","https://www.youtube.com/channel/UCCo4e9QV91vd6UV74Gv-HIg"]},ensure_ascii=False)
    doc=f'''<!doctype html>
<html lang="{lang}" dir="{dr}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="#f5efe6">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}icon.png">
<link rel="apple-touch-icon" href="{p}icon.png">
<link rel="stylesheet" href="{p}site.css">
<link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div id="app">{body}</div>
<script src="{p}site.js"></script>
</body>
</html>
'''
    fn=f'{out}/{key}.html'; os.makedirs(os.path.dirname(fn),exist_ok=True); open(fn,'w').write(doc)
    print(key,lang,'pill removed:',n)
shutil.copy(out+'/index.html',out+'/404.html')
s=open(out+'/404.html').read()
for x in ['site.css','site.js','icon.png','media/','index.html','work.html','services.html','about.html','contact.html','privacy.html','lang/','portfolio/']:
    s=s.replace(f'href="{x}',f'href="/{x}').replace(f'src="{x}',f'src="/{x}').replace(f'poster="{x}',f'poster="/{x}')
open(out+'/404.html','w').write(s)
open(out+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
open(out+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc></url>' for u in urls)+'</urlset>\n')

card(192,192,.86,out+'/icon-192.png'); card(512,512,.8,out+'/icon-512.png')
json.dump({"name":"لمسة","short_name":"لمسة","start_url":"/","display":"standalone","background_color":"#f5efe6","theme_color":"#f5efe6","dir":"rtl","lang":"ar","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}]},open(out+'/site.webmanifest','w'),ensure_ascii=False)

import sys; sys.path.insert(0,'app'); import app_build; app_build.run(out)

# a real "page not found" page: today's header, footer and dock around a short message
h=open(out+'/about.html').read()
body=('<section class="nf"><p class="kick">404</p><h1>الصفحة غير موجودة</h1>'
      '<p>الرابط الذي فتحته غير موجود أو تغيّر.</p><p dir="ltr" lang="en">Page not found.</p>'
      '<div class="row"><a class="btn" href="/">الرئيسية</a><a class="btn line" href="/work.html">أعمالنا</a></div></section>')
h,n=re.subn(r'(<main>).*(</main>)',lambda m:m[1]+body+m[2],h,count=1,flags=re.S) if '<section class="vision"' in h else (h,0)
assert n==1
about=open(out+'/about.html').read()
head=about[about.index('<main>')+6:about.index('<section')]
foot=about[about.index('</main>'):]
if '<footer' in about[about.index('<main>'):about.index('</main>')]:
    foot=about[about.index('<footer'):]; foot='</main>'+foot if '</main>' not in foot else foot
top=about[:about.index('<main>')+6]
h=top+head+body+foot
h=h.replace('<head>','<head>\n<base href="/">\n<meta name="robots" content="noindex">',1)
h=re.sub(r'<title[^>]*>.*?</title>','<title>الصفحة غير موجودة | لمسة</title>',h,count=1)
h=re.sub(r'<link rel="canonical"[^>]*>\n?','',h)
h=h.replace('<a href="/about.html" hreflang="ar"','<a href="/" hreflang="ar"').replace(' aria-current=page','').replace('/lang/about-','/lang/').replace('lang/about-','lang/')
open(out+'/404.html','w').write(h)

import v10; v10.run(out)
import v11; v11.run(out)

# how search engines show the site: favicon (48px multiples), site name and publisher
from PIL import Image
Image.open(out+'/icon-192.png').save(out+'/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
_icons=('<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">\n'
        '<link rel="apple-touch-icon" sizes="180x180" href="/icon.png">\n<meta property="og:site_name" content="لمسة">')
import glob
for _p in glob.glob(out+'/**/*.html',recursive=True):
    if _p.endswith('admin.html'): continue
    _h=open(_p).read()
    _h=re.sub(r'<link rel="?(?:icon|apple-touch-icon)"?[^>]*>\n?','',_h)
    open(_p,'w').write(_h.replace('</head>',_icons+'\n</head>',1))
_ld={"@context":"https://schema.org","@graph":[
    {"@type":"Organization","@id":BASE+"/#org","name":"لمسة","alternateName":"Lamsa","url":BASE+"/","logo":BASE+"/icon-512.png"},
    {"@type":"WebSite","@id":BASE+"/#site","name":"لمسة","alternateName":"Lamsa","url":BASE+"/","publisher":{"@id":BASE+"/#org"}}]}
_p=out+'/index.html'; _h=open(_p).read()
# home snippet: Marwan's approved wording; the hero banner is kept out of snippets so Google takes it
_d='من نحن؟ لمسة وكالة تسويق، نقدم جميع خدمات الإعلانات بمختلف أنواعها للأفراد والشركات والمؤسسات. تواصل معنا الآن'
_h,_n=re.subn(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"(?: data-t="[^"]*")?',lambda m:m[1]+_d+'"',_h); assert _n==2
_h,_n=re.subn(r'<div class="bnr"',r'<div data-nosnippet class="bnr"',_h); assert _n==1
# trial hashtag line at the bottom of the home page, never part of the snippet
_h,_n=re.subn(r'<p class="fend">',lambda m:'<p class="fend"><span data-nosnippet>#لمسة #وكالة_تسويق #تصميم_إعلانات</span></p>'+m[0],_h); assert _n==1
open(_p,'w').write(_h.replace('</head>','<script type="application/ld+json">'+json.dumps(_ld,ensure_ascii=False)+'</script>\n</head>',1))

# Google Search Console ownership tag (public value, home page only); keep it or Google drops the verification
_p=out+'/index.html'; _h=open(_p).read()
open(_p,'w').write(_h.replace('<head>','<head>\n<meta name="google-site-verification" content="WXqYafFn6jo01YUhYEFLX3quid8J-mzBuUUAJGezHAg" />',1))

# Regional offers and the public email/channel controls.
import offers, contact_public
assert not os.environ.get('REQUIRE_LAMSA_OFFERS') or os.environ.get('LAMSA_OFFERS_DIR'), 'Missing regional offer inputs'
offers.run(out)
contact_public.run(out)

# Search results and link previews: each main Arabic and English page gets its own description.
_DESC={
 'work':('نماذج تصميم توضيحية من لمسة تبيّن أسلوبنا في إعلانات المتاجر والمناسبات.','Illustrative Lamsa design samples showing our style for store ads and occasions.'),
 'services':('خدمات لمسة: فيديو إعلاني، إعلان صوتي، تصاميم، خطة نشر ونصوص، بناء جمهور، نشر يومي، ومواقع وتطبيقات.','Lamsa services: promo video, voice ads, design, publishing plans and copy, audience building, daily posting, websites and apps.'),
 'about':('تعرّف على لمسة، وكالة تسويق محلية برؤية عالمية من التربة بتعز، تخدم عن بُعد.','Meet Lamsa, a local marketing agency with a global vision, based in At Turbah, Taiz, and working remotely.'),
 'contact':('تواصل مع لمسة بالبريد الإلكتروني أو نموذج الطلب، وتابع قناتنا.','Contact Lamsa by email or the request form, and follow our channel.'),
 'privacy':('سياسة الخصوصية في موقع لمسة: ما نجمعه، ولماذا، وكيف نتعامل معه.','Lamsa website privacy policy: what we collect, why, and how we handle it.'),
 'order':('اطلب خدمة من لمسة: أخبرنا بما تبيع وما تحتاج، وتعرف التكلفة قبل أي التزام.','Request a Lamsa service: tell us what you sell and what you need, and know the cost before you commit.'),
 'service-video':('فيديو إعلاني قصير لمتجرك ومناسباتك، من صور بضاعتك، مع لمسة.','Short promo videos for your store and occasions, made from your product photos, by Lamsa.'),
 'service-voice':('إعلان صوتي قصير يعرّف بمتجرك أو عرضك، للإذاعة وسماعات المحلات، من لمسة.','Short voice ads that introduce your store or offer, for radio and in-store speakers, by Lamsa.'),
 'service-design':('تصاميم للمناسبات والأعياد والشعارات والبنرات واللوحات الضوئية من لمسة.','Designs for occasions and holidays, logos, banners and light signs by Lamsa.'),
 'service-plan':('خطة نشر بتوقيت مناسب ونصوص تسويقية لصفحات نشاطك من لمسة.','A timed publishing plan and marketing copy for your business pages, by Lamsa.'),
 'service-audience':('بناء جمهور لنشاطك على واتساب وفيسبوك وتلجرام ويوتيوب مع لمسة.','Build your business audience on WhatsApp, Facebook, Telegram and YouTube with Lamsa.'),
 'service-daily':('نشر يومي وإدارة لصفحات التواصل حتى تبقى صفحاتك حاضرة.','Daily posting and social page management that keeps your pages active.'),
 'service-web':('مواقع وصفحات ويب وتطبيقات ومتاجر إلكترونية لنشاطك من لمسة.','Websites, web pages, apps and online stores for your business, by Lamsa.')}
for _n,(_a,_e) in _DESC.items():
    for _f,_d in ((_n,_a),(f'lang/{_n}-en',_e)):
        _p=f'{out}/{_f}.html'; _h=open(_p,encoding='utf-8').read()
        _h,_c=re.subn(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"(?: data-t="[^"]*")?',lambda m:m[1]+html.escape(_d)+'"',_h); assert _c==2,(_f,_c)
        open(_p,'w',encoding='utf-8').write(_h)
for _p in glob.glob(out+'/**/*.html',recursive=True):
    _h=open(_p,encoding='utf-8').read()
    _h=_h.replace('<meta property="og:site_name"','<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:site_name"',1)
    open(_p,'w',encoding='utf-8').write(_h)
# the tagline beside the logo was 10px on phones
open(out+'/v11.css','a',encoding='utf-8').write('\n@media(max-width:759px){header .logo span{font-size:12px!important;line-height:1.5}}\n')
