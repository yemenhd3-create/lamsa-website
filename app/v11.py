# Owner round, Dec 31: light home (details open on tap), tap-only service list, quiet brand icons.
# Icons: Phosphor duotone, MIT licence (c) Phosphor Icons, https://github.com/phosphor-icons/core , inlined so they cost no requests.
import glob, hashlib, html as H, json, os, re, shutil
LANGS=['ar','en','zh','tr','es']
SVG={'video': '<path d="M200,72V184a8,8,0,0,1-8,8H32a8,8,0,0,1-8-8V72a8,8,0,0,1,8-8H192A8,8,0,0,1,200,72Z" class="g"/><path d="M251.77,73a8,8,0,0,0-8.21.39L208,97.05V72a16,16,0,0,0-16-16H32A16,16,0,0,0,16,72V184a16,16,0,0,0,16,16H192a16,16,0,0,0,16-16V159l35.56,23.71A8,8,0,0,0,248,184a8,8,0,0,0,8-8V80A8,8,0,0,0,251.77,73ZM192,184H32V72H192V184Zm48-22.95-32-21.33V116.28L240,95Z"/>', 'voice': '<path d="M168,64v64a40,40,0,0,1-40,40h0a40,40,0,0,1-40-40V64a40,40,0,0,1,40-40h0A40,40,0,0,1,168,64Z" class="g"/><path d="M128,176a48.05,48.05,0,0,0,48-48V64a48,48,0,0,0-96,0v64A48.05,48.05,0,0,0,128,176ZM96,64a32,32,0,0,1,64,0v64a32,32,0,0,1-64,0Zm40,143.6V240a8,8,0,0,1-16,0V207.6A80.11,80.11,0,0,1,48,128a8,8,0,0,1,16,0,64,64,0,0,0,128,0,8,8,0,0,1,16,0A80.11,80.11,0,0,1,136,207.6Z"/>', 'design': '<path d="M224,32c0,32.81-31.64,67.43-58.64,91.05A84.39,84.39,0,0,0,133,90.64C156.57,63.64,191.19,32,224,32Z" class="g"/><path d="M232,32a8,8,0,0,0-8-8c-44.08,0-89.31,49.71-114.43,82.63A60,60,0,0,0,32,164c0,30.88-19.54,44.73-20.47,45.37A8,8,0,0,0,16,224H92a60,60,0,0,0,57.37-77.57C182.3,121.31,232,76.08,232,32ZM92,208H34.63C41.38,198.41,48,183.92,48,164a44,44,0,1,1,44,44Zm32.42-94.45q5.14-6.66,10.09-12.55A76.23,76.23,0,0,1,155,121.49q-5.9,4.94-12.55,10.09A60.54,60.54,0,0,0,124.42,113.55Zm42.7-2.68a92.57,92.57,0,0,0-22-22c31.78-34.53,55.75-45,69.9-47.91C212.17,55.12,201.65,79.09,167.12,110.87Z"/>', 'plan': '<path d="M216,48V88H40V48a8,8,0,0,1,8-8H208A8,8,0,0,1,216,48Z" class="g"/><path d="M208,32H184V24a8,8,0,0,0-16,0v8H88V24a8,8,0,0,0-16,0v8H48A16,16,0,0,0,32,48V208a16,16,0,0,0,16,16H208a16,16,0,0,0,16-16V48A16,16,0,0,0,208,32ZM72,48v8a8,8,0,0,0,16,0V48h80v8a8,8,0,0,0,16,0V48h24V80H48V48ZM208,208H48V96H208V208Zm-38.34-85.66a8,8,0,0,1,0,11.32l-48,48a8,8,0,0,1-11.32,0l-24-24a8,8,0,0,1,11.32-11.32L116,164.69l42.34-42.35A8,8,0,0,1,169.66,122.34Z"/>', 'audience': '<path d="M168,144a40,40,0,1,1-40-40A40,40,0,0,1,168,144ZM64,56A32,32,0,1,0,96,88,32,32,0,0,0,64,56Zm128,0a32,32,0,1,0,32,32A32,32,0,0,0,192,56Z" class="g"/><path d="M244.8,150.4a8,8,0,0,1-11.2-1.6A51.6,51.6,0,0,0,192,128a8,8,0,0,1,0-16,24,24,0,1,0-23.24-30,8,8,0,1,1-15.5-4A40,40,0,1,1,219,117.51a67.94,67.94,0,0,1,27.43,21.68A8,8,0,0,1,244.8,150.4ZM190.92,212a8,8,0,1,1-13.85,8,57,57,0,0,0-98.15,0,8,8,0,1,1-13.84-8,72.06,72.06,0,0,1,33.74-29.92,48,48,0,1,1,58.36,0A72.06,72.06,0,0,1,190.92,212ZM128,176a32,32,0,1,0-32-32A32,32,0,0,0,128,176ZM72,120a8,8,0,0,0-8-8A24,24,0,1,1,87.24,82a8,8,0,1,0,15.5-4A40,40,0,1,0,37,117.51,67.94,67.94,0,0,0,9.6,139.19a8,8,0,1,0,12.8,9.61A51.6,51.6,0,0,1,64,128,8,8,0,0,0,72,120Z"/>', 'daily': '<path d="M223.69,42.18l-58.22,192a8,8,0,0,1-14.92,1.25L108,148,20.58,105.45a8,8,0,0,1,1.25-14.92l192-58.22A8,8,0,0,1,223.69,42.18Z" class="g"/><path d="M227.32,28.68a16,16,0,0,0-15.66-4.08l-.15,0L19.57,82.84a16,16,0,0,0-2.49,29.8L102,154l41.3,84.87A15.86,15.86,0,0,0,157.74,248q.69,0,1.38-.06a15.88,15.88,0,0,0,14-11.51l58.2-191.94c0-.05,0-.1,0-.15A16,16,0,0,0,227.32,28.68ZM157.83,231.85l-.05.14,0-.07-40.06-82.3,48-48a8,8,0,0,0-11.31-11.31l-48,48L24.08,98.25l-.07,0,.14,0L216,40Z"/>', 'web': '<path d="M200,64V80H176a16,16,0,0,0-16,16v80H40a16,16,0,0,1-16-16V64A16,16,0,0,1,40,48H184A16,16,0,0,1,200,64Z" class="g"/><path d="M224,72H208V64a24,24,0,0,0-24-24H40A24,24,0,0,0,16,64v96a24,24,0,0,0,24,24H152v8a24,24,0,0,0,24,24h48a24,24,0,0,0,24-24V96A24,24,0,0,0,224,72ZM40,168a8,8,0,0,1-8-8V64a8,8,0,0,1,8-8H184a8,8,0,0,1,8,8v8H176a24,24,0,0,0-24,24v72Zm192,24a8,8,0,0,1-8,8H176a8,8,0,0,1-8-8V96a8,8,0,0,1,8-8h48a8,8,0,0,1,8,8Zm-96,16a8,8,0,0,1-8,8H88a8,8,0,0,1,0-16h40A8,8,0,0,1,136,208Zm80-96a8,8,0,0,1-8,8H192a8,8,0,0,1,0-16h16A8,8,0,0,1,216,112Z"/>', 'how': '<path d="M224,200a24,24,0,1,1-24-24A24,24,0,0,1,224,200Z" class="g"/><path d="M200,168a32.06,32.06,0,0,0-31,24H72a32,32,0,0,1,0-64h96a40,40,0,0,0,0-80H72a8,8,0,0,0,0,16h96a24,24,0,0,1,0,48H72a48,48,0,0,0,0,96h97a32,32,0,1,0,31-40Zm0,48a16,16,0,1,1,16-16A16,16,0,0,1,200,216Z"/>', 'compare': '<path d="M208,80v96H48V80Z" class="g"/><path d="M213.66,181.66l-32,32a8,8,0,0,1-11.32-11.32L188.69,184H48a8,8,0,0,1,0-16H188.69l-18.35-18.34a8,8,0,0,1,11.32-11.32l32,32A8,8,0,0,1,213.66,181.66Zm-139.32-64a8,8,0,0,0,11.32-11.32L67.31,88H208a8,8,0,0,0,0-16H67.31L85.66,53.66A8,8,0,0,0,74.34,42.34l-32,32a8,8,0,0,0,0,11.32Z"/>', 'sectors': '<path d="M224,96v16a32,32,0,0,1-64,0V96H96v16a32,32,0,0,1-64,0V96L46.34,45.8A8,8,0,0,1,54,40H202a8,8,0,0,1,7.69,5.8Z" class="g"/><path d="M231.69,93.81,217.35,43.6A16.07,16.07,0,0,0,202,32H54A16.07,16.07,0,0,0,38.65,43.6L24.31,93.81A7.94,7.94,0,0,0,24,96v16a40,40,0,0,0,16,32v72a8,8,0,0,0,8,8H208a8,8,0,0,0,8-8V144a40,40,0,0,0,16-32V96A7.94,7.94,0,0,0,231.69,93.81ZM54,48H202l11.42,40H42.61Zm98,56v8a24,24,0,0,1-48,0v-8ZM51.06,132.2A24,24,0,0,1,40,112v-8H88v8a24,24,0,0,1-35.12,21.26A7.88,7.88,0,0,0,51.06,132.2ZM200,208H56V151.2a40.57,40.57,0,0,0,8,.8,40,40,0,0,0,32-16,40,40,0,0,0,64,0,40,40,0,0,0,32,16,40.57,40.57,0,0,0,8-.8Zm16-96a24,24,0,0,1-11.07,20.2,8.08,8.08,0,0,0-1.8,1.05A24,24,0,0,1,168,112v-8h48Z"/>'}
SLUGS=['video','voice','design','plan','audience','daily','web']
FOLDS={
 'how':('how',{'ar':('كيف تولد حملتك','خمس محطات، اضغط لتشاهدها'),'en':('How your campaign is born','Five stops, tap to see them'),'zh':('您的营销活动如何诞生','五个步骤，点击查看'),'tr':('Kampanyanız nasıl doğar','Beş durak, görmek için dokunun'),'es':('Cómo nace tu campaña','Cinco paradas, toca para verlas')}),
 'compare':('compare',{'ar':('لمسة واحدة تقلب الموازين','قبل وبعد، اسحب وشاهد'),'en':('One touch changes everything','Before and after, drag to see'),'zh':('一次点睛，大不相同','前后对比，拖动查看'),'tr':('Tek dokunuş fark yaratır','Önce ve sonra, sürükleyip görün'),'es':('Un toque lo cambia todo','Antes y después, desliza para ver')}),
 'sectors':('sectors',{'ar':('نماذج حسب محلك','اضغط لتشاهد ما يناسبك'),'en':('Samples for your shop','Tap to find yours'),'zh':('按店铺类型看示例','点击查看适合您的'),'tr':('Dükkânınıza göre örnekler','Sizinkini görmek için dokunun'),'es':('Ejemplos según tu tienda','Toca para ver el tuyo')}),
}
PICK={'ar':'اختر الخدمة','en':'Choose a service','zh':'选择服务','tr':'Hizmet seçin','es':'Elige un servicio'}
REG={l:{} for l in LANGS}
def T(lang,text,tag):
    k='t'+hashlib.sha1(f'{lang}|{text}'.encode()).hexdigest()[:10]
    REG[lang].setdefault(k,{'k':k,'t':text,'p':['index']})
    return f'<{tag} data-t="{k}">{H.escape(text,quote=False)}</{tag}>'
