#!/usr/bin/env python3
"""Builds the QZero patient app preview: screens/<group>/<name>.html, assets/locales, tools/locales/*.json, index.html (gallery)."""
import json, os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

for m in ('screens_a', 'screens_b', 'screens_c', 'screens_d', 'screens_e', 'screens_g'):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m + '.py')):
        importlib.import_module(m)

GROUPS = [
 ('start', 'g.start', 'g.startD'), ('home', 'g.home', 'g.homeD'), ('appts', 'g.appts', 'g.apptsD'), ('doctors', 'g.doctors', 'g.doctorsD'), ('guide', 'g.guide', 'g.guideD'), ('profile', 'g.profile', 'g.profileD'),
 ('chat', 'g.chat', 'g.chatD'), ('points', 'g.points', 'g.pointsD'), ('requests', 'g.requests', 'g.requestsD'), ('family', 'g.family', 'g.familyD'), ('settings', 'g.settings', 'g.settingsD'),
 ('link', 'g.link', 'g.linkD'), ('states', 'g.states', 'g.statesD'),
]
for k, ar, en, da, de in [
 ('start','البداية والتسجيل','Getting started','8 أسئلة قصيرة تبني ملفك: الموبايل، الكود، الرقم القومي، الاسم، الدم، الحساسية، المزمن، الإشعارات.','Eight short questions build the profile: phone, code, national ID, name, blood, allergies, chronic, notifications.'),
 ('home','الرئيسية','Home','دورك الحالي، طلبات الوصول، اختصارات، آخر نشاط.','Your live turn, access requests, shortcuts and recent activity.'),
 ('appts','الحجز والمواعيد','Booking and visits','حجز بسؤال في كل شاشة، الدور المباشر، وملخص الزيارة.','Booking one question at a time, the live queue and the visit summary.'),
 ('doctors','الدكاترة والعيادات','Doctors and clinics','دكاتري، البحث، بروفايل الدكتور والعيادة، ومكان "مُروَّج" واحد بشرح شفاف.','My doctors, search, doctor and clinic profiles, and one clearly labelled promoted slot.'),
 ('guide','أعراضي','My symptoms','اكتب اللي مضايقك واقترح تخصص مناسب (مش تشخيص)، مع تنبيه الطوارئ للأعراض الخطيرة.','Describe what bothers you and get a suggested specialty (not a diagnosis), with an emergency notice for red-flag symptoms.'),
 ('chat','الرسايل والملاحظات','Messages and feedback','محادثة مع العيادة، وإرسال شكوى أو اقتراح ومتابعة حالته.','Chat with the clinic, and send a complaint or suggestion and follow its status.'),
 ('points','نقاطي','My points','نقاط الولاء في كل عيادة، وازاي تكسبها وتستبدلها.','Loyalty points per clinic, how to earn them and how to redeem them.'),
 ('profile','ملفي الطبي','My health profile','الأساسيات، التاريخ، المستندات، مين يشوف ملفي، وسجل الوصول.','Essentials, history, documents, who can see it, and the access log.'),
 ('requests','طلبات الوصول','Access requests','الموافقة على طلب بصلاحية ومدة، الإلغاء، وكود الاستقبال.','Approve a request with scope and duration, revoke, and the reception code.'),
 ('family','العيلة','Family','إضافة طفل بنفس الرقم القومي، ملفه، وتحويل السيطرة عند 18.','Add a child under your account, their profile, and handover at 18.'),
 ('settings','الإعدادات والخصوصية','Settings and privacy','الخصوصية، بطاقة الطوارئ، الأمان، اللغة، وحذف الحساب.','Privacy, emergency card, security, language and deleting the account.'),
 ('link','الموافقة بالرابط (بدون تطبيق)','Approval by link (no app)','رسالة SMS ثم صفحة ويب بكود تحقق للموافقة، وبعدها دعوة لتحميل التطبيق.','An SMS, then a web page with a code to approve, followed by an invitation to get the app.'),
 ('states','الحالات','States','فاضي، بدون إنترنت، خطأ، وتحميل.','Empty, offline, error and loading.'),
]:
    L(k and 'g.' + k, ar, en); L('g.' + k + 'D', da, de)

