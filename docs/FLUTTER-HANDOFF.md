# تسليم Flutter

## ما بين الويب والموبايل
نفس الألوان والزوايا والخطوط وأسلوب الأسئلة. الفروق: شريط تبويب سفلي، شاشات منزلقة (bottom sheets)، زرار الإجراء الرئيسي ثابت في أسفل الشاشة، وأهداف ضغط 48dp.

## الألوان (`ThemeData` / `ColorScheme`)
| الدور | قيمة | استخدام |
|---|---|---|
| primary (brand-600) | `#0B6BCB` | الأزرار الأساسية، التحديد |
| brand-100 / 200 | `#E0F2FE` / `#BAE6FD` | خلفية العنصر المحدد |
| brand-700 / 800 | `#0A56A3` / `#084A8C` | حلقة التركيز، نص التبويب النشط |
| ink-900 → 50 | `#0F172A` `#1E293B` `#334155` `#475569` `#566579` `#CBD5E1` `#E2E8F0` `#F1F5F9` `#F8FAFC` | النصوص والحدود والأسطح |
| success | `#15803D` على `#F0FDF4` | مؤكد |
| warning | `#B45309` على `#FFFBEB` | غير مؤكد، تنبيه |
| danger | `#DC2626` (زر) / `#B91C1C` (نص) على `#FEF2F2` | حذف وإيقاف |
| tints | sky `#DDF1FE`، mint `#CCF5EC`، lemon `#FDF1C7`، blush `#FDE3E3`، sage `#DDF6E4` | بلوكات ملوّنة (النص عليها ink-900) |

## الوضع الداكن (`darkTheme` + `ThemeMode.system`)
مستويات الخلفية: canvas `#0B1220` ← surface (البطاقات) `#121A2E` ← ink-100 `#1A2339`. تدرّج الحبر بيتعكس: النص الأساسي `#F1F5F9` (ink-900)، الثانوي `#CBD5E1`، الخافت `#9AA9C1`، الحدود `#28334D` والحقول `#5B6B8C`. الأزرق الأساسي `#0B6BCB` **ما بيتغيّرش** (نص أبيض عليه 5.28:1)؛ النصوص والروابط وحلقة التركيز بتبقى `#8EC8F5`، والخلفيات المحددة `#12304F`.
البلوكات الملوّنة: sky `#112B45`، mint `#0F3A34`، lemon `#3B3213`، blush `#40202A`، sage `#14392A` (النص عليها `#F1F5F9`). الحالات: success `#86EFAC` على `#0F2E1E`، warning `#FCD34D` على `#3A2B0C`، danger `#FCA5A5` على `#3C1519`.
قواعد: زرار "حبر" (`btn-ink`) بيتحول لخلفية فاتحة ونص غامق. بطاقة "حبر" (دورك/الطوارئ) والبطاقة الزرقاء بتفضل غامقة/زرقاء في الوضعين. الـQR بخلفية بيضاء دائماً. المظهر: تلقائي (حسب الجهاز) أو فاتح أو داكن، من شاشة "اللغة والمظهر". كل أزواج التباين اتحسبت في `tools/darkgen.py`.

## قاعدة الألوان 60-30-10 (مهمة للتنفيذ)
**60%** سطح (`canvas` فاتح `#F8FAFC` / داكن `#0B1220`) مع بطاقات `surface` بيضاء/`#121A2E`. **30%** لون ثانوي واحد: `tint-sky` + الحبر. **10%** أكسنت `#0B6BCB` للإجراء والاختيار والتبويب النشط فقط. الأخضر والأصفر والأحمر معنى بس. **ممنوع** استخدام باستيل مختلف للزينة (mint/blush/sage)؛ المسموح: `tint-lemon` لـ"يحتاج انتباه" و`tint-mint` لشاشات النجاح.
في `ThemeData`: `scaffoldBackgroundColor = canvas`، `cardTheme.color = surface`، `colorScheme.primary = #0B6BCB`، و`secondaryContainer = tint-sky`.

