from lib import *

def prov(kind):
    if kind == 'doc':
        return chip(ic('badge-check', 'size-4') + x('pv.doc'), 'bg-success-50 text-success-700')
    return chip(ic('user', 'size-4') + x('pv.self'), 'bg-warning-50 text-warning-700')
L('pv.doc','مؤكدة من دكتور','Confirmed by a doctor')
L('pv.self','منك، غير مؤكدة','From you, not confirmed')
L('pv.docBy','مؤكدة من د. سارة علي · أغسطس 2026','Confirmed by Dr. Sara Ali · Aug 2026')

# ================================================================ PROFILE
L('t.me','ملفي الطبي · QZero','My health profile · QZero')
L('me.h','ملفي الطبي','My health profile')
L('me.id','الرقم القومي','National ID')
L('me.blood','فصيلة الدم','Blood type')
L('me.bloodS','مهمة في الطوارئ','Vital in emergencies')
L('me.allergies','الحساسية','Allergies')
L('me.pen','بنسلين','Penicillin')
L('me.penS','طفح جلدي · متوسطة','Skin rash · moderate')
L('me.addAllergy','إضافة حساسية','Add an allergy')
L('me.chronic','الأمراض المزمنة','Chronic conditions')
L('me.bp','ضغط مرتفع','High blood pressure')
L('me.meds','الأدوية الحالية','Current medicines')
L('me.med1','أملوديبين 5 ملجم','Amlodipine 5 mg')
L('me.med1s','مرة يومياً · من روشتة د. سارة علي','Once daily · from Dr. Sara Ali')
L('me.addMed','إضافة دواء','Add a medicine')
L('me.history','التاريخ الطبي','Medical history')
L('me.historyS','الزيارات من كل العيادات','Visits from every clinic')
L('me.docs','المستندات','Documents')
L('me.docsS','تحاليل وأشعة','Lab results and scans')
L('me.sharing','مين يشوف ملفي','Who can see my profile')
L('me.sharingS','2 عندهم صلاحية الآن','2 have access right now')
L('me.log','سجل الوصول','Access log')
L('me.logS','كل مرة اتفتح فيها ملفك','Every time your profile was opened')
L('me.edit','تعديل','Edit')
L('me.who','الملف ده بتاع','Viewing')
L('common.settings','الإعدادات','Settings')
sw = ('<div class="flex items-center gap-2" role="group" aria-label="%s"><span class="chip chip-ink" aria-current="true">%s</span>'
      '<a class="chip bg-ink-100 text-ink-800 !py-2" href="%s">%s</a><a class="icon-btn !size-10 !w-10 !h-10" href="%s" %s>%s</a></div>')
screen('me', 't.me', appbar(right='<a class="icon-btn" href="%s" %s>%s</a>' % (href('settings'), xa(aria_label='common.settings'), ic('settings', 'size-6'))) + main(
    '<div class="flex items-center gap-4">%s<div class="min-w-0"><h1 class="t-h">%s</h1><p class="t-note">%s <bdi dir="ltr">••••••••••4821</bdi></p></div></div>' % (avatar('أ', 'avatar-lg'), x('w.card.name', 'span'), x('me.id'))
    + '<div class="mt-4 flex items-center gap-2" role="group" aria-label="%s"><span class="chip chip-ink" aria-current="true">%s</span><a class="chip bg-ink-100 text-ink-800 !py-2" href="%s">%s</a><a class="icon-btn !h-10 !w-10" href="%s" aria-label="%s">%s</a></div>' % (
        LOC['me.who'][0], x('common.me'), href('child'), x('wh.kid'), href('addchild'), LOC['wh.new'][0], ic('plus', 'size-5'))
    + '<div class="tile tile-sky mt-5 flex items-center justify-between"><div><p class="t-label !text-ink-800">%s</p><p class="t-note !text-ink-800">%s</p></div><p class="bignum !text-6xl" dir="ltr">O+</p></div>' % (x('me.blood'), x('me.bloodS'))
    + '<section class="card mt-4" aria-labelledby="al-h"><div class="flex items-center justify-between"><h2 id="al-h" class="font-bold">%s</h2><a class="min-h-11 content-center font-semibold text-brand-700 underline" href="%s">%s</a></div>' % (x('me.allergies'), href('addallergy'), x('common.add'))
    + '<div class="mt-2 flex items-start gap-3"><span class="row-ico !bg-danger-50 !text-danger-700">%s</span><div class="flex-1"><b class="block">%s</b><span class="t-note block">%s</span><div class="mt-2">%s</div></div></div></section>' % (ic('alert-circle', 'size-5'), x('me.pen'), x('me.penS'), prov('doc'))
    + '<section class="card mt-4" aria-labelledby="ch-h"><div class="flex items-center justify-between"><h2 id="ch-h" class="font-bold">%s</h2><a class="min-h-11 content-center font-semibold text-brand-700 underline" href="%s">%s</a></div><div class="mt-2 flex flex-wrap items-center gap-2"><b>%s</b>%s</div></section>' % (x('me.chronic'), href('editbasics'), x('me.edit'), x('me.bp'), prov('doc'))
    + '<section class="card mt-4" aria-labelledby="md-h"><div class="flex items-center justify-between"><h2 id="md-h" class="font-bold">%s</h2><a class="min-h-11 content-center font-semibold text-brand-700 underline" href="%s">%s</a></div><div class="mt-2 flex items-start gap-3"><span class="row-ico">%s</span><div><b class="block">%s</b><span class="t-note">%s</span></div></div></section>' % (x('me.meds'), href('editbasics'), x('me.addMed'), ic('pill', 'size-5'), x('me.med1'), x('me.med1s'))
    + '<ul class="rows mt-4">%s</ul>' % ''.join('<li>%s</li>' % row(i, x(a), x(b), to) for i, a, b, to in (
        ('history', 'me.history', 'me.historyS', 'history'), ('file-text', 'me.docs', 'me.docsS', 'docs'), ('eye', 'me.sharing', 'me.sharingS', 'sharing'), ('list-checks', 'me.log', 'me.logS', 'log'))))
    + tabbar('profile'))

