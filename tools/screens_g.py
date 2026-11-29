"""Patient app · BRD gaps: AI symptom guidance, waitlist, running late, reschedule, QR check-in, rating, digital Rx and reminders,
chat with the clinic, complaints and suggestions, loyalty points, appearance (theme dropdown)."""
from lib import *
from doctors_lib import *

import gstrings  # noqa: F401  (registers the strings)

def sw(i, key, sub=None, on=True):
    return ('<li class="flex min-h-16 items-center gap-3.5 py-2"><span class="row-main"><b id="%s-l">%s</b>%s</span><label class="sw"><input type="checkbox" role="switch"%s aria-labelledby="%s-l"><span></span></label></li>'
            % (i, x(key), ('<small>%s</small>' % x(sub)) if sub else '', ' checked' if on else '', i))

# ---------------------------------------------------------------- AI symptom guidance (FR-18)
body = (appbar('home', 'sy.h') + main(
    x('sy.h', 'h1', 't-q mt-1') + x('sy.sub', 'p', 't-lead mt-2')
    + '<label class="sr-only" for="sym">%s</label><textarea id="sym" class="input mt-5" rows="4" %s></textarea>' % (esc(LOC['sy.h'][0]), xa(placeholder='sy.ph'))
    + '<button type="button" class="btn btn-soft btn-sm mt-3">%s%s</button>' % (ic('mic', 'size-5'), x('sy.mic'))
    + '<p class="banner banner-info mt-5">%s%s</p>' % (ic('info', 'size-5'), x('sy.warn', 'span'))
    + '<a class="mt-4 flex min-h-12 items-center gap-2 font-semibold text-danger-700 underline" href="%s">%s%s</a>' % (href('redflag'), ic('siren', 'size-5'), x('sy.emerg'))))
screen('symptoms', 't.symptoms', body + cta(btn('sy.go', 'symresult', 'primary', 'sparkles')))

docs = '<ul class="mt-2 grid gap-3">%s%s</ul>' % (dcard('س', 'dk.sara', 'dk.internal', 'dk.nour', 'dk.next1'), dcard('ط', 'dk.tarek', 'dk.internal', 'dk.waha', 'dk.next2'))
body = (appbar('symptoms', 'sy.res') + main(
    '<div class="tile tile-sky text-center"><p class="font-semibold">%s</p><p class="mt-2 text-3xl font-extrabold">%s</p><p class="t-note mt-2">%s</p></div>' % (x('sy.res'), x('sy.resV'), x('sy.why'))
    + '<p class="banner banner-info mt-4">%s%s</p>' % (ic('info', 'size-5'), x('sy.warn', 'span'))
    + '<h2 class="mt-5 font-bold">%s</h2>%s<p class="t-note mt-4">%s</p>' % (x('sy.docs'), docs, x('sy.conf'))))
screen('symresult', 't.symresult', body + cta(btn('sy.again', 'symptoms', 'line')))

body = (appbar('symptoms', 'rf.back') + main(
    '<div class="mx-auto mt-4 grid size-24 place-items-center rounded-full bg-danger-50 text-danger-700" aria-hidden="true">%s</div>' % ic('siren', 'size-12')
    + '<div role="alert"><h1 class="t-q mt-5 text-center">%s</h1><p class="t-lead mt-3 text-center">%s</p></div><p class="banner banner-danger mt-5">%s%s</p>' % (x('rf.h'), x('rf.p'), ic('alert-circle', 'size-5'), x('rf.sign', 'span'))))
screen('redflag', 't.redflag', body + cta('<a class="btn btn-danger" href="tel:123">%s%s</a>' % (ic('phone', 'size-5'), x('rf.call')), btn('rf.back', 'symptoms', 'line')))

# ---------------------------------------------------------------- waitlist (FR-12)
body = (appbar('doctor', 'wl.h') + main(
    '<div class="flex items-center gap-3">%s<div><b class="block">%s</b><span class="t-note">%s</span></div></div>' % (davatar('ه'), x('dk.heba'), x('dk.peds'))
    + x('wl.p', 'p', 't-lead mt-4')
    + '<fieldset class="mt-5"><legend class="sr-only">%s</legend><div class="pick-grid"><label class="pick"><input class="sr-only" type="radio" name="w" checked>%s</label><label class="pick"><input class="sr-only" type="radio" name="w">%s</label></div></fieldset>' % (esc(LOC['wl.h'][0]), x('wl.any'), x('wl.day'))
    + x('wl.note', 'p', 't-note mt-4')))
