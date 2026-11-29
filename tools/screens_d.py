from lib import *

def switch(idn, k, ks, on=True):
    return ('<li class="flex items-center gap-3 py-3"><label class="row-main" for="%s"><b>%s</b><small>%s</small></label><span class="sw"><input id="%s" type="checkbox" role="switch"%s><span></span></span></li>'
            % (idn, x(k), x(ks), idn, ' checked' if on else ''))

# ================================================================ SETTINGS
L('t.settings','الإعدادات · QZero','Settings · QZero')
L('st.h','الإعدادات','Settings')
L('st.phone','+20 101 234 5678','+20 101 234 5678')
L('st.privacy','الخصوصية والبيانات','Privacy and data')
L('st.privacyS','مين يشوف إيه، وبياناتك','Who sees what, and your data')
L('st.emerg','بطاقة الطوارئ','Emergency card')
L('st.emergS','فصيلة الدم والحساسية من شاشة القفل','Blood type and allergies from the lock screen')
L('st.sec','الأمان','Security')
L('st.secS','البصمة والأجهزة','Biometrics and devices')
L('st.lang','اللغة والمظهر','Language and appearance')
L('st.langS','العربية · مظهر تلقائي','Arabic · automatic appearance')
L('st.help','المساعدة والدعم','Help and support')
L('st.logout','تسجيل الخروج','Sign out')
L('st.delete','حذف الحساب','Delete account')
L('st.ver','الإصدار 1.0 (تصميم)','Version 1.0 (design)')
screen('settings', 't.settings', appbar('me', 'st.h') + main(
    '<div class="card flex items-center gap-4">%s<div><b class="block text-lg">%s</b><span class="t-note" dir="ltr">+20 101 234 5678</span></div></div>' % (avatar('أ', 'avatar-lg'), x('w.card.name', 'span'))
    + '<ul class="rows mt-4">%s</ul>' % ''.join('<li>%s</li>' % row(i, x(a), x(b) if b else None, to) for i, a, b, to in (
        ('lock', 'st.privacy', 'st.privacyS', 'privacy'), ('siren', 'st.emerg', 'st.emergS', 'emergency'), ('fingerprint', 'st.sec', 'st.secS', 'security'),
        ('languages', 'st.lang', 'st.langS', 'language'), ('palette', 'st.look', 'st.lookS', 'appearance'), ('help-circle', 'st.help', None, '#')))
    + '<ul class="rows mt-2"><li>%s</li><li><a class="row text-danger-700" href="%s"><span class="row-ico !bg-danger-50 !text-danger-700">%s</span><span class="row-main"><b>%s</b></span></a></li></ul>' % (
        row('log-out', x('st.logout'), None, 'welcome'), href('delete'), ic('trash-2', 'size-5'), x('st.delete'))
    + x('st.ver', 'p', 't-note mt-5 text-center')) + tabbar('profile'))

# ---- privacy
L('t.privacy','الخصوصية · QZero','Privacy · QZero')
L('pr.h','الخصوصية والبيانات','Privacy and data')
L('pr.s1','مشاركة الأساسيات عند الحجز','Share essentials when I book')
L('pr.s1s','العيادة اللي حجزت عندها تشوفها لحد آخر يوم الزيارة.','The clinic you booked sees them until the end of the visit day.')
L('pr.s2','إشعار عند كل فتح لملفي','Notify me whenever my profile is opened')
L('pr.s2s','تعرف أول بأول مين فتح ملفك.','Know right away who opened it.')
L('pr.data','بياناتي','My data')
L('pr.export','تصدير بياناتي','Export my data')
L('pr.exportS','ملف يحتوي كل اللي في ملفك وسجل الوصول','A file with everything in your profile and access log')
L('pr.policy','سياسة الخصوصية','Privacy policy')
L('pr.promise','بياناتك الطبية مش بتتباع ولا بتتشارك لأغراض إعلانية. (التزام تصميمي يحتاج مراجعة قانونية قبل الإطلاق)','Your health data is not sold or shared for advertising. (A design commitment that needs legal review before launch)')
screen('privacy', 't.privacy', appbar('settings', 'pr.h') + main(
    '<ul class="rows mt-2">%s%s</ul>' % (switch('p1', 'pr.s1', 'pr.s1s'), switch('p2', 'pr.s2', 'pr.s2s'))
    + '<h2 class="t-label mt-6">%s</h2><ul class="rows mt-1"><li>%s</li><li>%s</li></ul>' % (x('pr.data'), row('download', x('pr.export'), x('pr.exportS'), '#'), row('file-text', x('pr.policy'), None, '#'))
    + '<p class="banner banner-info mt-6">%s%s</p>' % (ic('shield-check', 'size-5'), x('pr.promise', 'span'))))

