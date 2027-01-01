# Owner request, Dec 30 (third round): the rest of the wording is editable from the panel too:
# form labels, menu choices, tab titles, hints, ready-made messages, the assistant window.
import re, json, html as H, urllib.parse, hashlib, glob

def key(lang,text): return 't'+hashlib.sha1(f'{lang}|{text}'.encode()).hexdigest()[:10]
ATTRS={'placeholder':'خانة','aria-label':None,'data-hello':'رسالة واتساب جاهزة','data-products':'رسالة واتساب جاهزة','data-service':'رسالة واتساب جاهزة','data-shop':'رسالة واتساب جاهزة','data-city':'رسالة واتساب جاهزة'}
MSG={'wait':'أثناء الإرسال','ok':'بعد وصول الطلب','fields':'خانة ناقصة','rate':'طلبات كثيرة','fail':'تعذر الإرسال','hi':'أول سطر في رسالة واتساب','weak':'كلمة سر قصيرة','wrong':'دخول خاطئ','locked':'محاولات كثيرة','exists':'رقم مسجل','off':'التسجيل متوقف','hello':'ترحيب الحساب','none':'لا توجد طلبات','new':'حالة: جديد','doing':'حالة: قيد العمل','done':'حالة: منجز','cancel':'حالة: ملغي','confirm':'تأكيد الحذف','deleted':'بعد الحذف'}