screen('waitjoin', 't.waitjoin', body + cta(btn('wl.join', 'home', 'primary', 'hourglass')))

body = (appbar('notifs', 'wo.h') + main(
    '<div class="tile tile-mint mt-2 text-center"><span class="mx-auto grid size-16 place-items-center rounded-full bg-surface text-success-700" aria-hidden="true">%s</span><h1 class="t-q mt-4">%s</h1><p class="t-lead mt-2">%s</p>'
    '<p class="t-label mt-5">%s</p><p class="bignum" dir="ltr" data-countdown="900">15:00</p></div><p class="t-note mt-4 text-center">%s</p>' % (ic('calendar-clock', 'size-8'), x('wo.h'), x('wo.when'), x('wo.left'), x('wo.note'))))
screen('waitoffer', 't.waitoffer', body + cta(btn('wo.take', 'booked', 'primary', 'check'), btn('wo.skip', 'home', 'line')))

# ---------------------------------------------------------------- running late (EX-01) and reschedule (FR-01.8)
body = (appbar('queue', 'lt.h') + main(
    x('lt.p', 'p', 't-lead mt-1') + '<fieldset class="mt-5"><legend class="sr-only">%s</legend><div class="pick-grid">%s</div></fieldset>' % (
        esc(LOC['lt.h'][0]), ''.join('<label class="pick"><input class="sr-only" type="radio" name="m"%s>%s</label>' % (' checked' if i == 1 else '', x(k)) for i, k in enumerate(('lt.m1', 'lt.m2', 'lt.m3'))))))
screen('late', 't.late', body + cta(btn('lt.send', 'queue', 'primary', 'send')))

body = (appbar('apptdetail', 'rs.h') + main(
    x('rs.p', 'p', 't-lead mt-1') + '<div class="card mt-4"><p class="t-label">%s</p><p class="mt-1 font-semibold">%s</p></div>' % (x('rs.cur'), x('rv.whenV'))
    + '<ul class="mt-4 grid gap-2.5">%s</ul>' % ''.join('<li><label class="opt"><input class="sr-only" type="radio" name="t"%s><span class="font-semibold">%s</span>%s</label></li>' % (' checked' if i == 0 else '', x(k), ic('check', 'opt-check')) for i, k in enumerate(('rs.t1', 'rs.t2', 'rs.t3')))))
screen('resched', 't.resched', body + cta(btn('rs.go', 'booked', 'primary')))

# ---------------------------------------------------------------- QR check-in (FR-25.1)
body = (appbar('queue', 'ck.h') + main(
    x('ck.p', 'p', 't-lead mt-1')
    + '<div class="mx-auto mt-5 grid aspect-square w-64 place-items-center rounded-3xl border-4 border-dashed border-brand-600 bg-ink-100" aria-hidden="true">%s</div>' % ic('scan-line', 'size-24 text-brand-700')
    + '<a class="mt-5 flex min-h-12 items-center justify-center font-semibold text-brand-700 underline" href="%s">%s</a>' % (href('code'), x('ck.manual')) + x('ck.note', 'p', 't-note mt-2 text-center')))
screen('scanqr', 't.scanqr', body + cta(btn('ck.go', 'queue', 'primary', 'check')))

