# Owner request, Dec 30 (second round): every page in five languages, plans page, editable texts.
import re, json, html as H, urllib.parse, hashlib, os, glob, shutil
AR=re.compile('[\u0600-\u06ff]')
LANGS=['ar','en','zh','tr','es']
NAMES={'ar':'عربي','en':'EN','zh':'中文','tr':'TR','es':'ES'}
DICT=json.load(open('app/tr.json',encoding='utf-8'))
PAGES=['work','services','about','contact','privacy','plans','account']
# client names and the brand stay as written
KEEP={'مركز عرطات التربة','مركز أقل سعر','كنج السعر المناسب','مركز السعر المناسب','ترند التربة','شي إن التربة','مطعم الشيباني','حلويات الرشيد','مكتب 22 مايو للعقارات','عربي','© 2026 Lamsa · لمسة'}
ATTRS='alt|aria-label|placeholder|title|content|data-hello|data-products|data-service|data-shop|data-city|data-close|data-open|data-label|data-shimmer'

MINE={'ar':'حسابي','en':'My account','zh':'我的账户','tr':'Hesabım','es':'Mi cuenta'}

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

ACCOUNT=('<section><p class="kick">حسابي</p><h1 data-h2>حساب العميل</h1><p>أنشئ حساباً لتتابع طلباتك من هنا.</p>'
 '<div id="acc"><p id="accOut" role="status"></p>'
 '<form id="loginF" class="ofrm box" hidden><h2>دخول</h2><label>رقم واتساب<input name="phone" type="tel" required maxlength="30" autocomplete="username" dir="ltr"></label><label>كلمة السر<input name="password" type="password" required maxlength="128" autocomplete="current-password"></label><button class="go">دخول</button></form>'
 '<form id="regF" class="ofrm box" hidden><h2>حساب جديد</h2><label>اسمك<input name="name" required maxlength="80" autocomplete="name"></label><label>رقم واتساب<input name="phone" type="tel" required maxlength="30" autocomplete="username" dir="ltr" placeholder="+967"></label><label>كلمة السر (8 أحرف على الأقل)<input name="password" type="password" required minlength="8" maxlength="128" autocomplete="new-password"></label><input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="go">أنشئ الحساب</button></form>'
 '<div id="me" hidden><h2 id="hello"></h2><h3>طلباتي</h3><ul id="my" class="olist"></ul><p class="olink"><a class="go" href="order.html">اطلب خدمة</a></p><div class="row"><button id="bye" class="mini" type="button">خروج</button><button id="del" class="mini" type="button">احذف حسابي</button></div></div>'
 '<p class="fine">نسيت كلمة السر؟ راسلنا على واتساب ونعيّن لك كلمة جديدة.</p></div></section>')
AMSG={'ar':dict(wait='لحظة…',fields='اكتب اسمك ورقماً صحيحاً.',weak='كلمة السر 8 أحرف على الأقل.',wrong='الرقم أو كلمة السر غير صحيحة.',locked='محاولات كثيرة. حاول لاحقاً.',exists='لهذا الرقم حساب. ادخل به أو راسلنا.',off='التسجيل متوقف حالياً.',fail='تعذر الاتصال. حاول مرة أخرى.',hello='أهلاً',none='لا توجد طلبات بعد. الطلبات التي ترسلها وأنت داخل حسابك تظهر هنا.',new='جديد',doing='قيد العمل',done='منجز',cancel='ملغي',confirm='حذف حسابك نهائياً؟',deleted='حُذف الحساب.'),
'en':dict(wait='One moment…',fields='Enter your name and a valid number.',weak='The password needs at least 8 characters.',wrong='Wrong number or password.',locked='Too many attempts. Try later.',exists='This number already has an account. Sign in or message us.',off='Sign-up is closed for now.',fail='Could not connect. Try again.',hello='Hello',none='No requests yet. Requests you send while signed in appear here.',new='New',doing='In progress',done='Done',cancel='Cancelled',confirm='Delete your account for good?',deleted='Account deleted.'),
'zh':dict(wait='请稍候…',fields='请填写姓名和有效号码。',weak='密码至少需要 8 个字符。',wrong='号码或密码错误。',locked='尝试次数过多，请稍后再试。',exists='该号码已有账户，请登录或联系我们。',off='目前暂停注册。',fail='连接失败，请重试。',hello='您好',none='暂无需求。登录状态下提交的需求会显示在这里。',new='新需求',doing='处理中',done='已完成',cancel='已取消',confirm='确定永久删除账户？',deleted='账户已删除。'),
'tr':dict(wait='Bir saniye…',fields='Adınızı ve geçerli bir numara girin.',weak='Şifre en az 8 karakter olmalı.',wrong='Numara veya şifre yanlış.',locked='Çok fazla deneme. Sonra tekrar deneyin.',exists='Bu numaranın hesabı var. Giriş yapın veya bize yazın.',off='Kayıt şu an kapalı.',fail='Bağlanılamadı. Tekrar deneyin.',hello='Merhaba',none='Henüz talep yok. Giriş yaptıktan sonra gönderdiğiniz talepler burada görünür.',new='Yeni',doing='Hazırlanıyor',done='Tamamlandı',cancel='İptal',confirm='Hesabınız kalıcı olarak silinsin mi?',deleted='Hesap silindi.'),
'es':dict(wait='Un momento…',fields='Escriba su nombre y un número válido.',weak='La contraseña necesita al menos 8 caracteres.',wrong='Número o contraseña incorrectos.',locked='Demasiados intentos. Pruebe más tarde.',exists='Este número ya tiene cuenta. Entre o escríbanos.',off='El registro está cerrado por ahora.',fail='No se pudo conectar. Inténtelo de nuevo.',hello='Hola',none='Aún no hay pedidos. Los que envíe con la sesión iniciada aparecen aquí.',new='Nuevo',doing='En curso',done='Terminado',cancel='Cancelado',confirm='¿Eliminar su cuenta para siempre?',deleted='Cuenta eliminada.')}
def account_data(h,lang):
    from i18n import ORDER, SERVICES
    d=dict(AMSG[lang],services=dict(zip(SERVICES,ORDER[lang]['S'])))
    a='<div id="acc"'; assert a in h
    h=h.replace(a,f'{a} data-msg="{H.escape(json.dumps(d,ensure_ascii=False))}"')
    return h.replace('</body>','<script src="/account.js"></script>\n</body>')

