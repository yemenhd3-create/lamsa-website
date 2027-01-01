import hashlib
"""Build link-only sales pages from an explicitly supplied private offer directory."""
from pathlib import Path
import json, os, re, shutil
from html import escape as e
from contact_public import pair

REGIONS = {'yemen','gulf','china','international'}
EXTRAS = {'ar':['تصميم إضافي','فيديو قصير إضافي','إعلان صوتي إضافي','صفحة إضافية للنشر شهرياً'], 'en':['Extra design','Extra short video','Extra voice ad','Extra page published to, per month']}
STAGES = {'ar':[
('الطلب','نرد خلال يوم عمل','أسئلة عن نشاطكم وهدفكم','لا شيء'),
('العرض','خلال يومي عمل','عرض مكتوب بالباقة والسعر والمحتوى والشروط','لا شيء'),
('البدء','عند موافقتكم','موافقة كتابية وإيصال','50%'),
('المواد','3 أيام عمل منكم','الشعار والصور والأسعار، وشخص واحد يعتمد','لا شيء'),
('الفكرة والخطة','يومان بعد المواد','خطة الشهر وفكرة كل مادة، تعتمدونها','لا شيء'),
('الإنتاج','أول نماذج خلال 3 أيام من الاعتماد، والباقي خلال 30 يوماً','التصاميم، ونص الفيديو قبل إنتاجه','30% عند تسليم 40%، و20% عند تسليم 70%'),
('المراجعة والقبول','3 أيام عمل، ثم تذكير ويومان','جولتا تعديل، وخطؤنا مجاني','لا شيء'),
('النشر','حسب الجدول','لا نشر دون موافقة مكتوبة','ميزانية الإعلان للمنصة مباشرة'),
('الإقفال','آخر الشهر','كشف بالمسلّم وتقرير، وتسليم المواد بعد السداد','أي رصيد متبقٍ'),
('التجديد','قبل الشهر التالي بـ7 أيام','خطة الشهر التالي، أو إزالة صلاحياتنا','بموافقتكم فقط')],
'en':[
('Request','Reply within 1 working day','Questions about your business and goal','None'),
('Offer','Within 2 working days','Written offer: package, price, content, terms','None'),
('Start','On your approval','Written approval and receipt','50%'),
('Materials','3 working days from you','Logo, photos, prices, one approver','None'),
('Idea and plan','2 days after materials','Monthly plan and the idea behind each item; you approve','None'),
('Production','First samples 3 days after approval, rest within 30 days','Designs, and video scripts before production','30% at 40% delivered, 20% at 70% delivered'),
('Review and acceptance','3 working days, then reminder and 2 days','Two revision rounds; our mistakes are free','None'),
('Publishing','Per the plan','Nothing published without written approval','Ad budget paid to the platform directly'),
('Closing','End of month','Delivery statement and report; items released once paid','Any balance'),
('Renewal','7 days before next month','Next plan, or we remove our access','Only with your approval')]}
PAYMENT = {
'yemen':'50% قبل البدء، و50% في اليوم 15 وقبل تسليم بقية المواد. للمنظمات التي تعمل بأمر شراء: 30% مع الأمر، و70% خلال 15 يوماً من التسليم. السعر بالدولار، ويُدفع به أو بالسعودي أو بالريال اليمني بسعر منطقة العميل يوم الدفع. رسوم التحويل على العميل.',
'gulf':'50% قبل البدء، و30% عند تسليم 40% من مواد الشهر، و20% عند تسليم 70% منها. السعر بالريال السعودي، ويُدفع به أو بما يعادله بالدولار يوم الدفع. رسوم التحويل على العميل.',
'china':"50% before the start, 30% when 40% of the month's items are delivered, and 20% when 70% are delivered. Prices are in Chinese yuan (CNY), payable in CNY or the US dollar equivalent on the day of payment. Transfer fees are paid by the client.",
'international':"50% before the start, 30% when 40% of the month's items are delivered, and 20% when 70% are delivered. Prices are in US dollars. Transfer fees are paid by the client."}

