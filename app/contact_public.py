from pathlib import Path
import re

EMAIL='lamsa.ads.ye@gmail.com'
CHANNEL='https://whatsapp.com/channel/0029Vb9GxuZI1rcm8b3tsR2e'
LABELS={
 'ar':('تابع القناة','راسلنا بالبريد','نموذج الطلب','البريد الإلكتروني','أرسل لنا طلبك من النموذج أو راسلنا بالبريد.'),
 'en':('Follow the channel','Email us','Request form','Email','Use the request form or contact us by email.'),
 'zh':('关注频道','发送邮件','提交需求','邮件','请提交需求或发送邮件联系我们。'),
 'tr':('Kanalı takip et','E-posta gönder','Talep formu','E-posta','Talep formunu kullanın veya e-posta gönderin.'),
 'es':('Seguir el canal','Escríbenos por correo','Formulario de solicitud','Correo electrónico','Usa el formulario de solicitud o escríbenos por correo.')}
MAIL_ICON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>'
CHANNEL_ICON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 4h16v12H9l-5 4V4zM8 8h8M8 12h5"/></svg>'

def pair(lang):
    cn,ml,_,_,_=LABELS[lang]
    return (f'<span class="contact-pair"><a class="contact-action" href="{CHANNEL}" target="_blank" rel="noopener noreferrer">{CHANNEL_ICON}<span>{cn}</span></a>'
            f'<a class="contact-action" href="mailto:{EMAIL}">{MAIL_ICON}<span>{ml}</span></a></span>')

# The original templates use a local marker for legacy contact controls. Resolve
# it once, late in the build, after all page and language variants are generated.
LEGACY=re.compile(r'<a\b(?=[^>]*href="#contact-by-email(?:\?[^"<>]*)?")[^>]*>.*?</a>',re.S)
OLD_TEXT={
 'ar':{'راسلنا على واتساب':'راسلنا بالبريد','أرسلها على واتساب':'أرسلها بالبريد','أكمل على واتساب':'تابع بالبريد','تفتح المحادثة برسالتك':'تفتح مسودة بريد','راسلنا على واتساب.':'راسلنا بالبريد الإلكتروني.','بمراسلتنا على واتساب':'بمراسلتنا بالبريد الإلكتروني','والتفاصيل على واتساب':'والتفاصيل في نموذج الطلب','رسالتك جاهزة، فقط أرسلها':'سنرد عليك بالبريد'},
 'en':{'Message us on WhatsApp':'Email us','Send on WhatsApp':'Send by email','Continue on WhatsApp':'Continue by email','Opens the chat with your message':'Opens a draft email','Message us on WhatsApp.':'Email us.','Message us on WhatsApp to have them deleted.':'Email us to have them deleted.','Your message is ready to send':'We will reply by email'},
 'zh':{'通过 WhatsApp 联系我们':'通过电子邮件联系我们','用 WhatsApp 联系我们':'用电子邮件联系我们','发送到 WhatsApp':'通过邮件发送','打开聊天并带上您的消息':'打开邮件草稿','在 WhatsApp 确认':'邮件联系','您的消息已准备好发送':'我们将通过邮件回复'},
 'tr':{'WhatsApp’tan yazın':'E-posta gönderin','WhatsApp’tan gönder':'E-posta gönder','WhatsApp’tan devam et':'E-postayla devam et','Sohbet mesajınızla açılır':'Bir e-posta taslağı açılır'},
 'es':{'Escríbanos por WhatsApp':'Escríbanos por correo','Escríbenos por WhatsApp':'Escríbenos por correo','Enviar por WhatsApp':'Enviar por correo','Abre el chat con su mensaje':'Abre un borrador de correo','Confirmar por WhatsApp':'Contactar por correo'}}