# ---------------------------------------------------------------- rate a visit (FR-16)
stars = ''.join('<label class="pick justify-center"><input class="sr-only" type="radio" name="st"%s><span aria-hidden="true" dir="ltr">%d ★</span><span class="sr-only">%s</span></label>' % (' checked' if i == 5 else '', i, esc(LOC['rt.s%d' % i][0])) for i in range(1, 6))
body = (appbar('summary', 'rt.h') + main(
    '<div class="flex items-center gap-3">%s<div><b class="block">%s</b><span class="t-note">%s</span></div></div>' % (davatar('س'), x('dk.sara'), x('rt.sub'))
    + '<p class="mt-3">%s</p>' % chip(ic('badge-check', 'size-4') + x('rt.ver'), 'bg-success-50 text-success-700 border border-success-border')
    + '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="mt-2 grid grid-cols-5 gap-2">%s</div></fieldset>' % (x('rt.stars'), stars)
    + '<label class="sr-only" for="rv">%s</label><textarea id="rv" class="input mt-4" rows="4" %s></textarea>' % (esc(LOC['rt.ph'][0]), xa(placeholder='rt.ph')) + x('rt.note', 'p', 't-note mt-3')))
screen('rate', 't.rate', body + cta(btn('rt.send', 'points', 'primary', 'send')))

# ---------------------------------------------------------------- digital Rx + medicine reminders (FR-22.1, FR-14)
body = (appbar('summary', 'rx.h') + main(
    '<p class="t-note">%s</p><section class="card mt-3 px-4 py-1"><ul class="rows">%s%s</ul></section>' % (x('rx.by'), '<li>%s</li>' % row('pill', x('sm.rx1'), x('sm.rx1s')), '<li>%s</li>' % row('pill', x('sm.rx2'), x('sm.rx2s')))
    + '<p class="banner banner-info mt-4">%s%s</p><p class="t-note mt-3 flex items-center gap-2">%s%s</p>' % (ic('stamp', 'size-5'), x('rx.stamp', 'span'), ic('calendar-check', 'size-4'), x('rx.next'))
    + '<ul class="rows mt-3"><li>%s</li></ul>' % row('bell-ring', x('rx.rem'), None, 'medrem')))
screen('rxview', 't.rxview', body + cta('<a class="btn btn-primary" href="#">%s%s</a>' % (ic('share-2', 'size-5'), x('rx.share')), btn('sm.pdf', 'rxview', 'line', 'download')))

body = (appbar('rxview', 'mr.h') + main(
    x('mr.p', 'p', 't-lead mt-1') + '<ul class="rows mt-3">%s%s</ul>' % (sw('m1', 'mr.1', 'mr.1s'), sw('m2', 'mr.2', 'mr.2s', False)) + x('mr.end', 'p', 't-note mt-4')))
screen('medrem', 't.medrem', body)

# ---------------------------------------------------------------- chat with the clinic (FR-07) + complaints (FR-06.1)
def chat_row(letter, name, sub, tm, unread, to='thread'):
    return ('<li><a class="flex items-center gap-3 py-3 no-underline" href="%s">%s<span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note block truncate">%s</span></span>'
            '<span class="flex flex-col items-end gap-1"><span class="text-caption text-ink-600">%s</span>%s</span></a></li>') % (
            href(to), avatar(letter), x(name), x(sub), x(tm), ('<span class="grid min-w-5 place-items-center rounded-full bg-brand-600 px-1.5 text-caption font-bold text-white" aria-label="%s">1</span>' % esc(LOC['ch.unread'][0])) if unread else '')
body = (appbar('home', 'cth.h') + main(
    '<p class="banner banner-info">%s%s</p>' % (ic('clock', 'size-5'), x('ch.avg', 'span'))
    + '<section class="card mt-3 px-4 py-1"><ul class="divide-y divide-[var(--glass-line)]">%s%s</ul></section>' % (chat_row('ع', 'ch.c1', 'ch.c1s', 'ch.t1', True), chat_row('م', 'ch.c2', 'ch.c2s', 'ch.t2', False))
    + '<ul class="rows mt-3"><li>%s</li></ul>' % row('message-square-plus', x('ch.feedback'), x('ch.feedbackS'), 'complaint')))
screen('chats', 't.chats', body)

