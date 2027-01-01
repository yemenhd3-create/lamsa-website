// Pricing is deterministic and uses the same records as the unlisted pages.
// The publication build injects only the approved catalog into the worker, never browser JavaScript.
const OFFERS=/*__OFFERS__*/{};
const OFFER_ASK={ar:'في أي بلد يقع نشاطكم؟ أذكر البلد أو اختر اليمن، الخليج، الصين، أو الدولي.',en:'Where is your business based? Name the country or choose Yemen, Gulf, China, or International.',zh:'您的企业位于哪个国家？请输入国家或选择：也门、海湾、中国或国际。',tr:'İşletmeniz hangi ülkede? Ülkeyi yazın veya Yemen, Körfez, Çin ya da Uluslararası seçin.',es:'¿En qué país está tu empresa? Indica el país o elige Yemen, Golfo, China o Internacional.'};
const OFFER_OTHER={ar:'أعطيك أسعار منطقة واحدة لنشاطكم. للتأكد من المنطقة أو طلب عرض مختلف، راسلنا بالبريد الإلكتروني.',en:'I can quote one region for your business. Email us to confirm your region or ask for a different offer.',zh:'我只能提供一个地区的报价。如需确认地区或咨询其他方案，请发送邮件联系我们。',tr:'İşletmeniz için tek bir bölgenin fiyatını verebilirim. Bölgenizi doğrulamak veya farklı bir teklif için e-posta gönderin.',es:'Puedo darte precios de una región para tu empresa. Confirma tu región o pide otra oferta por correo electrónico.'};
const REGION_RX={
 yemen:/اليمن|\b(?:yemen|yemeni)\b|也门/i,
 gulf:/الخليج|السعودي[ةه]|الإمارات|الامارات|الكويت|البحرين|قطر|ع[ُ]?مان|دبي|الرياض|\b(?:gulf|gcc|saudi(?: arabia)?|uae|emirates|dubai|riyadh|kuwait|bahrain|qatar|oman|golfo|körfez)\b|海湾|沙特|阿联酋|科威特|巴林|卡塔尔|阿曼/i,
 china:/الصين|\b(?:china|chinese|çin)\b|中国/i,
 international:/الدولي[ةه]?|دولي[ةه]?|بلد آخر|\b(?:international|internacional|other countr(?:y|ies)|ulusi?lararası)\b|国际|其他国家/i
};
const OFFER_Q=/(باق[ةه]|الباقات|باقات|بلس|(?:^|\s)برو(?:\s|$)|الدفع|دفعات|تقسيط|إضافي|اضافي|اضافات|إضافات|\b(?:packages?|plans?|add[- ]?ons?|extras?|payment|installments?|paquetes?|pago|cuotas?|paket(?:ler)?|ödeme|taksit)\b|套餐|附加|付款|分期)/i;
const OFFER_PAY=/(الدفع|دفعات|تقسيط|\b(?:payment|installments?|pago|cuotas?|ödeme|taksit)\b|付款|分期)/i;
const OFFER_EXTRA=/(إضافي|اضافي|اضافات|إضافات|\b(?:add[- ]?ons?|extras?)\b|附加)/i;
const COMPARE_REGIONS=/(كل المناطق|جميع المناطق|مقارنة المناطق|بين المناطق|all (?:four|regions|markets)|each (?:region|country|market)|across (?:regions|markets)|todos los pa[ií]ses|所有地区|各地区)/i;
const OFFER_QUALIFY={ar:'أكيد. حتى أرشح لك الأنسب: ما نوع نشاطك، وما اسمه، ومن أي مدينة وبلد؟',en:'Sure. So I can suggest the right fit: what kind of business is it, what is its name, and which city and country?',zh:'好的。为了推荐合适的方案：请问您做哪类业务、名称是什么、在哪个城市和国家？',tr:'Elbette. Size uygun olanı önerebilmem için: işletmenizin türü ve adı nedir, hangi şehir ve ülkede?',es:'Claro. Para recomendarte lo adecuado: ¿qué tipo de negocio es, cómo se llama y en qué ciudad y país está?'};
// A quoted price is never presented as final, and the reply leaves the conversation open.
const OFFER_FINAL={ar:'التكلفة قد تتغير حسب نوع عملكم وحجمه، وتتحدد نهائياً بعد معرفة التفاصيل.',en:'The cost can change with the type and size of the work, and is confirmed once we know the details.'};
const OFFER_GOAL={ar:'ما هدفكم القادم من الإعلان؟',en:'What is your next goal for your advertising?'};
const OFFER_GOAL_OK={ar:'ممتاز، هذا يساعدنا نحدد الأنسب. أرسلوا هدفكم واسم نشاطكم من زر «اطلب خدمة» أسفل المحادثة لنحدد التكلفة النهائية.',en:'Good, that helps us find the right fit. Send your goal and business name through “Request a service” below so we can confirm the cost.'};
const BIZ=/(محل|متجر|دكان|بقال|مطعم|كافي|مقهى|بوفيه|صالون|معرض|بوتيك|شركة|شركه|مؤسس|جمعي|جامعة|كلية|معهد|مدرسة|مستشفى|مستوصف|عيادة|صيدلي|مختبر|مصنع|مركز|مكتب|وكالة|فندق|ورشة|مخبز|\b(?:shop|store|restaurant|cafe|company|clinic|school|university|factory|hotel|salon|ngo|charity|office|tienda|empresa|dükkan|mağaza|şirket)\b|公司|商店|工厂|餐厅)/i;
const BIZ_BIG=/(شركة|شركه|مؤسس|جمعي|جامعة|كلية|معهد|مستشفى|مصنع|مجموعة|\b(?:company|factory|university|hospital|group|empresa|şirket)\b|公司|工厂)/i;
const OFFER_ALL=/(كل الباقات|جميع الباقات|الباقات كلها|قارن|الفرق بين|\ball (?:the )?(?:packages|plans)\b|\bcompare\b|difference between|所有套餐|全部套餐|tüm paketler|todos los paquetes)/i;
const OFFER_NEXT=/^(?:نعم|ايوه|أيوه|اي|طيب|yes|ok|okay|好的|evet|sí)[\s.!،]*$|التالي[ةه]?|الأخرى|غيرها|أرخص|ارخص|أكبر|اكبر|أعلى|\bnext\b|\bother\b|cheaper|bigger|下一个/i;
const OFFER_EXTRA_LABELS={ar:['تصميم إضافي','فيديو قصير إضافي','إعلان صوتي إضافي','صفحة إضافية للنشر شهرياً'],en:['Extra design','Extra short video','Extra voice ad','Extra publishing page per month']};
const COUNTRY_CODES='AD AE AF AG AL AM AO AR AT AU AZ BA BB BD BE BF BG BH BI BJ BN BO BR BS BT BW BY BZ CA CD CF CG CH CI CL CM CN CO CR CU CV CY CZ DE DJ DK DM DO DZ EC EE EG ER ES ET FI FJ FR GA GB GD GE GH GM GN GQ GR GT GW GY HK HN HR HT HU ID IE IL IN IQ IR IS IT JM JO JP KE KG KH KI KM KN KP KR KW KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MG MH MK ML MM MN MO MR MT MU MV MW MX MY MZ NA NE NG NI NL NO NP NR NZ OM PA PE PG PH PK PL PS PT PW PY QA RO RS RU RW SA SB SC SD SE SG SI SK SL SM SN SO SR SS ST SV SY SZ TD TG TH TJ TL TM TN TO TR TT TV TW TZ UA UG US UY UZ VA VC VE VN VU WS XK YE ZA ZM ZW'.split(' ');
const COUNTRY_GROUP={YE:'yemen',SA:'gulf',AE:'gulf',OM:'gulf',QA:'gulf',KW:'gulf',BH:'gulf',CN:'china'};
const COUNTRY_KEYS=new Map();
const normCountry=s=>s.normalize('NFC').trim().toLowerCase().replace(/[.!?؟。]$/,'').trim();
for(const lang of ['ar','en','zh','es','tr']){
 const names=new Intl.DisplayNames([lang],{type:'region'});
 for(const code of COUNTRY_CODES){const name=names.of(code);if(name)COUNTRY_KEYS.set(normCountry(name),COUNTRY_GROUP[code]||'international');}
}
COUNTRY_KEYS.set('uk','international');COUNTRY_KEYS.set('usa','international');COUNTRY_KEYS.set('مصر','international');
// Cities let a visitor answer "where are you?" naturally. A place named after في/من wins over words inside a business name.
const CITY={yemen:'عدن|صنعاء|تعز|التربة|المكلا|الحديدة|إب|مأرب|ذمار|سيئون|لحج|أبين|شبوة|حضرموت|المهرة|الضالع|صعدة|aden|sana.?a|taiz|mukalla|hodeidah|ibb|marib',
 gulf:'الرياض|جدة|الدمام|مكة|دبي|أبوظبي|أبو ظبي|الشارقة|مسقط|صلالة|الدوحة|المنامة|riyadh|jeddah|dubai|abu dhabi|sharjah|muscat|doha|manama',
 china:'قوانغتشو|ييوو|ايوو|شنتشن|بكين|شنغهاي|guangzhou|yiwu|shenzhen|beijing|shanghai|广州|义乌|深圳|北京|上海'};
