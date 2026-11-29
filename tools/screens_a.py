from lib import *
from doctors_lib import *

TOTAL = 8   # onboarding questions: phone, code, id, name, blood, allergies, chronic, permissions

# ============================================================ START
L('t.welcome','QZero · أهلاً بيك','QZero · Welcome')
L('w.h','ملفك الطبي معاك في أي عيادة','Your health profile, wherever you go')
L('w.p','فصيلة دمك وحساسيتك وتاريخك في مكان واحد. وإنت اللي بتقرر مين يشوفه.','Blood type, allergies and history in one place. You decide who sees it.')
L('w.b1','إنت اللي بتوافق','You approve every access')
L('w.b1s','أي دكتور محتاج موافقتك من التطبيق.','Every doctor needs your approval in the app.')
L('w.b2','تلغي في أي وقت','Cancel any time')
L('w.b2s','وتشوف مين فتح ملفك وإمتى.','See who opened your file and when.')
L('w.b3','أطفالك معاك','Your children, too')
L('w.b3s','ضيف أولادك على نفس الحساب.','Add your kids to the same account.')
L('w.start','ابدأ','Get started')
L('w.have','عندي حساب','I already have an account')
L('w.card.name','أحمد محمود','Ahmed Mahmoud')
L('w.card.blood','فصيلة الدم','Blood type')
L('w.card.allergy','حساسية بنسلين','Penicillin allergy')

card = ('<div class="mx-auto mt-4 w-full max-w-[17rem] rounded-3xl bg-surface p-4 shadow-lift"><div class="flex items-center gap-3">%s<div><p class="font-bold">%s</p><p class="text-small text-ink-600" dir="ltr">••••••••••4821</p></div></div>'
        '<div class="mt-3 flex items-center justify-between rounded-2xl bg-tint-sky px-3 py-2"><span class="text-small font-semibold">%s</span><span class="text-2xl font-extrabold" dir="ltr">O+</span></div>'
        '<p class="mt-2 inline-flex items-center gap-1.5 rounded-pill bg-warning-50 px-3 py-1 text-small font-semibold text-warning-700">%s%s</p></div>') % (
        avatar('أ'), x('w.card.name'), x('w.card.blood'), ic('alert-circle', 'size-4'), x('w.card.allergy'))
screen('welcome', 't.welcome', main(
    '<div class="flex items-center justify-between py-2"><span class="flex items-center gap-2 text-xl font-extrabold"><span class="grid size-9 place-items-center rounded-xl bg-brand-600 text-white" aria-hidden="true">Q</span>QZero</span>'
    '<button type="button" class="btn btn-line btn-sm" data-lang-toggle>English</button></div>'
    '<div class="tile tile-sky mt-2 !pb-8" aria-hidden="true">' + card + '</div>'
    + x('w.h', 'h1', 't-q mt-7') + x('w.p', 'p', 't-lead mt-3')
    + '<ul class="mt-6 grid gap-4">' + ''.join(
        '<li class="flex items-start gap-3"><span class="row-ico">%s</span><span><b class="block">%s</b><span class="text-ink-600">%s</span></span></li>' % (ic(i, 'size-5'), x(a), x(b))
        for i, a, b in (('shield-check', 'w.b1', 'w.b1s'), ('eye', 'w.b2', 'w.b2s'), ('baby', 'w.b3', 'w.b3s'))) + '</ul>')
    + cta(btn('w.start', 'phone', 'primary', trail='arrow-right'), btn('w.have', 'phone', 'line')))

# ---- phone
L('t.phone','تسجيل الدخول · QZero','Sign in · QZero')
L('ph.h','رقم موبايلك؟','What is your mobile number?')
L('ph.p','هنبعتلك كود تحقق على الرقم ده.','We will text you a verification code.')
L('ph.label','رقم الموبايل','Mobile number')
L('ph.terms','بالمتابعة بتوافق على الشروط وسياسة الخصوصية.','By continuing you accept the terms and privacy policy.')
screen('phone', 't.phone', appbar('welcome') + progress(1, TOTAL) + main(
    x('ph.h', 'h1', 't-q mt-4') + x('ph.p', 'p', 't-lead mt-3')
    + '<label class="t-label mt-8 block" for="phone">%s</label><div class="mt-2 flex items-center gap-3" dir="ltr"><span class="chip bg-ink-100 text-ink-900 !py-3 !text-base">+20</span>'
      '<input id="phone" class="input" type="tel" inputmode="tel" autocomplete="tel-national" value="101 234 5678" dir="ltr"></div>' % x('ph.label')
    + x('ph.terms', 'p', 't-note mt-5')) + cta(btn('common.next', 'otp', 'primary', trail='arrow-right')))

