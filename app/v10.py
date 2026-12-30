# Owner request, Dec 30 night (14 notes): banner frame, compact services + service pages, samples row, wizard, footer showpiece.
import re, json, html as H, hashlib, glob, os, urllib.parse
exec(open('app/v10_text.py',encoding='utf-8').read())
LANGS=['ar','en','zh','tr','es']
SLUGS=['video','voice','design','plan','audience','daily','web']
ROOT=os.environ.get('BASE','https://lamsa-ads.pages.dev')

def ic(n,cls=''):
    return f'<svg class="i10 {cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[n]}</svg>'

def url(page,lang):  # page: index|services|order|companies|work|...|svc:slug
    if page.startswith('svc:'):
        s=page[4:]; return f'/service-{s}.html' if lang=='ar' else f'/lang/service-{s}-{lang}.html'
    if page=='index': return '/' if lang=='ar' else f'/lang/{lang}.html'
    return f'/{page}.html' if lang=='ar' else f'/lang/{page}-{lang}.html'

REG={l:{} for l in LANGS}
def T(lang,text,page='services',tag='span',cls=''):
    k='t'+hashlib.sha1(f'{lang}|{text}'.encode()).hexdigest()[:10]
    e=REG[lang].setdefault(k,{'k':k,'t':text,'p':[]})
    if page not in e['p']: e['p'].append(page)
    c=f' class="{cls}"' if cls else ''
    return f'<{tag}{c} data-t="{k}">{H.escape(text,quote=False)}</{tag}>'

def wa(msg): return 'https://wa.me/967770976559?text='+urllib.parse.quote(msg)

def deck(lang):
    s=S[lang]
    return ('<div class="deck" aria-hidden="true">'+''.join(f'<img class="p{i}" src="/media/s-{n}.webp" width="600" height="750" alt="" loading="lazy">' for i,n in enumerate((2,3,1)))+'</div>')

def grid(lang,skip=None):
    return '<div class="sg">'+''.join(
        f'<a class="st" href="{url("svc:"+s,lang)}"><span class="sic">{ic(s)}</span>{T(lang,SV[lang][s][0],tag="b")}{T(lang,SV[lang][s][1],tag="small")}</a>'
        for s in SLUGS if s!=skip)+'</div>'

def services_block(lang):
    a=AUD[lang]
    tabs=''.join(f'<button type="button" role="tab" data-a="{i}" aria-selected="{"true" if i==0 else "false"}">{ic(("person","shop","building")[i])}{T(lang,x[0])}</button>' for i,x in enumerate(a))
    panels=''
    for i,(name,line,chips) in enumerate(a):
        more=f'<a class="amore" href="{url("companies",lang)}">{T(lang,S[lang]["companies"])}</a>' if i==2 else f'<a class="amore" href="{url("order",lang)}">{T(lang,S[lang]["order"])}</a>'
        panels+=(f'<div class="apanel" role="tabpanel" data-a="{i}"{"" if i==0 else " hidden"}>{T(lang,line,tag="p")}<ul>'
                 +''.join(T(lang,c,tag="li") for c in chips)+f'</ul>{more}</div>')
    return (f'<div class="svc2">{deck(lang)}<div class="aud" role="tablist">{tabs}</div>{panels}'
            f'{T(lang,S[lang]["pick"],tag="h3",cls="sgh")}{grid(lang)}</div>')

def service_main(lang,slug):
    name,short,intro,items=SV[lang][slug]; s=S[lang]
    cards=''.join(f'<li><span class="n">{ic("spark")}</span>{T(lang,x)}</li>' for x in items)
    return (f'<section class="sp"><a class="back" href="{url("services",lang)}">{T(lang,s["all"])}</a>'
      f'<div class="sphero"><span class="sic big">{ic(slug)}</span><h1 data-h2>{H.escape(name)}</h1>{T(lang,short,tag="p",cls="lead")}</div>'
      f'{T(lang,intro,tag="p",cls="intro")}{T(lang,s["offer"],tag="h2")}<ul class="offer">{cards}</ul>'
      f'{T(lang,s["terms"],tag="p",cls="fine")}'
      f'<div class="spcta"><a class="wasend" href="{H.escape(wa(s["hello"]+" "+name))}" target="_blank" rel="noopener"><span class="wi">{ic("whatsapp")}</span><span>{T(lang,s["ask"],tag="b")}{T(lang,s["asksub"],tag="small")}</span></a>'
      f'<a class="btn line" href="{url("order",lang)}">{T(lang,s["order"])}</a></div>'
      f'{T(lang,s["others"],tag="h3",cls="sgh")}{grid(lang,slug)}</section>\n')

SOCIAL=[('whatsapp','WhatsApp','https://wa.me/967770976559'),('facebook','Facebook','https://www.facebook.com/61552070271795'),
        ('instagram','Instagram',''),('x','X',''),('tiktok','TikTok',''),('youtube','YouTube','https://www.youtube.com/channel/UCCo4e9QV91vd6UV74Gv-HIg'),('email','Email','')]