PRIVACY={
 'ar':('يُفتح في واتساب وأنت ترسله بنفسك، وبعدها تنطبق سياسة واتساب.','تُفتح مسودة في تطبيق بريدك، وأنت تقرر إن كنت سترسلها.'),
 'en':('it opens in WhatsApp and you send it yourself, and then WhatsApp’s policy applies.','it opens an email draft and you decide whether to send it.'),
 'zh':('它会在 WhatsApp 中打开，由您自己发送，之后适用 WhatsApp 的政策。','它会打开邮件草稿，您可以自行决定是否发送。'),
 'tr':('WhatsApp’ta açılır, siz gönderirsiniz ve sonrasında WhatsApp politikası geçerlidir.','bir e-posta taslağı açılır ve göndermeye siz karar verirsiniz.'),
 'es':('se abre en WhatsApp y usted lo envía; después se aplica la política de WhatsApp.','se abre un borrador de correo y usted decide si lo envía.')}
MORE_COPY={
 'ar':{},
 'en':{'write to us on WhatsApp':'email us','and the details on WhatsApp':'and the details by email','It opens in WhatsApp, where you decide whether to send it.':'It opens an email draft, which you can choose whether to send.','Ask us on WhatsApp to delete them.':'Email us to have them deleted.'},
 'zh':{'详情在 WhatsApp 上聊':'详情请发邮件','信息将在 WhatsApp 中打开，由您决定是否发送。':'将打开邮件草稿，由您决定是否发送。'},
 'tr':{'ayrıntılar WhatsApp’ta':'ayrıntıları e-postayla gönderin','Mesaj WhatsApp’ta açılır ve göndermeye siz karar verirsiniz.':'Bir e-posta taslağı açılır; göndermeye siz karar verirsiniz.'},
 'es':{'escríbanos por WhatsApp':'escríbanos por correo','los detalles por WhatsApp':'los detalles por correo','El mensaje se abre en WhatsApp y usted decide si lo envía.':'Se abre un borrador de correo y usted decide si lo envía.','Pide por WhatsApp que los borremos.':'Pide por correo que los borremos.','Puede pedir que los borremos por WhatsApp.':'Puede pedir por correo que los borremos.'}}

def reword(h,lang):
    h=h.replace(*PRIVACY[lang]); fixes=OLD_TEXT[lang]|MORE_COPY[lang]
    for old,new in sorted(fixes.items(),key=lambda x:-len(x[0])):h=h.replace(old,new)
    return h

# Honest notice for the private follow-up links (see /r/ in the worker).
LINKS={
 'ar':('ملفات تعريف ارتباط','استثناء واحد: قد ترسل لمسة إلى مؤسسة رابطاً خاصاً بها، يسجل وقت فتحه وبلد الاتصال لنعرف أن العرض فُتح، دون حفظ عنوان IP.'),
 'en':('cookies','One exception: Lamsa may send an organisation its own link, which records when it was opened and the country of the connection, so we know the offer was opened. No IP address is stored.'),
 'zh':('Cookie','唯一例外：Lamsa 可能向某个机构发送专属链接，该链接会记录打开时间和连接所在国家，以便我们知道报价已被打开，不保存 IP 地址。'),
 'tr':('çerez','Tek istisna: Lamsa bir kuruma özel bir bağlantı gönderebilir; bu bağlantı, teklifin açıldığını bilmemiz için açılma zamanını ve bağlantının ülkesini kaydeder. IP adresi saklanmaz.'),
 'es':('cookies','Una excepción: Lamsa puede enviar a una organización un enlace propio, que registra cuándo se abre y el país de la conexión, para saber que la oferta se abrió. No se guarda la dirección IP.')}