# ---- otp
L('t.otp','كود التحقق · QZero','Verification code · QZero')
L('ot.h','اكتب الكود اللي وصلك','Enter the code we sent')
L('ot.p','بعتناه على','Sent to')
L('ot.label','كود التحقق من 6 أرقام','6-digit verification code')
L('ot.resend','ما وصلكش؟ ابعت تاني بعد','Did not get it? Resend in')
screen('otp', 't.otp', appbar('phone') + progress(2, TOTAL) + main(
    x('ot.h', 'h1', 't-q mt-4') + '<p class="t-lead mt-3">%s <bdi dir="ltr" class="font-semibold text-ink-900">+20 101 234 5678</bdi></p>' % x('ot.p')
    + '<fieldset class="mt-8"><legend class="sr-only">%s</legend><div class="otp">%s</div></fieldset>' % (x('ot.label'), ''.join(
        '<input type="text" inputmode="numeric" autocomplete="%s" maxlength="1" aria-label="%d / 6"%s>' % ('one-time-code' if i == 0 else 'off', i + 1, ' value="%s"' % '48291'[i] if i < 5 else '') for i in range(6)))
    + '<p class="t-note mt-5">%s <span class="font-bold text-ink-900" dir="ltr" data-countdown="42">0:42</span></p>' % x('ot.resend'))
    + cta(btn('common.next', 'nid', 'primary', trail='arrow-right')))

# ---- national id
L('t.nid','الرقم القومي · QZero','National ID · QZero')
L('ni.h','رقمك القومي؟','Your national ID?')
L('ni.label','الرقم القومي (14 رقم)','National ID (14 digits)')
L('ni.why','بنستخدمه عشان نربط ملفك بأي عيادة. الرقم لوحده ما بيفتحش حاجة: كل عيادة محتاجة موافقتك.','We use it to link your profile to any clinic. The number alone opens nothing: every clinic needs your approval.')
L('ni.kids','عندك أطفال؟ هتضيفهم بعد ما تخلّص.','Have children? You can add them when you are done.')
screen('nid', 't.nid', appbar('otp') + progress(3, TOTAL) + main(
    x('ni.h', 'h1', 't-q mt-4')
    + '<label class="t-label mt-8 block" for="nid">%s</label><input id="nid" class="field-line mt-1" type="text" inputmode="numeric" maxlength="14" autocomplete="off" dir="ltr" value="29005150100135" aria-describedby="nid-why">' % x('ni.label')
    + '<p id="nid-why" class="banner banner-info mt-6">%s%s</p>' % (ic('lock', 'size-5'), x('ni.why', 'span'))
    + x('ni.kids', 'p', 't-note mt-4')) + cta(btn('common.next', 'pname', 'primary', trail='arrow-right')))

# ---- name
L('t.pname','اسمك · QZero','Your name · QZero')
L('nm.h','اسمك إيه؟','What is your name?')
L('nm.label','الاسم الكامل','Full name')
L('nm.note','زي ما هو في البطاقة، عشان العيادات تتعرف عليك.','As it appears on your ID, so clinics can recognise you.')
screen('pname', 't.pname', appbar('nid') + progress(4, TOTAL) + main(
    x('nm.h', 'h1', 't-q mt-4')
    + '<label class="t-label mt-8 block" for="name">%s</label><input id="name" class="field-line mt-1" type="text" autocomplete="name" value="أحمد محمود علي" %s>' % (x('nm.label'), 'aria-describedby="nm-note"')
    + x('nm.note', 'p', 't-note mt-4', 'id="nm-note"')) + cta(btn('common.next', 'blood', 'primary', trail='arrow-right')))