# ---- add allergy
L('t.addallergy','إضافة حساسية · QZero','Add an allergy · QZero')
L('aa.h','إضافة حساسية','Add an allergy')
L('aa.name','اسم الدواء أو المادة','Medicine or substance')
L('aa.ph','مثلاً: سلفا','For example: sulfa')
L('aa.react','بتعمل إيه معاك؟','What happens to you?')
for k, ar, en in [('rash','طفح جلدي','Skin rash'),('swell','تورم','Swelling'),('breath','ضيق نفس','Shortness of breath'),('nausea','غثيان','Nausea'),('other','حاجة تانية','Something else')]:
    L('aa.r.' + k, ar, en)
L('aa.sev','درجتها','How severe')
L('aa.s1','خفيفة','Mild'); L('aa.s2','متوسطة','Moderate'); L('aa.s3','شديدة','Severe')
L('aa.note','بتتسجل "منك، غير مؤكدة" لحد ما دكتور يأكدها. الدكتور مش بيعتمد عليها لوحدها في القرارات الخطيرة.','It is saved as "from you, not confirmed" until a doctor confirms it. Doctors do not rely on it alone for risky decisions.')
screen('addallergy', 't.addallergy', appbar('me', 'aa.h') + main(
    '<label class="t-label mt-3 block" for="an">%s</label><input id="an" class="input mt-2" type="text" %s>' % (x('aa.name'), xa(placeholder='aa.ph'))
    + '<fieldset class="mt-6"><legend class="t-label">%s</legend><div class="pick-grid mt-2">%s</div></fieldset>' % (x('aa.react'), ''.join(
        '<label class="pick"><input class="sr-only" type="checkbox" name="react" value="%s"%s>%s</label>' % (k, ' checked' if k == 'rash' else '', x('aa.r.' + k)) for k in ('rash', 'swell', 'breath', 'nausea', 'other')))
    + '<fieldset class="mt-6"><legend class="t-label">%s</legend><div class="seg mt-2">%s</div></fieldset>' % (x('aa.sev'), ''.join(
        '<label><input type="radio" name="sev" value="%d"%s>%s</label>' % (i, ' checked' if i == 2 else '', x('aa.s%d' % i)) for i in (1, 2, 3)))
    + '<p class="banner banner-info mt-6">%s%s</p>' % (ic('info', 'size-5'), x('aa.note', 'span')))
    + cta(btn('common.save', 'me', 'primary')))

# ---- edit basics
L('t.editbasics','تعديل الأساسيات · QZero','Edit essentials · QZero')
L('eb.h','تعديل الأساسيات','Edit essentials')
L('eb.meds','الأدوية الحالية','Current medicines')
L('eb.medPh','اسم الدواء وجرعته','Medicine name and dose')
L('eb.remove','حذف','Remove')
L('eb.addBtn','إضافة','Add')
screen('editbasics', 't.editbasics', appbar('me', 'eb.h') + main(
    '<fieldset class="mt-3"><legend class="t-label">%s</legend><div class="blood mt-2">%s</div></fieldset>' % (x('me.blood'), ''.join(
        '<label class="pick"><input class="sr-only" type="radio" name="b" value="%s"%s><span dir="ltr">%s</span></label>' % (b, ' checked' if b == 'O+' else '', b) for b in ('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-')))
    + '<fieldset class="mt-6"><legend class="t-label">%s</legend><div class="pick-grid mt-2">%s</div></fieldset>' % (x('me.chronic'), ''.join(
        '<label class="pick"><input class="sr-only" type="checkbox" name="c" value="%s"%s>%s</label>' % (k, ' checked' if k == 'bp' else '', x('ch.' + k)) for k in ('bp', 'dm', 'asthma', 'heart', 'thy', 'kid')))
    + '<h2 class="t-label mt-6">%s</h2><ul class="rows mt-1"><li class="!min-h-16"><span class="row-ico">%s</span><span class="row-main"><b>%s</b><small>%s</small></span><button type="button" class="icon-btn" aria-label="%s">%s</button></li></ul>' % (x('eb.meds'), ic('pill', 'size-5'), x('me.med1'), x('me.med1s'), LOC['eb.remove'][0], ic('trash-2', 'size-5'))
    + '<div class="mt-3 flex gap-2"><label class="sr-only" for="mn">%s</label><input id="mn" class="input" type="text" %s><a class="btn btn-soft" href="#">%s</a></div>' % (x('eb.medPh'), xa(placeholder='eb.medPh'), x('eb.addBtn')))
    + cta(btn('common.save', 'me', 'primary')))