def build():
    import avatars  # noqa: F401  (writes assets/doctors/*.svg)
    ids = {s['id'] for s in SCREENS}
    missing = [a[0] for a in SCREENS_INDEX if a[0] not in ids]
    if missing: print('NOT YET BUILT:', ', '.join(missing))
    for s in SCREENS:
        out = os.path.join(ROOT, 'screens', s['group'], s['name'] + '.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w').write(page_html(s))
    gallery()
    ar = {k: v[0] for k, v in sorted(LOC.items())}; en = {k: v[1] for k, v in sorted(LOC.items())}
    os.makedirs(os.path.join(ROOT, 'assets/locales'), exist_ok=True); os.makedirs(os.path.join(ROOT, 'tools/locales'), exist_ok=True)
    for lang, d in (('ar', ar), ('en', en)):
        open(os.path.join(ROOT, 'assets/locales/%s.js' % lang), 'w').write('/* generated */\nwindow.QZ_I18N = window.QZ_I18N || {};\nwindow.QZ_I18N.%s = %s;\n' % (lang, json.dumps(d, ensure_ascii=False, indent=1)))
        json.dump(d, open(os.path.join(ROOT, 'tools/locales/%s.json' % lang), 'w'), ensure_ascii=False, indent=2)
    print('built %d screens, %d strings' % (len(SCREENS), len(LOC)))

L('gal.title', 'QZero · تطبيق المريض', 'QZero · Patient app')
L('gal.lead', 'كل شاشات تطبيق المريض (Flutter) بنفس نظام التصميم والويب. اضغط على أي شاشة لفتحها، أو ابدأ التجربة من أول شاشة.', 'Every screen of the patient app (Flutter), in the same design system as the web. Open any screen, or start the walkthrough from the first one.')
L('gal.start', 'ابدأ التجربة', 'Start the walkthrough')
L('gal.count', 'شاشة', 'screens')
L('gal.open', 'افتح', 'Open')
L('gal.note', 'محتوى تجريبي: الأسماء والأرقام وهمية. الأيقونات من Lucide.', 'Sample content: names and numbers are fictional. Icons are from Lucide.')
L('gal.nav', 'مجموعات الشاشات', 'Screen groups')
L('gal.dark', 'الوضع الداكن', 'Dark mode')

SW_ = (('royal', '#2B4BE0'), ('ocean', '#096AB3'), ('rose', '#C52049'), ('emerald', '#0D7351'), ('violet', '#6826D9'), ('sunset', '#AB470D'), ('graphite', '#5A687C'))
SWATCHES = ''.join('<button type="button" class="swatch" data-palette-pick="%s" aria-pressed="false" %s><i style="background:%s"></i></button>' % (k, xa(aria_label='pal.' + k), c) for k, c in SW_)