# ---- emergency card
L('t.emergency','بطاقة الطوارئ · QZero','Emergency card · QZero')
L('em.h','بطاقة الطوارئ','Emergency card')
L('em.p','لو حصلتلك حالة طوارئ، فريق الإسعاف يقدر يشوف فصيلة دمك وحساسيتك من شاشة القفل من غير ما يفتح الموبايل.','In an emergency, responders can see your blood type and allergies from the lock screen without unlocking the phone.')
L('em.on','تفعيل بطاقة الطوارئ','Turn on the emergency card')
L('em.pending','قيد القرار','Pending decision')
L('em.pendingS','ده قرار مفتوح (قانوني وطبي). التصميم جاهز، والتفعيل مش هيحصل قبل المراجعة.','This is an open decision (legal and medical). The design is ready; it will not be enabled before review.')
L('em.card','هيظهر بس:','Only shows:')
L('em.contact','رقم شخص نتواصل معه','Emergency contact')
L('em.contactV','منى أحمد · +20 100 000 0000','Mona Ahmed · +20 100 000 0000')
screen('emergency', 't.emergency', appbar('settings', 'em.h') + main(
    x('em.p', 'p', 't-lead mt-2') + '<p class="mt-4">%s</p>' % chip(ic('clock', 'size-4') + x('em.pending'), 'bg-warning-50 text-warning-700')
    + '<ul class="rows mt-2">%s</ul>' % switch('em1', 'em.on', 'em.pendingS', False)
    + '<p class="t-label mt-5">%s</p><div class="tile tile-ink mt-2" aria-hidden="true"><p class="flex items-center gap-2 font-bold text-danger-border">%s%s</p><div class="mt-3 grid grid-cols-2 gap-3"><div><p class="text-small text-ink-300">%s</p><p class="text-4xl font-extrabold" dir="ltr">O+</p></div>'
      '<div><p class="text-small text-ink-300">%s</p><p class="font-bold">%s</p></div></div><p class="mt-3 text-small text-ink-300">%s</p><p class="font-semibold">%s</p></div>' % (
        x('em.card'), ic('siren', 'size-5'), x('em.h'), x('me.blood'), x('me.allergies'), x('me.pen'), x('em.contact'), x('em.contactV'))))

# ---- security
L('t.security','الأمان · QZero','Security · QZero')
L('se.h','الأمان','Security')
L('se.bio','فتح التطبيق بالبصمة','Unlock with biometrics')
L('se.bioS','بصمة الوجه أو الإصبع','Face or fingerprint')
L('se.phone','تغيير رقم الموبايل','Change mobile number')
L('se.phoneS','بنتحقق من هويتك الأول','We verify your identity first')
L('se.dev','الأجهزة المسجّلة','Signed-in devices')
L('se.d1','الجهاز ده','This device')
L('se.d1s','آخر نشاط: دلوقتي','Last active: now')
L('se.d2','جهاز تاني','Another device')
L('se.d2s','آخر نشاط: 3 أيام','Last active: 3 days ago')
L('se.out','سجّل الخروج من باقي الأجهزة','Sign out of other devices')
L('se.lost','ضيّعت موبايلك؟ بنتحقق من هويتك قبل أي استرجاع، عشان محدش ينتحل حسابك.','Lost your phone? We verify your identity before any recovery, so nobody can impersonate you.')
screen('security', 't.security', appbar('settings', 'se.h') + main(
    '<ul class="rows mt-2">%s</ul>' % switch('sb', 'se.bio', 'se.bioS')
    + '<ul class="rows"><li>%s</li></ul>' % row('smartphone', x('se.phone'), x('se.phoneS'), '#')
    + '<h2 class="t-label mt-6">%s</h2><ul class="rows mt-1"><li>%s</li><li>%s</li></ul>' % (x('se.dev'),
        row('smartphone', x('se.d1'), x('se.d1s'), trail=chip(x('common.me'), 'bg-brand-100 text-brand-800')), row('smartphone', x('se.d2'), x('se.d2s')))
    + '<a class="btn btn-line mt-4 w-full" href="#">%s</a><p class="banner banner-info mt-5">%s%s</p>' % (x('se.out'), ic('info', 'size-5'), x('se.lost', 'span'))))

