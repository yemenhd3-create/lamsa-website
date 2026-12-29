import shutil,re
def run(out):
    sys.path.insert(0,'app'); import v7
    import glob
    for f in ['_worker.js','admin.html','admin.js','panel.css','order.js','live.js','chat.js','sw.js','motion.js','v7.css']: shutil.copy('app/'+f,out+'/'+f)
    nav_old='<a href="contact.html">تواصل</a>'
    ar=['index','work','services','about','contact','privacy','404']
    for k in ar:
        p=f'{out}/{k}.html'; h=open(p).read(); pre='/' if k=='404' else ''
        h=re.sub(r'(<a href="/?contact\.html"[^>]*>تواصل</a>)',rf'\1<a href="{pre}order.html">اطلب خدمة</a>',h)
        h=h.replace('</head>',f'<link rel="stylesheet" href="{pre}panel.css">\n</head>').replace('</body>','<script src="/live.js"></script>\n</body>')
        if k in ('services','contact'):
            h=h.replace('</main>',f'<p class="olink"><a class="go" href="order.html">أرسل طلبك من الموقع</a></p>\n</main>',1)
        if k=='privacy':
            h,n=re.subn(r'(<p[^>]*>ما تكتبه في النموذج)',r'<p>نموذج «اطلب خدمة» يحفظ اسمك ورقمك وتفاصيل طلبك لدى لمسة للرد عليك فقط، ويمكنك طلب حذفها بمراسلتنا على واتساب.</p>\1',h); assert n==1
            h=h.replace('<p>نموذج «اطلب خدمة»','<p>المساعد الذكي في الموقع يرد آلياً عبر خدمة Cloudflare للذكاء الاصطناعي. لا نحفظ المحادثة، فلا تكتب فيه معلومات حساسة.</p><p>نموذج «اطلب خدمة»')
            h=h.replace('ما تكتبه في النموذج لا يُحفظ في الموقع','أما ما تكتبه في «اختر طلبك» فلا يُحفظ في الموقع')
            h=h.replace('هذا الموقع لا يستخدم ملفات تعريف الارتباط ولا أدوات تتبّع','الموقع لا يستخدم أدوات تتبّع، ولا ملفات تعريف ارتباط للزوار')
        open(p,'w').write(h)
    pages(out)
    base=re.search(r'Sitemap: (\S+)/sitemap\.xml',open(out+'/robots.txt').read())[1]
    new=['order','companies']+[f'lang/{k}-{l}' for k in ('order','companies') for l in ('en','zh','tr','es')]
    sm=open(out+'/sitemap.xml').read()
    open(out+'/sitemap.xml','w').write(sm.replace('</urlset>',''.join(f'<url><loc>{base}/{u}</loc></url>' for u in new)+'</urlset>'))
    shutil.copy('app/media/w-shein.webp',out+'/media/w-shein.webp')
    logo=Image.open(out+'/media/logo-light.webp').convert('RGBA')
    dark=Image.new('RGBA',logo.size,(42,29,21,0)); dark.putalpha(logo.getchannel('A')); dark.save(out+'/media/logo-dark.webp',lossless=True)
    open(out+'/site.css','a').write(open('app/cream.css').read())
    for p in glob.glob(out+'/*.html')+glob.glob(out+'/lang/*.html'):
        if p.endswith('admin.html'): continue
        h=open(p).read()
        if '/live.js' not in h: h=h.replace('</body>','<script src="/live.js"></script>\n</body>')
        h=finish(h,p[len(out)+1:-5],base)
        h=v7.apply(h,p[len(out)+1:-5])
        if 'panel.css' not in h: h=h.replace('</head>','<link rel="stylesheet" href="/panel.css">\n</head>')
        open(p,'w').write(h.replace('</body>','<script src="/chat.js"></script>\n</body>'))

import html as H, json, sys, os
from PIL import Image
def finish(h,key,base):
    # every page needs one main heading; keep the look of the h2 it replaces
    if '<h1' not in h:
        h=re.sub(r'<h2([^>]*)>(.*?)</h2>',lambda m:f'<h1{m[1]} data-h2>{m[2]}</h1>',h,count=1,flags=re.S)
    return h
