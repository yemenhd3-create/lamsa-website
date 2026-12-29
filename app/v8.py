# Owner request, Dec 30 (second round): every page in five languages, plans page, editable texts.
import re, json, html as H, urllib.parse, hashlib, os, glob, shutil
AR=re.compile('[\u0600-\u06ff]')
LANGS=['ar','en','zh','tr','es']
NAMES={'ar':'عربي','en':'EN','zh':'中文','tr':'TR','es':'ES'}
DICT=json.load(open('app/tr.json',encoding='utf-8'))
PAGES=['work','services','about','contact','privacy','plans']
# client names and the brand stay as written
KEEP={'مركز عرطات التربة','مركز أقل سعر','كنج السعر المناسب','مركز السعر المناسب','ترند التربة','شي إن التربة','مطعم الشيباني','حلويات الرشيد','مكتب 22 مايو للعقارات','عربي','© 2026 Lamsa · لمسة'}
ATTRS='alt|aria-label|placeholder|title|content|data-hello|data-products|data-service|data-shop|data-city|data-close|data-open|data-label|data-shimmer'

def href(page,lang):
    if page=='index': return '/' if lang=='ar' else f'/lang/{lang}.html'
    if page.startswith('portfolio'): return {'en':'/portfolio/index.html'}.get(lang,f'/portfolio/{lang}.html')
    return f'/{page}.html' if lang=='ar' else f'/lang/{page}-{lang}.html'

def bar(page,lang):
    a=''.join(f'<a href="{href(page,l)}" hreflang="{l}"{" aria-current=page" if l==lang else ""}>{NAMES[l]}</a>' for l in LANGS)
    return f'<nav class="langs" aria-label="Language">{a}</nav>'

def set_bar(h,page,lang):
    h,n=re.subn(r'<nav class="langs".*?</nav>',lambda m:bar(page,lang),h,count=1,flags=re.S)
    if not n: h=h.replace('<header class="top',bar(page,lang)+'<header class="top',1)
    return h

def translate(h,i,missing):
    def tr(s):
        k=' '.join(s.split())
        if not AR.search(k) or k in KEEP: return None
        if k not in DICT: missing.add(k); return None
        return DICT[k][i]
    keep=[]
    def hold(m): keep.append(m[0]); return f'\x00{len(keep)-1}\x00'
    h=re.sub(r'<(script|style)\b.*?</\1>|<nav class="langs".*?</nav>',hold,h,flags=re.S)
    def text(m):
        raw=H.unescape(m[1]); v=tr(raw)
        if v is None: return m[0]
        lead=raw[:len(raw)-len(raw.lstrip())]; tail=raw[len(raw.rstrip()):]
        return '>'+lead+H.escape(v,quote=False)+tail+'<'
    h=re.sub(r'>([^<>\x00]+)<',text,h)
    def attr(m):
        v=tr(H.unescape(m[2]))
        return m[0] if v is None else f'{m[1]}="{H.escape(v)}"'
    h=re.sub(rf'\b({ATTRS})="([^"]*)"',attr,h)
    def wa(m):
        v=tr(urllib.parse.unquote(m[1]))
        return m[0] if v is None else 'text='+urllib.parse.quote(v)
    h=re.sub(r'text=(%[0-9A-F]{2}[^"&]*)',wa,h)
    return re.sub('\x00(\\d+)\x00',lambda m:keep[int(m[1])],h)

def relink(h,lang):
    def fix(m):
        attr,u=m[1],m[2]
        if re.match(r'(https?:|mailto:|tel:|data:|#|/)',u) or not u: return m[0]
        path,sep,rest=re.match(r'([^#?]*)([#?]?)(.*)',u).groups()
        base=path[:-5] if path.endswith('.html') else path
        if attr=='href' and base in ['index','order','companies']+PAGES: return f'{attr}="{href(base,lang)}{sep}{rest}"'
        if attr=='href' and base=='portfolio/index': return f'{attr}="{href("portfolio",lang)}"'
        return f'{attr}="/{u}"'
    return re.sub(r'\b(href|src|poster|data-poster)="([^"]*)"',fix,h)