def icon(n): return f'<span class="m3" aria-hidden="true"><svg viewBox="0 0 256 256" fill="currentColor">{SVG[n]}</svg></span>'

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
    # videos inside a closed section must cost nothing until it is opened
    sectors=sectors.replace(' autoplay','').replace('preload="metadata"','preload="none"')
    body={'how':cycle+method,'compare':compare,'sectors':sectors}
    out='<div class="folds">'
    for k,(ic,txt) in FOLDS.items():
        title,sub=txt[lang]
        out+=f'<details class="fold" id="fold-{k}"><summary>{icon(ic)}<span>{T(lang,title,"b")}{T(lang,sub,"small")}</span><i aria-hidden="true"></i></summary><div class="fbody">{body[k]}</div></details>'
    out+='</div>'
    i=h.index('<section id="faq"')
    return h[:i]+out+h[i:]

def art(h):
    for slug in SLUGS:
        h=re.sub(rf'(<a class="st" href="[^"]*service-{slug}(?:-\w\w)?\.html"><span class="sic)(">)<svg.*?</svg>',lambda m:m[1]+' has3'+m[2]+icon(slug),h,flags=re.S)
    return h

def samples(out,lang):
    """the home page's two labelled sample videos, for the video service page: nothing downloads until play is tapped"""
    home=open(out+('/index.html' if lang=='ar' else f'/lang/{lang}.html')).read()
    figs=[]
    for n in ('perfume','coffee'):
        f=next(f for f in re.findall(r'<figure>(?:(?!</figure>).)*</figure>',home,re.S) if f'v-{n}.mp4' in f)
        figs.append(f.replace(' muted loop playsinline autoplay',' controls playsinline').replace('preload="metadata"','preload="none"'))
    return '<div class="svid">'+''.join(figs)+'</div>'

