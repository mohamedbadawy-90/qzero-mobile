from lib import *
from doctors_lib import *

# ================================================================ find a doctor
L('t.finddoc','الدكاترة · QZero','Doctors · QZero')
L('dx.h','الدكاترة','Doctors')
L('dx.ph','اسم الدكتور أو التخصص أو العيادة','Doctor, specialty or clinic')
L('dx.label','بحث','Search')
L('dx.filter','التخصص','Specialty')
L('dx.all','الكل','All')
L('dx.results','النتائج','Results')
L('dx.count','4 دكاترة','4 doctors')
L('dx.note','الدكاترة والعيادات بيظهروا من بياناتهم هم. QZero ما بيقيّمش الأطباء.','Doctors and clinics appear from their own details. QZero does not rate doctors.')
filters = ''.join('<label class="pick"><input class="sr-only" type="radio" name="f" value="%s"%s>%s</label>' % (k, ' checked' if k == 'all' else '', x(t))
                  for k, t in (('all', 'dx.all'), ('internal', 'sp.internal'), ('peds', 'sp.peds'), ('derm', 'sp.derm'), ('dental', 'sp.dental')))
L('sp.derm','جلدية','Dermatology'); L('sp.internal','باطنة','Internal medicine'); L('sp.peds','أطفال','Pediatrics'); L('sp.dental','أسنان','Dental')
screen('finddoc', 't.finddoc', appbar('home') + main(
    x('dx.h', 'h1', 't-q mt-2')
    + '<div class="relative mt-4"><label class="sr-only" for="q">%s</label><span class="pointer-events-none absolute inset-y-0 start-4 grid place-items-center text-ink-500">%s</span><input id="q" class="input !ps-12" type="search" %s></div>' % (x('dx.label'), ic('search', 'size-5'), xa(placeholder='dx.ph'))
    + '<fieldset class="mt-4"><legend class="sr-only">%s</legend><div class="hscroll">%s</div></fieldset>' % (x('dx.filter'), filters)
    + '<div class="mt-4">%s</div>' % promo()
    + '<h2 class="t-label mt-6">%s · %s</h2><ul class="mt-2 grid gap-3">%s%s%s%s</ul>' % (x('dx.results'), x('dx.count'),
        dcard('س', 'dk.sara', 'dk.internal', 'dk.nour', 'dk.next1'), dcard('ط', 'dk.tarek', 'dk.internal', 'dk.nour', 'dk.next2'),
        dcard('ه', 'dk.heba', 'dk.peds', 'dk.nour', 'dk.next3', ''), dcard('م', 'dk.mona', 'dk.derm', 'dk.waha', 'dk.next4', ''))
    + x('dx.note', 'p', 't-note mt-5')) + tabbar('home'))

# ================================================================ my doctors
L('t.mydocs','دكاتري · QZero','My doctors · QZero')
L('dm.h','دكاتري','My doctors')
L('dm.p','الدكاترة اللي زرتهم. احجز متابعة بضغطة.','Doctors you have visited. Book a follow-up in one tap.')
L('dm.rebook','احجز متابعة','Book a follow-up')
L('dm.find','ابحث عن دكتور جديد','Find a new doctor')
def mine(letter, name, spec, last, tone=''):
    return ('<li class="card"><a class="flex items-center gap-3 no-underline" href="%s">%s<span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note block">%s</span><span class="t-note block">%s</span></span>%s</a>'
            '<a class="btn btn-soft btn-sm mt-3 w-full" href="%s">%s</a></li>') % (href('docprofile'), davatar(letter, tone), x(name), x(spec), x(last), ic('chevron-right', 'chev rtl:-scale-x-100'), href('day'), x('dm.rebook'))
screen('mydocs', 't.mydocs', appbar('home') + main(
    x('dm.h', 'h1', 't-q mt-2') + x('dm.p', 'p', 't-lead mt-2')
    + '<ul class="mt-5 grid gap-3">%s%s%s</ul>' % (mine('س', 'dk.sara', 'dk.internal', 'dk.last1'), mine('ط', 'dk.tarek', 'dk.internal', 'dk.last2'), mine('ه', 'dk.heba', 'dk.peds', 'dk.last3', '')))
    + cta(btn('dm.find', 'finddoc', 'line', icon='search')) + tabbar('home'))