# ---- blood type
L('t.blood','فصيلة الدم · QZero','Blood type · QZero')
L('bl.h','فصيلة دمك؟','Your blood type?')
L('bl.p','مهمة جداً في الطوارئ. تقدر تتخطى وتضيفها بعدين.','Vital in emergencies. You can skip and add it later.')
L('bl.unknown','مش عارف','I do not know')
bl = ''.join('<label class="pick"><input class="sr-only" type="radio" name="blood" value="%s"%s><span dir="ltr">%s</span></label>' % (b, ' checked' if b == 'O+' else '', b) for b in ('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'))
screen('blood', 't.blood', appbar('pname', right='<a class="btn btn-sm !px-3 font-semibold" href="%s">%s</a>' % (href('allergies'), x('common.skip'))) + progress(5, TOTAL) + main(
    x('bl.h', 'h1', 't-q mt-4') + x('bl.p', 'p', 't-lead mt-3')
    + '<fieldset class="mt-8"><legend class="sr-only">%s</legend><div class="blood">%s</div><label class="pick mt-3 w-full justify-center"><input class="sr-only" type="radio" name="blood" value="?">%s</label></fieldset>' % (x('bl.h'), bl, x('bl.unknown')))
    + cta(btn('common.next', 'allergies', 'primary', trail='arrow-right')))

# ---- allergies
L('t.allergies','الحساسية · QZero','Allergies · QZero')
L('al.h','عندك حساسية من أي حاجة؟','Do you have any allergies?')
L('al.p','اختار كل اللي ينطبق. بتتسجل "منك" لحد ما دكتور يأكدها.','Pick all that apply. They are saved as "from you" until a doctor confirms them.')
for k, ar, en in [('pen','بنسلين','Penicillin'),('sulfa','سلفا','Sulfa drugs'),('asp','أسبرين','Aspirin'),('nsaid','مسكنات NSAIDs','NSAID painkillers'),('latex','لاتكس','Latex'),
                  ('nuts','مكسرات','Nuts'),('egg','بيض','Eggs'),('milk','لبن','Milk'),('shell','مأكولات بحرية','Shellfish')]:
    L('al.' + k, ar, en)
L('al.none','مفيش حساسية','No allergies')
L('al.other','حاجة تانية','Something else')
al = ''.join('<label class="pick"><input class="sr-only" type="checkbox" name="allergy" value="%s"%s>%s</label>' % (k, ' checked' if k == 'pen' else '', x('al.' + k))
             for k in ('pen', 'sulfa', 'asp', 'nsaid', 'latex', 'nuts', 'egg', 'milk', 'shell'))
screen('allergies', 't.allergies', appbar('blood', right='<a class="btn btn-sm !px-3 font-semibold" href="%s">%s</a>' % (href('chronic'), x('common.skip'))) + progress(6, TOTAL) + main(
    x('al.h', 'h1', 't-q mt-4') + x('al.p', 'p', 't-lead mt-3')
    + '<fieldset class="mt-7"><legend class="sr-only">%s</legend><div class="pick-grid">%s<label class="pick"><input class="sr-only" type="checkbox" name="allergy" value="none">%s</label>'
      '<a class="pick" href="%s">%s%s</a></div></fieldset>' % (x('al.h'), al, x('al.none'), href('addallergy'), ic('plus', 'size-4'), x('al.other')))
    + cta(btn('common.next', 'chronic', 'primary', trail='arrow-right')))

# ---- chronic
L('t.chronic','أمراض مزمنة · QZero','Chronic conditions · QZero')
L('ch.h','عندك أمراض مزمنة؟','Any chronic conditions?')
L('ch.p','بتساعد الدكتور يختار العلاج الأنسب.','It helps the doctor choose the right treatment.')
for k, ar, en in [('bp','ضغط مرتفع','High blood pressure'),('dm','سكر','Diabetes'),('asthma','ربو','Asthma'),('heart','قلب','Heart disease'),('thy','غدة درقية','Thyroid'),('kid','كلى','Kidney disease'),('none','مفيش','None')]:
    L('ch.' + k, ar, en)
