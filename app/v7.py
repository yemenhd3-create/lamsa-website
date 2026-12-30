# Owner request, Dec 30: scroll story, request choices in the bottom form, clearer contact footer.
import re, json, math, html as H
from i18n import ORDER, SERVICES
STORY=json.load(open('app/story.json',encoding='utf-8'))
HOME={'index':'ar','lang/en':'en','lang/zh':'zh','lang/tr':'tr','lang/es':'es'}
# first two choices are the two kinds of client; values stay Arabic for the manager
TOP=['حملة تسويق محلية متكاملة','شركة: تسويق بالعربية']
L={
'ar':dict(top=TOP,msg='رسالة عامة للمدير',sample='نموذج توضيحي',sec='الأقسام',srv='الخدمات',ct='تواصل معنا',ctl='أرسل طلبك أو رسالتك من هنا، أو راسلنا على واتساب.',h='أخبرنا عن بضاعتك أو حملتك',keep='عند الإرسال من هنا نحفظ اسمك ورقمك وطلبك للرد عليك فقط.',det='تفاصيل طلبك أو رسالتك (اختياري)'),
'en':dict(top=['Full local marketing campaign','Company: marketing in Arabic'],msg='General message to the manager',sample='Illustrative sample',sec='Sections',srv='Services',ct='Contact us',ctl='Send your request or message here, or write to us on WhatsApp.',h='Tell us about your product or campaign',keep='If you send from here we save your name, number and request only to reply to you.',det='Your request or message (optional)'),
'zh':dict(top=['本地整合营销活动','公司：阿拉伯语营销'],msg='给负责人的留言',sample='示例图',sec='栏目',srv='服务',ct='联系我们',ctl='在此提交需求或留言，或通过 WhatsApp 联系我们。',h='告诉我们您的产品或活动',keep='从此处提交时，我们仅为回复您而保存姓名、号码和需求。',det='需求或留言（选填）'),
'tr':dict(top=['Kapsamlı yerel pazarlama kampanyası','Şirket: Arapça pazarlama'],msg='Yöneticiye genel mesaj',sample='Örnek görsel',sec='Bölümler',srv='Hizmetler',ct='İletişim',ctl='Talebinizi veya mesajınızı buradan gönderin ya da WhatsApp’tan yazın.',h='Ürününüzü veya kampanyanızı anlatın',keep='Buradan gönderirseniz adınızı, numaranızı ve talebinizi yalnızca size dönüş için saklarız.',det='Talebiniz veya mesajınız (isteğe bağlı)'),
'es':dict(top=['Campaña local completa','Empresa: marketing en árabe'],msg='Mensaje general al responsable',sample='Muestra ilustrativa',sec='Secciones',srv='Servicios',ct='Contacto',ctl='Envíe aquí su pedido o mensaje, o escríbanos por WhatsApp.',h='Cuéntenos sobre su producto o campaña',keep='Si envía desde aquí guardamos su nombre, número y pedido solo para responderle.',det='Su pedido o mensaje (opcional)')}
# home privacy line: the old form stored nothing, the new one can
OLD={'en':'The information in the contact form is not stored on the site.','zh':'联系表单中的信息不会保存在网站上。','tr':'İletişim formuna yazılanlar sitede saklanmaz.','es':'Lo que escriba en el formulario no se guarda en el sitio.'}
def story(lang):
    s=STORY[lang];t=L[lang];n=len(s['steps'])
    scenes=['<img class="s-logo" src="/media/logo-light.webp" alt="">',
      '<div class="cal">'+''.join(f'<i{" class=on" if k in (1,4,7,10,12) else ""}></i>' for k in range(14))+'</div>',
      f'<figure class="s-ad"><img src="/media/dress-ad.webp" alt="" loading="lazy"><small>{t["sample"]}</small></figure>',
      '<div class="ok">✓</div>',
      '<div class="crowd">'+'<i></i>'*13+'</div>']
    sc=''.join(f'<div class="scene{" on" if i==0 else ""}">{x}<b>{H.escape(s["steps"][i][0])}</b></div>' for i,x in enumerate(scenes))
    li=''.join(f'<li{" class=on" if i==0 else ""}><span>{i+1:02d}</span><div><h3>{H.escape(a)}</h3><p>{H.escape(b)}</p></div></li>' for i,(a,b) in enumerate(s['steps']))
    return (f'<section id="method" class="story2"><p class="kick">{s["kick"]}</p><h2>{s["title"]}</h2><div class="sgrid">'
            f'<div class="sstage" aria-hidden="true"><div class="scount"><em>01</em> / {n:02d}</div>{sc}</div><ol>{li}</ol></div></section>')