def run(out):
    T=json.load(open(out+'/texts.json',encoding='utf-8'))
    index={l:{e['k']:e for e in v} for l,v in T.items()}
    def add(lang,text,page,hint=None,k=None):
        k=k or key(lang,text)
        e=index[lang].setdefault(k,{'k':k,'t':text,'p':[]})
        if page not in e['p']: e['p'].append(page)
        if hint: e.setdefault('h',hint)
        return k
    for p in sorted(glob.glob(out+'/*.html')+glob.glob(out+'/lang/*.html')+glob.glob(out+'/portfolio/*.html')):
        rel=p[len(out)+1:-5]
        if rel in('admin','404'): continue
        h=open(p).read(); lang=re.search(r'<html lang="(\w+)"',h)[1]
        page=re.sub(r'-(en|zh|tr|es)$','',rel[5:]) if rel.startswith('lang/') else ('portfolio' if rel.startswith('portfolio/') else rel)
        if page in('en','zh','tr','es'): page='index'
        def title(m):
            t=H.unescape(m[1]).strip(); return f'<title data-t="{add(lang,t,page,"عنوان التبويب")}">{m[1]}</title>'
        h=re.sub(r'<title>([^<]*)</title>',title,h,count=1)
        def meta(m):
            t=H.unescape(m[2]).strip()
            return f'{m[1]}{m[2]}" data-t="{add(lang,t,page,"وصف الصفحة في محركات البحث")}"' if t else m[0]
        h=re.sub(r'(<meta (?:name="description"|property="og:description"|property="og:title") content=")([^"]+)"',meta,h)
        # keep scripts aside, then the visible leftovers
        keep=[]
        def hold(m): keep.append(m[0]); return f'\x00{len(keep)-1}\x00'
        h=re.sub(r'<(script|style|svg)\b.*?</\1>|<nav class="langs".*?</nav>',hold,h,flags=re.S)
        def label(m):
            t=' '.join(H.unescape(m[2]).split())
            return m[0] if not t else f'{m[1]}<x-t data-t="{add(lang,t,page,"اسم خانة")}">{m[2]}</x-t>{m[3]}'
        h=re.sub(r'(<label[^<>]*>)([^<>]+)(<(?:input|select|textarea))',label,h)
        def option(m):
            t=' '.join(H.unescape(m[2]).split())
            return f'<option{m[1]} data-t="{add(lang,t,page,"خيار في القائمة")}">{m[2]}</option>' if t else m[0]
        h=re.sub(r'<option((?: [^<>]*)?)>([^<>]+)</option>',option,h)
        def tags(m):
            tag=m[0]; keys={}
            for a,hint in ATTRS.items():
                v=re.search(rf'\s{a}="([^"]+)"',tag)
                if v and re.search(r'[^\W\d_]',H.unescape(v[1])): keys[a]=add(lang,H.unescape(v[1]),page,hint or 'وصف لقارئ الشاشة')
            w=re.search(r'href="https://wa\.me/\d+\?text=([^"&]+)"',tag)
            if w: keys['wa']=add(lang,urllib.parse.unquote(w[1]),page,'رسالة واتساب جاهزة')
            d=re.search(r'\sdata-msg="([^"]*)"',tag)
            if d:
                for k,v in json.loads(H.unescape(d[1])).items():
                    if isinstance(v,str): keys['data-msg.'+k]=add(lang,v,page,MSG.get(k,'رسالة تلقائية'))
            if not keys: return tag
            end='/>' if tag.endswith('/>') else '>'
            return tag[:-len(end)]+f' data-tk="{H.escape(json.dumps(keys,separators=(",",":")))}"'+end
        h=re.sub(r'<[a-zA-Z][^<>]*>',tags,h)
        # text that shares its element with something else gets its own wrapper
        head,sep,body=h.partition('<body'); stack=[]; parts=[]
        for tok in re.findall(r'<[^>]+>|[^<]+',sep+body):
            if tok.startswith('</'):
                if stack: stack.pop()
            elif tok.startswith('<'):
                if not re.match(r'<(img|input|br|meta|link|source|hr|wbr|!)',tok) and not tok.endswith('/>'): stack.append(tok)
            else:
                t=' '.join(H.unescape(tok).split())
                top=stack[-1] if stack else ''
                if re.search(r'[^\W\d_]',t) and '\x00' not in tok and ' data-t=' not in top and not re.match(r'<(option|textarea|title|x-t)\b',top):
                    tok=f'<x-t data-t="{add(lang,t,page)}">{tok}</x-t>'
            parts.append(tok)
        h=head+''.join(parts)
        open(p,'w').write(re.sub('\x00(\\d+)\x00',lambda m:keep[int(m[1])],h))
    # wording that lives in scripts: the assistant window and automatic replies
    names=['زر المساعد','عنوان نافذة المساعد','زر الإغلاق','ترحيب المساعد','سؤال سريع','تلميح خانة السؤال','زر الإرسال','زر اطلب خدمة','زر واتساب','تنبيه أسفل المحادثة','عند تعذر الرد','عند كثرة الأسئلة']
    for lang,v in json.load(open('app/chat.json',encoding='utf-8')).items():
        for i,x in enumerate(v):
            for j,y in (enumerate(x) if isinstance(x,list) else [(None,x)]):
                add(lang,y,'chat',names[i],f'u.chat.{lang}.{i}'+('' if j is None else f'.{j}'))
    w=open('app/_worker.js',encoding='utf-8').read()
    block=w[w.index('const PRICE_A={'):w.index('async function assistant')]
    for lang,t in re.findall(r"(\w\w):'([^']*)'",block): add(lang,t,'auto','رد المساعد على سؤال السعر',f'u.price.{lang}.0')
    block=w[w.index('const UI={'):w.index('const price=')]
    plan=['اسم العملة','اسم العملة','اسم العملة','عند إخفاء السعر','زر الباقة','عنوان طرق الدفع','صاحب الحساب','رقم الحساب','ملاحظة التحويل']
    for lang,row in re.findall(r"(\w\w):\[(.*?)\]",block):
        for i,t in enumerate(re.findall(r"'([^']*)'",row)): add(lang,t,'auto',plan[i],f'u.plan.{lang}.{i}')
    json.dump({l:list(v.values()) for l,v in index.items()},open(out+'/texts.json','w'),ensure_ascii=False,separators=(',',':'))