def gallery():
    nav = ''.join('<li><a class="nav-pill" href="#%s">%s</a></li>' % (g, x(t)) for g, t, _ in GROUPS)
    secs = []
    for g, t, d in GROUPS:
        items = [s for s in SCREENS if s['group'] == g]
        order = {a[0]: i for i, a in enumerate(SCREENS_INDEX)}
        items.sort(key=lambda s: order[s['id']])
        for s_ in items:
            L('gl.' + s_['id'], LOC[s_['title']][0].split(' · ')[0], LOC[s_['title']][1].split(' · ')[0])
        cards = ''.join(
            '<li class="w-[255px] shrink-0"><a class="group block no-underline" href="screens/%s/%s.html"><div dir="ltr" class="h-[550px] w-[255px] overflow-hidden rounded-[2rem] border-[6px] border-[var(--bezel)] bg-surface shadow-lift"><iframe loading="lazy" tabindex="-1" aria-hidden="true" data-src="screens/%s/%s.html" class="pointer-events-none h-[844px] w-[390px] origin-top-left scale-[.6] border-0" title=""></iframe></div>'
            '<p class="mt-3 font-semibold group-hover:underline">%s</p></a></li>' % (s['group'], s['name'], s['group'], s['name'], x('gl.' + s['id'])) for s in items)
        secs.append('<section id="%s" class="scroll-mt-24 py-10" aria-labelledby="h-%s"><h2 id="h-%s" class="text-title">%s</h2><p class="mt-2 max-w-3xl text-lead text-ink-700">%s <span class="text-ink-600">· %d %s</span></p>'
                    '<ul class="mt-6 flex gap-5 overflow-x-auto pb-4" tabindex="0" aria-labelledby="h-%s">%s</ul></section>' % (g, g, g, x(t), x(d), len(items), x('gal.count'), g, cards))
    html = ('<!doctype html>\n<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title data-i18n="gal.title">%s</title><meta name="color-scheme" content="light dark"><link rel="stylesheet" href="dist/qzero.css"><script src="assets/theme.js"></script><script src="assets/palette.js"></script></head><body class="bg-ink-50" style="background:radial-gradient(70%% 50%% at 15%% 0%%,var(--bg-1),transparent 70%%),radial-gradient(60%% 50%% at 100%% 30%%,var(--bg-2),transparent 70%%),var(--color-ink-50)">'
            '<a class="skip-link" href="#main" data-i18n="common.skipLink">%s</a>'
            '<header class="sticky top-0 z-40 border-b border-[var(--glass-line)]" style="background:var(--glass-strong);-webkit-backdrop-filter:blur(24px);backdrop-filter:blur(24px)"><div class="mx-auto flex w-full max-w-[1300px] flex-wrap items-center gap-x-4 gap-y-2 px-5 py-3 md:px-8"><span class="flex items-center gap-2.5 text-2xl font-extrabold"><span class="grid size-10 place-items-center rounded-xl bg-brand-600 text-xl text-white" aria-hidden="true">Q</span>QZero</span><div class="ms-auto flex flex-wrap items-center gap-3"><div class="pal-dots" role="group" %s>%s</div><div class="seg-mini" role="group"><button type="button" data-style-pick="glass" aria-pressed="false"></button><button type="button" data-style-pick="flat" aria-pressed="false"></button></div><div class="seg-mini" role="group" aria-label="%s"><button type="button" data-mode-pick="auto" aria-pressed="false"></button><button type="button" data-mode-pick="light" aria-pressed="false"></button><button type="button" data-mode-pick="dark" aria-pressed="false"></button></div><button type="button" class="btn btn-line btn-sm" data-lang-toggle>English</button></div></div><nav class="mx-auto w-full max-w-[1300px] overflow-x-auto px-5 pb-2 md:px-8" %s><ul class="flex w-max gap-1">%s</ul></nav></header>'
            '<main id="main" tabindex="-1" class="mx-auto w-full max-w-[1300px] px-5 pb-20 pt-10 outline-none md:px-8"><h1 class="text-display">%s</h1><p class="mt-5 max-w-3xl text-lead text-ink-700">%s</p>'
            '<p class="mt-8"><a class="btn btn-primary" href="screens/start/welcome.html">%s</a></p>%s<p class="mt-10 text-small text-ink-600">%s</p></main>'
            '<script src="assets/locales/ar.js"></script><script src="assets/locales/en.js"></script><script src="assets/i18n.js"></script>'
            '<script>(function(){function load(){var l=QZ.lang(),t=QZTheme.get(),qs="?lang="+l+"&theme="+t+"&palette="+QZPalette.get()+"&style="+QZStyle.get();document.querySelectorAll("iframe[data-src]").forEach(function(f){f.src=f.getAttribute("data-src")+qs});'
            'document.querySelectorAll("a[href^=\\"screens/\\"]").forEach(function(a){var h=a.getAttribute("href").split("?")[0];a.setAttribute("href",h+qs)})}'
            'document.addEventListener("qz:lang",load);document.addEventListener("qz:theme",load);document.addEventListener("qz:palette",load);document.addEventListener("qz:style",load);if(window.QZ)load();})();</script></body></html>') % (
            esc(LOC['gal.title'][0]), esc(LOC['common.skipLink'][0]), xa(aria_label='common.palette'), SWATCHES, esc(LOC['ap.mode'][0]), xa(aria_label='gal.nav'), nav, x('gal.title'), x('gal.lead'), x('gal.start'), ''.join(secs), x('gal.note'))
    open(os.path.join(ROOT, 'index.html'), 'w').write(html)

if __name__ == '__main__':
    build()