AI={'ar':'مولّد بالذكاء الاصطناعي','en':'AI-generated','zh':'AI 生成','tr':'Yapay zekâ üretimi','es':'Generada con IA'}
NAMES={'en':['Marwan’s voice','Male voice','Female voice'],'zh':['Marwan 的声音','男声','女声'],'tr':['Marwan’ın sesi','Erkek sesi','Kadın sesi'],'es':['La voz de Marwan','Voz masculina','Voz femenina']}
def voices(h,lang):
    """the voice section is filled from the control panel; the old fixed players are dropped"""
    names=NAMES.get(lang,['صوت مروان','صوت رجل','صوت امرأة'])
    own=H.escape(json.dumps(dict(zip(['w-lamsa-ad.mp3','w-ai-male.mp3','w-ai-female.mp3'],names)),ensure_ascii=False))
    h,n=re.subn(r'(<figure class="aud" id="audio">.*?</summary>).*?(</details></figure>)',lambda m:m[1]+f'<div class="voices" data-own="{own}" data-ai="{AI[lang]}"></div>'+m[2],h,flags=re.S); assert n==1,lang
    i=h.rfind('<section',0,h.index('class="voices"')); j=h.index('>',i)
    return h[:j]+' hidden'+h[j:]

def run(out):
    for f in ('w-ai-male.mp3','w-ai-female.mp3'): shutil.copy('src/media/'+f,out+'/media/'+f)
    for f in glob.glob(out+'/media/w-voice-*'): os.remove(f)
    for page in glob.glob(out+'/*.html')+glob.glob(out+'/lang/*.html'):
        if page.endswith('admin.html'): continue
        rel=page[len(out)+1:-5]; h=open(page).read(); lang=re.search(r'<html lang="(\w+)"',h)[1]
        if rel=='index' or re.fullmatch(r'lang/(en|zh|tr|es)',rel): h=folds(h,lang)
        h=art(h)
        if rel=='work' or re.fullmatch(r'lang/work-(en|zh|tr|es)',rel): h=voices(h,lang)
        m=re.fullmatch(r'(?:lang/)?service-([a-z]+)(?:-(?:en|zh|tr|es))?',rel)
        if m:
            slug=m[1]
            h=re.sub(r'<span class="sic big"><svg.*?</svg></span>',lambda _:'<span class="sic big has3">'+icon(slug)+'</span>',h,count=1,flags=re.S)
            if slug=='video':
                src=samples(out,lang)
                h,n=re.subn(r'(<p class="intro".*?</p>)',lambda x:x[1]+src,h,count=1,flags=re.S); assert n,rel
        h=h.replace('<select name="service"',f'<select data-pick="{H.escape(PICK[lang])}" name="service"')
        h=h.replace('</head>','<link rel="stylesheet" href="/v11.css">\n</head>',1).replace('</body>','<script src="/v11.js"></script>\n</body>',1)
        open(page,'w').write(h)
    for f in ('v11.css','v11.js'): shutil.copy('app/'+f,out+'/'+f)
    tx=json.load(open(out+'/texts.json',encoding='utf-8'))
    for l in LANGS:
        seen={e['k'] for e in tx[l]}; tx[l]+=[e for k,e in REG[l].items() if k not in seen]
    json.dump(tx,open(out+'/texts.json','w'),ensure_ascii=False,separators=(',',':'))
    print('v11 done')
