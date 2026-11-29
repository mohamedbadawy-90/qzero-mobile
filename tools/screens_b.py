from lib import *
from doctors_lib import davatar

BK = 6   # booking questions: specialty, doctor, day, time, who, review

# ---------------------------------------------------------------- appointments list
L('t.appts','مواعيدي · QZero','My visits · QZero')
L('ap.h','مواعيدي','My visits')
L('ap.up','القادمة','Upcoming')
L('ap.past','السابقة','Past')
L('ap.today','النهارده 10:30','Today 10:30')
L('ap.sara','د. سارة علي · باطنة','Dr. Sara Ali · Internal medicine')
L('ap.nour','عيادة النور، المعادي','Al Nour Clinic, Maadi')
L('ap.heba','د. هبة فؤاد · أطفال','Dr. Heba Fouad · Pediatrics')
L('ap.for','لـ يوسف','For Youssef')
L('ap.d25','25 نوفمبر · 6:00 م','Nov 25 · 6:00 PM')
L('ap.v1','14 أغسطس 2026','Aug 14, 2026')
L('ap.v1s','التهاب حلق · د. سارة علي','Sore throat · Dr. Sara Ali')
L('ap.v2','2 مايو 2026','May 2, 2026')
L('ap.v2s','متابعة ضغط وتحاليل · د. سارة علي','Blood pressure follow-up and tests · Dr. Sara Ali')
L('ap.book','احجز موعد جديد','Book a new visit')
L('ap.arrived','وصلت: في الدور','Checked in: in the queue')
L('ap.confirmed','مؤكد','Confirmed')
def appt_card(to, when, who, place, chip, tone='bg-brand-100 text-brand-800', extra=''):
    return ('<a class="card block no-underline" href="%s"><div class="flex items-center justify-between gap-3"><p class="font-bold">%s</p>%s</div><p class="mt-1">%s</p><p class="t-note">%s</p>%s</a>'
            % (href(to), when, chip, who, place, extra))
up = (appt_card('queue', x('ap.today'), x('ap.sara'), x('ap.nour'), chip(ic('timer', 'size-4') + x('ap.arrived'), 'bg-brand-100 text-brand-800'))
      + appt_card('apptdetail', x('ap.d25'), x('ap.heba'), x('ap.nour'), chip(ic('check', 'size-4') + x('ap.confirmed'), 'bg-success-50 text-success-700'), extra='<p class="mt-2 text-small font-semibold text-ink-700">%s</p>' % x('ap.for')))
past = '<ul class="rows">' + '<li>' + row('file-text', x('ap.v1'), x('ap.v1s'), 'summary') + '</li><li>' + row('file-text', x('ap.v2'), x('ap.v2s'), 'summary') + '</li></ul>'
screen('appts', 't.appts', main(
    x('ap.h', 'h1', 't-q mt-3') + '<h2 class="t-label mt-6">%s</h2><div class="mt-2 grid gap-3">%s</div><h2 class="t-label mt-7">%s</h2><div class="mt-1">%s</div>' % (x('ap.up'), up, x('ap.past'), past))
    + cta(btn('ap.book', 'specialty', 'primary', icon='plus')) + tabbar('appts'))

# ---------------------------------------------------------------- booking: specialty
L('t.specialty','اختار التخصص · QZero','Choose a specialty · QZero')
L('bk.q1','محتاج أنهي تخصص؟','Which specialty do you need?')
for k, ar, en in [('internal','باطنة','Internal medicine'),('peds','أطفال','Pediatrics'),('derm','جلدية','Dermatology'),('dental','أسنان','Dental'),('eye','عيون','Eye care'),('ortho','عظام','Orthopedics')]:
    L('sp.' + k, ar, en)
spi = [('internal', 'stethoscope'), ('peds', 'baby'), ('derm', 'sparkles'), ('dental', 'smile'), ('eye', 'eye'), ('ortho', 'bone')]
screen('specialty', 't.specialty', appbar('appts') + progress(1, BK) + main(
    x('bk.q1', 'h1', 't-q mt-3') + '<fieldset class="mt-6"><legend class="sr-only">%s</legend><div class="grid grid-cols-2 gap-3">%s</div></fieldset>' % (x('bk.q1'), ''.join(
        '<label class="pick !flex-col !items-start !justify-between !rounded-3xl !p-4 min-h-28 w-full"><input class="sr-only" type="radio" name="spec" value="%s"%s>%s<span class="text-lg">%s</span></label>' % (k, ' checked' if k == 'internal' else '', ic(i, 'size-7'), x('sp.' + k)) for k, i in spi)))
    + cta(btn('common.next', 'doctor', 'primary', trail='arrow-right')))