def cycle(lang):
    # the five stage names around the brand: names only, the method itself stays private
    names=[x[0] for x in STORY[lang]['steps']]; rtl=lang=='ar'
    def at(deg,r):
        x=r*math.cos(math.radians(deg)); return round(50-x if rtl else 50+x,2),round(50+r*math.sin(math.radians(deg)),2)
    arrows=''.join(f'<path d="M-2.4 -2.6L2 0L-2.4 2.6" transform="translate({round(50+36*math.cos(math.radians(a)),2)} {round(50+36*math.sin(math.radians(a)),2)}) rotate({a+90})"/>' for a in range(-54,306,36))
    nodes=''.join(f'<li style="left:{at(-90+72*i,36)[0]}%;top:{at(-90+72*i,36)[1]}%"><span>{H.escape(n)}</span></li>' for i,n in enumerate(names))
    return (f'<div class="cycle"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="36"/><g class="flow">{arrows}</g></svg>'
            f'<span class="core">{"لمسة" if rtl else "Lamsa"}</span><ol>{nodes}</ol></div>')
def contact(lang):
    o=ORDER[lang];t=L[lang]
    pairs=list(zip(TOP[:1],t['top'][:1]))+list(zip(SERVICES,o['S']))+[('رسالة عامة',t['msg'])]
    opts=f'<option value="">{o["pick"]}</option>'+''.join(f'<option value="{v}">{H.escape(x)}</option>' for v,x in pairs)
    msg=H.escape(json.dumps(o['msg'],ensure_ascii=False),quote=True)
    return (f'<section id="contact" class="cta order2"><p class="kick">{t["ct"]}</p><h2>{t["h"]}</h2><p class="matrix-prose">{t["ctl"]}</p>'
      f'<form id="order" class="ofrm" data-msg="{msg}">'
      f'<label>{o["name"]}<input name="name" required maxlength="80" autocomplete="name"></label>'
      f'<label>{o["phone"]}<input name="phone" type="tel" required maxlength="30" autocomplete="tel" dir="ltr" placeholder="+967"></label>'
      f'<label>{o["biz"]}<input name="business" maxlength="120"></label>'
      f'<label>{o["svc"]}<select name="service" required>{opts}</select></label>'
      f'<label>{t["det"]}<textarea name="details" rows="4" maxlength="1400"></textarea></label>'
      '<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
      f'<button class="go">{o["send"]}</button><a id="waNow" class="btn line" href="https://wa.me/967770976559" target="_blank" rel="noopener">{o["wa"]}</a></form>'
      f'<p id="orderOut" role="status"></p><p><a id="orderWa" class="btn wa" target="_blank" rel="noopener" hidden>{o["wa"]}</a></p><p class="fine">{t["keep"]}</p></section>')