const NOLETTER='(?![\\u0621-\\u064aa-z])';
const cityRx=(k,lead)=>new RegExp(lead+'(?:'+CITY[k]+')'+NOLETTER,'i');
function offerRegion(text){
 const groups=Object.keys(CITY);
 const located=groups.filter(k=>cityRx(k,'(?:(?:^|\\s)(?:في|من|in|from)\\s+|(?:^|\\s)ب)').test(text));
 if(located.length)return located;
 const cities=groups.filter(k=>cityRx(k,k==='china'?'':'(?:^|[^\\u0621-\\u064aa-z])(?:و)?').test(text));
 if(cities.length===1&&!REGION_RX.china.test(text))return cities;
 const hits=Object.keys(REGION_RX).filter(k=>REGION_RX[k].test(text));
 if(hits.length)return hits;
 const short=normCountry(text.replace(/^(?:i.m (?:based )?in |we.re (?:based )?in |my business is (?:based )?in |our business is (?:based )?in |from |من |نحن في |أنا في |نشاطنا في )/i,''));
 const region=COUNTRY_KEYS.get(short);if(region)return[region];
 // a country named inside a longer answer: "a shop in Germany", "مطعم، مصر"
 const parts=text.split(/[،,]|(?:^|\s)(?:في|من|in|from)\s+/i).slice(1).map(x=>COUNTRY_KEYS.get(normCountry(x))).filter(Boolean);
 return [...new Set(parts)];
}
function offerReply(body,msgs,lang){
 if(!Object.keys(OFFERS).length)return null;
 const users=msgs.filter(m=>m.role==='user').map(m=>m.content), q=users.at(-1)||'';
 const bot=msgs.filter(m=>m.role==='assistant').map(m=>m.content), last=bot.at(-1)||'';
 const mentions=offerRegion(q), asks=t=>PRICE_Q.test(t)||OFFER_Q.test(t);
 const prior=users.slice(0,-1), priorPrice=prior.some(asks);
 const packs=[/(الأساسية|الاول[ىية]|الأول[ىية]|\bfirst\b|\bbasic\b|(?:package|باقة)\s*[1١]|^[1١]$)/i,/(بلس|الثاني[ةه]?|\bsecond\b|\bplus\b|(?:package|باقة)\s*[2٢]|^[2٢]$)/i,/(برو(?![\u0621-\u064a])|الثالث[ةه]?|\bthird\b|\bpro\b|(?:package|باقة)\s*[3٣]|^[3٣]$)/i];
 const named=t=>packs.map((r,i)=>r.test(t)?i:-1).filter(i=>i>=0);
 // the visitor is answering our own question about the business or the country
 const answering=(Object.values(OFFER_QUALIFY).includes(last)||Object.values(OFFER_ASK).includes(last))&&(mentions.length||BIZ.test(q)||!/[؟?？]\s*$/.test(q));
 const follow=named(q).length||OFFER_NEXT.test(q);
 // an answer to "what is your next goal?" gets a next step, and the thread stays open
 const goalAsked=Object.keys(OFFER_GOAL).find(k=>last.includes(OFFER_GOAL[k]));
 if(goalAsked&&!asks(q)&&!/شكر|\bthank|谢谢|^(?:لا|no)[\s.!،]*$/i.test(q.trim())&&!follow&&!OFFER_ALL.test(q)&&!mentions.length&&!/[؟?？]\s*$/.test(q))return OFFER_GOAL_OK[goalAsked]+(goalAsked==='ar'?' تحبون أعرض لكم باقة أخرى للمقارنة؟':' Would you like to see another package to compare?');
 if(!asks(q)&&!OFFER_ALL.test(q)&&!COMPARE_REGIONS.test(q)&&!answering&&!(priorPrice&&(mentions.length||follow)))return null;
 const scope=typeof body.offerPath==='string'&&/^\/offer-[0-9a-f]{32}\/?$/.test(body.offerPath)?Object.keys(OFFERS).find(k=>body.offerPath.replace(/\/$/,'')==='/offer-'+OFFERS[k].key):null;
 if(COMPARE_REGIONS.test(q)||(mentions.length>1&&!answering))return OFFER_OTHER[lang];
 let region=mentions.length===1?mentions[0]:undefined;
 // A page can describe only its own offer. On the main site, ambiguous history never picks a price.
 const earlier=[...new Set(prior.map(offerRegion).filter(h=>h.length===1).flat())];
 if(scope&&region&&region!==scope)return OFFER_OTHER[lang];
 if(scope&&earlier.some(k=>k!==scope))return OFFER_OTHER[lang];
 if(!region&&earlier.length===1)region=earlier[0];
 if(!scope&&region&&earlier.some(k=>k!==region))return OFFER_OTHER[lang];
 if(!region)region=scope;
 // the question being answered: this message, or the earlier price question it follows up
 const ctx=asks(q)||OFFER_ALL.test(q)||(follow&&!answering)?q:(prior.findLast(asks)||q);
 const picked=named(ctx), direct=picked.length===1||OFFER_PAY.test(ctx)||OFFER_EXTRA.test(ctx);
 // Qualify once before a general price answer; a question about one package, payment or extras is answered directly.
 const asked=bot.some(t=>Object.values(OFFER_QUALIFY).includes(t));
 const known=users.some(t=>BIZ.test(t))&&region;
 const shown=d=>d.tiers.map((p,i)=>bot.some(t=>t.includes('«'+p[0]+'»:'))?i:-1).filter(i=>i>=0);
 const d=region&&Object.hasOwn(OFFERS,region)?OFFERS[region]:null;
 if(!direct&&!asked&&!known&&!(d&&shown(d).length))return OFFER_QUALIFY[lang];
 if(!d)return OFFER_ASK[lang];
 const code=(n,u)=>`${n.toLocaleString('en-US')} ${u}`;
 // isolate the figures so right-to-left text keeps amount, unit and conversion in order
 const priceText=(p)=>'\u2066'+code(p[1],d.unit)+(p.length>4?' ('+code(p[4],'SAR')+')':'')+'\u2069';
 const ar=d.lang==='ar';
 if(OFFER_PAY.test(ctx))return d.payment;
 if(OFFER_EXTRA.test(ctx))return (ar?'أسعار تقريبية: ':'Indicative prices: ')+OFFER_EXTRA_LABELS[d.lang].map((k,i)=>`${k}: ${code(d.extras[i],d.extraUnit)}`).join(ar?'، ':'; ')+'. '+OFFER_FINAL[d.lang]+(ar?' ماذا تحتاجون منها تحديداً؟':' Which of these do you need?');
 // "all of them" gets names and prices only, never every package's contents
 if(OFFER_ALL.test(ctx)||picked.length>1)return (ar?`باقات ${d.label}، أسعار تقريبية شهرياً: `:`${d.label}, indicative monthly prices: `)+d.tiers.map(p=>`${p[0]}: ${priceText(p)}`).join(ar?'؛ ':'; ')+'. '+OFFER_FINAL[d.lang]+(ar?' أي باقة أفصّلها لكم؟':' Which one should I explain?');
 const seen=shown(d), lastShown=d.tiers.findIndex(p=>last.includes('«'+p[0]+'»:'));
 const text=users.join(' ');
 let i=picked.length===1?picked[0]:null, suggested=false;
 if(i===null&&/أرخص|ارخص|cheaper/i.test(q))i=0;
 if(i===null&&/أكبر|اكبر|أعلى|bigger/i.test(q))i=d.tiers.length-1;
 if(i===null&&seen.length&&follow){const from=lastShown<0?seen.at(-1):lastShown;i=[1,2].map(n=>(from+n)%d.tiers.length).find(n=>!seen.includes(n))??(from+1)%d.tiers.length}
 if(i===null){i=/فروع|branches/i.test(text)?d.tiers.length-1:BIZ_BIG.test(text)?1:0;suggested=true}
 const p=d.tiers[i], rest=d.tiers.map((_,n)=>n).filter(n=>n!==i&&!seen.includes(n)), next=rest.find(n=>n>i)??rest[0];
 const head=suggested?(ar?`أقترح لكم كبداية (${d.label}) `:`A good starting point (${d.label}): `):'';
 const body_=ar?`باقة «${p[0]}»: سعرها التقريبي يبدأ من ${priceText(p)} شهرياً (سعر افتتاحي لأول 3 أشهر)، وتشمل ${p[2].replace(/[.。]$/,'')}. ${OFFER_FINAL.ar}`:`«${p[0]}»: starts from about ${priceText(p)} per month (opening price for the first 3 months). ${p[2]} ${OFFER_FINAL.en}`;
 const tail=' '+OFFER_GOAL[d.lang]+(next===undefined?'':ar?` ولو أحببتم أعرض لكم باقة ${d.tiers[next][0]}.`:` I can also show you ${d.tiers[next][0]}.`);
 return head+body_+tail;
}