# ---- history
L('t.history','التاريخ الطبي · QZero','Medical history · QZero')
L('hi.h','التاريخ الطبي','Medical history')
L('hi.p','كل زيارة اتكتبت في أي عيادة على QZero.','Every visit written at any clinic on QZero.')
L('hi.t1','النهارده','Today')
L('hi.t1s','زيارة جارية · عيادة النور · د. سارة علي','In progress · Al Nour Clinic · Dr. Sara Ali')
L('hi.t2','14 أغسطس 2026','Aug 14, 2026')
L('hi.t2s','التهاب حلق · عيادة النور','Sore throat · Al Nour Clinic')
L('hi.t3','2 مايو 2026','May 2, 2026')
L('hi.t3s','متابعة ضغط وتحاليل · عيادة النور','Blood pressure follow-up and tests · Al Nour Clinic')
L('hi.t4','10 يناير 2026','Jan 10, 2026')
L('hi.t4s','إنفلونزا موسمية · عيادة الأمل','Seasonal flu · Al Amal Clinic')
tl = ''.join('<li><a class="block no-underline" href="%s"><p class="font-bold">%s</p><p class="t-note">%s</p></a></li>' % (href('visit'), x('hi.t%d' % i), x('hi.t%ds' % i)) for i in (1, 2, 3, 4))
screen('history', 't.history', appbar('me', 'hi.h') + main(x('hi.p', 'p', 't-lead mt-2') + '<ol class="tl mt-6">%s</ol>' % tl))

# ---- visit detail
L('t.visit','تفاصيل الزيارة · QZero','Visit details · QZero')
L('vi.h','زيارة 14 أغسطس','Visit on Aug 14')
L('vi.by','كتبها د. سارة علي · عيادة النور','Written by Dr. Sara Ali · Al Nour Clinic')
L('vi.c','الشكوى','Complaint')
L('vi.cv','ألم في الحلق وصعوبة في البلع من 3 أيام.','Sore throat and trouble swallowing for 3 days.')
L('vi.see','مين شاف الزيارة دي','Who has seen this visit')
L('vi.seeV','عيادة النور (دايماً) · د. طارق نبيل (30 يوم)','Al Nour Clinic (always) · Dr. Tarek Nabil (30 days)')
L('vi.note','الملاحظة الطبية بتفضل في سجل العيادة اللي كتبتها، حتى لو أوقفت الوصول.','The medical note stays in the record of the clinic that wrote it, even if you stop access.')
screen('visit', 't.visit', appbar('history', 'vi.h') + main(
    '<p class="t-note">%s</p><div class="mt-3">%s</div>' % (x('vi.by'), prov('doc'))
    + '<h2 class="t-label mt-6">%s</h2><p class="mt-1">%s</p><h2 class="t-label mt-5">%s</h2><p class="mt-1 text-lg font-semibold">%s</p>' % (x('vi.c'), x('vi.cv'), x('sm.dx'), x('sm.dxv'))
    + '<a class="btn btn-soft mt-5" href="%s">%s%s</a>' % (href('summary'), ic('file-text', 'size-5'), x('sm.h'))
    + '<h2 class="t-label mt-6">%s</h2><p class="mt-1">%s</p><p class="banner banner-info mt-5">%s%s</p>' % (x('vi.see'), x('vi.seeV'), ic('info', 'size-5'), x('vi.note', 'span'))))

# ---- documents
L('t.docs','المستندات · QZero','Documents · QZero')
L('dc.h','المستندات','Documents')
L('dc.1','تحليل دم شامل (PDF)','Complete blood count (PDF)')
L('dc.1s','معمل الشفاء · 3 مايو 2026','Al Shifa Lab · May 3, 2026')
L('dc.2','أشعة بطن (صورة)','Abdominal scan (image)')
L('dc.2s','رفعتها أنت · 10 يناير 2026','Uploaded by you · Jan 10, 2026')
L('dc.up','رفع مستند','Upload a document')
L('dc.note','المستندات اللي رفعتها بتتعلّم "منك" والدكتور بيراجعها.','Documents you upload are marked "from you" and the doctor reviews them.')
screen('docs', 't.docs', appbar('me', 'dc.h') + main(
    '<ul class="rows mt-2"><li>%s</li><li>%s</li></ul>' % (row('flask-conical', x('dc.1'), x('dc.1s'), trail=ic('download', 'chev')), row('image', x('dc.2'), x('dc.2s'), trail=ic('download', 'chev')))
    + x('dc.note', 'p', 't-note mt-5')) + cta('<a class="btn btn-primary" href="#">%s%s</a>' % (ic('camera', 'size-5'), x('dc.up'))))