PLANS=('<section><p class="kick">الأسعار</p><h1 data-h2>الباقات وطرق الدفع</h1><p>تعرف التكلفة قبل أي التزام. لا يوجد دفع إلكتروني داخل الموقع.</p>'
 '<div id="plans"><p class="pempty">لم تُعلن الباقات بعد. أرسل طلبك ونرد عليك بالتكلفة.</p></div><div id="pays"></div>'
 '<p class="olink"><a class="go" href="order.html">اطلب خدمة</a></p></section>')

def run(out):
    site=os.environ.get('BASE','https://lamsa-agency.pages.dev')
    h=open(out+'/contact.html').read()
    a=h.index('>',h.index('<main'))+1; b=h.index('</main>')
    h=h[:a]+PLANS+h[b:]
    h=re.sub(r'<title>.*?</title>','<title>الباقات وطرق الدفع | لمسة</title>',h)
    h=h.replace(' aria-current=page','')
    h=h.replace(f'{site}/contact',f'{site}/plans')
    h=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*',r'\1تعرف التكلفة قبل أي التزام. لا يوجد دفع إلكتروني داخل الموقع.',h)
    open(out+'/plans.html','w').write(h)
    # the plans link stays hidden until the manager adds a visible plan or payment method
    for p in glob.glob(out+'/*.html')+glob.glob(out+'/lang/*.html'):
        if p.endswith('admin.html'): continue
        h=open(p).read()
        h=h.replace('>أعمالي · Portfolio · 作品集</a>','>أعمالي</a>')
        m=re.search(r'/lang/(?:\w+-)?(\w+)\.html$',p); lang=m[1] if m else 'ar'
        label={'ar':'الباقات','en':'Plans','zh':'套餐','tr':'Paketler','es':'Planes'}[lang]
        pre='/' if p.endswith('404.html') or lang!='ar' else ''
        h=re.sub(r'(<a href="[^"]*(?:contact(?:-\w+)?\.html|#contact)"[^>]*>[^<]*</a>)',lambda m:m[1]+f'<a class="plink" href="{pre}{href("plans",lang).lstrip("/") if lang=="ar" else href("plans",lang).lstrip("/")}" hidden>{label}</a>',h)
        open(p,'w').write(h)
    missing=set()
    for page in PAGES:
        src=open(f'{out}/{page}.html').read()
        src=src.replace(f'>أعمالي</a>','>أعمالي</a>')
        for i,lang in enumerate(LANGS[1:]):
            h=translate(src,i,missing)
            h=relink(h,lang)
            h=re.sub(r'<a class="plink" href="[^"]*" hidden>[^<]*</a>',f'<a class="plink" href="{href("plans",lang)}" hidden>{["Plans","套餐","Paketler","Planes"][i]}</a>',h)
            h=re.sub(r'<html lang="ar" dir="rtl"',f'<html lang="{lang}" dir="ltr"',h)
            h=h.replace(f'{site}/{page}"',f'{site}/lang/{page}-{lang}"')
            h=set_bar(h,page,lang)
            open(f'{out}/lang/{page}-{lang}.html','w').write(h)
    # language bar on the Arabic sub-pages and on the existing order/company pages
    for page in ['index','order','companies']+PAGES:
        for lang in LANGS:
            p=out+('/'+page+'.html' if lang=='ar' else (f'/lang/{lang}.html' if page=='index' else f'/lang/{page}-{lang}.html'))
            h=open(p).read()
            h=re.sub(r'href="(?:\.\./|/)?portfolio/(?:index|zh)\.html"',f'href="{href("portfolio",lang) if lang!="ar" else "/portfolio/ar.html"}"',h)
            h=set_bar(h,page,lang)
            if lang!='ar':
                # section anchors on the language home pages become real translated pages
                for anchor,target in (('real','work'),('services','services'),('method','about'),('contact','contact'),('privacy','privacy')):
                    h=re.sub(rf'(<(?:nav)[^>]*>(?:(?!</nav>).)*?</nav>)',lambda m:re.sub(rf'href="(?:{lang}\.html)?#{anchor}"',f'href="{href(target,lang)}"',m[0]),h,flags=re.S)
            open(p,'w').write(h)
    h=open(out+'/404.html').read(); open(out+'/404.html','w').write(re.sub(r'href="/?portfolio/index\.html"','href="/portfolio/ar.html"',h))
    portfolio(out,missing)
    assert not missing,'untranslated:\n'+'\n'.join(sorted(missing))
    tag(out)
    urls=''.join(f'<url><loc>{site}/lang/{p}-{l}</loc></url>' for p in PAGES[:-1] for l in LANGS[1:])
    sm=open(out+'/sitemap.xml').read(); open(out+'/sitemap.xml','w').write(sm.replace('</urlset>',urls+'</urlset>'))

