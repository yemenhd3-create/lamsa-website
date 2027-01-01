import shutil,re
def run(out):
    sys.path.insert(0,'app'); import v7
    import glob
    for f in ['_worker.js','admin.html','admin.js','panel.css','order.js','b2b.js','crm.js','live.js','mascot.js','chat.js','sw.js','motion.js','v7.css']: shutil.copy('app/'+f,out+'/'+f)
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
        open(p,'w').write(h.replace('</body>','<script src="/mascot.js"></script>\n<script src="/chat.js"></script>\n</body>'))

import html as H, json, sys, os
from PIL import Image
def finish(h,key,base):
    # every page needs one main heading; keep the look of the h2 it replaces
    if '<h1' not in h:
        h=re.sub(r'<h2([^>]*)>(.*?)</h2>',lambda m:f'<h1{m[1]} data-h2>{m[2]}</h1>',h,count=1,flags=re.S)
    return h
sys.path.insert(0,'app'); from i18n import ORDER,COMPANIES,SERVICES
# request form for companies and institutions: saved for the manager's panel, answered on screen with a reference
BF={'ar':dict(org='اسم الشركة أو المؤسسة',contact='اسم المسؤول',kind='نوع الجهة',country='البلد',email='البريد الإلكتروني',phone='رقم واتساب (مع رمز البلد)',either='اكتب البريد أو رقم واتساب، أحدهما على الأقل.',need='ماذا تحتاجون؟',pick='اختر',kinds=['شركة','مؤسسة','منظمة','جامعة أو معهد','مستشفى أو مركز صحي','محل أو متجر','أخرى'],countries=['اليمن','السعودية','الإمارات','عُمان','قطر','الكويت','البحرين','الصين','بلد آخر'],send='أرسل الطلب',note='نحفظ بيانات جهتكم للرد عليكم فقط، ويمكنكم طلب حذفها بمراسلتنا على واتساب.',wait='جارٍ الإرسال…',ok='استلمنا طلبكم. رقم المتابعة:',keep='احتفظوا بهذا الرقم (صوّروا الشاشة). سنتواصل معكم على البريد أو الرقم الذي كتبتموه.',wa='أكدوا على واتساب',hi='السلام عليكم، أرسلنا طلباً من موقع لمسة. رقم المتابعة:',fields='تأكدوا من الحقول، ومنها البريد أو رقم واتساب.',rate='وصلتنا عدة طلبات منكم، راسلونا على واتساب.',fail='تعذر الإرسال. راسلونا على واتساب.'),
'en':dict(org='Company or organisation',contact='Contact person',kind='Type',country='Country',email='Email',phone='WhatsApp number (with country code)',either='Give an email or a WhatsApp number, at least one.',need='What do you need?',pick='Choose',kinds=['Company','Institution','Organisation / NGO','University or institute','Hospital or health centre','Shop or store','Other'],countries=['Yemen','Saudi Arabia','UAE','Oman','Qatar','Kuwait','Bahrain','China','Other'],send='Send request',note='We keep your details only to reply to you. Message us on WhatsApp to have them deleted.',wait='Sending…',ok='We received your request. Reference number:',keep='Keep this number (take a screenshot). We will reply to the email or number you gave.',wa='Confirm on WhatsApp',hi='Hello, we sent a request on the Lamsa website. Reference:',fields='Check the fields, including an email or a WhatsApp number.',rate='We already received several requests from you. Message us on WhatsApp.',fail='Could not send. Message us on WhatsApp.'),
'zh':dict(org='公司或机构名称',contact='联系人',kind='类型',country='国家',email='电子邮箱',phone='WhatsApp 号码（含国家区号）',either='邮箱和 WhatsApp 号码至少填写一项。',need='您需要什么？',pick='请选择',kinds=['公司','机构','社会组织','大学或学院','医院或诊所','商店','其他'],countries=['也门','沙特阿拉伯','阿联酋','阿曼','卡塔尔','科威特','巴林','中国','其他'],send='提交',note='我们仅为回复您而保存这些信息。如需删除，请通过 WhatsApp 联系我们。',wait='正在发送…',ok='我们已收到您的需求。编号：',keep='请保存此编号（可截图）。我们会通过您填写的邮箱或号码回复。',wa='在 WhatsApp 确认',hi='您好，我们已在 Lamsa 网站提交需求。编号：',fields='请检查各项内容，并填写邮箱或 WhatsApp 号码。',rate='我们已收到您的多次提交，请通过 WhatsApp 联系我们。',fail='发送失败，请通过 WhatsApp 联系我们。'),
'tr':dict(org='Şirket veya kurum adı',contact='Yetkili kişi',kind='Tür',country='Ülke',email='E-posta',phone='WhatsApp numarası (ülke koduyla)',either='E-posta veya WhatsApp numarasından en az birini yazın.',need='Neye ihtiyacınız var?',pick='Seçin',kinds=['Şirket','Kurum','Sivil toplum kuruluşu','Üniversite veya enstitü','Hastane veya sağlık merkezi','Mağaza','Diğer'],countries=['Yemen','Suudi Arabistan','BAE','Umman','Katar','Kuveyt','Bahreyn','Çin','Diğer'],send='Gönder',note='Bilgilerinizi yalnızca size dönüş yapmak için saklarız. Silinmesi için WhatsApp’tan yazın.',wait='Gönderiliyor…',ok='Talebinizi aldık. Takip numarası:',keep='Bu numarayı saklayın (ekran görüntüsü alın). Yazdığınız e-posta veya numaradan dönüş yapacağız.',wa='WhatsApp’ta onaylayın',hi='Merhaba, Lamsa sitesinden talep gönderdik. Takip numarası:',fields='Alanları kontrol edin; e-posta veya WhatsApp numarası gerekli.',rate='Sizden birkaç talep aldık. WhatsApp’tan yazın.',fail='Gönderilemedi. WhatsApp’tan yazın.'),
'es':dict(org='Empresa o institución',contact='Persona de contacto',kind='Tipo',country='País',email='Correo electrónico',phone='Número de WhatsApp (con prefijo)',either='Indica un correo o un número de WhatsApp, al menos uno.',need='¿Qué necesitan?',pick='Elige',kinds=['Empresa','Institución','Organización / ONG','Universidad o instituto','Hospital o centro de salud','Tienda','Otro'],countries=['Yemen','Arabia Saudí','EAU','Omán','Catar','Kuwait','Baréin','China','Otro'],send='Enviar',note='Guardamos los datos solo para responder. Pide por WhatsApp que los borremos.',wait='Enviando…',ok='Recibimos su solicitud. Número de referencia:',keep='Guarde este número (haga una captura). Responderemos al correo o número que indicó.',wa='Confirmar por WhatsApp',hi='Hola, enviamos una solicitud en la web de Lamsa. Referencia:',fields='Revise los campos, incluido un correo o un número de WhatsApp.',rate='Ya recibimos varias solicitudes. Escríbanos por WhatsApp.',fail='No se pudo enviar. Escríbanos por WhatsApp.')}
def orgform(lang,title):
    t=BF[lang]; e=H.escape
    opts=lambda vals,labels:f'<option value="">{t["pick"]}</option>'+''.join(f'<option value="{v}">{e(l)}</option>' for v,l in zip(vals,labels))
    msg=e(json.dumps({k:t[k] for k in ('wait','ok','keep','hi','fields','rate','fail')},ensure_ascii=False),quote=True)
    return (f'<div id="request"><h3>{e(title)}</h3><form id="b2b" class="ofrm" data-msg="{msg}">'
      f'<label>{t["org"]}<input name="name" required maxlength="150" autocomplete="organization"></label>'
      f'<label>{t["contact"]}<input name="contact" required maxlength="80" autocomplete="name"></label>'
      f'<label>{t["kind"]}<select name="kind" required>{opts(["company","institution","ngo","university","health","shop","other"],t["kinds"])}</select></label>'
      f'<label>{t["country"]}<select name="country" required>{opts(["YE","SA","AE","OM","QA","KW","BH","CN","other"],t["countries"])}</select></label>'
      f'<label>{t["email"]}<input name="email" type="email" maxlength="120" autocomplete="email" dir="ltr"></label>'
      f'<label>{t["phone"]}<input name="phone" type="tel" maxlength="30" autocomplete="tel" dir="ltr"></label>'
      f'<p><small>{t["either"]}</small></p>'
      f'<label>{t["need"]}<textarea name="need" rows="4" required minlength="5" maxlength="1500"></textarea></label>'
      '<input class="hp" name="website_url" tabindex="-1" autocomplete="off" aria-hidden="true">'
      f'<button class="go">{t["send"]}</button></form><div id="b2bOut" role="status"></div>'
      f'<p><a id="b2bWa" class="btn wa" target="_blank" rel="noopener" hidden>{t["wa"]}</a></p><p><small>{t["note"]}</small></p></div>')

def page(base,lang,name,title,main,extra_js=''):
    h=base
    if lang=='ar': a=h.index('<main'); a=h.index('>',a)+1; b=h.index('</main>')
    else: a=h.index('</header>')+9; b=h.index('<footer')
    h=h[:a]+main+h[b:]
    h=re.sub(r'<title>.*?</title>',f'<title>{H.escape(title)}</title>',h)
    h=h.replace(' aria-current=page','')
    h=re.sub(r'<link rel="canonical"[^>]*>\n?|<meta property="og:(title|url|description)"[^>]*>\n?|<meta name="description"[^>]*>\n?','',h,flags=re.S)
    first=re.search(r'<h2[^>]*>(.*?)</h2>',main,re.S); about=re.search(r'</h2><p>(.*?)</p>',main,re.S)
    desc=H.escape(re.sub(r'<[^>]+>','',about[1] if about else first[1]),quote=True); site=os.environ.get('BASE','https://lamsa-ads.pages.dev')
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
          f'<p class="olink"><a class="go" href="#request">{cta}</a></p>{orgform(lang,cta)}</section>')
        page(base,lang,f'{d}/{comp_url}',ct,main,'<script src="/b2b.js"></script>')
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