# ================================================================ doctor profile
L('t.docprofile','ملف الدكتور · QZero','Doctor profile · QZero')
L('dp.about','عن الدكتور','About')
L('dp.bio','استشارية باطنة، مهتمة بالضغط والسكر والغدة الدرقية، وبتتابع مرضاها بخطة علاج واضحة.','Internal medicine consultant focused on blood pressure, diabetes and thyroid, following patients with a clear treatment plan.')
L('dp.focus','اهتمامات','Focus areas')
L('dp.f1','ضغط','Blood pressure'); L('dp.f2','سكر','Diabetes'); L('dp.f3','غدة درقية','Thyroid')
L('dp.slots','المواعيد القريبة','Next available')
L('dp.s1','النهارده 6:00 م','Today 6:00 PM'); L('dp.s2','النهارده 6:40 م','Today 6:40 PM'); L('dp.s3','بكره 6:20 م','Tomorrow 6:20 PM')
L('dp.langs','اللغات','Languages'); L('dp.langsV','العربية · English','Arabic · English')
L('dp.clinic','العيادة','Clinic')
L('dp.pay','الكشف بيتدفع في العيادة.','You pay at the clinic.')
L('dp.info','المعلومات دي من العيادة نفسها. QZero ما بيقيّمش الأطباء.','This information comes from the clinic itself. QZero does not rate doctors.')
L('dp.book','احجز مع د. سارة','Book with Dr. Sara')
L('dp.seen','زرتها النهارده','You visited her today')
screen('docprofile', 't.docprofile', appbar('finddoc') + main(
    '<div class="flex items-center gap-4">%s<div class="min-w-0"><h1 class="t-h">%s</h1><p class="t-note">%s</p><p class="mt-2">%s</p></div></div>' % (avatar('س', 'avatar-xl', 'sara'), x('dk.sara', 'span'), x('dk.internal'), chip(ic('check', 'size-4') + x('dp.seen'), 'bg-success-50 text-success-700'))
    + '<h2 class="t-label mt-6">%s</h2><p class="mt-1">%s</p>' % (x('dp.about'), x('dp.bio'))
    + '<h2 class="t-label mt-5">%s</h2><div class="pick-grid mt-2">%s</div>' % (x('dp.focus'), ''.join('<span class="chip bg-ink-100 text-ink-800 !py-2">%s</span>' % x('dp.f%d' % i) for i in (1, 2, 3)))
    + '<h2 class="t-label mt-6">%s</h2><div class="pick-grid mt-2">%s</div>' % (x('dp.slots'), ''.join('<a class="pick no-underline" href="%s">%s</a>' % (href('review'), x('dp.s%d' % i)) for i in (1, 2, 3)))
    + '<ul class="rows mt-5"><li>%s</li><li>%s</li></ul>' % (row('building-2', x('dk.nour'), x('dp.clinic'), 'clinicprofile'), row('languages', x('dp.langsV'), x('dp.langs')))
    + x('dp.pay', 'p', 't-note mt-4') + x('dp.info', 'p', 't-note mt-1')) + cta(btn('dp.book', 'day', 'primary', trail='arrow-right')))

def docrow(letter, name, spec):
    return ('<li><a class="row" href="%s">%s<span class="row-main"><b>%s</b><small>%s</small></span>%s</a></li>' % (href('docprofile'), davatar(letter), x(name), x(spec), ic('chevron-right', 'chev rtl:-scale-x-100')))