# ---- who can see my profile
L('t.sharing','مين يشوف ملفي · QZero','Who can see my profile · QZero')
L('sh.h','مين يشوف ملفي','Who can see my profile')
L('sh.p','دول اللي عندهم صلاحية دلوقتي. تقدر توقف أي واحد في أي وقت.','These have access right now. You can stop any of them at any time.')
L('sh.now','عندهم صلاحية','Have access')
L('sh.a','عيادة النور · د. سارة علي','Al Nour Clinic · Dr. Sara Ali')
L('sh.aS','الأساسيات · لحد آخر النهارده','Essentials · until the end of today')
L('sh.b','د. طارق نبيل','Dr. Tarek Nabil')
L('sh.bS','التاريخ الكامل · باقي 21 يوم','Full history · 21 days left')
L('sh.stop','إيقاف','Stop')
L('sh.ended','انتهت','Ended')
L('sh.c','معمل الشفاء','Al Shifa Lab')
L('sh.cS','نتائج التحاليل · انتهت 3 مايو','Lab results · ended May 3')
def grant(icon, a, b, stop=True):
    return ('<li class="card flex items-center gap-3"><span class="row-ico">%s</span><span class="row-main"><b>%s</b><small>%s</small></span>%s</li>'
            % (ic(icon, 'size-5'), x(a), x(b), '<a class="btn btn-line btn-sm" href="%s">%s</a>' % (href('revoke'), x('sh.stop')) if stop else ''))
screen('sharing', 't.sharing', appbar('me', 'sh.h') + main(
    x('sh.p', 'p', 't-lead mt-2') + '<h2 class="t-label mt-6">%s</h2><ul class="mt-2 grid gap-3">%s%s</ul>' % (x('sh.now'), grant('hospital' if False else 'building-2', 'sh.a', 'sh.aS'), grant('user-round', 'sh.b', 'sh.bS'))
    + '<h2 class="t-label mt-7">%s</h2><ul class="mt-2 grid gap-3 opacity-80">%s</ul>' % (x('sh.ended'), grant('flask-conical', 'sh.c', 'sh.cS', False))))

# ---- access log
L('t.log','سجل الوصول · QZero','Access log · QZero')
L('lg.h','سجل الوصول','Access log')
L('lg.p','كل مرة اتفتح فيها ملفك. السجل ده مش بيتعدل ولا بيتمسح.','Every time your profile was opened. This log cannot be edited or erased.')
L('lg.1','د. سارة علي فتحت الأساسيات','Dr. Sara Ali opened your essentials')
L('lg.1s','عيادة النور · النهارده 10:32','Al Nour Clinic · today 10:32')
L('lg.2','معمل الشفاء شاف نتائج التحاليل','Al Shifa Lab viewed your lab results')
L('lg.2s','3 مايو 2026 · 11:05','May 3, 2026 · 11:05')
L('lg.3','د. طارق نبيل فتح التاريخ الكامل','Dr. Tarek Nabil opened your full history')
L('lg.3s','عيادة النور · 20 أكتوبر 2026','Al Nour Clinic · Oct 20, 2026')
L('lg.export','تصدير السجل','Export the log')
screen('log', 't.log', appbar('me', 'lg.h') + main(
    x('lg.p', 'p', 't-lead mt-2') + '<ol class="tl mt-6">%s</ol>' % ''.join('<li><p class="font-bold">%s</p><p class="t-note">%s</p></li>' % (x('lg.%d' % i), x('lg.%ds' % i)) for i in (1, 2, 3)))
    + cta('<a class="btn btn-line" href="#">%s%s</a>' % (ic('download', 'size-5'), x('lg.export'))))

# ================================================================ REQUESTS
L('t.inbox','طلبات الوصول · QZero','Access requests · QZero')
L('rq.h','طلبات الوصول','Access requests')
L('rq.p','أي دكتور أو معمل عايز يشوف ملفك بيبعتلك طلب هنا. ما بيتفتح حاجة من غير موافقتك.','Any doctor or lab that wants your profile sends a request here. Nothing opens without your approval.')
L('rq.wait','بانتظار موافقتك','Waiting for you')
L('rq.past','سابقة','Earlier')
L('rq.a','عيادة النور · د. سارة علي','Al Nour Clinic · Dr. Sara Ali')
L('rq.aS','عايزة أساسيات ملفك · لزيارة النهارده','Wants your essentials · for today\'s visit')
L('rq.b','معمل الشفاء','Al Shifa Lab')
L('rq.bS','عايز نتائج التحاليل · 30 يوم','Wants your lab results · 30 days')
L('rq.review','راجع الطلب','Review')
L('rq.p1','د. طارق نبيل','Dr. Tarek Nabil')
L('rq.p1s','التاريخ الكامل · 30 يوم','Full history · 30 days')
L('rq.p2','عيادة الأمل','Al Amal Clinic')
L('rq.p2s','الأساسيات · رفضتها','Essentials · you declined')
L('rq.ok','وافقت','Approved')
L('rq.no','رفضت','Declined')
def req_card(ic_, a, b):
    return ('<li class="card"><div class="flex items-start gap-3"><span class="row-ico !bg-tint-lemon !text-ink-900">%s</span><div class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note">%s</span></div></div>'
            '<a class="btn btn-primary btn-sm mt-3 w-full" href="%s">%s</a></li>') % (ic(ic_, 'size-5'), x(a), x(b), href('request'), x('rq.review'))