# ---------------------------------------------------------------- doctor
L('t.doctor','اختار الدكتور · QZero','Choose a doctor · QZero')
L('bk.q2','اختار الدكتور','Choose your doctor')
L('dr.sara','د. سارة علي','Dr. Sara Ali')
L('dr.tarek','د. طارق نبيل','Dr. Tarek Nabil')
L('dr.spec','باطنة · عيادة النور','Internal medicine · Al Nour Clinic')
L('dr.first','أول ميعاد: النهارده','First slot: today')
L('dr.first2','أول ميعاد: بكره','First slot: tomorrow')
L('dr.pay','الكشف بيتدفع في العيادة.','You pay at the clinic.')
def dr_card(k, letter, first, checked):
    return ('<label class="card flex cursor-pointer items-center gap-3 has-[:checked]:border-brand-600 has-[:checked]:bg-brand-50 has-[:focus-visible]:outline has-[:focus-visible]:outline-3 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-focus">'
            '<input class="sr-only" type="radio" name="dr" value="%s"%s>%s<span class="min-w-0 flex-1"><b class="block">%s</b><span class="block text-small text-ink-600">%s</span><span class="mt-1 block text-small font-semibold text-success-700">%s</span></span>%s</label>'
            % (k, ' checked' if checked else '', davatar(letter), x('dr.' + k), x('dr.spec'), x(first), ic('check', 'size-6 text-brand-700 opacity-0 [label:has(:checked)_&]:opacity-100')))
screen('doctor', 't.doctor', appbar('specialty') + progress(2, BK) + main(
    x('bk.q2', 'h1', 't-q mt-3') + '<fieldset class="mt-6"><legend class="sr-only">%s</legend><div class="grid gap-3">%s%s</div></fieldset>' % (x('bk.q2'), dr_card('sara', 'س', 'dr.first', True), dr_card('tarek', 'ط', 'dr.first2', False))
    + x('dr.pay', 'p', 't-note mt-5') + '<a class="mt-2 inline-flex min-h-11 items-center font-semibold text-brand-700 underline" href="%s">%s</a>' % (href('finddoc'), x('dk.search'))) + cta(btn('common.next', 'day', 'primary', trail='arrow-right')))

# ---------------------------------------------------------------- day
L('t.day','اختار اليوم · QZero','Choose a day · QZero')
L('bk.q3','اليوم المناسب؟','Which day suits you?')
L('dy.month','نوفمبر 2026','November 2026')
L('dy.note','الأيام المتاحة بس هي اللي ظاهرة. الجمعة إجازة.','Only available days are shown. Friday is closed.')
for i, (ar, en) in enumerate([('الأحد','Sun'),('الاثنين','Mon'),('الثلاثاء','Tue'),('الأربعاء','Wed'),('الخميس','Thu'),('السبت','Sat')]):
    L('wd.%d' % i, ar, en)
days = [(0, 22), (1, 23), (2, 24), (3, 25), (4, 26), (5, 28)]
screen('day', 't.day', appbar('doctor') + progress(3, BK) + main(
    x('bk.q3', 'h1', 't-q mt-3') + '<p class="t-label mt-5">%s</p>' % x('dy.month')
    + '<fieldset class="mt-2"><legend class="sr-only">%s</legend><div class="grid grid-cols-3 gap-3">%s</div></fieldset>' % (x('bk.q3'), ''.join(
        '<label class="pick !flex-col !gap-0 !rounded-2xl min-h-20 w-full justify-center"><input class="sr-only" type="radio" name="day" value="%d"%s><span class="text-small font-semibold">%s</span><span class="text-2xl font-extrabold" dir="ltr">%d</span></label>' % (n, ' checked' if n == 22 else '', x('wd.%d' % w), n) for w, n in days))
    + x('dy.note', 'p', 't-note mt-5')) + cta(btn('common.next', 'time', 'primary', trail='arrow-right')))