def run(out):
    out=Path(out)
    for p in out.rglob('*.html'):
        if p.name=='admin.html':continue
        h=p.read_text(encoding='utf-8'); found=re.search(r'<html lang="([a-z]+)"',h)
        lang=found[1] if found and found[1] in LABELS else 'ar'
        home=p.relative_to(out).as_posix() in ('index.html','lang/en.html','lang/zh.html','lang/tr.html','lang/es.html')
        order='/order' if lang=='ar' else '/lang/order-'+lang
        _,ml,ol,_,_=LABELS[lang]
        h=re.sub(r'<a\b(?=[^>]*\bdata-soc="whatsapp")[^>]*>.*?</a>','',h,flags=re.S)
        h=re.sub(r'<a\b(?=[^>]*\bid="(?:waNow|orderWa|b2bWa)")[^>]*>.*?</a>','',h,flags=re.S)
        h=re.sub(r'\sdata-wa="[^"]*"','',h)
        # The home pair occupies the original hero contact position. No duplicate channel below.
        if home:
            a=h.index('<p class="row">'); b=h.index('</p>',a)
            chunk,n=LEGACY.subn(lambda _:pair(lang),h[a:b],count=1)
            if not n:raise ValueError('missing hero contact: '+str(p))
            h=h[:a]+chunk+h[b:]
        def legacy(m):
            txt=m[0]; o=txt[:txt.index('>')+1]; label=re.sub(r'<[^>]*>','',txt).strip()
            if 'class="sc ' in o or 'class="pill2 ' in o:return ''
            # This also handles the old dock and service-footer variants. The dock retains its separate request button.
            if 'class="btn wa' in o and ('pick-aware' in o or 'wa-link' in o):return ''
            if 'class="wasend"' in o and not home and '<footer class="foot3">' in h[:m.start()] and '</footer>' not in h[h.index('<footer class="foot3">'):m.start()]:return pair(lang)
            if 'class="wasend"' in o and '<footer class="foot3">' in h[:m.start()] and '</footer>' not in h[h.index('<footer class="foot3">'):m.start()]:return ''
            if ' send' in o or 'class="send' in o:return f'<a class="btn line pick-email" href="mailto:{EMAIL}">{ml}</a>'
            if 'class="more' in o and label:return f'<a class="more" href="{order}">{ol}</a>'
            return f'<a class="btn line" href="mailto:{EMAIL}">{ml}</a>'
        h=LEGACY.sub(legacy,h)
        # Contact details list: the former WhatsApp row now names the email route.
        h=re.sub(r'<dt[^>]*>(?:واتساب|WhatsApp)</dt><dd>.*?</dd>',lambda _:f'<dt>{LABELS[lang][3]}</dt><dd><a class="more" href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></dd>',h,flags=re.S)
        h=reword(h,lang)
        if p.stem=='privacy' or p.stem.startswith('privacy-'):
            mark,note=LINKS[lang]
            m=next((m for m in re.finditer(r'<p\b[^>]*>.*?</p>',h,re.S) if mark in m[0]),None)
            assert m,'privacy notice anchor: '+str(p)
            h=h[:m.end()]+f'<p>{note}</p>'+h[m.end():]
        p.write_text(h,encoding='utf-8')
    css=out/'site.css'
    css.write_text(css.read_text(encoding='utf-8')+'''\n.sc[aria-disabled=true]{display:none!important}.contact-pair{display:inline-grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;max-width:100%;vertical-align:middle}.contact-action{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:9px 14px;border:1px solid #7a511d;border-radius:12px;background:#7a511d;color:#fff7eb!important;text-decoration:none;font-size:.9rem;font-weight:750;text-align:center;line-height:1.25}.contact-action:hover{background:#4e3419;border-color:#4e3419}.contact-action:focus-visible{outline:2px solid var(--ink);outline-offset:3px}.contact-action svg{width:18px;height:18px;flex:none}.hero .contact-pair{flex:0 1 auto}.offer-hero .contact-pair{margin-block:12px;display:grid;width:max-content}.offer-view .contact-action{font-size:.91rem}@media(max-width:480px){.contact-action{padding-inline:9px;gap:5px}.contact-action svg{width:16px;height:16px}}\n''',encoding='utf-8')
