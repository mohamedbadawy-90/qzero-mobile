"""Shared strings and components for doctor discovery (used by Home and the Doctors screens)."""
from lib import *

# ---- people and places (sample content)
for k, ar, en in [('sara','د. سارة علي','Dr. Sara Ali'),('tarek','د. طارق نبيل','Dr. Tarek Nabil'),('heba','د. هبة فؤاد','Dr. Heba Fouad'),('mona','د. منى سعيد','Dr. Mona Saeed')]:
    L('dk.' + k, ar, en)
L('dk.internal','باطنة','Internal medicine'); L('dk.peds','أطفال','Pediatrics'); L('dk.derm','جلدية وتجميل','Dermatology')
L('dk.nour','عيادة النور','Al Nour Clinic'); L('dk.waha','عيادة الواحة','Al Waha Clinic')
L('dk.last1','آخر زيارة: النهارده','Last visit: today'); L('dk.last2','آخر زيارة: 20 أكتوبر','Last visit: Oct 20'); L('dk.last3','آخر زيارة: 3 مارس (ليوسف)','Last visit: Mar 3 (for Youssef)')
L('dk.next1','أول ميعاد: النهارده 6:00 م','First slot: today 6:00 PM'); L('dk.next2','أول ميعاد: بكره 6:20 م','First slot: tomorrow 6:20 PM')
L('dk.next3','أول ميعاد: 25 نوفمبر 6:00 م','First slot: Nov 25 6:00 PM'); L('dk.next4','أول ميعاد: بكره 7:00 م','First slot: tomorrow 7:00 PM')
L('dk.mine','دكاتري','My doctors'); L('dk.all','عرض الكل','See all'); L('dk.book','احجز','Book')
L('dk.search','ابحث عن دكتور أو تخصص','Search for a doctor or specialty')
L('dk.promo','مُروَّج','Sponsored'); L('dk.why','ليه شايف ده؟','Why am I seeing this?')
L('dk.promoLine','جلدية وتجميل · عيادة الواحة','Dermatology · Al Waha Clinic')

PHOTO = {'س': 'sara', 'ط': 'tarek', 'ه': 'heba', 'م': 'mona'}
def davatar(letter, cls=''):
    return avatar(letter, cls, PHOTO.get(letter))

def dmini(letter, name, spec, last, tone=''):
    """Compact doctor card for the horizontal row on Home."""
    return ('<li class="w-56"><a class="card block h-full no-underline" href="%s"><div class="flex items-center gap-3">%s<div class="min-w-0"><b class="block">%s</b><span class="t-note">%s</span></div></div>'
            '<p class="t-note mt-3">%s</p><span class="btn btn-soft btn-sm mt-3 w-full" aria-hidden="true">%s</span></a></li>') % (href('docprofile'), davatar(letter, tone), x(name), x(spec), x(last), x('dk.book'))

def dcard(letter, name, spec, clinic, nxt, tone=''):
    """Doctor row used in lists."""
    return ('<li><a class="card flex items-center gap-3 no-underline" href="%s">%s<span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note block">%s · %s</span>'
            '<span class="mt-1 block text-small font-semibold text-success-700">%s</span></span>%s</a></li>') % (
            href('docprofile'), davatar(letter, tone), x(name), x(spec), x(clinic), x(nxt), ic('chevron-right', 'chev rtl:-scale-x-100'))

def promo():
    """The one promoted placement. Always labelled with text (not colour alone), dashed border, and an explanation link."""
    return ('<section class="rounded-3xl border-2 border-dashed border-ink-400 p-4" aria-labelledby="promo-h"><div class="flex items-center justify-between gap-3">%s'
            '<a class="min-h-11 content-center text-small font-semibold text-brand-700 underline" href="%s">%s</a></div>'
            '<a class="mt-3 flex items-center gap-3 no-underline" href="%s">%s<span class="min-w-0 flex-1"><b id="promo-h" class="block">%s</b><span class="t-note">%s</span>'
            '<span class="mt-1 block text-small font-semibold text-success-700">%s</span></span>%s</a></section>') % (
            chip(ic('megaphone', 'size-4') + x('dk.promo'), 'bg-ink-100 text-ink-800'), href('whyad'), x('dk.why'), href('docprofile'),
            davatar('م'), x('dk.mona'), x('dk.promoLine'), x('dk.next4'), ic('chevron-right', 'chev rtl:-scale-x-100'))

# ---- orders from the doctor (shown on Home and in notifications)
L('od.h','من دكتورك','From your doctor')
L('od.rx','روشتة جديدة','New prescription')
L('od.rxS','د. سارة علي · اختار الصيدلية وأكّد','Dr. Sara Ali · choose a pharmacy and confirm')
L('od.ref','إحالة تحاليل','Lab referral')
L('od.refS','د. سارة علي · اختار المعمل','Dr. Sara Ali · choose the lab')
L('nf.5','روشتة جديدة من د. سارة علي','New prescription from Dr. Sara Ali')
L('nf.5s','أكّد الصيدلية عشان الدواء يتجهّز','Confirm the pharmacy so the medicines get prepared')
L('nf.6','د. سارة علي طلبت تحاليل','Dr. Sara Ali requested lab tests')
L('nf.6s','اختار المعمل المناسب','Choose the lab that suits you')