# ---- language and notifications
L('t.language','اللغة والمظهر · QZero','Language and appearance · QZero')
L('lg2.h','اللغة والمظهر','Language and appearance')
L('lg2.theme','المظهر','Appearance')
L('lg2.themeS','"تلقائي" يتبع إعداد جهازك.','"Auto" follows your device setting.')
L('lg2.t.auto','تلقائي','Auto')
L('lg2.t.light','فاتح','Light')
L('lg2.t.dark','داكن','Dark')
L('lg2.lang','لغة التطبيق','App language')
L('lg2.n','الإشعارات','Notifications')
L('lg2.n1','طلبات الوصول','Access requests')
L('lg2.n1s','دايماً شغّالة، لأنها بتخص ملفك.','Always on, because it concerns your profile.')
L('lg2.n2','تذكير المواعيد','Visit reminders')
L('lg2.n3','تحديثات الدور','Queue updates')
L('lg2.n3s','لما دورك يقرّب.','When your turn gets close.')
sw2 = ('<li class="flex items-center gap-3 py-3"><label class="row-main" for="%s"><b>%s</b>%s</label><span class="sw"><input id="%s" type="checkbox" role="switch" checked%s><span></span></span></li>')
screen('language', 't.language', appbar('settings', 'lg2.h') + main(
    '<div class="card mt-2 flex items-center justify-between gap-3"><b>%s</b><button type="button" class="btn btn-line btn-sm" data-lang-toggle>English</button></div>' % x('lg2.lang')
    + '<h2 class="t-label mt-6">%s</h2><div class="seg mt-2" role="radiogroup" aria-label="%s">%s</div><p class="t-note mt-2">%s</p>' % (x('lg2.theme'), LOC['lg2.theme'][0], ''.join(
        '<label><input type="radio" name="theme" data-theme-set="%s"%s>%s</label>' % (k, ' checked' if k == 'auto' else '', x('lg2.t.' + k)) for k in ('auto', 'light', 'dark')), x('lg2.themeS'))
    + '<h2 class="t-label mt-6">%s</h2><ul class="rows mt-1">%s%s%s</ul>' % (x('lg2.n'),
        sw2 % ('n1', x('lg2.n1'), '<small>%s</small>' % x('lg2.n1s'), 'n1', ' disabled'), sw2 % ('n2', x('lg2.n2'), '', 'n2', ''), sw2 % ('n3', x('lg2.n3'), '<small>%s</small>' % x('lg2.n3s'), 'n3', ''))))

# ---- delete account
L('t.delete','حذف الحساب · QZero','Delete account · QZero')
L('dl.h','حذف حسابك؟','Delete your account?')
L('dl.p','ملفك الشخصي وسجل الوصول هيتحذفوا بعد 30 يوم، وتقدر ترجع قبلها. اللي كتبته العيادات في زياراتها بيفضل في سجلاتها حسب القانون.','Your profile and access log are deleted after 30 days, and you can come back before then. What clinics wrote in their visits stays in their records as the law requires.')
L('dl.c','فاهم اللي هيتحذف واللي هيفضل','I understand what is deleted and what stays')
L('dl.ok','احذف حسابي','Delete my account')
L('dl.keep','ارجع','Go back')
screen('delete', 't.delete', appbar('settings', 'st.h') + '<main id="main" tabindex="-1" class="screen-body"><div class="scrim" aria-hidden="true"></div>'
    + '<div class="sheet" role="dialog" aria-modal="true" aria-labelledby="dl-h"><div class="grab" aria-hidden="true"></div><span class="grid size-14 place-items-center rounded-full bg-danger-50 text-danger-700">%s</span>%s%s'
      '<label class="pick mt-4 !rounded-2xl !items-start"><input class="sr-only" type="checkbox"><span>%s</span></label><div class="mt-5 grid gap-3">%s%s</div></div></main>' % (
        ic('trash-2', 'size-7'), x('dl.h', 'h1', 't-h mt-4', 'id="dl-h"'), x('dl.p', 'p', 't-lead mt-2'), x('dl.c'),
        '<a class="btn btn-danger" href="%s">%s</a>' % (href('welcome'), x('dl.ok')), btn('dl.keep', 'settings', 'line')))

# ================================================================ APPROVAL BY LINK (mobile web, no app)
def browser(domain='qz.app'):
    return ('<div class="flex items-center gap-2 border-b border-ink-200 bg-ink-100 px-4 py-2 text-small" aria-hidden="true">%s<span class="flex-1 rounded-pill bg-surface px-3 py-1.5 text-center font-semibold" dir="ltr">%s</span></div>' % (ic('lock', 'size-4'), domain))