def footer(h,lang):
    m=re.search(r'<footer>(.*?)</footer>',h,re.S)
    if not m: return h
    f=m[1]; t=L[lang]; o=ORDER[lang]
    logo=re.search(r'<a class="logo".*?</a>',f,re.S)[0]; desc=re.search(r'</a>\s*(<p>.*?</p>)',f,re.S)[1]
    nav=re.search(r'<nav>.*?</nav>',f,re.S)[0]
    where=re.search(r'<p class="where">(.*?)</p>',f,re.S)
    wa=re.search(r'<a [^>]*href="(https://wa\.me/[^"]*)"[^>]*>(<svg.*?</svg>)',f,re.S)
    srv=''.join(f'<li>{H.escape(x)}</li>' for x in o['S'][:6])
    pills=(f'<a class="pill2 wa-link" href="{wa[1] if wa else "https://wa.me/967770976559"}" target="_blank" rel="noopener">{wa[2] if wa else ""}<bdi dir="ltr">+967 770 976 559</bdi></a>'
      '<a class="pill2" href="https://www.facebook.com/61552070271795" target="_blank" rel="noopener">Facebook</a>'
      '<a class="pill2" href="https://www.youtube.com/channel/UCCo4e9QV91vd6UV74Gv-HIg" target="_blank" rel="noopener">YouTube</a>')
    new=(f'<footer class="foot2"><div class="fwrap"><div class="fbrand">{logo}{desc}</div>'
      f'<div class="fcard"><h4>{t["ct"]}</h4><div class="pills">{pills}</div>'+(f'<p class="where">{where[1]}</p>' if where else '')+'</div>'
      f'<div class="fcol"><h4>{t["sec"]}</h4>{nav}</div><div class="fcol"><h4>{t["srv"]}</h4><ul>{srv}</ul></div></div>'
      '<p class="fend">© 2026 Lamsa · لمسة</p></footer>')
    return h[:m.start()]+new+h[m.end():]
CROWD_ICON='<svg class="glyph" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle class="tone" cx="9" cy="8" r="3"/><path d="M3.5 19c.5-3.500 2.600-5 5.500-5s5 1.500 5.500 5M16 5.500a3 3 0 0 1 0 5.500M17.500 14.200c1.700.6 2.700 2.200 3 4.800"/></svg>'
def method(h,lang):
    # the services page shows the same five stages as the home circle
    m=re.search(r'<ol class="steps thread">.*?</ol>',h,re.S)
    icons=re.findall(r'<svg.*?</svg>',m[0],re.S); assert len(icons)==4,lang
    li=''.join(f'<li><div class="step-head"><span class="icon-box" aria-hidden="true">{x}</span><b>{"١٢٣٤٥"[i] if lang=="ar" else i+1}</b></div><h3>{H.escape(a)}</h3><p>{H.escape(b)}</p></li>' for i,(x,(a,b)) in enumerate(zip(icons+[CROWD_ICON],STORY[lang]['steps'])))
    return h[:m.start()]+'<ol class="steps thread five">'+li+'</ol>'+h[m.end():]
def apply(h,key):
    lang=re.search(r'<html lang="(\w+)"',h)[1]
    if key in HOME:
        h,a=re.subn(r'<section id="method".*?</section>',lambda m:story(lang),h,count=1,flags=re.S)
        h,b=re.subn(r'<section id="contact" class="cta">.*?</section>',lambda m:contact(lang),h,count=1,flags=re.S)
        assert a==1 and b==1,(key,a,b)
        h,c=re.subn(r'<div class="stage">',lambda m:cycle(lang)+m[0],h,count=1); assert c==1
        # the plan comes before the gallery, so pictures sit lower on the page
        m=re.search(r'<section id="method".*?</section>',h,re.S); sec=m[0]; h=h.replace(sec,'',1)
        assert '<section id="real">' in h; h=h.replace('<section id="real">',sec+'<section id="real">',1)
        if lang in OLD:
            assert OLD[lang] in h,key
            h=h.replace(OLD[lang],L[lang]['keep'])
        h=h.replace('</body>','<script src="/order.js"></script>\n</body>')
    h=footer(h,lang)
    return h.replace('</head>','<link rel="stylesheet" href="/v7.css">\n</head>').replace('</body>','<script src="/motion.js"></script>\n</body>')