# ---------------------------------------------------------------- time
L('t.time','اختار الوقت · QZero','Choose a time · QZero')
L('bk.q4','الساعة كام؟','What time?')
L('tm.session','الفترة المسائية · 6:00 م إلى 10:00 م','Evening session · 6:00 PM to 10:00 PM')
L('tm.taken','المواعيد المشطوبة محجوزة.','Struck-through slots are taken.')
L('tm.note','كل ميعاد 20 دقيقة. وقت الدخول ممكن يتأخر لو الدكتور اتأخر.','Each slot is 20 minutes. Entry time can shift if the doctor runs late.')
slots = ['6:00', '6:20', '6:40', '7:00', '7:20', '7:40', '8:00', '8:20', '8:40']
taken = {'6:20', '7:20'}
screen('time', 't.time', appbar('day') + progress(4, BK) + main(
    x('bk.q4', 'h1', 't-q mt-3') + '<p class="t-label mt-5">%s</p>' % x('tm.session')
    + '<fieldset class="mt-2"><legend class="sr-only">%s</legend><div class="grid grid-cols-3 gap-3">%s</div></fieldset>' % (x('bk.q4'), ''.join(
        ('<label class="pick justify-center w-full %s"><input class="sr-only" type="radio" name="time" value="%s"%s%s><span class="text-lg" dir="ltr">%s</span></label>' % (
            'opacity-50 line-through cursor-not-allowed' if t in taken else '', t, ' disabled' if t in taken else '', ' checked' if t == '6:00' else '', t)) for t in slots))
    + '<p class="t-note mt-3 flex items-center gap-2">%s<span>%s</span></p>' % (ic('info', 'size-4'), x('tm.taken')) + x('tm.note', 'p', 't-note mt-3')) + cta(btn('common.next', 'who', 'primary', trail='arrow-right')))

# ---------------------------------------------------------------- who
L('t.who','الزيارة لمين؟ · QZero','Who is the visit for? · QZero')
L('bk.q5','الزيارة لمين؟','Who is the visit for?')
L('wh.me','أنا','Me')
L('wh.meS','أحمد محمود · 38 سنة','Ahmed Mahmoud · 38 y')
L('wh.kid','يوسف','Youssef')
L('wh.kidS','ابني · 10 سنين','My son · 10 y')
L('wh.new','إضافة طفل','Add a child')
L('wh.note','لو الزيارة لطفل، الدكتور بيشوف ملف الطفل بموافقتك أنت كولي أمر.','For a child, the doctor sees the child profile with your approval as guardian.')
def who(k, letter, ks, checked):
    return ('<label class="card flex cursor-pointer items-center gap-3 has-[:checked]:border-brand-600 has-[:checked]:bg-brand-50 has-[:focus-visible]:outline has-[:focus-visible]:outline-3 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-focus">'
            '<input class="sr-only" type="radio" name="who" value="%s"%s>%s<span class="flex-1"><b class="block">%s</b><span class="text-small text-ink-600">%s</span></span></label>' % (k, ' checked' if checked else '', avatar(letter), x('wh.' + k), x('wh.' + ks)))
screen('who', 't.who', appbar('time') + progress(5, BK) + main(
    x('bk.q5', 'h1', 't-q mt-3') + '<fieldset class="mt-6"><legend class="sr-only">%s</legend><div class="grid gap-3">%s%s</div></fieldset>' % (x('bk.q5'), who('me', 'أ', 'meS', True), who('kid', 'ي', 'kidS', False))
    + '<a class="btn btn-line btn-sm mt-4" href="%s">%s%s</a>' % (href('addchild'), ic('plus', 'size-4'), x('wh.new')) + x('wh.note', 'p', 't-note mt-5')) + cta(btn('common.next', 'review', 'primary', trail='arrow-right')))

# ---------------------------------------------------------------- review
L('t.review','راجع حجزك · QZero','Review your booking · QZero')
L('bk.q6','راجع حجزك','Review your booking')
L('rv.doc','الدكتور','Doctor')
L('rv.when','الميعاد','When')
L('rv.whenV','النهارده 22 نوفمبر · 6:00 م','Today, Nov 22 · 6:00 PM')
L('rv.who','المريض','Patient')
L('rv.share','بالحجز بتسمح لعيادة النور تشوف أساسيات ملفك (فصيلة الدم، الحساسية، المزمن، الأدوية) لحد آخر يوم الزيارة. تقدر تلغي ده في أي وقت.','By booking you let Al Nour Clinic see your essentials (blood type, allergies, chronic conditions, medicines) until the end of the visit day. You can cancel this any time.')
L('rv.full','شارك التاريخ الكامل كمان','Also share my full history')
L('rv.fullS','الزيارات السابقة والمستندات. مش لازم.','Past visits and documents. Not required.')
L('rv.confirm','أكّد الحجز','Confirm booking')
screen('review', 't.review', appbar('who') + progress(6, BK) + main(
    x('bk.q6', 'h1', 't-q mt-3')
    + '<dl class="kv card mt-6"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd dir="auto">%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl>' % (x('rv.doc'), x('dr.sara'), x('rv.when'), x('rv.whenV'), x('rv.who'), x('wh.meS'))
    + '<p class="banner banner-info mt-5">%s%s</p>' % (ic('shield-check', 'size-5'), x('rv.share', 'span'))
    + '<div class="mt-4 flex items-center gap-3 rounded-2xl border-2 border-ink-200 p-4"><label for="fullsh" class="min-w-0 flex-1"><b class="block">%s</b><span class="text-small text-ink-600">%s</span></label><span class="sw"><input id="fullsh" type="checkbox" role="switch"><span></span></span></div>' % (x('rv.full'), x('rv.fullS')))
    + cta(btn('rv.confirm', 'booked', 'primary')))

