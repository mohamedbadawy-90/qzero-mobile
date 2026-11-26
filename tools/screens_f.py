from lib import *
from doctors_lib import *

# ---- shared sample data (same pharmacies, labs and medicines as the doctor's web system)
for k, ar, en in [('p.amal','صيدلية الأمل','Al Amal Pharmacy'),('p.shifa24','صيدلية الشفاء 24 ساعة','Al Shifa 24h Pharmacy'),('p.maadi','صيدلية المعادي','Maadi Pharmacy'),('p.dar','صيدلية دار الدواء','Dar El Dawa Pharmacy'),
                  ('l.shifa','معمل الشفاء','Al Shifa Lab'),('l.cairo','معمل القاهرة التحليلي','Cairo Analytical Lab'),('l.nile','معمل النيل','Nile Lab')]:
    L('px.' + k, ar, en)
L('px.areaA','المعادي · شارع 9','Maadi · Street 9'); L('px.areaB','المعادي · دجلة','Maadi · Degla'); L('px.areaC','المعادي · الكورنيش','Maadi · Corniche'); L('px.areaD','زهراء المعادي','Zahraa El Maadi')
L('px.open','مفتوحة دلوقتي','Open now'); L('px.h24','24 ساعة','Open 24 hours'); L('px.closed','مقفولة دلوقتي','Closed now')
L('px.delivery','فيه توصيل','Delivers')
L('px.allIn','كل الأدوية متاحة','All medicines in stock'); L('px.low','متاحة، وفيه كمية قليلة','In stock, some low'); L('px.miss','ناقص 1 من 2','Missing 1 of 2')
L('px.omep','أوميبرازول 20 ملجم','Omeprazole 20 mg'); L('px.omepS','كبسولة مرة يومياً قبل الفطار · 14 يوم','One capsule once daily before breakfast · 14 days')
L('px.amox','أموكسيسيلين 500 ملجم','Amoxicillin 500 mg'); L('px.amoxS','كبسولة 3 مرات يومياً · 7 أيام','One capsule 3 times a day · 7 days')
L('px.drLine','د. سارة علي · باطنة · النهارده','Dr. Sara Ali · Internal medicine · today')

def pharm_card(k, areaK, km, hoursK, delivery, sumK, tone, checked=False):
    return ('<label class="card flex cursor-pointer items-start gap-3 has-[:checked]:border-brand-600 has-[:checked]:bg-brand-50 has-[:focus-visible]:outline has-[:focus-visible]:outline-3 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-focus">'
            '<input class="sr-only" type="radio" name="ph" value="%s"%s>%s<span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note block">%s · <bdi dir="ltr">%s</bdi> %s · %s%s</span><span class="chip mt-2 %s">%s</span></span></label>'
            % (k, ' checked' if checked else '', '<span class="row-ico mt-0.5">%s</span>' % ic('map-pin', 'size-5'), x('px.p.' + k), x(areaK), km, x('px.km'), x(hoursK),
               (' · ' + x('px.delivery')) if delivery else '', tone, x(sumK)))
L('px.km','كم','km')

