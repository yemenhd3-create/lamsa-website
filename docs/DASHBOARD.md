# لوحة متابعة موقع لمسة
آخر تحديث: 30 ديسمبر 2026

- الرابط المعتمد: https://lamsa-ads.pages.dev. **نُشر 31 ديسمبر بأمر «انشر»**: الفهرسة مفتوحة لهذا النطاق فقط (شرط اسم النطاق في app/_worker.js)، و/admin وصفحة 404 وأي نطاق آخر تبقى noindex. عند ربط نطاق خاص يجب تحديث الشرط.
- وسم تحقق Google Search Console في head الصفحة الرئيسية (آخر build.py). لا تحذفه، وإلا يسقط التحقق.
- ظهور Google (1 يناير): favicon.ico وأيقونات 192/180، og:site_name «لمسة»، بيانات WebSite وOrganization (آخر build.py)، وdata-nosnippet على المساعد (app/chat.js). وصف الرئيسية بصياغة مروان المعتمدة (1 يناير)، وبانر الرئيسية data-nosnippet. سطر هاشتاج تجريبي أسفل الرئيسية (data-nosnippet). تحديث Google للنتيجة يأخذ أياماً إلى أسابيع.
- قناة واتساب «لمسة | نصيحة تسويقية يومية» (1 يناير، بطلب مروان): بطاقة متابعة في الرئيسية وزر في تذييل كل الصفحات (آخر build.py). نصوص اللغات الأخرى ترجمة آلية.
- طلبات الشركات والمؤسسات (1 يناير، بطلب مروان): نموذج في صفحة «للشركات» برقم متابعة على الشاشة (POST /api/b2b)، وتبويب «المؤسسات» في اللوحة (الحالة، سجل المراسلات، المتابعة، الإحصائيات، CSV). جداول orgs وorglog. اللوحة لا ترسل رسائل. لا يوجد تأكيد بالبريد (غير متاح مجاناً على pages.dev).
- المواقع القديمة (31 ديسمبر، بأمر القائد، دون حذف أي مشروع أو بيانات): lamsa-agency يحوّل كل مساراته 301 إلى lamsa-ads (docs/agency-redirect_worker.js، والرجوع بـ Rollback)، وlamsa-preview-6f6 وlamsa-yem وlamsa-spin-preview ممنوعة من محركات البحث.
- قاعدة البيانات واحدة (lamsa) في حساب صاحب الموقع. نسخة كلمة مرور المدير للرجوع: settings.password_before_publish.
- مشروعان قديمان باقيان ولا يُحذفان دون موافقته.
- المعاينة: https://lamsa-preview-6f6.pages.dev (آخر ما في site-v6).
- لا دمج إلى main دون أمر صاحب الموقع.

## حالة المراحل
| المرحلة | الحالة |
| --- | --- |
| M1 الأساس والتصميم | على المعاينة: البيج هو المظهر الأساسي، والداكن من اللوحة |
| M2 الصفحات وخمس لغات | على المعاينة، الترجمات لم يراجعها متحدث أصلي |
| M3 لوحة المدير والمعرض | على المعاينة، المعرض ستة «نماذج تصميم» |
| M4 الطلبات والدفع | على المعاينة، بلا دفع إلكتروني |
| M5 المساعد الذكي | يعمل. الشخصية تقف بحجمها الكامل على طرف الشريط السفلي، وتنتقل فوق المحادثة عند فتحها. لها عروض حركية يرسمها كود الصفحة (app/mascot.js): شقلبة كبرى، سحر، رقص، نوم واستيقاظ، إشارة للواتساب. على المعاينة وتنتظر المراجعة |
| M6 النشر ومحركات البحث | منشور على lamsa-ads.pages.dev (31 ديسمبر)، والتقديم في Google Search Console يقوم به صاحب الموقع |
| M7 الشركات | منجز، بانتظار مراجعة النص |

## ينتظر صاحب الموقع
- تأكيد العبارات التسويقية.
- اختيار صوتي «اسمع»: البديلان مولّدان بأداة الكلام الداخلية، بلا نص ترخيص مكتوب.
- التقديم لمحركات البحث (Google Search Console).
- أسعار الباقات وطرق الدفع، يضيفها المدير من اللوحة. الصفحة مخفية ما لم تُضف باقة.

## لم يُختبر
- على جوال أندرويد فعلي.
- وصول إشعار الطلب الجديد على جهاز المدير.
- مراجعة مستقلة قبل الدمج.

## تشغيل البناء
`python3 build.py` (يحتاج Pillow). الصور والخطوط موجودة في الفرع. الناتج في dist.

## البنر الرئيسي وحسابات التواصل (الإعدادات)
- البنر: ارفع حتى 6 صور (الأفضل 4:3)، مع رابط اختياري. تظهر في أول الصفحة بعد العبارة الرئيسية وتتبدل تلقائياً.
- حسابات التواصل: ضع رابط انستجرام وX وتيك توك والبريد، فتعمل أيقوناتها أسفل الموقع. واتساب وفيسبوك ويوتيوب تعمل من الآن.

## جولة 31 ديسمبر (على المعاينة فقط)
- الرئيسية: دائرة المراحل وشرح الحملة، وقبل/بعد، ونماذج المحلات صارت ثلاثة أقسام تُفتح بالضغط.
- قائمة الخدمة في نماذج الطلب تُفتح بالضغط على زرها فقط.
- أيقونات ثلاثية الأبعاد (Craftwork CFW) ورسوم (Vesta) بحركة هادئة. ملفاتها **خارج git** لأن رخصتها تمنع إعادة التوزيع والمستودع عام. قبل البناء ضع مجلدها وعيّن `LAMSA_PRIVATE` (فيه icons/ وart/)، وبدونه تظهر الأيقونات الخطية القديمة. لا تنشر بناءً بلا هذا المجلد.
- Dec 31, 01:05, after owner review: CFW metallic icons and Vesta art removed from the site (did not suit the page or Arabic type). Replaced with inline Phosphor duotone icons (MIT, in git, no private folder needed). Video service page now shows the two labelled sample videos, loaded only on play. Preview only.
- Dec 31, 01:25: Cartesia voices removed from the site; owner's recording kept; two AI voices added (labelled). Voices are managed in the panel (الأعمال tab: add, replace, rename, hide, delete; 1 MB each, 8 max). Mascot's big leap lowered.
- Dec 31, 01:35 (preview panel): owner's enhanced versions of the two AI voices uploaded as-is (panel, not git); plain AI versions hidden. Two test banners added. WhatsApp + Facebook fields filled (Facebook kept at the known Lamsa page 61552070271795).
- Dec 31, 01:55, leader's decisions: admin/setup is closed unless the `SETUP_CODE` environment secret (8+ chars) is set and sent with the request; PBKDF2 raised 50000 to 100000 (ceiling, do not exceed), older hashes still sign in and are upgraded at next login. Live is not published until the owner writes «انشر».

## مؤجل إلى ما بعد النشر
- بقية ملاحظات Pally (قائمتها عند صاحب الموقع).
- تحسين الشبكة الضعيفة: تأجيل صور المساعد وصور العرض إلى ما بعد ظهور الصفحة.
