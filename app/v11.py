# Owner round, Dec 31: light home (details open on tap), tap-only service list, quiet 3D icons and service art.
# The licensed artwork is NOT in git (public repo). Point LAMSA_PRIVATE at the private folder; without it the build keeps the line icons.
import glob, hashlib, html as H, json, os, re, shutil
PRIV=os.environ.get('LAMSA_PRIVATE','/workspace/lamsa-private')
LANGS=['ar','en','zh','tr','es']
ICON={'video':'image','voice':'mic','design':'cube','plan':'calendar','audience':'user','daily':'notification','web':'compass'}
FOLDS={
 'how':('chat',{'ar':('كيف تولد حملتك','خمس محطات، اضغط لتشاهدها'),'en':('How your campaign is born','Five stops, tap to see them'),'zh':('您的营销活动如何诞生','五个步骤，点击查看'),'tr':('Kampanyanız nasıl doğar','Beş durak, görmek için dokunun'),'es':('Cómo nace tu campaña','Cinco paradas, toca para verlas')}),
 'compare':('image',{'ar':('لمسة واحدة تقلب الموازين','قبل وبعد، اسحب وشاهد'),'en':('One touch changes everything','Before and after, drag to see'),'zh':('一次点睛，大不相同','前后对比，拖动查看'),'tr':('Tek dokunuş fark yaratır','Önce ve sonra, sürükleyip görün'),'es':('Un toque lo cambia todo','Antes y después, desliza para ver')}),
 'sectors':('cart',{'ar':('نماذج حسب محلك','اضغط لتشاهد ما يناسبك'),'en':('Samples for your shop','Tap to find yours'),'zh':('按店铺类型看示例','点击查看适合您的'),'tr':('Dükkânınıza göre örnekler','Sizinkini görmek için dokunun'),'es':('Ejemplos según tu tienda','Toca para ver el tuyo')}),
}
PICK={'ar':'اختر الخدمة','en':'Choose a service','zh':'选择服务','tr':'Hizmet seçin','es':'Elige un servicio'}
REG={l:{} for l in LANGS}
def T(lang,text,tag):
    k='t'+hashlib.sha1(f'{lang}|{text}'.encode()).hexdigest()[:10]
    REG[lang].setdefault(k,{'k':k,'t':text,'p':['index']})
    return f'<{tag} data-t="{k}">{H.escape(text,quote=False)}</{tag}>'
def have(kind,n): return os.path.exists(f'{PRIV}/{kind}/{n}.webp')
def icon(n,cls='m3'):
    return f'<img class="{cls}" src="/m3/i-{n}.webp" width="176" height="176" alt="" loading="lazy" decoding="async">'

def cut(h,start):
    """take one balanced element that begins at the regex match; return (html without it, element)"""
    m=re.search(start,h)
    if not m: return h,''
    tag=re.match(r'<(\w+)',m[0])[1]; depth=0
    for t in re.finditer(rf'<(/?){tag}\b[^>]*>',h[m.start():]):
        depth+=-1 if t[1] else 1
        if depth==0:
            a,b=m.start(),m.start()+t.end(); return h[:a]+h[b:],h[a:b]
    raise AssertionError('unbalanced '+start)

def folds(h,lang):
    h,cycle=cut(h,r'<div class="cycle">')
    h,method=cut(h,r'<section id="method"')
    h,compare=cut(h,r'<section id="compare"')
    h,sectors=cut(h,r'<section id="sectors"')
    assert cycle and method and compare and sectors,('home parts',lang)
    body={'how':cycle+method,'compare':compare,'sectors':sectors}
    out='<div class="folds">'
    for k,(ic,txt) in FOLDS.items():
        title,sub=txt[lang]
        pic=icon(ic) if have('icons',ic) else '<span class="m3 dot"></span>'
        out+=f'<details class="fold" id="fold-{k}"><summary>{pic}<span>{T(lang,title,"b")}{T(lang,sub,"small")}</span><i aria-hidden="true"></i></summary><div class="fbody">{body[k]}</div></details>'
    out+='</div>'
    i=h.index('<section id="faq"')
    return h[:i]+out+h[i:]

def art(h):
    for slug,n in ICON.items():
        if have('icons',n):
            h=re.sub(rf'(<a class="st" href="[^"]*service-{slug}(?:-\w\w)?\.html"><span class="sic)(">)<svg.*?</svg>',lambda m:m[1]+' has3'+m[2]+icon(n),h,flags=re.S)
    return h

def run(out):
    os.makedirs(out+'/m3',exist_ok=True)
    for kind,p in (('icons','i-'),('art','v-')):
        for f in glob.glob(f'{PRIV}/{kind}/*.webp'): shutil.copy(f,f'{out}/m3/{p}{os.path.basename(f)}')
    for page in glob.glob(out+'/*.html')+glob.glob(out+'/lang/*.html'):
        if page.endswith('admin.html'): continue
        rel=page[len(out)+1:-5]; h=open(page).read(); lang=re.search(r'<html lang="(\w+)"',h)[1]
        if rel=='index' or re.fullmatch(r'lang/(en|zh|tr|es)',rel): h=folds(h,lang)
        h=art(h)
        m=re.fullmatch(r'(?:lang/)?service-([a-z]+)(?:-(?:en|zh|tr|es))?',rel)
        if m:
            slug=m[1]
            if have('icons',ICON[slug]):
                h=re.sub(r'<span class="sic big"><svg.*?</svg></span>',lambda _:'<span class="sic big has3">'+icon(ICON[slug])+'</span>',h,count=1,flags=re.S)
            if have('art',slug):
                h,n=re.subn(r'(<p class="intro")',lambda x:f'<img class="sart" src="/m3/v-{slug}.webp" width="520" height="420" alt="" loading="lazy" decoding="async">'+x[1],h,count=1); assert n,rel
        h=h.replace('<select name="service"',f'<select data-pick="{H.escape(PICK[lang])}" name="service"')
        h=h.replace('</head>','<link rel="stylesheet" href="/v11.css">\n</head>',1).replace('</body>','<script src="/v11.js"></script>\n</body>',1)
        open(page,'w').write(h)
    for f in ('v11.css','v11.js'): shutil.copy('app/'+f,out+'/'+f)
    tx=json.load(open(out+'/texts.json',encoding='utf-8'))
    for l in LANGS:
        seen={e['k'] for e in tx[l]}; tx[l]+=[e for k,e in REG[l].items() if k not in seen]
    json.dump(tx,open(out+'/texts.json','w'),ensure_ascii=False,separators=(',',':'))
    print('v11 done')