# ================================================================ new prescription
L('t.rxnew','روشتة جديدة · QZero','New prescription · QZero')
L('rx.h','روشتة جديدة','New prescription')
L('rx.meds','الأدوية','Medicines')
L('rx.warn','فيه تنبيه حساسية للبنسلين. الدكتورة راجعته وأكدته.','There is a penicillin allergy alert. The doctor reviewed and confirmed it.')
L('rx.pharm','الصيدلية','Pharmacy')
L('rx.byDoc','الدكتورة اختارت لك','Chosen by your doctor')
L('rx.change','غيّر الصيدلية','Change pharmacy')
L('rx.how','طريقة الاستلام','How you get it')
L('rx.pickup','استلام من الصيدلية','Pickup'); L('rx.deliv','توصيل لحد البيت','Delivery')
L('rx.priv','الصيدلية بتشوف الروشتة بعد ما تأكّد الطلب بس.','The pharmacy sees the prescription only after you confirm the order.')
L('rx.pay','الدفع للصيدلية عند الاستلام.','You pay the pharmacy when you receive the medicines.')
L('rx.ok','أكّد الطلب','Confirm the order')
screen('rxnew', 't.rxnew', appbar('home') + main(
    x('rx.h', 'h1', 't-q mt-2')
    + '<p class="mt-3 flex items-center gap-3">%s<span class="t-note">%s</span></p>' % (davatar('س'), x('px.drLine'))
    + '<h2 class="t-label mt-6">%s</h2><ul class="rows mt-1"><li>%s</li><li>%s</li></ul>' % (x('rx.meds'), row('pill', x('px.omep'), x('px.omepS')), row('pill', x('px.amox'), x('px.amoxS')))
    + '<p class="banner banner-warn mt-3">%s%s</p>' % (ic('alert-circle', 'size-5'), x('rx.warn', 'span'))
    + '<div class="mt-6 flex items-center justify-between"><h2 class="t-label">%s</h2><a class="min-h-11 content-center font-semibold text-brand-700 underline" href="%s">%s</a></div>' % (x('rx.pharm'), href('pharmchoose'), x('rx.change'))
    + '<div class="card mt-2"><div class="flex items-start gap-3"><span class="row-ico">%s</span><div class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note block">%s · <bdi dir="ltr">0.4</bdi> %s · %s · %s</span><span class="chip mt-2 bg-success-50 text-success-700">%s%s</span></div></div><p class="t-note mt-3">%s</p></div>' % (
        ic('map-pin', 'size-5'), x('px.p.amal'), x('px.areaA'), x('px.km'), x('px.open'), x('px.delivery'), ic('check', 'size-4'), x('px.allIn'), x('rx.byDoc'))
    + '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="seg mt-2"><label><input type="radio" name="how" checked>%s</label><label><input type="radio" name="how">%s</label></div></fieldset>' % (x('rx.how'), x('rx.pickup'), x('rx.deliv'))
    + '<p class="banner banner-info mt-5">%s%s</p>' % (ic('lock', 'size-5'), x('rx.priv', 'span')) + x('rx.pay', 'p', 't-note mt-3'))
    + cta(btn('rx.ok', 'rxstatus', 'primary')))

# ================================================================ choose a pharmacy
L('t.pharmchoose','اختار الصيدلية · QZero','Choose a pharmacy · QZero')
L('ph.h','اختار الصيدلية','Choose a pharmacy')
L('ph.p','مرتبة حسب توافر أدويتك وأقرب مسافة.','Ranked by how many of your medicines are in stock, then distance.')
L('ph.pick','اختار','Choose')
L('ph.note','التوافر من أنظمة الصيدليات وبيتحدّث كل شوية (بيانات تجريبية).','Availability comes from the pharmacies\' systems and refreshes regularly (sample data).')
screen('pharmchoose', 't.pharmchoose', appbar('rxnew') + main(
    x('ph.h', 'h1', 't-q mt-2') + x('ph.p', 'p', 't-lead mt-2')
    + '<fieldset class="mt-5"><legend class="sr-only">%s</legend><div class="grid gap-3">%s%s%s%s</div></fieldset>' % (x('ph.h'),
        pharm_card('amal', 'px.areaA', '0.4', 'px.open', True, 'px.allIn', 'bg-success-50 text-success-700', True),
        pharm_card('shifa24', 'px.areaD', '2.8', 'px.h24', True, 'px.allIn', 'bg-success-50 text-success-700'),
        pharm_card('maadi', 'px.areaC', '0.9', 'px.open', True, 'px.low', 'bg-warning-50 text-warning-700'),
        pharm_card('dar', 'px.areaB', '1.2', 'px.open', False, 'px.miss', 'bg-warning-50 text-warning-700'))
    + x('ph.note', 'p', 't-note mt-4')) + cta(btn('ph.pick', 'rxnew', 'primary')))