ch = ''.join('<label class="pick"><input class="sr-only" type="checkbox" name="chronic" value="%s"%s>%s</label>' % (k, ' checked' if k == 'bp' else '', x('ch.' + k)) for k in ('bp', 'dm', 'asthma', 'heart', 'thy', 'kid', 'none'))
screen('chronic', 't.chronic', appbar('allergies', right='<a class="btn btn-sm !px-3 font-semibold" href="%s">%s</a>' % (href('perms'), x('common.skip'))) + progress(7, TOTAL) + main(
    x('ch.h', 'h1', 't-q mt-4') + x('ch.p', 'p', 't-lead mt-3')
    + '<fieldset class="mt-7"><legend class="sr-only">%s</legend><div class="pick-grid">%s</div></fieldset>' % (x('ch.h'), ch))
    + cta(btn('common.next', 'perms', 'primary', trail='arrow-right')))

# ---- permissions
L('t.perms','الإشعارات والأمان · QZero','Notifications and security · QZero')
L('pm.h','خلينا نوصلك في الوقت المناسب','Let us reach you at the right time')
L('pm.p','تقدر تغيّر ده في أي وقت من الإعدادات.','You can change this any time in Settings.')
L('pm.n1','طلبات الوصول لملفك','Requests to open your profile')
L('pm.n1s','لازم تعرف أول بأول.','You should know right away.')
L('pm.n2','تذكير بالمواعيد والدور','Appointment and queue reminders')
L('pm.n2s','قبل الميعاد وقبل دورك.','Before your visit and before your turn.')
L('pm.n3','بصمة الوجه أو الإصبع','Face or fingerprint unlock')
L('pm.n3s','عشان ملفك يفضل بتاعك.','To keep your profile yours.')
def sw_row(icon, k, ks, on, idn):
    return ('<li class="flex items-center gap-3 py-3"><span class="row-ico">%s</span><label class="row-main" for="%s"><b>%s</b><small>%s</small></label>'
            '<span class="sw"><input id="%s" type="checkbox" role="switch"%s><span></span></span></li>') % (ic(icon, 'size-5'), idn, x(k), x(ks), idn, ' checked' if on else '')
screen('perms', 't.perms', appbar('chronic') + progress(8, TOTAL) + main(
    x('pm.h', 'h1', 't-q mt-4') + x('pm.p', 'p', 't-lead mt-3')
    + '<ul class="rows mt-6">%s%s%s</ul>' % (sw_row('bell', 'pm.n1', 'pm.n1s', True, 'n1'), sw_row('calendar-days', 'pm.n2', 'pm.n2s', True, 'n2'), sw_row('fingerprint', 'pm.n3', 'pm.n3s', True, 'n3')))
    + cta(btn('common.done', 'ready', 'primary')))

# ---- ready
L('t.ready','ملفك جاهز · QZero','Your profile is ready · QZero')
L('rd.h','ملفك جاهز','Your profile is ready')
L('rd.p','أي عيادة تطلب ملفك هيوصلك إشعار، وإنت اللي توافق.','When a clinic asks for your profile you get a notification, and you decide.')
L('rd.s1','الأساسيات','Essentials')
L('rd.s1v','فصيلة O+ · حساسية بنسلين · ضغط','O+ · Penicillin allergy · Hypertension')
L('rd.s2','طريقة الدخول','Sign-in')
L('rd.s2v','موبايل + بصمة','Mobile + biometrics')
L('rd.go','ادخل لتطبيقك','Open the app')
screen('ready', 't.ready', main(
    '<div class="tile tile-mint mt-10 text-center"><span class="mx-auto grid size-20 place-items-center rounded-full bg-surface text-success-700">%s</span>%s%s</div>' % (ic('check', 'size-10'), x('rd.h', 'h1', 't-q mt-5'), x('rd.p', 'p', 't-lead mt-3'))
    + '<dl class="kv card mt-6"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl>' % (x('rd.s1'), x('rd.s1v'), x('rd.s2'), x('rd.s2v')))
    + cta(btn('rd.go', 'home', 'primary', trail='arrow-right')))