screen('inbox', 't.inbox', main(
    x('rq.h', 'h1', 't-q mt-3') + x('rq.p', 'p', 't-lead mt-2')
    + '<h2 class="t-label mt-6">%s <span class="chip bg-danger-600 text-white" aria-hidden="true">2</span></h2><ul class="mt-2 grid gap-3">%s%s</ul>' % (x('rq.wait'), req_card('building-2', 'rq.a', 'rq.aS'), req_card('flask-conical', 'rq.b', 'rq.bS'))
    + '<h2 class="t-label mt-7">%s</h2><ul class="rows mt-1"><li>%s</li><li>%s</li></ul>' % (x('rq.past'),
        row('user-round', x('rq.p1'), x('rq.p1s'), trail=chip(x('rq.ok'), 'bg-success-50 text-success-700')), row('building-2', x('rq.p2'), x('rq.p2s'), trail=chip(x('rq.no'), 'bg-ink-100 text-ink-700'))))
    + tabbar('requests'))

# ---- request detail / approve
L('t.request','طلب وصول · QZero','Access request · QZero')
L('rd2.h','عيادة النور · د. سارة علي طلبت تشوف ملفك','Al Nour Clinic · Dr. Sara Ali asks to see your profile')
L('rd2.why','السبب: زيارتك النهارده الساعة 10:30','Reason: your visit today at 10:30')
L('rd2.asked','هي طلبت: الأساسيات','She asked for: essentials')
L('rd2.what','تسمح بإيه؟','What do you allow?')
L('rd2.s1','الأساسيات','Essentials')
L('rd2.s1s','فصيلة الدم، الحساسية، المزمن، الأدوية','Blood type, allergies, chronic conditions, medicines')
L('rd2.s2','التاريخ الكامل','Full history')
L('rd2.s2s','الأساسيات + الزيارات والمستندات','Essentials plus visits and documents')
L('rd2.for','لمدة قد إيه؟','For how long?')
L('rd2.d1','الزيارة دي','This visit')
L('rd2.d1s','لحد آخر النهارده','Until the end of today')
L('rd2.d2','30 يوم','30 days')
L('rd2.d2s','لزيارات المتابعة','For follow-up visits')
L('rd2.d3','لحد ما ألغي','Until I cancel')
L('rd2.d3s','مش مفضّل إلا لدكتورك الدائم','Best only for your regular doctor')
L('rd2.ctl','إنت اللي بتتحكم. تقدر توقف الوصول في أي وقت من "مين يشوف ملفي".','You are in control. You can stop access at any time from "Who can see my profile".')
L('rd2.ok','موافق','Approve')
L('rd2.no','رفض','Decline')
def optcard(name, k, ks, checked, val):
    return ('<label class="card flex cursor-pointer items-center gap-3 !p-3.5 has-[:checked]:border-brand-600 has-[:checked]:bg-brand-50 has-[:focus-visible]:outline has-[:focus-visible]:outline-3 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-focus">'
            '<input class="sr-only" type="radio" name="%s" value="%s"%s><span class="min-w-0 flex-1"><b class="block">%s</b><span class="text-small text-ink-600">%s</span></span>%s</label>'
            % (name, val, ' checked' if checked else '', x(k), x(ks), ic('check', 'size-5 text-brand-700 opacity-0 [label:has(:checked)_&]:opacity-100')))
screen('request', 't.request', appbar('inbox') + main(
    '<div class="flex items-start gap-3 pt-1">%s<div><h1 class="t-h">%s</h1><p class="t-note mt-1">%s</p></div></div>' % (avatar('ن', '!bg-tint-lemon'), x('rd2.h', 'span'), x('rd2.why'))
    + '<p class="chip mt-3 bg-ink-100 text-ink-800">%s</p>' % x('rd2.asked')
    + '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="mt-2 grid gap-2">%s%s</div></fieldset>' % (x('rd2.what'), optcard('scope', 'rd2.s1', 'rd2.s1s', True, 'e'), optcard('scope', 'rd2.s2', 'rd2.s2s', False, 'f'))
    + '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="mt-2 grid gap-2">%s%s%s</div></fieldset>' % (x('rd2.for'), optcard('dur', 'rd2.d1', 'rd2.d1s', True, 'v'), optcard('dur', 'rd2.d2', 'rd2.d2s', False, 'm'), optcard('dur', 'rd2.d3', 'rd2.d3s', False, 'u'))
    + '<p class="banner banner-info mt-5">%s%s</p>' % (ic('shield-check', 'size-5'), x('rd2.ctl', 'span')))
    + cta(btn('rd2.ok', 'approved', 'primary'), btn('rd2.no', 'inbox', 'line')))

# ---- approved
L('t.approved','تمت الموافقة · QZero','Approved · QZero')
L('apv.h','تمت الموافقة ✓','Approved ✓')
L('apv.p','عيادة النور تقدر تشوف الأساسيات لحد آخر النهارده. اتسجّل ده في سجل الوصول.','Al Nour Clinic can see your essentials until the end of today. This is recorded in your access log.')
L('apv.see','مين يشوف ملفي','Who can see my profile')
L('apv.back','رجوع للطلبات','Back to requests')
screen('approved', 't.approved', main(
    '<div class="tile tile-mint mt-12 text-center"><span class="mx-auto grid size-20 place-items-center rounded-full bg-surface text-success-700">%s</span>%s%s</div>' % (ic('shield-check', 'size-10'), x('apv.h', 'h1', 't-q mt-5'), x('apv.p', 'p', 't-lead mt-3')))
    + cta(btn('apv.see', 'sharing', 'primary'), btn('apv.back', 'inbox', 'line')))