bub = lambda cls, k, sub=None: '<div class="max-w-[85%%] rounded-3xl px-4 py-3 %s"><p>%s</p>%s</div>' % (cls, x(k), ('<p class="mt-1 text-caption opacity-90">%s</p>' % x(sub)) if sub else '')
body = (appbar('chats', 'ch.c1') + main(
    '<div class="flex flex-col gap-3"><div class="flex justify-end">%s</div><div class="flex justify-start">%s</div>'
    '<section class="card self-center" aria-label="%s"><p class="flex items-center gap-2 font-bold">%s%s</p><p class="mt-1 font-semibold">%s</p><button type="button" class="btn btn-primary btn-sm mt-3 w-full">%s</button></section></div>' % (
        bub('bg-brand-600 text-white', 'th.a'), bub('bg-[var(--glass-strong)] border border-[var(--glass-line)]', 'th.b', 'th.b2'), esc(LOC['th.sugg'][0]), ic('calendar-clock', 'size-5'), x('th.sugg'), x('th.suggV'), x('th.accept'))))
compose = ('<footer class="cta"><div class="flex items-center gap-2"><button type="button" class="icon-btn" %s>%s</button><input class="input" %s><button type="button" class="btn btn-primary !min-h-14 !px-4" %s>%s</button></div></footer>' % (
    xa(aria_label='th.attach'), ic('paperclip', 'size-5'), xa(placeholder='th.ph', aria_label='th.ph'), xa(aria_label='th.send'), ic('send', 'size-5 rtl:-scale-x-100')))
screen('thread', 't.thread', body + compose)

body = (appbar('chats', 'cp.h') + main(
    '<fieldset><legend class="t-label">%s</legend><div class="seg mt-2"><label><input type="radio" name="ty" checked>%s</label><label><input type="radio" name="ty">%s</label></div></fieldset>' % (x('cp.type'), x('cp.t1'), x('cp.t2'))
    + '<label class="t-label mt-4 block" for="cl">%s</label><input id="cl" class="input mt-1" value="%s" readonly>' % (x('cp.clinic'), esc(LOC['ch.c1'][0]))
    + '<label class="opt mt-4"><input class="peer sr-only" type="checkbox" checked><span class="font-semibold">%s</span>%s</label>' % (x('cp.visit'), ic('check', 'opt-check'))
    + '<label class="sr-only" for="cd">%s</label><textarea id="cd" class="input mt-4" rows="5" %s></textarea>' % (esc(LOC['cp.ph'][0]), xa(placeholder='cp.ph'))))
screen('complaint', 't.complaint', body + cta(btn('cp.send', 'complaintdone', 'primary', 'send')))

steps = ''.join('<li class="flex items-center gap-3 py-2"><span class="grid size-8 place-items-center rounded-full %s">%s</span><span class="font-semibold">%s</span></li>' % (c, i, x(k)) for c, i, k in (('bg-success-50 text-success-700', ic('check', 'size-4'), 'cx.s1'), ('bg-ink-100 text-ink-700', '2', 'cx.s2'), ('bg-ink-100 text-ink-700', '3', 'cx.s3')))
body = main('<div class="mt-8 flex justify-center"><div class="grid size-24 place-items-center rounded-full hero" aria-hidden="true">%s</div></div><h1 class="t-q mt-6 text-center">%s</h1><p class="t-lead mt-2 text-center">%s <b dir="ltr">TK-2041</b></p>'
            '<ul class="card mt-6 px-4 py-1">%s</ul><p class="t-note mt-3 text-center">%s</p>' % (ic('check-check', 'size-12'), x('cx.h'), x('cx.p'), steps, x('cx.note')))
screen('complaintdone', 't.complaintdone', body + cta(btn('cx.home', 'chats', 'primary')))