# ================================================================ prescription status
L('t.rxstatus','حالة طلب الدواء · QZero','Medicine order status · QZero')
L('rs.h','حالة طلب الدواء','Medicine order status')
L('rs.s1','اتبعتت من الدكتورة','Sent by your doctor'); L('rs.s2','أكّدت الطلب','You confirmed the order')
L('rs.s3','الصيدلية بتجهّز طلبك','The pharmacy is preparing your order'); L('rs.s4','جاهز للاستلام','Ready for pickup')
L('rs.done','تم','Done'); L('rs.now','جاري','In progress'); L('rs.next','التالي','Next')
L('rs.code','كود الاستلام','Pickup code'); L('rs.codeP','اقرا الكود للصيدلي أو خليه يمسح الـQR.','Read the code to the pharmacist or let them scan the QR.')
L('rs.call','اتصل بالصيدلية','Call the pharmacy'); L('rs.dir','الاتجاهات','Directions')
def step(titleK, stateK, tone):
    return '<li><p class="font-bold">%s</p><p class="mt-1">%s</p></li>' % (x(titleK), chip(ic('check' if stateK == 'rs.done' else 'clock', 'size-4') + x(stateK), tone))
screen('rxstatus', 't.rxstatus', appbar('home', 'rs.h') + main(
    '<a class="mt-2 flex items-center gap-3 no-underline" href="#"><span class="row-ico">%s</span><span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note">%s</span></span>%s</a>' % (ic('map-pin', 'size-5'), x('px.p.amal'), x('px.areaA'), ic('chevron-right', 'chev rtl:-scale-x-100'))
    + '<ol class="tl mt-6">%s%s%s%s</ol>' % (step('rs.s1', 'rs.done', 'bg-success-50 text-success-700'), step('rs.s2', 'rs.done', 'bg-success-50 text-success-700'),
        step('rs.s3', 'rs.now', 'bg-warning-50 text-warning-700'), step('rs.s4', 'rs.next', 'bg-ink-100 text-ink-700'))
    + '<div class="card mt-6 text-center"><p class="t-label">%s</p><div class="mx-auto mt-3 w-36 rounded-2xl bg-white p-2">%s</div><p class="mt-3 text-4xl font-extrabold tracking-widest" dir="ltr" aria-label="7 3 4 2">7342</p><p class="t-note mt-2">%s</p></div>' % (x('rs.code'), qr_svg(11), x('rs.codeP')))
    + cta('<a class="btn btn-primary" href="#">%s%s</a>' % (ic('phone', 'size-5'), x('rs.call')), '<a class="btn btn-line" href="#">%s%s</a>' % (ic('map-pin', 'size-5'), x('rs.dir'))))

# ================================================================ lab referral
L('t.refnew','إحالة تحاليل · QZero','Lab referral · QZero')
L('rf.h','إحالة تحاليل','Lab referral')
L('rf.tests','المطلوب','Requested')
L('rf.t1','صورة دم كاملة','Complete blood count'); L('rf.t2','سكر تراكمي','HbA1c (glycated haemoglobin)')
L('rf.noteL','ملاحظة من الدكتورة','Note from your doctor'); L('rf.note','صايم 8 ساعات قبل التحليل.','Fast for 8 hours before the test.')
L('rf.urg','عادي','Routine')
L('rf.open','الدكتورة سابت لك اختيار المعمل. اختار الأنسب ليك.','Your doctor left the choice of lab to you. Pick the one that suits you.')
L('rf.choose','اختار المعمل','Choose a lab')
screen('refnew', 't.refnew', appbar('home') + main(
    x('rf.h', 'h1', 't-q mt-2')
    + '<p class="mt-3 flex items-center gap-3">%s<span class="t-note">%s</span>%s</p>' % (davatar('س'), x('px.drLine'), chip(x('rf.urg'), 'bg-ink-100 text-ink-800'))
    + '<h2 class="t-label mt-6">%s</h2><ul class="rows mt-1"><li>%s</li><li>%s</li></ul>' % (x('rf.tests'), row('flask-conical', x('rf.t1')), row('flask-conical', x('rf.t2')))
    + '<h2 class="t-label mt-5">%s</h2><p class="mt-1">%s</p>' % (x('rf.noteL'), x('rf.note'))
    + '<p class="banner banner-info mt-5">%s%s</p>' % (ic('info', 'size-5'), x('rf.open', 'span'))) + cta(btn('rf.choose', 'refchoose', 'primary', trail='arrow-right')))