sys.path.insert(0,'app'); from i18n import ORDER,COMPANIES,SERVICES
def page(base,lang,name,title,main,extra_js=''):
    h=base
    if lang=='ar': a=h.index('<main'); a=h.index('>',a)+1; b=h.index('</main>')
    else: a=h.index('</header>')+9; b=h.index('<footer')
    h=h[:a]+main+h[b:]
    h=re.sub(r'<title>.*?</title>',f'<title>{H.escape(title)}</title>',h)
    h=h.replace(' aria-current=page','')
    h=re.sub(r'<link rel="canonical"[^>]*>\n?|<meta property="og:(title|url|description)"[^>]*>\n?|<meta name="description"[^>]*>\n?','',h,flags=re.S)
    first=re.search(r'<h2[^>]*>(.*?)</h2>',main,re.S); about=re.search(r'</h2><p>(.*?)</p>',main,re.S)
    desc=H.escape(re.sub(r'<[^>]+>','',about[1] if about else first[1]),quote=True); site=os.environ.get('BASE','https://lamsa-agency.pages.dev')
    url=f"{site}/{name.split('/',1)[1][:-5]}"; t=H.escape(title,quote=True)
    h=h.replace('</title>',f'</title>\n<meta name="description" content="{desc}">\n<link rel="canonical" href="{url}">\n<meta property="og:title" content="{t}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{url}">',1)
    if extra_js: h=h.replace('</body>',extra_js+'\n</body>')
    open(name,'w').write(h)
def pages(out):
    for lang,t in ORDER.items():
        ar=lang=='ar'
        base=open(out+('/contact.html' if ar else f'/lang/{lang}.html')).read()
        if not ar:
            base=base.replace('href="#',f'href="{lang}.html#')
        order_url='order.html' if ar else f'order-{lang}.html'
        comp_url='companies.html' if ar else f'companies-{lang}.html'
        d=out if ar else out+'/lang'
        opts=f'<option value="">{t["pick"]}</option>'+''.join(f'<option value="{v}">{H.escape(l)}</option>' for v,l in zip(SERVICES,t['S']))
        msg=H.escape(json.dumps(t['msg'],ensure_ascii=False),quote=True)
        privacy=f'<p><a class="more" href="privacy.html">{t["priv"]}</a></p>' if ar else f'<p><small>{t["note"]}</small></p>'
        form=(f'<section><p class="kick">{t["kick"]}</p><h2>{t["h"]}</h2><form id="order" class="ofrm" data-msg="{msg}">'
          f'<label>{t["name"]}<input name="name" required maxlength="80" autocomplete="name"></label>'
          f'<label>{t["phone"]}<input name="phone" type="tel" required maxlength="30" autocomplete="tel" dir="ltr"></label>'
          f'<label>{t["biz"]}<input name="business" maxlength="120"></label>'
          f'<label>{t["svc"]}<select name="service" required>{opts}</select></label>'
          f'<label>{t["det"]}<textarea name="details" rows="4" maxlength="1400"></textarea></label>'
          '<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
          f'<button class="go">{t["send"]}</button></form><p id="orderOut" role="status"></p>'
          f'<p><a id="orderWa" class="btn wa" target="_blank" rel="noopener" hidden>{t["wa"]}</a></p>{privacy}</section>')
        page(base,lang,f'{d}/{order_url}',t['title'],form,f'<script src="{"" if ar else "../"}order.js"></script>')
        ct,kick,h2,lead,items,trust,cta=COMPANIES[lang]
        lis=''.join(f'<li><b>{x}</b>{y}</li>' for x,y in items)
        main=(f'<section><p class="kick">{kick}</p><h2>{h2}</h2><p>{lead}</p><ul class="olist">{lis}</ul><p>{trust}</p>'
          f'<p class="olink"><a class="go" href="{order_url}?type=company">{cta}</a></p></section>')
        page(base,lang,f'{d}/{comp_url}',ct,main)
    # link the new pages from every existing page
    for lang,t in ORDER.items():
        if lang=='ar':
            for k in ['index','work','services','about','contact','privacy','404','order','companies']:
                p=f'{out}/{k}.html'; h=open(p).read(); pre='/' if k=='404' else ''
                if '>اطلب خدمة</a>' not in h: h=re.sub(r'(<a href="/?contact\.html"[^>]*>تواصل</a>)',rf'\1<a href="{pre}order.html">اطلب خدمة</a>',h)
                h=re.sub(r'(<a href="/?privacy\.html"[^>]*>الخصوصية</a>)',rf'<a href="{pre}companies.html">للشركات</a>\1',h,count=1)
                open(p,'w').write(h)
        else:
            for k in [lang,'order-'+lang,'companies-'+lang]:
                p=f'{out}/lang/{k}.html'; h=open(p).read()
                links=f'<p class="olink"><a class="go" href="order-{lang}.html">{t["link"]}</a></p><p class="olink"><a class="more" href="companies-{lang}.html">{t["companies"]}</a></p>'
                i=h.index('<footer'); 
                if k==lang: h=h[:i]+links+h[i:]
                elif k.startswith('order'): h=h[:i]+f'<p class="olink"><a class="more" href="companies-{lang}.html">{t["companies"]}</a></p>'+h[i:]
                open(p,'w').write(h)

_run=run
def run(out):
    _run(out)
    import v8; v8.run(out)