# ---------------------------------------------------------------- loyalty points (FR-09)
def led(k, v): return '<li class="flex items-center justify-between gap-3 py-3"><span>%s</span><b class="text-success-700" dir="ltr">%s</b></li>' % (x(k), v)
body = (appbar('home', 'pt.h') + main(
    '<section class="hero p-5"><p class="hero-sub font-semibold">%s</p><p class="mt-1 text-sm">%s</p><p class="fig mt-2" dir="ltr">85 <span class="text-xl">%s</span></p>'
    '<div class="progress mt-3 rounded-full bg-white/25" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="85" aria-label="%s"><span style="--p:85%%"></span></div><p class="hero-sub mt-2 text-small">%s</p></section>'
    '<h2 class="mt-5 font-bold">%s</h2><ul class="mt-2 grid grid-cols-2 gap-2.5">%s</ul>'
    '<section class="card mt-4 px-4 py-1"><h2 class="pt-2 font-bold">%s</h2><ul class="divide-y divide-[var(--glass-line)]">%s%s%s</ul></section><p class="t-note mt-3">%s</p>' % (
        x('pt.clinic'), x('pt.bal'), esc(LOC['rd.pts'][0]), esc(LOC['pt.bal'][0]), x('pt.next'),
        x('pt.earn'), ''.join('<li class="card flex items-center justify-between gap-2 p-3"><span class="text-small font-semibold">%s</span><b dir="ltr">+%s</b></li>' % (x(k), v) for k, v in (('pt.e1', 10), ('pt.e2', 15), ('pt.e3', 5), ('pt.e4', 20))),
        x('pt.led'), led('pt.l1', '+10'), led('pt.l2', '+5'), led('pt.l3', '+15'), x('pt.perClinic'))))
screen('points', 't.points', body + cta(btn('pt.go', 'redeem', 'primary', 'gift')))

body = (appbar('points', 'rdm.h') + main(
    '<ul class="grid gap-2.5">%s</ul>' % ''.join('<li><label class="opt"><input class="sr-only" type="radio" name="rw"%s>%s<span class="min-w-0 flex-1 font-semibold">%s</span><span class="chip bg-ink-100 text-ink-900" dir="ltr">%d</span></label></li>' % (' checked' if i == 0 else '', ic('gift', 'size-5'), x(k), v) for i, (k, v) in enumerate((('rd.1', 100), ('rd.2', 150))))
    + '<section class="card mt-5 text-center"><p class="t-label">%s</p><p class="mt-1 text-3xl font-extrabold tracking-widest" dir="ltr">QZ-7F3K</p><div class="mx-auto mt-3 w-40 rounded-2xl bg-white p-2">%s</div><p class="t-note mt-3">%s</p></section>' % (x('rd.code'), qr_svg(5, 21), x('rd.show'))))
screen('redeem', 't.redeem', body + cta(btn('rd.use', 'points', 'primary')))

# ---------------------------------------------------------------- appearance: theme dropdown + swatches + glass/flat
SW = (('ocean', '#096AB3'), ('rose', '#C52049'), ('emerald', '#0D7351'), ('violet', '#6826D9'), ('sunset', '#AB470D'), ('graphite', '#5A687C'))
swatches = ''.join('<button type="button" class="swatch" data-palette-pick="%s" aria-pressed="false" %s><i style="background:%s"></i></button>' % (k, xa(aria_label='pal.' + k), c) for k, c in SW)
mode = ''.join('<label><input type="radio" name="mode" data-theme-set="%s">%s</label>' % (v, x(k)) for v, k in (('auto', 'ap.auto'), ('light', 'ap.light'), ('dark', 'ap.dark')))
stylesel = ''.join('<label><input type="radio" name="style" data-style-set="%s">%s</label>' % (v, x(k)) for v, k in (('glass', 'ap.glass'), ('flat', 'ap.flat')))
body = (appbar('settings', 'lk.h') + main(
    x('ap.sub', 'p', 't-lead') + '<label class="t-label mt-5 block" for="pal">%s</label><select id="pal" class="pal-select mt-2" data-palette-select></select><div class="pal-dots mt-2" role="group" %s>%s</div>' % (x('ap.pal'), xa(aria_label='ap.pal'), swatches)
    + '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="seg mt-2">%s</div><p class="t-note mt-2">%s</p></fieldset>' % (x('ap.style'), stylesel, x('ap.styleS'))
    + '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="seg mt-2">%s</div></fieldset>' % (x('ap.mode'), mode)
    + '<h2 class="mt-6 font-bold">%s</h2><section class="hero mt-2 p-5"><p class="text-xl font-extrabold">%s</p><p class="hero-sub mt-1">%s</p><span class="btn btn-white btn-sm mt-3" aria-hidden="true">%s</span></section>' % (x('ap.prev'), x('ap.prevBtn'), x('ap.prevS'), x('ap.prevBtn'))
    + x('ap.note', 'p', 't-note mt-4')))
screen('appearance', 't.appearance', body)