def render(region, d, terms, downloadable=False):
    ar = d['lang']=='ar'
    home = '/' if ar else '/lang/en'
    form = '/companies#request' if ar else '/lang/companies-en#request'
    brand = 'لمسة' if ar else 'Lamsa'
    tagline = 'وكالة تسويق محلية برؤية عالمية' if ar else 'A local marketing agency with a global vision'
    intro = ('أنت لا تدفع مقابل تصميم، بل تدفع مقابل فكرة. فكل الأفكار موجودة، ولكن الفكرة المميزة… لمسة.' if ar else 'You are not paying for a design, you are paying for an idea. Ideas are everywhere, but the distinctive idea is… Lamsa.')
    sub = 'السعر هو ثمن الفكرة. نبدأ معكم بها، ونريد أن نكبر معاً.' if ar else 'The price is for the idea. We start with it, and we want to grow with you.'
    monthly,add,work,pay,download,request,contact = (('الباقات الشهرية','إضافات بسعر ثابت','مراحل العمل من الطلب إلى التسليم','الدفع','حمّل العرض الكامل (PDF)','اطلب عرضاً لشركتك','للتواصل') if ar else ('Monthly packages','Fixed-price extras','From request to delivery','Payment','Download the full offer (PDF)','Request an offer for your company','Contact'))
    plan = 'فكرة لكل مادة ضمن خطة محتوى شهرية نعتمدها معكم قبل الإنتاج.' if ar else 'An idea behind every item, within a monthly content plan agreed with you before production.'
    note = ('سعر افتتاحي شهري لأول 3 أشهر، وسعر ما بعدها نتفق عليه قبل نهاية الشهر الثالث. ميزانية الإعلان الممول خارج الباقة. التصوير الميداني غير مشمول. العرض صالح 30 يوماً. الطلب المستعجل خلال 24 ساعة بزيادة 50%.'+(' المحتوى بالعربية.' if region=='gulf' else '') if ar else 'Prices are monthly opening prices for the first 3 months; the price after that is agreed before the end of month three. Content is in English or Arabic; other languages are not included. Paid ad budget is separate. On-site filming is not included. This offer is valid for 30 days. Rush delivery within 24 hours: +50%.')
    def money(n, unit):
        return f'<bdi dir="ltr">{n:,} {unit}</bdi>'
    cards = ''.join(f'<article><h3>{e(p[0])}</h3><p class="amount">{money(p[1],d["unit"])}{(" <small>("+money(p[4],"SAR")+")</small>") if len(p)>4 else ""}</p><span>{"شهرياً" if ar else "per month"}</span><p>{e(p[3] if len(p)>3 else plan)}</p><p><b>{"المحتوى الشهري:" if ar else "Each month:"}</b> {e(p[2])}</p></article>' for p in d['tiers'])
    extras = ''.join(f'<div><dt>{e(k)}</dt><dd>{money(n,d["extraUnit"])}</dd></div>' for k,n in zip(EXTRAS[d['lang']],d['extras']))
    stages = ''.join(f'<li><h3>{e(a)}</h3><p><b>{e(b)}</b></p><p>{e(c)}</p><p class="stpay">{pay}: {e("50% في اليوم 15 وقبل تسليم بقية المواد" if region=="yemen" and i==5 else p)}</p></li>' for i,(a,b,c,p) in enumerate(STAGES[d['lang']]))
    termtitle = 'شروط التسليم والقبول' if ar else 'Delivery and acceptance terms'
    termhtml = ''.join(f'<details><summary>{i}. {e(t)}</summary><ul>'+''.join(f'<li>{e(p)}</li>' for p in clauses)+'</ul></details>' for i,(t,clauses) in enumerate(terms,1))
    url=f'/offer-{d["key"]}'
    pdf_link=f'<p><a class="btn line" href="{url}.pdf" download="lamsa-offer-{region}.pdf">{download}</a></p>' if downloadable else ''
    preview='باقات شهرية من لمسة للمؤسسات والشركات. اطّلع على التفاصيل وتواصل معنا.' if ar else 'Lamsa monthly social media packages for companies. See the details and contact us.'
    return f'''<!doctype html><html lang="{d['lang']}" dir="{'rtl' if ar else 'ltr'}" data-theme="cream"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet"><meta name="referrer" content="same-origin">
<meta name="theme-color" content="#f5efe6"><title>{e(d['title'])} | {brand}</title>
<meta name="description" content="{preview}"><meta property="og:type" content="website"><meta property="og:site_name" content="{brand}"><meta property="og:title" content="{e(d['title'])}"><meta property="og:description" content="{preview}"><meta property="og:url" content="https://lamsa-ads.pages.dev{url}"><meta property="og:image" content="https://lamsa-ads.pages.dev/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><link rel="apple-touch-icon" href="/icon.png">
<link rel="icon" href="/favicon.ico"><link rel="stylesheet" href="/site.css"><link rel="stylesheet" href="/panel.css"><link rel="stylesheet" href="/offers.css"></head>
<body class="offer-view"><main class="offer"><div class="offer-head"><a href="{home}"><img width="120" src="/media/logo-dark.webp" alt="{brand}"></a><span>{tagline}</span></div>
<div class="offer-hero"><h1>{e(d['title'])}</h1><p>{intro}</p><p>{sub}</p><a class="btn" href="{form}">{request}</a>{pair(d["lang"])}</div>
<div class="offer-section"><h2>{monthly}</h2><div class="offer-cards">{cards}</div><p class="offer-note">{note}</p></div>
<div class="offer-section"><h2>{add}</h2><dl class="offer-extras">{extras}</dl></div>
<div class="offer-section"><h2>{pay}</h2><p>{e(PAYMENT[region])}</p><h2>{work}</h2><ol class="offer-stages">{stages}</ol></div>
<div class="offer-section"><h2>{termtitle}</h2>{termhtml}{pdf_link}</div>
<footer class="offer-section"><h2>{contact}</h2><p><a dir="ltr" href="mailto:lamsa.ads.ye@gmail.com">lamsa.ads.ye@gmail.com</a></p></footer></main>
<script src="/mascot.js"></script><script src="/chat.js"></script></body></html>'''