# ---------------------------------------------------------------- booked
L('t.booked','تم الحجز · QZero','Booked · QZero')
L('bd.h','تم حجزك ✓','You are booked ✓')
L('bd.p','هنبعتلك تذكير قبل الميعاد. ولما توصل، دورك بيتحدّث لحظة بلحظة.','We will remind you before the visit. When you arrive, your turn updates live.')
L('bd.view','عرض الموعد','View the visit')
L('bd.home','الرئيسية','Home')
L('bd.n','رقم دورك المتوقع','Your expected turn number')
screen('booked', 't.booked', main(
    '<div class="tile tile-mint mt-10 text-center"><span class="mx-auto grid size-20 place-items-center rounded-full bg-surface text-success-700">%s</span>%s%s<p class="t-label mt-6">%s</p><p class="bignum" dir="ltr">12</p></div>' % (
        ic('calendar-check', 'size-10'), x('bd.h', 'h1', 't-q mt-5'), x('bd.p', 'p', 't-lead mt-3'), x('bd.n'))
    + '<dl class="kv card mt-5"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl>' % (x('rv.doc'), x('dr.sara'), x('rv.when'), x('rv.whenV')))
    + cta(btn('bd.view', 'apptdetail', 'primary'), btn('bd.home', 'home', 'line')))

# ---------------------------------------------------------------- live queue
L('t.queue','دورك المباشر · QZero','Your live turn · QZero')
L('qu.h','دورك المباشر','Your live turn')
L('qu.my','رقم دورك','Your turn number')
L('qu.now','الدور الحالي','Now serving')
L('qu.ahead','قدامك 5 أشخاص','5 people ahead of you')
L('qu.eta','الانتظار المتوقع حوالي 55 دقيقة','Estimated wait about 55 minutes')
L('qu.leave','اخرج من البيت 9:05','Leave home at 9:05')
L('qu.leaveS','حوالي 20 دقيقة بالسيارة.','About 20 minutes by car.')
L('qu.live','دورك بيتحدّث تلقائياً.','Your turn updates automatically.')
L('qu.dir','الاتجاهات للعيادة','Directions to the clinic')
L('qu.cancel','إلغاء الحجز','Cancel booking')
L('qu.clinic','عيادة النور · د. سارة علي','Al Nour Clinic · Dr. Sara Ali')
L('qu.session','الجلسة المسائية 6:00 م إلى 10:00 م','Evening session, 6:00 PM to 10:00 PM')
screen('queue', 't.queue', appbar('home', 'qu.h') + main(
    '<div class="tile tile-brand text-center"><p class="font-semibold text-brand-50">%s</p><p class="bignum" dir="ltr">12</p><p class="mt-2 text-brand-50">%s <b class="text-xl" dir="ltr">07</b></p><p class="mt-1 font-semibold text-brand-50">%s</p></div>' % (x('qu.my'), x('qu.now'), x('qu.ahead'))
    + '<p class="mt-4 flex items-center gap-2 font-semibold">%s%s</p>' % (ic('clock', 'size-5'), x('qu.eta'))
    + '<div class="tile tile-lemon mt-4 flex items-start gap-3">%s<div><b class="block">%s</b><span>%s</span></div></div>' % (ic('car', 'size-6'), x('qu.leave'), x('qu.leaveS'))
    + '<p class="mt-4"><b>%s</b></p><p class="t-note">%s</p><p class="t-note mt-3" role="status" aria-live="polite">%s</p>' % (x('qu.clinic'), x('qu.session'), x('qu.live'))
    + '<ul class="rows mt-3"><li>%s</li><li>%s</li></ul>' % (row('qr-code', x('ck.h'), None, 'scanqr'), row('clock', x('lt.h'), None, 'late')))
    + cta('<a class="btn btn-soft" href="#">%s%s</a>' % (ic('map-pin', 'size-5'), x('qu.dir')), '<a class="btn btn-line" href="%s">%s</a>' % (href('cancelbk'), x('qu.cancel'))))