def footer(h,lang):
    m=re.search(r'<footer class="foot2">.*?</footer>',h,re.S)
    if not m: return h
    s=S[lang]; f=m[0]
    logo=re.search(r'<a class="logo".*?</a>',f,re.S)[0]
    soc=''
    for k,label,u in SOCIAL:
        attrs=f'href="{u}" target="_blank" rel="noopener"' if u else f'aria-disabled="true" title="{H.escape(s["soon"])}"'
        soc+=f'<a class="sc sc-{k}" data-soc="{k}" {attrs}><span>{ic(k)}</span><small>{label}</small></a>'
    nav=''.join(f'<a{" class=%s" % c if c else ""}{" hidden" if c=="plink" else ""} href="{u}">{T(lang,t,"index")}</a>' for t,u,c in (
        (s['n'][0],url('index',lang),''),(s['n'][1],url('work',lang),''),(s['n'][2],url('services',lang),''),(s['n'][3],url('about',lang),''),
        (s['n'][4],url('contact',lang),''),(s['n'][10],url('plans',lang),'plink'),(s['n'][5],url('account',lang),'myacc'),(s['n'][6],url('order',lang),''),
        (s['n'][7],url('companies',lang),''),(s['n'][8],url('privacy',lang),''),(s['n'][9],f'/portfolio/{lang}.html' if lang!='en' else '/portfolio/index.html','')))
    srv=''.join(f'<a href="{url("svc:"+x,lang)}">{T(lang,SV[lang][x][0],"index")}</a>' for x in SLUGS)
    new=(f'<footer class="foot3"><div class="f3top">{logo}{T(lang,s["slogan"],"index","p")}'
         f'<a class="wasend" href="{H.escape(wa(s["hello"]))}" target="_blank" rel="noopener"><span class="wi">{ic("whatsapp")}</span><span>{T(lang,s["ask"],"index","b")}{T(lang,s["asksub"],"index","small")}</span></a></div>'
         f'<div class="f3soc">{soc}</div>'
         f'<div class="f3cols"><div><h4>{T(lang,s["sec"],"index")}</h4><nav>{nav}</nav></div><div><h4>{T(lang,s["srv"],"index")}</h4><nav>{srv}</nav></div></div>'
         f'<p class="f3where">{ic("pin")}{T(lang,s["where"],"index")}</p><p class="fend">© 2026 Lamsa · لمسة</p></footer>')
    return h[:m.start()]+new+h[m.end():]

def options(h,lang):
    def sel(m):
        opts=f'<option value="">{H.escape(S[lang]["choose"])}</option>'+''.join(f'<option value="{v}">{H.escape(x)}</option>' for v,x in zip(SVALUES,SLABELS[lang]))
        return (m[1]+opts+'</select></label>'+f'<label class="other" hidden>{H.escape(S[lang]["otherl"])}<input name="other" maxlength="150" dir="auto"></label>')
    h=re.sub(r'(<select name="service"[^>]*>).*?</select>(?:</x-t>)?</label>',sel,h,flags=re.S)
    def acc(m):
        d=json.loads(H.unescape(m[1])); d.setdefault('services',{}).update(zip(SVALUES,SLABELS[lang])); return f'data-msg="{H.escape(json.dumps(d,ensure_ascii=False))}"'
    if 'id="acc"' in h: h=re.sub(r'data-msg="([^"]*)"',acc,h,count=1)
    return h

def chips(h,lang):
    s=S[lang]
    for k,vals in (('g',s['goods']),('n',s['needs'])):
        bt=''.join(f'<button type="button" aria-pressed="false">{H.escape(x)}</button>' for x in vals)
        extra=f'<label class="store">{T(lang,s["store"],"index")}<input name="store" maxlength="80" dir="auto" data-label="{H.escape(s["storek"])}"></label>' if k=='g' else ''
        h,n=re.subn(rf'(<div class="chips" role="group" data-k="{k}">).*?</div>',lambda m:m[1]+bt+'</div>'+extra,h,count=1,flags=re.S)
    return h

def send_buttons(h,lang):
    s=S[lang]
    def f(m):
        a=m[0]; open_=a[:a.index('>')+1]
        open_=re.sub(r' data-t="[^"]*"','',open_).replace('class="','class="wasend ',1)
        open_=re.sub(r'\b(btn|wa|line) ','',open_); open_=re.sub(r' (btn|wa|line|wa-link)(?=[ "])','',open_)
        return f'{open_}<span class="wi">{ic("whatsapp")}</span><span>{T(lang,s["send"],"index","b")}{T(lang,s["sendsub"],"index","small")}</span></a>'
    return re.sub(r'<a [^>]*class="(?:btn wa send[^"]*|send btn wa[^"]*)"[^>]*>.*?</a>',f,h,flags=re.S)

def marquee(h,lang):
    m=re.search(r'<div class="real">(.*?</a>)</div>',h,re.S)
    if not m: return h
    one=m[1].replace(' loading="lazy"','')
    two=re.sub(r'<a ',r'<a aria-hidden="true" tabindex="-1" ',one)
    return h[:m.start()]+f'<div class="marq"><div class="mtrack">{one}{two}</div></div>'+h[m.end():]