# ---- revoke (confirmation sheet over the list)
L('t.revoke','إيقاف الوصول · QZero','Stop access · QZero')
L('rv2.h','إيقاف وصول عيادة النور؟','Stop Al Nour Clinic\'s access?')
L('rv2.p','العيادة مش هتقدر تفتح ملفك تاني. اللي اتكتب في زياراتها قبل كده هيفضل في سجلها الطبي.','The clinic will no longer be able to open your profile. What it wrote in past visits stays in its medical record.')
L('rv2.ok','أوقف الوصول','Stop access')
L('rv2.keep','سيبه زي ما هو','Keep it')
screen('revoke', 't.revoke', appbar('sharing', 'sh.h') + '<main id="main" tabindex="-1" class="screen-body"><div class="scrim" aria-hidden="true"></div>'
    + '<div class="sheet" role="dialog" aria-modal="true" aria-labelledby="rv-h"><div class="grab" aria-hidden="true"></div><span class="grid size-14 place-items-center rounded-full bg-danger-50 text-danger-700">%s</span>%s%s<div class="mt-6 grid gap-3">%s%s</div></div></main>'
    % (ic('shield-alert', 'size-7'), x('rv2.h', 'h1', 't-h mt-4', 'id="rv-h"'), x('rv2.p', 'p', 't-lead mt-2'),
       '<a class="btn btn-danger" href="%s">%s</a>' % (href('sharing'), x('rv2.ok')), btn('rv2.keep', 'sharing', 'line')))

# ---- cancel booking (confirmation sheet)
L('t.cancelbk','إلغاء الحجز · QZero','Cancel booking · QZero')
L('cb.h','إلغاء الحجز؟','Cancel this booking?')
L('cb.p','هنبلّغ العيادة وميعادك هيتفتح لمريض تاني. وصلاحية العيادة على ملفك هتتوقف.','We will tell the clinic and your slot will open for someone else. The clinic\'s access to your profile will stop.')
L('cb.ok','إلغاء الحجز','Cancel booking')
L('cb.keep','احتفظ بالحجز','Keep the booking')
screen('cancelbk', 't.cancelbk', appbar('apptdetail', 'ad.h') + '<main id="main" tabindex="-1" class="screen-body"><div class="scrim" aria-hidden="true"></div>'
    + '<div class="sheet" role="dialog" aria-modal="true" aria-labelledby="cb-h"><div class="grab" aria-hidden="true"></div><span class="grid size-14 place-items-center rounded-full bg-danger-50 text-danger-700">%s</span>%s%s<div class="mt-6 grid gap-3">%s%s</div></div></main>'
    % (ic('calendar-x', 'size-7'), x('cb.h', 'h1', 't-h mt-4', 'id="cb-h"'), x('cb.p', 'p', 't-lead mt-2'),
       '<a class="btn btn-danger" href="%s">%s</a>' % (href('appts'), x('cb.ok')), btn('cb.keep', 'apptdetail', 'line')))

# ---- my code
L('t.code','كودي للاستقبال · QZero','My reception code · QZero')
L('cd.h','كودك للاستقبال','Your reception code')
L('cd.p','اقرا الكود ده للموظف أو خليه يمسح الـQR. بيفتح الأساسيات بس لحد آخر النهارده.','Read this code to the receptionist or let them scan the QR. It opens essentials only, until the end of today.')
L('cd.exp','الكود بيتغيّر كمان','The code changes in')
L('cd.new','كود جديد','New code')
L('cd.warn','اقرا الكود لحد وانت معاه فقط.','Only share the code with someone who is with you.')
L('cd.scope','الكود هيفتح','The code opens')
L('cd.s1','الأساسيات','Essentials')
L('cd.s2','التاريخ الكامل','Full history')
screen('code', 't.code', appbar('home', 'cd.h') + main(
    x('cd.p', 'p', 't-lead mt-1')
    + '<div class="card mt-5 text-center"><div class="mx-auto w-48 rounded-2xl bg-white p-2">%s</div><p class="mt-4 text-5xl font-extrabold tracking-widest" dir="ltr" aria-label="4 8 2 9 1 5">482 915</p>'
      '<p class="t-note mt-2">%s <b class="text-ink-900" dir="ltr" data-countdown="299">4:59</b></p></div>' % (qr_svg(), x('cd.exp'))
    + '<div class="mt-5"><p class="t-label">%s</p><div class="seg mt-2"><label><input type="radio" name="cs" checked>%s</label><label><input type="radio" name="cs">%s</label></div></div>' % (x('cd.scope'), x('cd.s1'), x('cd.s2'))
    + '<p class="banner banner-warn mt-5">%s%s</p>' % (ic('alert-circle', 'size-5'), x('cd.warn', 'span')))
    + cta('<a class="btn btn-line" href="#">%s%s</a>' % (ic('refresh-cw', 'size-5'), x('cd.new'))))