# ============================================================ HOME
L('t.home','الرئيسية · QZero','Home · QZero')
L('hm.hi','صباح الخير يا أحمد','Good morning, Ahmed')
L('common.add','إضافة','Add')
L('hm.sub','خليك على اطلاع على ملفك ومواعيدك.','Stay on top of your profile and visits.')
L('hm.turn','دورك النهارده','Your turn today')
L('hm.clinic','عيادة النور · د. سارة علي','Al Nour Clinic · Dr. Sara Ali')
L('hm.now','الدور الحالي','Now serving')
L('hm.ahead','قدامك 5','5 ahead of you')
L('hm.track','تابع دورك','Track your turn')
L('hm.req','طلبان بانتظار موافقتك','2 requests waiting for you')
L('hm.reqs','عيادة النور ومعمل الشفاء','Al Nour Clinic and Al Shifa Lab')
L('hm.q1','احجز موعد','Book a visit')
L('hm.q2','كودي للاستقبال','My reception code')
L('hm.q3','أطفالي','My children')
L('hm.q4','ملفي الطبي','My health profile')
L('hm.comp','ملفك مكتمل 80%','Your profile is 80% complete')
L('hm.compS','ضيف أدويتك الحالية عشان الدكتور يشوف الصورة كاملة.','Add your current medicines so the doctor sees the full picture.')
L('hm.recent','آخر نشاط','Recent activity')
L('hm.r1','د. سارة علي فتحت أساسيات ملفك','Dr. Sara Ali opened your essentials')
L('hm.r1s','النهارده 10:32 · بموافقتك على الزيارة','Today 10:32 · allowed for this visit')
L('hm.all','عرض الكل','See all')
L('common.notifs','الإشعارات','Notifications')
home = (
    '<div class="flex items-center gap-3 pt-1">%s<div class="min-w-0 flex-1"><h1 class="t-h">%s</h1><p class="t-note">%s</p></div>'
    '<a class="icon-btn" href="%s" %s>%s<span class="absolute end-2.5 top-2.5 size-3 rounded-full bg-danger-600 ring-2 ring-surface" aria-hidden="true"></span></a></div>'
    % (avatar('أ'), x('hm.hi', 'span'), x('hm.sub', 'span'), href('notifs'), xa(aria_label='common.notifs'), ic('bell', 'size-6')))
home += ('<a class="mt-4 flex min-h-14 items-center gap-3 rounded-pill border-2 border-ink-300 px-5 text-ink-600 no-underline" href="%s">%s<span>%s</span></a>' % (href('finddoc'), ic('search', 'size-5'), x('dk.search')))
home += ('<a class="tile tile-sky mt-5 block no-underline" href="%s"><p class="flex items-center gap-2 font-semibold text-brand-800">%s%s</p><p class="mt-1">%s</p>'
         '<div class="mt-3 flex items-end justify-between"><p class="bignum text-brand-700" dir="ltr">12</p><div class="text-end"><p class="text-small text-ink-700">%s</p><p class="text-3xl font-extrabold" dir="ltr">07</p><p class="font-semibold text-brand-800">%s</p></div></div>'
         '<span class="btn btn-primary btn-sm mt-4 w-full" aria-hidden="true">%s</span></a>') % (
         href('queue'), ic('timer', 'size-5'), x('hm.turn'), x('hm.clinic'), x('hm.now'), x('hm.ahead'), x('hm.track'))
home += ('<a class="tile tile-lemon mt-4 flex items-center gap-3 no-underline" href="%s"><span class="grid size-12 place-items-center rounded-full bg-surface">%s</span><span class="flex-1"><b class="block">%s</b><span class="text-small">%s</span></span>%s</a>'
         % (href('inbox'), ic('shield-check', 'size-6'), x('hm.req'), x('hm.reqs'), ic('chevron-right', 'chev rtl:-scale-x-100')))
home += ('<section class="card mt-4" aria-labelledby="od-h"><h2 id="od-h" class="font-bold">%s</h2><ul class="rows mt-1"><li>%s</li><li>%s</li></ul></section>' % (
         x('od.h'), row('pill', x('od.rx'), x('od.rxS'), 'rxview'), row('message-circle', x('hm.chat'), x('ch.avg'), 'chats')))