## صورة الدكتور
`CircleAvatar`/`ClipRRect` مع `CachedNetworkImage`: placeholder = الحرف الأول على `tint-sky`، `errorWidget` = نفس الحرف. 48dp في القوائم، 104dp بزوايا 28 في بروفايل الدكتور. الصورة زخرفية (`excludeSemantics`) لأن الاسم بجانبها. 1:1 و512px على الأقل، وبعد مراجعة العيادة. بدون فلاتر في الداكن. **لا تُعرض صور المرضى.**

## الشكل والمسافات
زوايا: 8 / 12 / 16 / 24 / 32 / 40، والأزرار والشارات **pill (999)**. بطاقات 24 (`card`)، بلوكات 24 (`tile`)، الشاشات المنزلقة 32 من فوق. حدود البطاقات 2px بلون ink-200. ظل واحد خفيف (`shadow-md`) وظل عميق للإطار فقط.
مسافات: مضاعفات 4dp، حشو الشاشة الأفقي 20dp.

## الخط
**IBM Plex Sans Arabic** (400/500/600/700) للعربي واللاتيني. أحجام الموبايل: سؤال 30/1.25 (عربي 1.4) وزن 700، عنوان 24، نص 16، نص مساعد 17، ملاحظة 14، تسمية 13 بوزن 700، كابشن 12. **ممنوع letter-spacing على العربي.** احترم `textScaler` للمستخدم (اختبر 200%).

## المكونات ← ودجتس Flutter المقترحة
| التصميم | ودجت |
|---|---|
| `.btn` (primary/line/soft/danger) | `FilledButton`/`OutlinedButton`/مخصّص، الارتفاع 56، pill |
| `.pick` (اختيار متعدد/فردي) | `FilterChip` / `ChoiceChip` (الارتفاع 48) |
| `.blood` شبكة | `GridView` 4 أعمدة |
| `.sw` | `Switch.adaptive` (الدلالة: switch) |
| `.seg` | `SegmentedButton` |
| `.otp` | حقول 6 خانات (`Pinput` أو مخصّص)، اتجاه LTR دائماً، تعبئة تلقائية من SMS |
| `.tabbar` | `NavigationBar` (4 وجهات + شارة على "الطلبات") |
| `.appbar` | `AppBar` بدون ظل، السهم يتبدّل مع الاتجاه |
| `.sheet` + `.scrim` | `showModalBottomSheet` (`isScrollControlled`) |
| `.tl` (خط زمني) | `ListView` مع نقاط مخصّصة |
| `.skel` | shimmer بسيط (يوقف مع reduce-motion) |
| `.qr` (زخرفي) | مولّد QR حقيقي (`qr_flutter`) مع كود نصي مقروء بجانبه |
| بطاقة دكتور (`dcard` / `dmini`) | `Card` قابلة للضغط (`InkWell`)، أفاتار بحرف، اسم، تخصص · عيادة، وأول ميعاد بلون success مع النص. الصف الأفقي: `ListView` أفقي بعرض 224dp |
| **مُروَّج** (`promo`) | `Container` بحد متقطّع، شارة نصية "مُروَّج" بأيقونة (`Semantics` تقرأها "إعلان")، ورابط "ليه شايف ده؟" يفتح `showModalBottomSheet`. مكان واحد في الرئيسية وواحد في نتائج البحث بحد أقصى. **ممنوع** على شاشات الملف الطبي والطلبات والطوارئ والسجل |
| `.banner` (info/warn/danger/ok) | `MaterialBanner` أو `Container` بنفس الألوان، مع أيقونة ونص |

## التنقل (مقترح `go_router`)
تبويبات `StatefulShellRoute`: `home` ، `appts` ، `me` ، `inbox`. باقي المسارات فوقها. أسماء الشاشات في `docs/SCREENS.md` (العمود "يودّي إلى" هو الرسم البياني للتنقل).
خريطة المسارات: `/welcome`، `/onboarding/{phone,otp,nid,name,blood,allergies,chronic,perms,ready}`، `/home`، `/appts`، `/orders/rx`، `/orders/rx/pharmacies`، `/orders/rx/status`، `/orders/referral`، `/orders/referral/places`، `/orders/referral/status`، `/doctors`، `/doctors/mine`، `/doctors/:id`، `/clinics/:id`، `/book/{specialty,doctor,day,time,who,review,done}`، `/appts/:id`، `/queue/:id`، `/me`، `/me/{history,docs,sharing,log}`، `/inbox`، `/inbox/:id`، `/code`، `/family`، `/family/{add,add-id,:id,handoff}`، `/settings/{privacy,emergency,security,language,delete}`.