# ================================================================ FAMILY
L('t.family','عيلتي · QZero','My family · QZero')
L('fm.h','عيلتي','My family')
L('fm.p','أضف أولادك على حسابك. إنت بتوافق على أي وصول لملفاتهم.','Add your children to your account. You approve any access to their profiles.')
L('fm.me','أنا · أحمد محمود','Me · Ahmed Mahmoud')
L('fm.meS','38 سنة · O+','38 y · O+')
L('fm.kid','يوسف أحمد','Youssef Ahmed')
L('fm.kidS','ابني · 10 سنين · A+','My son · 10 y · A+')
L('fm.add','إضافة طفل','Add a child')
L('fm.rule','الطفل بيفضل على حسابك لحد ما يوصل 18 سنة، وبعدها الملف بيتنقل له.','A child stays on your account until 18, then the profile moves to them.')
L('fm.how','إزاي ده بيشتغل؟','How does that work?')
screen('family', 't.family', appbar('profile' if False else 'me') + main(
    x('fm.h', 'h1', 't-q mt-2') + x('fm.p', 'p', 't-lead mt-2')
    + '<ul class="mt-5 grid gap-3"><li><a class="card flex items-center gap-3 no-underline" href="%s">%s<span class="flex-1"><b class="block">%s</b><span class="t-note">%s</span></span>%s</a></li>'
      '<li><a class="card flex items-center gap-3 no-underline" href="%s">%s<span class="flex-1"><b class="block">%s</b><span class="t-note">%s</span></span>%s</a></li></ul>' % (
        href('me'), avatar('أ'), x('fm.me'), x('fm.meS'), ic('chevron-right', 'chev rtl:-scale-x-100'), href('child'), avatar('ي', ''), x('fm.kid'), x('fm.kidS'), ic('chevron-right', 'chev rtl:-scale-x-100'))
    + x('fm.rule', 'p', 't-note mt-5') + '<a class="mt-2 inline-flex min-h-11 items-center font-semibold text-brand-700 underline" href="%s">%s</a>' % (href('handoff'), x('fm.how')))
    + cta(btn('fm.add', 'addchild', 'primary', icon='user-plus')))

# ---- add child 1
CH = 2
L('t.addchild','إضافة طفل · QZero','Add a child · QZero')
L('ac.h','اسم الطفل وتاريخ ميلاده','Your child\'s name and birth date')
L('ac.name','الاسم','Name')
L('ac.dob','تاريخ الميلاد','Birth date')
L('ac.d','يوم','Day'); L('ac.m','شهر','Month'); L('ac.y','سنة','Year')
L('ac.g','النوع','Gender')
L('ac.g1','ولد','Boy'); L('ac.g2','بنت','Girl')
screen('addchild', 't.addchild', appbar('family') + progress(1, CH) + main(
    x('ac.h', 'h1', 't-q mt-3') + '<label class="t-label mt-6 block" for="cn">%s</label><input id="cn" class="input mt-2" type="text" value="يوسف أحمد محمود">' % x('ac.name')
    + '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="mt-2 grid grid-cols-3 gap-3" dir="ltr">%s</div></fieldset>' % (x('ac.dob'), ''.join(
        '<div><label class="sr-only" for="%s">%s</label><input id="%s" class="input text-center" inputmode="numeric" maxlength="%d" value="%s" aria-label="%s"></div>' % (i, LOC[k][0], i, ml, v, LOC[k][0]) for i, k, ml, v in (('dd', 'ac.d', 2, '12'), ('mm', 'ac.m', 2, '03'), ('yy', 'ac.y', 4, '2016'))))
    + '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="seg mt-2"><label><input type="radio" name="g" checked>%s</label><label><input type="radio" name="g">%s</label></div></fieldset>' % (x('ac.g'), x('ac.g1'), x('ac.g2')))
    + cta(btn('common.next', 'addid', 'primary', trail='arrow-right')))

# ---- add child 2
L('t.addid','رقم الطفل · QZero','Child ID · QZero')
L('ai.h','رقم الطفل القومي؟','Your child\'s national ID?')
L('ai.p','لو عنده رقم قومي اكتبه. لو لسه، ارفع شهادة الميلاد ونربطه بعدين.','If your child has a national ID, enter it. If not yet, upload the birth certificate and we link it later.')
L('ai.o1','عنده رقم قومي','Has a national ID')
L('ai.o2','لسه ما عندوش','Not yet')
L('ai.label','الرقم القومي (14 رقم)','National ID (14 digits)')
L('ai.upload','ارفع صورة شهادة الميلاد','Upload the birth certificate')
L('ai.why','بنراجعها عشان نتأكد إنك ولي الأمر. مش بتتشارك مع أي عيادة.','We check it to confirm you are the guardian. It is never shared with a clinic.')
L('ai.add','إضافة الطفل','Add the child')
screen('addid', 't.addid', appbar('addchild') + progress(2, CH) + main(
    x('ai.h', 'h1', 't-q mt-3') + x('ai.p', 'p', 't-lead mt-2')
    + '<fieldset class="mt-5"><legend class="sr-only">%s</legend><div class="seg"><label><input type="radio" name="has" checked>%s</label><label><input type="radio" name="has">%s</label></div></fieldset>' % (x('ai.h'), x('ai.o1'), x('ai.o2'))
    + '<label class="t-label mt-5 block" for="cid">%s</label><input id="cid" class="input mt-2" inputmode="numeric" maxlength="14" dir="ltr" value="31603120100149">' % x('ai.label')
    + '<a class="btn btn-line mt-4 w-full" href="#">%s%s</a>' % (ic('camera', 'size-5'), x('ai.upload')) + '<p class="banner banner-info mt-5">%s%s</p>' % (ic('lock', 'size-5'), x('ai.why', 'span')))
    + cta(btn('ai.add', 'added', 'primary')))