# ================================================================ choose a lab
L('t.refchoose','اختار المعمل · QZero','Choose a lab · QZero')
L('lc.h','اختار المعمل','Choose a lab')
L('lc.p','لأي معمل تحبه. النتيجة بترجع لملفك والدكتورة بتشوفها.','Any lab you like. The result returns to your profile and your doctor sees it.')
L('lc.t12','النتيجة خلال 12 ساعة','Results within 12 hours'); L('lc.t24','النتيجة خلال 24 ساعة','Results within 24 hours'); L('lc.t48','النتيجة خلال 48 ساعة','Results within 48 hours')
L('lc.home','سحب عينة من البيت','Home sample collection')
L('lc.book','أكّد الحجز','Confirm booking')
def lab_card(k, areaK, km, hoursK, tK, home, checked=False):
    return ('<label class="card flex cursor-pointer items-start gap-3 has-[:checked]:border-brand-600 has-[:checked]:bg-brand-50 has-[:focus-visible]:outline has-[:focus-visible]:outline-3 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-focus">'
            '<input class="sr-only" type="radio" name="lab" value="%s"%s><span class="row-ico mt-0.5">%s</span><span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note block">%s · <bdi dir="ltr">%s</bdi> %s · %s</span><span class="mt-1 block text-small font-semibold">%s%s</span></span></label>'
            % (k, ' checked' if checked else '', ic('flask-conical', 'size-5'), x('px.l.' + k), x(areaK), km, x('px.km'), x(hoursK), x(tK), (' · ' + x('lc.home')) if home else ''))
screen('refchoose', 't.refchoose', appbar('refnew') + main(
    x('lc.h', 'h1', 't-q mt-2') + x('lc.p', 'p', 't-lead mt-2')
    + '<fieldset class="mt-5"><legend class="sr-only">%s</legend><div class="grid gap-3">%s%s%s</div></fieldset>' % (x('lc.h'),
        lab_card('cairo', 'px.areaB', '1.5', 'px.open', 'lc.t12', True, True), lab_card('shifa', 'px.areaA', '0.6', 'px.open', 'lc.t24', True), lab_card('nile', 'px.areaD', '3.1', 'px.closed', 'lc.t48', False)))
    + cta(btn('lc.book', 'refstatus', 'primary')))

# ================================================================ referral status
L('t.refstatus','حالة إحالة التحاليل · QZero','Lab referral status · QZero')
L('rt.h','حالة إحالة التحاليل','Lab referral status')
L('rt.s1','اتبعتت من الدكتورة','Sent by your doctor'); L('rt.s2','حجزت في معمل القاهرة التحليلي','Booked at Cairo Analytical Lab')
L('rt.s2d','سحب عينة من البيت · بكره 9:00 ص','Home sample · tomorrow 9:00 AM')
L('rt.s3','سحب العينة','Sample collection'); L('rt.s4','النتيجة جاهزة','Result ready')
L('rt.note','النتيجة هتظهر في مستنداتك، والدكتورة هتشوفها.','The result appears in your documents and your doctor sees it.')
L('rt.docs','افتح مستنداتي','Open my documents')
screen('refstatus', 't.refstatus', appbar('home', 'rt.h') + main(
    '<ol class="tl mt-4">%s<li><p class="font-bold">%s</p><p class="t-note">%s</p><p class="mt-1">%s</p></li>%s%s</ol>' % (
        step('rt.s1', 'rs.done', 'bg-success-50 text-success-700'), x('rt.s2'), x('rt.s2d'), chip(ic('check', 'size-4') + x('rs.done'), 'bg-success-50 text-success-700'),
        step('rt.s3', 'rs.next', 'bg-ink-100 text-ink-700'), step('rt.s4', 'rs.next', 'bg-ink-100 text-ink-700'))
    + '<p class="banner banner-info mt-6">%s%s</p>' % (ic('file-text', 'size-5'), x('rt.note', 'span'))) + cta(btn('rt.docs', 'docs', 'primary')))