qa = [('calendar-days','hm.q1','specialty','tile-sky'),('sparkles','hm.sym','symptoms','tile-sky'),('qr-code','hm.q2','scanqr','tile-sky'),('gift','hm.pts','points','tile-sky'),('baby','hm.q3','family','tile-sky'),('heart-pulse','hm.q4','me','tile-sky')]
home += '<ul class="mt-4 grid grid-cols-2 gap-3">' + ''.join(
    '<li><a class="card flex min-h-28 flex-col justify-between no-underline" href="%s"><span class="row-ico">%s</span><b>%s</b></a></li>' % (href(to), ic(i, 'size-6'), x(k)) for i, k, to, t in qa) + '</ul>'
home += ('<section class="mt-6" aria-labelledby="dk-h"><div class="flex items-center justify-between"><h2 id="dk-h" class="font-bold">%s</h2><a class="min-h-11 content-center font-semibold text-brand-700 underline" href="%s">%s</a></div>'
         '<ul class="hscroll mt-2">%s%s%s</ul></section>') % (x('dk.mine'), href('mydocs'), x('dk.all'),
         dmini('س', 'dk.sara', 'dk.internal', 'dk.last1'), dmini('ط', 'dk.tarek', 'dk.internal', 'dk.last2'), dmini('ه', 'dk.heba', 'dk.peds', 'dk.last3', ''))
home += '<div class="mt-4">%s</div>' % promo()
home += ('<section class="card mt-4" aria-labelledby="comp-h"><h2 id="comp-h" class="font-bold">%s</h2><div class="progress mt-3 rounded-full" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="80" aria-labelledby="comp-h"><span style="--p:80%%"></span></div>'
         '<p class="t-note mt-3">%s</p><a class="btn btn-soft btn-sm mt-3" href="%s">%s</a></section>') % (x('hm.comp'), x('hm.compS'), href('me'), x('common.add'))
home += ('<section class="mt-6" aria-labelledby="rec-h"><div class="flex items-center justify-between"><h2 id="rec-h" class="font-bold">%s</h2><a class="min-h-11 content-center font-semibold text-brand-700 underline" href="%s">%s</a></div>'
         '<ul class="rows mt-1">%s</ul></section>') % (x('hm.recent'), href('log'), x('hm.all'), '<li>' + row('eye', x('hm.r1'), x('hm.r1s'), 'log') + '</li>')
screen('home', 't.home', main(home) + tabbar('home'))

# ---- notifications
L('t.notifs','الإشعارات · QZero','Notifications · QZero')
L('nf.h','الإشعارات','Notifications')
L('nf.t','اليوم','Today')
L('nf.1','عيادة النور طلبت أساسيات ملفك','Al Nour Clinic asked for your essentials')
L('nf.1s','وافق أو ارفض','Approve or decline')
L('nf.2','دورك قرّب: باقي 3 قبلك','Your turn is close: 3 ahead of you')
L('nf.2s','عيادة النور · د. سارة علي','Al Nour Clinic · Dr. Sara Ali')
L('nf.3','تم تأكيد حجزك الساعة 10:30','Your 10:30 booking is confirmed')
L('nf.3s','عيادة النور · النهارده','Al Nour Clinic · today')
L('nf.4','معمل الشفاء طلب نتائج التحاليل','Al Shifa Lab asked for your lab results')
L('nf.4s','بانتظار موافقتك','Waiting for you')
screen('notifs', 't.notifs', appbar('home') + main(
    x('nf.h', 'h1', 't-q mt-2') + '<h2 class="t-label mt-6">%s</h2><ul class="rows mt-1">%s</ul>' % (x('nf.t'),
    '<li>' + row('shield-check', x('nf.1'), x('nf.1s'), 'request', tone='!bg-tint-lemon !text-ink-900') + '</li>'
    '<li>' + row('timer', x('nf.2'), x('nf.2s'), 'queue') + '</li>'
    '<li>' + row('calendar-check', x('nf.3'), x('nf.3s'), 'apptdetail') + '</li>'
    '<li>' + row('flask-conical', x('nf.4'), x('nf.4s'), 'request', tone='!bg-tint-lemon !text-ink-900') + '</li>'
    '<li>' + row('pill', x('nf.5'), x('nf.5s'), 'rxview') + '</li>'
    '<li>' + row('hourglass', x('nf.6'), x('nf.6s'), 'waitoffer') + '</li>')) + tabbar('home'))