# ---- added
L('t.added','اتضاف الطفل · QZero','Child added · QZero')
L('ad2.h','اتضاف يوسف ✓','Youssef was added ✓')
L('ad2.p','ملفه بقى على حسابك. كمّل فصيلة الدم والحساسية عشان أي دكتور يلاقيهم.','His profile is on your account. Add his blood type and allergies so any doctor finds them.')
L('ad2.go','افتح ملف يوسف','Open Youssef\'s profile')
L('ad2.later','بعدين','Later')
screen('added', 't.added', main(
    '<div class="tile tile-mint mt-12 text-center"><span class="mx-auto grid size-20 place-items-center rounded-full bg-surface text-success-700">%s</span>%s%s</div>' % (ic('baby', 'size-10'), x('ad2.h', 'h1', 't-q mt-5'), x('ad2.p', 'p', 't-lead mt-3')))
    + cta(btn('ad2.go', 'child', 'primary'), btn('ad2.later', 'family', 'line')))

# ---- child profile
L('t.child','ملف يوسف · QZero','Youssef\'s profile · QZero')
L('cp.guard','أنت ولي الأمر','You are the guardian')
L('cp.noAllergy','مفيش حساسية مسجّلة','No allergies recorded')
L('cp.vacc','التطعيمات','Vaccinations')
L('cp.v1','تطعيمات الرضاعة','Infant vaccines')
L('cp.v1s','مكتملة','Complete')
L('cp.v2','الجرعة المنشطة (6 سنين)','Booster (age 6)')
L('cp.v2s','اتاخدت · 2022','Done · 2022')
L('cp.v3','جرعة السن 10 سنين','Age 10 dose')
L('cp.v3s','مستحقة بعد شهرين','Due in 2 months')
L('cp.mine','ملفي أنا','My own profile')
screen('child', 't.child', appbar('family', right='<a class="icon-btn" href="%s" %s>%s</a>' % (href('settings'), xa(aria_label='common.settings'), ic('settings', 'size-6'))) + main(
    '<div class="flex items-center gap-4">%s<div class="min-w-0"><h1 class="t-h">%s</h1><p class="t-note">%s</p></div></div>' % (avatar('ي', 'avatar-lg'), x('fm.kid', 'span'), x('fm.kidS'))
    + '<p class="mt-3">%s</p>' % chip(ic('shield-check', 'size-4') + x('cp.guard'), 'bg-tint-sky text-ink-900')
    + '<div class="tile tile-sky mt-4 flex items-center justify-between"><div><p class="t-label !text-ink-800">%s</p></div><p class="bignum !text-6xl" dir="ltr">A+</p></div>' % x('me.blood')
    + '<section class="card mt-4"><h2 class="font-bold">%s</h2><p class="mt-2 flex flex-wrap items-center gap-2"><b>%s</b>%s</p></section>' % (x('me.allergies'), x('cp.noAllergy'), prov('self'))
    + '<section class="card mt-4" aria-labelledby="vc-h"><h2 id="vc-h" class="font-bold">%s</h2><ul class="rows mt-1"><li>%s</li><li>%s</li><li>%s</li></ul></section>' % (x('cp.vacc'),
        row('syringe', x('cp.v1'), x('cp.v1s'), trail=chip(ic('check', 'size-4'), 'bg-success-50 text-success-700')), row('syringe', x('cp.v2'), x('cp.v2s'), trail=chip(ic('check', 'size-4'), 'bg-success-50 text-success-700')),
        row('syringe', x('cp.v3'), x('cp.v3s'), trail=chip(ic('clock', 'size-4'), 'bg-warning-50 text-warning-700')))
    + '<ul class="rows mt-4"><li>%s</li><li>%s</li></ul>' % (row('history', x('me.history'), x('me.historyS'), 'history'), row('eye', x('me.sharing'), x('me.sharingS'), 'sharing'))
    + '<a class="btn btn-line mt-4 w-full" href="%s">%s</a>' % (href('me'), x('cp.mine'))) + tabbar('profile'))

# ---- handoff at 18
L('t.handoff','عند 18 سنة · QZero','At 18 · QZero')
L('hf.h','لما يوصل 18 سنة','When your child turns 18')
L('hf.1','قبل ما يوصل بشهر بنبلّغك وبنبلّغه.','A month before, we notify you and your child.')
L('hf.2','هو يفعّل حسابه بالرقم القومي وكود على موبايله.','They activate their account with their national ID and a code on their phone.')
L('hf.3','ملفه بيتنقل له، وتاريخه الطبي بيفضل زي ما هو.','The profile moves to them and the medical history stays as it is.')
L('hf.4','وصولك لملفه بيتوقف، إلا لو هو وافق عليه.','Your access to the profile stops unless they approve it.')
screen('handoff', 't.handoff', appbar('family') + main(
    x('hf.h', 'h1', 't-q mt-3') + '<ol class="tl mt-6">%s</ol>' % ''.join('<li><p class="text-lg">%s</p></li>' % x('hf.%d' % i) for i in (1, 2, 3, 4))))