## الروشتة والإحالات (كيانات إضافية)
`PharmacyOrder` (المريض، الصيدلية أو `null` لو متروكة للمريض، الأدوية، الحالة: sent ← confirmed ← preparing ← ready، طريقة الاستلام، كود الاستلام)، `Referral` (نوع: lab/imaging، المطلوب، مستعجل، ملاحظة، المكان أو `null`، الحالة: sent ← booked ← done، والنتيجة كـ`Document`)، `Pharmacy` (توافر لكل دواء: in/low/out، مسافة، ساعات، توصيل)، `Provider` (معمل/مركز أشعة، زمن النتيجة، سحب من البيت). الواجهة بتستخدم نفس مكونات التصميم: بطاقات الاختيار (`ChoiceCard`) والخط الزمني للحالة.

## النصوص (i18n)
`tools/locales/ar.json` و`en.json`: 626 مفتاح بنقطة (`ap.h`). ملفات ARB تحتاج مفاتيح camelCase، فحوّلها بسكربت (`ap.h` ← `apH`). المتغيرات في النص (`{n}`) تتحوّل لـ ICU. **الأرقام لاتينية.** الجمل الفيها أرقام أو أسماء لاتينية داخل نص عربي: لفّها بـ `bdi`/`Directionality` عشان الترتيب (مثلاً الرقم القومي المقنّع `••••4821`).

## إمكانية الوصول (لازم تتنفّذ)
- أهداف الضغط **48×48dp** على الأقل. التباين نص عادي ≥ 4.5:1 (الألوان فوق متحقق منها).
- **الحالة بنص وأيقونة مش باللون وحده** (مؤكدة / غير مؤكدة، وصل / مؤقت).
- `Semantics`: لكل زرار أيقونة اسم، العناوين `header: true`، التقدم `value`، والمفاتيح `toggled`. التركيز بعد فتح الشاشة يروح للعنوان.
- لا تقدّم تلقائي بعد اختيار إجابة: المستخدم يضغط "التالي".
- رسائل الأخطاء بنص تقول المطلوب، ومعلنة بـ `SemanticsService.announce`.
- احترم `MediaQuery.disableAnimations` و`textScaler`.
- الكود (6 أرقام) ينقرأ حرف حرف في الـ Semantics.

## البيانات (كيانات مقترحة للباك إند)
`PatientProfile` (هوية، دم، حساسية[مصدر، مؤكد بواسطة]، مزمن، أدوية)، `Guardianship` (ولي الأمر ← الطفل)، `AccessRequest` (من، نطاق، مدة، حالة)، `AccessGrant` (نطاق، مدة، مصدر: حجز/طلب/كود، تاريخ الانتهاء)، `AccessLogEntry` (غير قابل للتعديل)، `Appointment`، `QueueTicket`، `Document`.

## صفحة الموافقة بالرابط (ويب)
خارج Flutter: صفحة ويب خفيفة (Angular أو ثابتة) بنفس الستايل، تفتح من رابط SMS، تتحقق بكود، تعرض الطلب، تسجّل الموافقة (`AccessGrant`)، وتدعو لتحميل التطبيق. الشاشات: `link/*`.

## الثيمات والزجاج (نفس تطبيق الدكتور)
6 ثيمات ألوان (`tools/palettes.py` ⟵ `src/palettes.css`)، وستايل زجاجي (`src/glass.css`) أو مسطّح (`data-style="flat"`)، فاتح وداكن. القيم والتفاصيل في `mobile/QZero-doctor/docs/FLUTTER-HANDOFF.md`. الزرار الأساسي: أبيض على `brand-600` بتباين 5.6:1 أو أكتر في كل الثيمات.