def banner(h,lang):
    m=re.search(r'(<section class="hero home" id="top"><div class="copy">)(<h1>.*?</h1>\s*<p class="sub"[^>]*>.*?</p>)',h,re.S)
    assert m,'hero '+lang
    return h[:m.start()]+f'{m[1]}<div class="bnr" aria-label="{H.escape(S[lang]["bnr"])}"><div class="bnr-track"><div class="bnr-slide bnr-text">{m[2]}</div></div></div><div class="bnr-dots"></div>'+h[m.end():]

def swap_main(h,body):
    a=h.index('<section',h.index('</header>')); b=h.index('<footer')
    tail=h[a:b]
    keep='</main>\n' if '</main>' in tail else ''
    return h[:a]+body+keep+h[b:]

def run(out):
    pages=[p for p in glob.glob(out+'/*.html')+glob.glob(out+'/lang/*.html')+glob.glob(out+'/portfolio/*.html') if not p.endswith('admin.html')]
    made=[]
    for lang in LANGS:
        src=open(out+url('services',lang)).read()
        for slug in SLUGS:
            name,short=SV[lang][slug][0],SV[lang][slug][1]
            h=swap_main(src,service_main(lang,slug))
            title=f'{name} | {"لمسة" if lang=="ar" else "Lamsa"}'
            h=re.sub(r'<title[^>]*>.*?</title>',lambda m:f'<title>{H.escape(title)}</title>',h,count=1,flags=re.S)
            h=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"(?: data-t="[^"]*")?',lambda m:m[1]+H.escape(short)+'"',h)
            h=re.sub(r'(<meta property="og:title" content=")[^"]*"(?: data-t="[^"]*")?',lambda m:m[1]+H.escape(title)+'"',h)
            h=h.replace(f'{ROOT}{url("services",lang)[:-5]}"',f'{ROOT}{url("svc:"+slug,lang)[:-5]}"')
            h=re.sub(r'<nav class="langs".*?</nav>',lambda m:re.sub(r'href="[^"]*"( hreflang="(\w+)")',lambda a:f'href="{url("svc:"+slug,a[2])}"{a[1]}',m[0]),h,count=1,flags=re.S)
            p=out+url('svc:'+slug,lang); open(p,'w').write(h); pages.append(p); made.append(url('svc:'+slug,lang)[:-5])
    for p in pages:
        rel=p[len(out)+1:-5]; h=open(p).read()
        lang=re.search(r'<html lang="(\w+)"',h)[1]
        h=re.sub(r',\s*"telephone":\s*"[^"]*"','',h)
        if rel in ('index','404') or re.fullmatch(r'lang/(en|zh|tr|es)',rel):
            if rel!='404':
                h=banner(h,lang); h=marquee(h,lang)
        if rel in ('index','services') or re.fullmatch(r'lang/((services-)?(en|zh|tr|es))',rel):
            h,n=re.subn(r'<div class="tiles">.*?</(?:a|article)></div></section>',lambda m:services_block(lang)+'</section>',h,count=1,flags=re.S)
            assert n==1,('tiles',rel)
            if 'services' in rel:
                h=re.sub(r'<section[^>]*>(?:(?!</section>).)*?<ol class="steps thread five">.*?</section>\n?','',h,count=1,flags=re.S)
        h=chips(h,lang)
        h=send_buttons(h,lang)
        h=options(h,lang)
        h=footer(h,lang)
        h=h.replace('</head>','<link rel="stylesheet" href="/v10.css">\n</head>',1).replace('</body>','<script src="/v10.js"></script>\n</body>',1)
        open(p,'w').write(h)
    js=open(out+'/site.js').read()
    a='[f.dataset.hello, ...extra, '; assert a in js
    js=js.replace(a,a+"(f.querySelector('[name=store]')?.value.trim()?f.querySelector('[name=store]').dataset.label+': '+f.querySelector('[name=store]').value.trim():''), ")
    a="form?.addEventListener('input',refresh);"; assert a in js
    open(out+'/site.js','w').write(js.replace(a,a+"pick.addEventListener('input',refresh);"))
    for f in ('v10.css','v10.js'): open(out+'/'+f,'w').write(open('app/'+f,encoding='utf-8').read())
    tx=json.load(open(out+'/texts.json',encoding='utf-8'))
    for l in LANGS:
        have={e['k'] for e in tx[l]}; tx[l]+=[e for k,e in REG[l].items() if k not in have]
    json.dump(tx,open(out+'/texts.json','w'),ensure_ascii=False,separators=(',',':'))
    sm=open(out+'/sitemap.xml').read()
    open(out+'/sitemap.xml','w').write(sm.replace('</urlset>',''.join(f'<url><loc>{ROOT}{u}</loc></url>' for u in made)+'</urlset>'))
    print('v10 pages',len(pages),'services',len(made))