def portfolio(out,missing):
    P=json.load(open('app/portfolio.json',encoding='utf-8'))
    site=os.environ.get('BASE','https://lamsa-agency.pages.dev')
    en=open(out+'/portfolio/index.html').read()
    for lang,d in P.items():
        h=en
        for k in sorted(d,key=len,reverse=True):
            assert k in en or H.escape(k) in en,('portfolio text not found',k)
            for old,new in ((f'>{k}<',f'>{d[k]}<'),(f'>{H.escape(k)}<',f'>{H.escape(d[k],quote=False)}<')): h=h.replace(old,new)
        h=h.replace('<html lang="en" dir="ltr"',f'<html lang="{lang}" dir="{"rtl" if lang=="ar" else "ltr"}"')
        h=h.replace(f'{site}/portfolio/"',f'{site}/portfolio/{lang}"')
        open(f'{out}/portfolio/{lang}.html','w').write(h)
    for lang in LANGS:
        p=out+href('portfolio',lang); h=open(p).read()
        h=re.sub(r'<nav class="pf-tabs".*?</nav>','',h,flags=re.S)
        h=h.replace('<header class="top pf">',bar('portfolio',lang)+'<header class="top pf">',1)
        h=h.replace('href="../index.html"',f'href="{href("index",lang)}"')
        h=h.replace('</head>','<link rel="stylesheet" href="/panel.css">\n<link rel="stylesheet" href="/v7.css">\n</head>').replace('</body>','<script src="/live.js"></script>\n<script src="/chat.js"></script>\n</body>')
        open(p,'w').write(h)

# every plain-text element gets a stable key so the manager can rewrite it from the panel
LEAF=re.compile(r'<(h1|h2|h3|h4|p|li|summary|a|button|span|b|small|em|div|dt|dd|figcaption)(\s[^<>]*)?>([^<>]+)</\1>')
def tag(out):
    index={l:{} for l in LANGS}
    files=sorted(glob.glob(out+'/*.html')+glob.glob(out+'/lang/*.html')+glob.glob(out+'/portfolio/*.html'))
    for p in files:
        rel=p[len(out)+1:-5]
        if rel in('admin','404'): pass
        if rel=='admin': continue
        h=open(p).read(); lang=re.search(r'<html lang="(\w+)"',h)[1]
        page=re.sub(r'-(en|zh|tr|es)$','',rel[5:]) if rel.startswith('lang/') else ('portfolio' if rel.startswith('portfolio/') else rel)
        if page in ('en','zh','tr','es'): page='index'
        keep=[]
        def hold(m): keep.append(m[0]); return f'\x00{len(keep)-1}\x00'
        h=re.sub(r'<(script|style|svg|head)\b.*?</\1>|<nav class="langs".*?</nav>',hold,h,flags=re.S)
        def add(m):
            t=' '.join(H.unescape(m[3]).split())
            if len(t)<2 or re.fullmatch(r'[\d\s+./·:©—-]+',t): return m[0]
            k='t'+hashlib.sha1(f'{lang}|{t}'.encode()).hexdigest()[:10]
            if rel!='404':
                e=index[lang].setdefault(k,{'k':k,'t':t,'p':[]})
                if page not in e['p']: e['p'].append(page)
            return f'<{m[1]}{m[2] or ""} data-t="{k}">{m[3]}</{m[1]}>'
        h=LEAF.sub(add,h)
        open(p,'w').write(re.sub('\x00(\\d+)\x00',lambda m:keep[int(m[1])],h))
    json.dump({l:list(v.values()) for l,v in index.items()},open(out+'/texts.json','w'),ensure_ascii=False,separators=(',',':'))
