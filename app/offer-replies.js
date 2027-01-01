// Pricing is deterministic and uses the same records as the unlisted pages.
// The publication build injects only the approved catalog into the worker, never browser JavaScript.
const OFFERS=/*__OFFERS__*/{};
const OFFER_ASK={ar:'في أي بلد يقع نشاطكم؟ أذكر البلد أو اختر اليمن، الخليج، الصين، أو الدولي.',en:'Where is your business based? Name the country or choose Yemen, Gulf, China, or International.',zh:'您的企业位于哪个国家？请输入国家或选择：也门、海湾、中国或国际。',tr:'İşletmeniz hangi ülkede? Ülkeyi yazın veya Yemen, Körfez, Çin ya da Uluslararası seçin.',es:'¿En qué país está tu empresa? Indica el país o elige Yemen, Golfo, China o Internacional.'};
const OFFER_OTHER={ar:'أعطيك أسعار منطقة واحدة لنشاطكم. للتأكد من المنطقة أو طلب عرض مختلف، راسلنا على واتساب.',en:'I can quote one region for your business. Message us on WhatsApp to confirm your region or ask for a different offer.',zh:'我只能提供一个地区的报价。如需确认地区或咨询其他方案，请通过 WhatsApp 联系我们。',tr:'İşletmeniz için tek bir bölgenin fiyatını verebilirim. Bölgenizi doğrulamak veya farklı bir teklif için WhatsApp’tan yazın.',es:'Puedo darte precios de una región para tu empresa. Confirma tu región o pide otra oferta por WhatsApp.'};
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
function offerRegion(text){
 const hits=Object.keys(REGION_RX).filter(k=>REGION_RX[k].test(text));
 if(hits.length)return hits;
 const short=normCountry(text.replace(/^(?:i.m (?:based )?in |we.re (?:based )?in |my business is (?:based )?in |our business is (?:based )?in |from |من |نحن في |أنا في |نشاطنا في )/i,''));
 const region=COUNTRY_KEYS.get(short);return region?[region]:[];
}
function offerReply(body,msgs,lang){
 if(!Object.keys(OFFERS).length)return null;
 const users=msgs.filter(m=>m.role==='user').map(m=>m.content), q=users.at(-1)||'';
 const mentions=offerRegion(q), asks=t=>PRICE_Q.test(t)||OFFER_Q.test(t);
 const prior=users.slice(0,-1), priorPrice=prior.some(asks);
 const follow=/(الثاني|الثالث|الأول|basic|plus|\bpro\b|[123١٢٣]|second|third|first)/i.test(q);
 if(!asks(q)&&!COMPARE_REGIONS.test(q)&&!(priorPrice&&(mentions.length||follow)))return null;
 if(mentions.length>1||COMPARE_REGIONS.test(q))return OFFER_OTHER[lang];
 const scope=typeof body.offerPath==='string'&&/^\/offer-[0-9a-f]{32}\/?$/.test(body.offerPath)?Object.keys(OFFERS).find(k=>body.offerPath.replace(/\/$/,'')==='/offer-'+OFFERS[k].key):null;
 let region=mentions[0];
 // A page can describe only its own offer. On the main site, ambiguous history never picks a price.
 const earlier=[...new Set(prior.flatMap(offerRegion))];
 if(scope&&region&&region!==scope)return OFFER_OTHER[lang];
 if(scope&&earlier.some(k=>k!==scope))return OFFER_OTHER[lang];
 if(!region&&earlier.length===1)region=earlier[0];
 if(!scope&&region&&earlier.some(k=>k!==region))return OFFER_OTHER[lang];
 if(!region)region=scope;
 const d=region&&Object.hasOwn(OFFERS,region)?OFFERS[region]:null;
 if(!d)return OFFER_ASK[lang];
 const code=(n,u)=>`${n.toLocaleString('en-US')} ${u}`;
 const priceText=(p)=>code(p[1],d.unit)+(p.length>4?' ('+code(p[4],'SAR')+')':'');
 const ctx=asks(q)?q:(prior.findLast(asks)||q);
 const ar=d.lang==='ar';
 let reply;
 if(OFFER_PAY.test(ctx))reply=d.payment;
 else if(OFFER_EXTRA.test(ctx))reply=OFFER_EXTRA_LABELS[d.lang].map((k,i)=>`${k}: ${code(d.extras[i],d.extraUnit)}`).join(ar?'، ':'; ')+'.';
 else {
  const match=[/(الأساسية|الاول[ىية]|الأول[ىية]|\bfirst\b|\bbasic\b|(?:package|باقة)\s*[1١]|^[1١]$)/i,/(بلس|الثاني[ةه]?|\bsecond\b|\bplus\b|(?:package|باقة)\s*[2٢]|^[2٢]$)/i,/(برو|الثالث[ةه]?|\bthird\b|\bpro\b|(?:package|باقة)\s*[3٣]|^[3٣]$)/i].map((r,i)=>r.test(q)?i:-1).filter(i=>i>=0);
  const plans=match.length===1?[d.tiers[match[0]]]:d.tiers;
  reply=(ar?`باقات ${d.label}، شهرياً: `:`${d.label} monthly packages: `)+plans.map(p=>`${p[0]}: ${priceText(p)} (${p[2]})`).join(ar?'؛ ':'; ')+(ar?' أسعار افتتاحية لأول 3 أشهر.':' Opening prices for the first 3 months.');
 }
 return reply;
}