def run(out):
    out = Path(out)
    worker = out/'_worker.js'
    source=worker.read_text(encoding='utf-8')
    assert source.count('/*__OFFER_ENGINE__*/') == 1
    source=source.replace('/*__OFFER_ENGINE__*/',Path('app/offer-replies.js').read_text(encoding='utf-8'))
    assert source.count('/*__OFFERS__*/{}')==1
    folder = os.environ.get('LAMSA_OFFERS_DIR')
    if not folder:
        worker.write_text(source,encoding='utf-8')
        return
    p=Path(folder)
    data=json.loads((p/'data.json').read_text(encoding='utf-8'))
    keys=json.loads((p/'keys.json').read_text(encoding='utf-8'))
    assert set(data)==set(keys)==REGIONS
    assert len(set(keys.values()))==4 and all(re.fullmatch('[a-f0-9]{32}', k) for k in keys.values())
    config={}
    for region, d in data.items():
        d['key']=keys[region]
        terms=json.loads((p/f'{region}-terms.json').read_text(encoding='utf-8'))
        assert len(terms)==10 and len(d['tiers'])==3 and len(d['extras'])==4
        for _,clauses in terms:
            for i,clause in enumerate(clauses):
                clauses[i]=clause.replace('رسالة بريد أو واتساب','رسالة بريد إلكتروني').replace('an email or WhatsApp message','an email')
        pdf=p/f'{region}.public.pdf'
        (out/f'offer-{d["key"]}.html').write_text(render(region,d,terms,pdf.is_file()),encoding='utf-8')
        if pdf.is_file():shutil.copyfile(pdf,out/f'offer-{d["key"]}.pdf')
        config[region]={**d,'payment':PAYMENT[region]}
    empty='/*__TRACKS__*/{"codes":{},"key":""}'
    assert source.count(empty)==1
    if (p/'tracks.json').is_file():
        t=json.loads((p/'tracks.json').read_text(encoding='utf-8'))
        assert all(re.fullmatch('[a-z0-9]{8}',c) and (r in REGIONS or r in ('/order.html','/lang/companies-en.html')) for c,r in t['codes'].items()) and len(t['key'])>=24
        source=source.replace(empty,json.dumps({'codes':t['codes'],'key':hashlib.sha256(t['key'].encode()).hexdigest()}))
    else: assert not os.environ.get('REQUIRE_LAMSA_OFFERS'),'Missing tracks.json'
    worker.write_text(source.replace('/*__OFFERS__*/{}',json.dumps(config,ensure_ascii=False)),encoding='utf-8')
    shutil.copyfile('app/offers.css',out/'offers.css')