L('t.sms','رسالة SMS · QZero','SMS message · QZero')
L('sm2.from','QZero','QZero')
L('sm2.time','النهارده 10:25','Today 10:25')
L('sm2.msg','عيادة النور بتطلب تشوف أساسيات ملفك الطبي لزيارة النهارده. للموافقة أو الرفض:','Al Nour Clinic asks to see the essentials of your medical profile for today\'s visit. To approve or decline:')
L('sm2.note','المريض اللي معاه الرابط ده بيوافق من غير ما يحمّل التطبيق.','The patient with this link can approve without installing the app.')
L('sm2.h','رسائل','Messages')
screen('sms', 't.sms', appbar(title='sm2.h') + main(
    '<p class="mt-2 text-center text-small text-ink-600">%s</p>' % x('sm2.time')
    + '<div class="mt-3 max-w-[85%%] rounded-3xl rounded-es-lg bg-ink-100 p-4"><p class="text-small font-bold text-ink-700">%s</p><p class="mt-1">%s <a class="font-semibold text-brand-700 underline" href="%s" dir="ltr">qz.app/r/8Kd2</a></p></div>' % (x('sm2.from'), x('sm2.msg'), href('lotp'))
    + x('sm2.note', 'p', 't-note mt-8 text-center')))

L('t.lotp','تأكيد الهوية · QZero','Verify · QZero')
L('lo.h','اكتب الكود اللي وصلك','Enter the code we sent')
L('lo.p','عشان نتأكد إنك صاحب الملف. الكود وصلك في رسالة تانية.','To make sure you own the profile. The code came in a second message.')
L('lo.ok','تحقّق','Verify')
screen('lotp', 't.lotp', browser() + main(
    '<div class="flex items-center gap-2 pt-4 text-xl font-extrabold"><span class="grid size-9 place-items-center rounded-xl bg-brand-600 text-white" aria-hidden="true">Q</span>QZero</div>'
    + x('lo.h', 'h1', 't-q mt-6') + x('lo.p', 'p', 't-lead mt-3')
    + '<fieldset class="mt-7"><legend class="sr-only">%s</legend><div class="otp">%s</div></fieldset>' % (x('ot.label'), ''.join('<input type="text" inputmode="numeric" maxlength="1" aria-label="%d / 6"%s>' % (i + 1, ' value="%s"' % '73104'[i] if i < 5 else '') for i in range(6))))
    + cta(btn('lo.ok', 'lrequest', 'primary')))

L('t.lrequest','طلب وصول · QZero','Access request · QZero')
L('lr.h','عيادة النور · د. سارة علي عايزة تشوف أساسيات ملفك','Al Nour Clinic · Dr. Sara Ali wants to see your essentials')
L('lr.sees','هتشوف:','She will see:')
L('lr.l1','فصيلة الدم','Blood type')
L('lr.l2','الحساسية','Allergies')
L('lr.l3','الأمراض المزمنة','Chronic conditions')
L('lr.l4','الأدوية الحالية','Current medicines')
L('lr.dur','لمدة: الزيارة دي (لحد آخر النهارده)','For: this visit (until the end of today)')
L('lr.no','مش هتشوف: تاريخك الكامل ومستنداتك.','She will not see: your full history or documents.')
screen('lrequest', 't.lrequest', browser() + main(
    x('lr.h', 'h1', 't-h mt-5') + '<p class="t-label mt-5">%s</p><ul class="mt-2 grid gap-2">%s</ul>' % (x('lr.sees'), ''.join('<li class="flex items-center gap-3">%s<span class="font-semibold">%s</span></li>' % (ic('check', 'size-5 text-success-700'), x('lr.l%d' % i)) for i in (1, 2, 3, 4)))
    + '<p class="banner banner-info mt-5">%s%s</p><p class="t-note mt-4">%s</p>' % (ic('clock', 'size-5'), x('lr.dur', 'span'), x('lr.no')))
    + cta(btn('rd2.ok', 'ldone', 'primary'), btn('rd2.no', 'sms', 'line')))

L('t.ldone','تمت الموافقة · QZero','Approved · QZero')
L('ld.h','تمت الموافقة ✓','Approved ✓')
L('ld.p','الدكتورة تقدر تشوف الأساسيات لحد آخر النهارده. تقدر توقف ده في أي وقت من التطبيق.','The doctor can see the essentials until the end of today. You can stop this any time in the app.')
L('ld.app','حمّل التطبيق','Get the app')
L('ld.appS','عشان تدير ملفك وتشوف مين فتحه وتضيف أولادك.','To manage your profile, see who opened it and add your children.')
L('ld.later','مش دلوقتي','Not now')
screen('ldone', 't.ldone', browser() + main(
    '<div class="tile tile-mint mt-8 text-center"><span class="mx-auto grid size-20 place-items-center rounded-full bg-surface text-success-700">%s</span>%s%s</div>' % (ic('check', 'size-10'), x('ld.h', 'h1', 't-q mt-5'), x('ld.p', 'p', 't-lead mt-3'))
    + '<div class="card mt-5"><b>%s</b><p class="t-note mt-1">%s</p></div>' % (x('ld.app'), x('ld.appS')))
    + cta(btn('ld.app', 'welcome', 'primary', icon='smartphone'), '<a class="btn btn-line" href="%s">%s</a>' % (href('sms'), x('ld.later'))))