# ---------------------------------------------------------------- appointment detail
L('t.apptdetail','تفاصيل الموعد · QZero','Visit details · QZero')
L('ad.h','تفاصيل الموعد','Visit details')
L('ad.shared','اللي العيادة تشوفه من ملفك','What the clinic can see of your profile')
L('ad.scope','الأساسيات · لحد آخر يوم الزيارة','Essentials · until the end of the visit day')
L('ad.stop','إيقاف المشاركة','Stop sharing')
L('ad.track','تابع دورك','Track your turn')
screen('apptdetail', 't.apptdetail', appbar('appts', 'ad.h') + main(
    '<div class="card"><dl class="kv"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl></div>' % (x('rv.doc'), x('dr.sara'), x('rv.when'), x('rv.whenV'), x('rv.who'), x('wh.meS'))
    + '<section class="tile tile-sky mt-5" aria-labelledby="sh-h"><h2 id="sh-h" class="flex items-center gap-2 font-bold">%s%s</h2><p class="mt-2">%s</p><a class="btn btn-line btn-sm mt-3 bg-surface" href="%s">%s</a></section>' % (
        ic('shield-check', 'size-5'), x('ad.shared'), x('ad.scope'), href('sharing'), x('ad.stop'))
    + '<ul class="rows mt-3"><li>%s</li></ul>' % row('calendar-clock', x('rs.h'), None, 'resched'))
    + cta(btn('ad.track', 'queue', 'primary', icon='timer'), '<a class="btn btn-line" href="%s">%s</a>' % (href('cancelbk'), x('qu.cancel'))))

# ---------------------------------------------------------------- visit summary
L('t.summary','ملخص الزيارة · QZero','Visit summary · QZero')
L('sm.h','ملخص الزيارة','Visit summary')
L('sm.by','14 أغسطس 2026 · د. سارة علي','Aug 14, 2026 · Dr. Sara Ali')
L('sm.dx','التشخيص','Diagnosis')
L('sm.dxv','التهاب حلق بكتيري','Bacterial sore throat')
L('sm.rx','الروشتة','Prescription')
L('sm.rx1','أموكسيسيلين 500 ملجم','Amoxicillin 500 mg')
L('sm.rx1s','كبسولة 3 مرات يومياً · 7 أيام','One capsule 3 times a day · 7 days')
L('sm.rx2','باراسيتامول 500 ملجم','Paracetamol 500 mg')
L('sm.rx2s','عند اللزوم · لا يزيد عن 4 يومياً','When needed · up to 4 a day')
L('sm.adv','التعليمات','Advice')
L('sm.advv','راحة وسوائل دافئة. ارجع بعد أسبوع لو الأعراض مستمرة.','Rest and warm fluids. Come back in a week if symptoms continue.')
L('sm.warn','فيه تنبيه حساسية: البنسلين. راجع مع الدكتور قبل أخذ الدواء الأول.','Allergy alert: penicillin. Check with the doctor before taking the first medicine.')
L('sm.pdf','حمّل الروشتة (PDF)','Download prescription (PDF)')
L('sm.add','أضف الأدوية لملفي','Add medicines to my profile')
screen('summary', 't.summary', appbar('appts', 'sm.h') + main(
    '<p class="t-note">%s</p>' % x('sm.by')
    + '<h2 class="t-label mt-5">%s</h2><p class="mt-1 text-lg font-semibold">%s</p>' % (x('sm.dx'), x('sm.dxv'))
    + '<p class="banner banner-warn mt-4">%s%s</p>' % (ic('alert-circle', 'size-5'), x('sm.warn', 'span'))
    + '<h2 class="t-label mt-6">%s</h2><ul class="rows mt-1"><li>%s</li><li>%s</li></ul>' % (x('sm.rx'), row('pill', x('sm.rx1'), x('sm.rx1s')), row('pill', x('sm.rx2'), x('sm.rx2s')))
    + '<h2 class="t-label mt-5">%s</h2><p class="mt-1">%s</p>' % (x('sm.adv'), x('sm.advv'))
    + '<ul class="rows mt-3"><li>%s</li><li>%s</li></ul>' % (row('bell-ring', x('rx.rem'), None, 'rxview'), row('star', x('rt.h'), None, 'rate')))
    + cta('<a class="btn btn-primary" href="%s">%s%s</a>' % (href('rxview'), ic('download', 'size-5'), x('sm.pdf')), '<a class="btn btn-line" href="%s">%s</a>' % (href('me'), x('sm.add'))))