# ================================================================ clinic profile
L('t.clinicprofile','ملف العيادة · QZero','Clinic profile · QZero')
L('cl.addr','العنوان','Address'); L('cl.addrV','12 شارع 9، المعادي، القاهرة','12 Street 9, Maadi, Cairo')
L('cl.hours','المواعيد','Hours'); L('cl.hoursV','السبت إلى الخميس · 10:00 ص إلى 10:00 م','Sat to Thu · 10:00 AM to 10:00 PM')
L('cl.phone','التليفون','Phone')
L('cl.specs','التخصصات','Specialties')
L('cl.docs','الدكاترة','Doctors')
L('cl.dir','الاتجاهات','Directions')
L('cl.book','احجز في العيادة','Book at the clinic')
screen('clinicprofile', 't.clinicprofile', appbar('docprofile') + main(
    '<div class="flex items-center gap-4"><span class="avatar avatar-lg !rounded-2xl" aria-hidden="true">%s</span><div class="min-w-0"><h1 class="t-h">%s</h1><p class="t-note">%s</p></div></div>' % (ic('building-2', 'size-8'), x('dk.nour', 'span'), x('cl.addrV'))
    + '<dl class="kv card mt-5"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd dir="ltr">+20 2 2345 6789</dd></div></dl>' % (x('cl.hours'), x('cl.hoursV'), x('cl.phone'))
    + '<h2 class="t-label mt-5">%s</h2><div class="pick-grid mt-2">%s</div>' % (x('cl.specs'), ''.join('<span class="chip bg-ink-100 text-ink-800 !py-2">%s</span>' % x(k) for k in ('sp.internal', 'sp.peds')))
    + '<h2 class="t-label mt-6">%s</h2><ul class="rows mt-1">%s%s%s</ul>' % (x('cl.docs'),
        docrow('س', 'dk.sara', 'dk.internal'), docrow('ط', 'dk.tarek', 'dk.internal'), docrow('ه', 'dk.heba', 'dk.peds'))
    + '<a class="btn btn-line mt-4 w-full" href="#">%s%s</a>' % (ic('map-pin', 'size-5'), x('cl.dir')) + x('dp.pay', 'p', 't-note mt-4')) + cta(btn('cl.book', 'specialty', 'primary', trail='arrow-right')))

# ================================================================ why am I seeing a promoted listing
L('t.whyad','ليه مُروَّج؟ · QZero','Why sponsored? · QZero')
L('wa.h','ليه شايف "مُروَّج"؟','Why am I seeing "Sponsored"?')
L('wa.p1','العيادات تقدر تدفع عشان تظهر في الأول.','Clinics can pay to appear first.')
L('wa.p2','بنختار حسب التخصص اللي بتدوّر عليه، مش حسب ملفك الطبي أو حالتك.','We choose by the specialty you search for, not by your medical profile or condition.')
L('wa.p3','ما بنشاركش بياناتك مع أي معلن، ولا بنستخدم شبكات إعلانات خارجية.','We never share your data with an advertiser and we use no external ad networks.')
L('wa.p4','الأماكن دي ما بتظهرش أبداً في ملفك الطبي أو الموافقات أو الطوارئ.','These never appear in your medical profile, approvals or emergency screens.')
L('wa.ok','فاهم','Got it')
L('wa.more','اعرف أكتر عن الخصوصية','Learn more about privacy')
screen('whyad', 't.whyad', appbar('finddoc') + '<main id="main" tabindex="-1" class="screen-body"><div class="scrim" aria-hidden="true"></div>'
    + '<div class="sheet" role="dialog" aria-modal="true" aria-labelledby="wa-h"><div class="grab" aria-hidden="true"></div><span class="grid size-14 place-items-center rounded-full bg-ink-100">%s</span>%s'
      '<ul class="mt-4 grid gap-3">%s</ul><div class="mt-6 grid gap-3">%s%s</div></div></main>' % (
        ic('megaphone', 'size-7'), x('wa.h', 'h1', 't-h mt-4', 'id="wa-h"'),
        ''.join('<li class="flex gap-3">%s<span>%s</span></li>' % (ic('check', 'size-5 mt-1 shrink-0 text-success-700'), x('wa.p%d' % i)) for i in (1, 2, 3, 4)),
        btn('wa.ok', 'finddoc', 'primary'), btn('wa.more', 'privacy', 'line')))