def make(out,page,main,title,desc,site):
    h=open(out+'/contact.html').read()
    a=h.index('>',h.index('<main'))+1; b=h.index('</main>')
    h=h[:a]+main+h[b:]
    h=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',h)
    h=h.replace(' aria-current=page','').replace(f'{site}/contact',f'{site}/{page}')
    h=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*',lambda m:m[1]+desc,h)
    h=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m[1]+title,h)
    open(f'{out}/{page}.html','w').write(h)

def run(out):
    import v7
    shutil.copy('app/account.js',out+'/account.js')
    cj=open(out+'/chat.js').read(); assert '__L__' in cj
    open(out+'/chat.js','w').write(cj.replace('__L__',json.dumps(json.load(open('app/chat.json',encoding='utf-8')),ensure_ascii=False)))
    p=out+'/privacy.html'; h=open(p).read()
    a='ولا ملفات تعريف ارتباط للزوار.'; assert a in h
    h=h.replace(a,'ولا ملفات تعريف ارتباط للزوار، إلا ملف تسجيل الدخول إن أنشأت حساباً.')
    h,n=re.subn(r'(<p[^>]*>نموذج «اطلب خدمة»)',r'<p>إذا أنشأت حساباً نحفظ اسمك ورقمك وكلمة سرك بصيغة مشفّرة وطلباتك. تستطيع حذف الحساب من صفحة «حسابي».</p>\1',h,count=1); assert n==1
    open(p,'w').write(h)
    site=os.environ.get('BASE','https://lamsa-agency.pages.dev')
    make(out,'plans',PLANS,'الباقات وطرق الدفع | لمسة','تعرف التكلفة قبل أي التزام. لا يوجد دفع إلكتروني داخل الموقع.',site)
    make(out,'account',ACCOUNT,'حسابي | لمسة','أنشئ حساباً لتتابع طلباتك من هنا.',site)
    # the plans link stays hidden until the manager adds a visible plan or payment method
    for p in glob.glob(out+'/*.html')+glob.glob(out+'/lang/*.html'):
        if p.endswith('admin.html'): continue
        h=open(p).read()
        h=h.replace('>أعمالي · Portfolio · 作品集</a>','>أعمالي</a>')
        m=re.search(r'/lang/(?:\w+-)?(\w+)\.html$',p); lang=m[1] if m else 'ar'
        label={'ar':'الباقات','en':'Plans','zh':'套餐','tr':'Paketler','es':'Planes'}[lang]
        pre='/' if p.endswith('404.html') or lang!='ar' else ''
        h=re.sub(r'(<a href="[^"]*(?:contact(?:-\w+)?\.html|#contact)"[^>]*>[^<]*</a>)',lambda m:m[1]+f'<a class="plink" href="{pre}{href("plans",lang).lstrip("/")}" hidden>{label}</a>'+f'<a class="myacc" href="{pre}{href("account",lang).lstrip("/")}">{MINE[lang]}</a>',h)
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
            h=re.sub(r'<a class="myacc" href="[^"]*">[^<]*</a>',f'<a class="myacc" href="{href("account",lang)}">{MINE[lang]}</a>',h)
            h=h.replace(f'{site}/{page}"',f'{site}/lang/{page}-{lang}"')
            if page=='account': h=account_data(h,lang)
            if page=='services': h=v7.method(h,lang)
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
    p=out+'/services.html'; h=v7.method(open(p).read(),'ar'); open(p,'w').write(h)
    p=out+'/404.html'; h=v7.method(open(p).read(),'ar'); open(p,'w').write(h)
    p=out+'/account.html'; h=account_data(open(p).read(),'ar'); open(p,'w').write(h)
    h=open(out+'/404.html').read(); open(out+'/404.html','w').write(re.sub(r'href="/?portfolio/index\.html"','href="/portfolio/ar.html"',h))
    portfolio(out,missing)
    assert not missing,'untranslated:\n'+'\n'.join(sorted(missing))
    tag(out)
    import v9; v9.run(out)
    urls=''.join(f'<url><loc>{site}/lang/{p}-{l}</loc></url>' for p in PAGES[:5] for l in LANGS[1:])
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