# ================================================================ STATES
L('t.empty','فاضي · QZero','Empty · QZero')
L('em2.h','مفيش طلبات دلوقتي','No requests right now')
L('em2.p','لما أي دكتور أو معمل يطلب يشوف ملفك هتلاقي الطلب هنا.','When a doctor or lab asks to see your profile, the request shows up here.')
screen('empty', 't.empty', main(
    x('rq.h', 'h1', 't-q mt-3') + '<div class="mt-10 text-center"><span class="mx-auto grid size-24 place-items-center rounded-full bg-tint-sky">%s</span>%s%s</div>' % (ic('shield-check', 'size-12'), x('em2.h', 'h2', 't-h mt-5'), x('em2.p', 'p', 't-lead mt-2'))) + tabbar('requests'))

L('t.offline','بدون إنترنت · QZero','Offline · QZero')
L('of.b','مفيش إنترنت. بنعرض آخر بيانات اتحفظت، وأي موافقة هتتبعت لما النت يرجع.','No connection. Showing the last saved data; any approval is sent when you are back online.')
L('of.retry','جرّب تاني','Try again')
screen('offline', 't.offline', main(
    '<p class="banner banner-warn mt-2" role="status">%s%s</p>' % (ic('wifi-off', 'size-5'), x('of.b', 'span'))
    + '<div class="flex items-center gap-4 mt-5">%s<h1 class="t-h">%s</h1></div><div class="tile tile-sky mt-4 flex items-center justify-between"><p class="t-label !text-ink-800">%s</p><p class="bignum !text-6xl" dir="ltr">O+</p></div>' % (avatar('أ', 'avatar-lg'), x('w.card.name', 'span'), x('me.blood'))
    + '<section class="card mt-4"><h2 class="font-bold">%s</h2><p class="mt-2 font-semibold">%s · %s</p></section>' % (x('me.allergies'), x('me.pen'), x('me.penS'))
    + '<a class="btn btn-line mt-5 w-full" href="%s">%s%s</a>' % (href('home'), ic('refresh-cw', 'size-5'), x('of.retry'))) + tabbar('home'))

L('t.error','حصلت مشكلة · QZero','Something went wrong · QZero')
L('er.h','حصلت مشكلة','Something went wrong')
L('er.p','ماقدرناش نحمّل البيانات. بياناتك في أمان. جرّب تاني بعد شوية.','We could not load the data. Your data is safe. Try again in a moment.')
L('er.code','كود الخطأ','Error code')
screen('error', 't.error', main(
    '<div class="mt-16 text-center"><span class="mx-auto grid size-24 place-items-center rounded-full bg-tint-blush">%s</span>%s%s<p class="t-note mt-3">%s <bdi dir="ltr">QZ-503</bdi></p></div>' % (ic('alert-circle', 'size-12'), x('er.h', 'h1', 't-q mt-6'), x('er.p', 'p', 't-lead mt-2'), x('er.code')))
    + cta(btn('of.retry', 'home', 'primary', icon='refresh-cw'), btn('bd.home', 'home', 'line')))

L('t.loading','جاري التحميل · QZero','Loading · QZero')
L('ld2.s','جاري تحميل ملفك','Loading your profile')
screen('loading', 't.loading', main(
    '<div class="mt-4" role="status" aria-busy="true"><h1 class="sr-only">%s</h1><div class="flex items-center gap-4" aria-hidden="true"><div class="skel size-[4.5rem] !rounded-full"></div><div class="flex-1 grid gap-2"><div class="skel h-5 w-2/3"></div><div class="skel h-4 w-1/2"></div></div></div>'
    '<div class="skel mt-5 h-24 !rounded-3xl" aria-hidden="true"></div><div class="skel mt-4 h-32 !rounded-3xl" aria-hidden="true"></div><div class="skel mt-4 h-32 !rounded-3xl" aria-hidden="true"></div></div>' % x('ld2.s')) + tabbar('profile'))
