"""Authoring helpers for the QZero patient app screens.
Every visible string is declared once with L(key, ar, en); the HTML carries the Arabic text and data-i18n keys,
and assets/i18n.js swaps the text at runtime. The generated JSON files are the ones Flutter's ARB / intl can be fed from."""
import html as _h, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOC = {}            # key -> (ar, en)
SCREENS = []        # dicts: id, group, name, title, html
GROUPS = {}         # group -> title key (ordered by first use)

def L(key, ar, en):
    LOC[key] = (ar, en)

def esc(s):
    return _h.escape(s, quote=False)

def ic(name, cls='size-6'):
    p = os.path.join(ROOT, 'tools/icons', name + '.svg')
    if not os.path.exists(p):
        raise FileNotFoundError('icon ' + name)
    inner = re.search(r'<svg[^>]*>(.*)</svg>', open(p).read(), re.S).group(1)
    inner = re.sub(r'\s+', ' ', inner).strip()
    return ('<svg class="%s" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>' % (cls, inner))

def x(key, tag='span', cls='', attrs=''):
    """Element with translated text (Arabic written into the HTML as the default)."""
    if key not in LOC: raise KeyError('missing key ' + key)
    c = ' class="%s"' % cls if cls else ''
    a = ' ' + attrs if attrs else ''
    return '<%s%s%s data-i18n="%s">%s</%s>' % (tag, c, a, key, esc(LOC[key][0]), tag)

def xh(key, tag='span', cls=''):
    """Same as x() but the value contains HTML (e.g. <b>)."""
    c = ' class="%s"' % cls if cls else ''
    return '<%s%s data-i18n-html="%s">%s</%s>' % (tag, c, key, LOC[key][0], tag)

def xa(**pairs):
    """Translated attributes: xa(placeholder='k1', **{'aria-label': 'k2'})"""
    out, keys = [], []
    for a, k in pairs.items():
        a = a.replace('_', '-')
        out.append('%s="%s"' % (a, _h.escape(LOC[k][0], quote=True)))
        keys.append('%s=%s' % (a, k))
    return ' '.join(out) + ' data-i18n-attr="%s"' % ';'.join(keys)

def href(sid):
    for s in SCREENS_INDEX:
        if s[0] == sid: return '../%s/%s.html' % (s[1], s[2])
    raise KeyError('unknown screen ' + sid)

# Screen registry: id -> (group, file name). Declared up-front so any screen can link to any other.
SCREENS_INDEX = [
 # start
 ('welcome','start','welcome'),('phone','start','phone'),('otp','start','otp'),('nid','start','nid'),('pname','start','name'),('blood','start','blood'),
 ('allergies','start','allergies'),('chronic','start','chronic'),('perms','start','perms'),('ready','start','ready'),
 # home
 ('home','home','home'),('notifs','home','notifications'),
 # appointments
 ('appts','appts','list'),('specialty','appts','specialty'),('doctor','appts','doctor'),('day','appts','day'),('time','appts','time'),
 ('who','appts','who'),('review','appts','review'),('booked','appts','booked'),('queue','appts','queue'),('apptdetail','appts','detail'),('cancelbk','appts','cancel'),('summary','appts','summary'),
 ('waitjoin','appts','waitlist'),('waitoffer','appts','waitlist-offer'),('late','appts','late'),('resched','appts','reschedule'),('scanqr','appts','check-in'),
 ('rate','appts','rate'),('rxview','appts','prescription'),('medrem','appts','medicine-reminders'),
 # doctors (discover, profiles, promoted placement)
 ('finddoc','doctors','find'),('mydocs','doctors','mine'),('docprofile','doctors','profile'),('clinicprofile','doctors','clinic'),('whyad','doctors','why-promoted'),
 # (pharmacy / lab ordering removed: out of scope for the MVP, the patient takes the stamped Rx)
 # AI symptom guidance (FR-18)
 ('symptoms','guide','symptoms'),('symresult','guide','result'),('redflag','guide','emergency'),
 # profile
 ('me','profile','me'),('addallergy','profile','add-allergy'),('editbasics','profile','edit-basics'),('history','profile','history'),
 ('visit','profile','visit'),('docs','profile','documents'),('sharing','profile','sharing'),('log','profile','access-log'),
 # requests
 ('inbox','requests','inbox'),('request','requests','request'),('approved','requests','approved'),('revoke','requests','revoke'),('code','requests','code'),
 # family
 ('family','family','list'),('addchild','family','add-child'),('addid','family','add-id'),('added','family','added'),('child','family','child'),('handoff','family','handoff'),
 # chat with the clinic, complaints and suggestions (FR-07, FR-06)
 ('chats','chat','list'),('thread','chat','thread'),('complaint','chat','complaint'),('complaintdone','chat','complaint-sent'),
 # loyalty (FR-09)
 ('points','points','home'),('redeem','points','redeem'),
 # settings
 ('settings','settings','home'),('privacy','settings','privacy'),('emergency','settings','emergency'),('security','settings','security'),('language','settings','language'),('appearance','settings','appearance'),('delete','settings','delete'),
 # link (SMS approval on the web)
 ('sms','link','sms'),('lotp','link','otp'),('lrequest','link','request'),('ldone','link','done'),
 # states
 ('empty','states','empty'),('offline','states','offline'),('error','states','error'),('loading','states','loading'),
]

# ---------------------------------------------------------------- shared strings
L('common.switchLang', 'تغيير اللغة إلى English', 'Change language to عربي')
L('common.back', 'رجوع', 'Back')
L('common.next', 'التالي', 'Next')
L('common.skip', 'تخطي', 'Skip')
L('common.skipLink', 'تخطي إلى المحتوى', 'Skip to content')
L('common.done', 'تم', 'Done')
L('common.save', 'حفظ', 'Save')
L('common.cancel', 'إلغاء', 'Cancel')
L('common.close', 'إغلاق', 'Close')
L('common.brand', 'QZero', 'QZero')
L('common.me', 'أنا', 'Me')
L('common.optional', 'اختياري', 'Optional')
for k, ar, en in [('home','الرئيسية','Home'),('appts','مواعيدي','Visits'),('profile','ملفي','Profile'),('requests','الطلبات','Requests')]:
    L('tab.' + k, ar, en)
L('tab.label', 'التنقل الرئيسي', 'Main navigation')
import json as _json
L('common.palette', 'الثيم', 'Theme')
L('ap.glass', 'زجاجي', 'Glass'); L('ap.flat', 'مسطّح', 'Flat')
for _k, _ar, _en in _json.load(open(os.path.join(ROOT, 'tools/palettes.json'), encoding='utf-8')):
    L('pal.' + _k, _ar, _en)

# ---------------------------------------------------------------- components
def statusbar():
    return ('<div class="statusbar" aria-hidden="true"><span dir="ltr">9:41</span><span class="flex items-center gap-1.5" dir="ltr">'
            '<svg width="18" height="12" viewBox="0 0 18 12" fill="currentColor"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5" width="3" height="7" rx="1"/><rect x="10" y="2" width="3" height="10" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
            '<svg width="26" height="12" viewBox="0 0 26 12" fill="none"><rect x=".5" y=".5" width="22" height="11" rx="3.5" stroke="currentColor"/><rect x="2" y="2" width="16" height="8" rx="2" fill="currentColor"/><rect x="24" y="4" width="2" height="4" rx="1" fill="currentColor"/></svg></span></div>')

def appbar(back=None, title=None, right=''):
    b = ''
    if back:
        b = '<a class="icon-btn" href="%s" %s>%s</a>' % (href(back), xa(aria_label='common.back'), ic('arrow-right', 'size-6 ltr:-scale-x-100'))
    else:
        b = '<span class="icon-btn" aria-hidden="true"></span>' if title else ''
    t = x(title, 'h1', 'appbar-title') if title else '<span class="flex-1"></span>'
    r = right or ('<span class="icon-btn" aria-hidden="true"></span>' if title else '')
    return '<header><div class="appbar">%s%s%s</div></header>' % (b, t, r)

def tabbar(active):
    items = [('home','home','home'),('appts','calendar-days','appts'),('profile','user-round','me'),('requests','shield-check','inbox')]
    out = []
    for key, icon, target in items:
        cur = ' aria-current="page"' if key == active else ''
        badge = '<span class="dot" aria-hidden="true">2</span>' if key == 'requests' else ''
        sr = '<span class="sr-only"> 2</span>' if key == 'requests' else ''
        out.append('<a class="tab" href="%s"%s><span class="tab-ico">%s</span>%s%s%s</a>' % (href(target), cur, ic(icon, 'size-6'), x('tab.' + key), badge, sr))
    return '<nav class="tabbar" %s>%s</nav>' % (xa(aria_label='tab.label'), ''.join(out))

def btn(key, to, kind='primary', icon=None, trail=None, extra=''):
    ic1 = ic(icon, 'size-5') if icon else ''
    ic2 = ic(trail, 'size-5 rtl:-scale-x-100') if trail else ''
    return '<a class="btn btn-%s" href="%s"%s>%s%s%s</a>' % (kind, href(to) if to in {s[0] for s in SCREENS_INDEX} else to, extra, ic1, x(key), ic2)

def cta(*parts):
    return '<footer class="cta">%s</footer>' % ''.join(parts)

def progress(n, total):
    return ('<!--PROG--><div class="px-5 pb-2"><div class="progress rounded-full" role="progressbar" aria-valuemin="0" aria-valuemax="%d" aria-valuenow="%d" %s><span style="--p:%d%%"></span></div></div><!--/PROG-->'
            % (total, n, xa(aria_label='common.progress'), round(n * 100 / total)))
L('common.progress', 'التقدم', 'Progress')

def main(inner, cls=''):
    return '<main id="main" tabindex="-1" class="screen-body %s">%s</main>' % (cls, inner)

def chip(text_html, cls='bg-ink-100 text-ink-800'):
    return '<span class="chip %s">%s</span>' % (cls, text_html)

def avatar(letter, cls='', photo=None):
    """Avatar: the initial is always rendered; a photo (if any) covers it, and is removed if it fails to load.
    The name sits next to the avatar, so the photo is decorative (alt="")."""
    img = ('<img src="../../assets/doctors/%s.svg" alt="" loading="lazy" onerror="this.remove()">' % photo) if photo else ''
    return '<span class="avatar %s" aria-hidden="true">%s%s</span>' % (cls, letter, img)

def row(icon, title, sub=None, to=None, trail=None, tone=''):
    inner = '<span class="row-ico %s">%s</span><span class="row-main"><b>%s</b>%s</span>%s' % (
        tone, ic(icon, 'size-5'), title, ('<small>%s</small>' % sub) if sub else '', trail if trail is not None else (ic('chevron-right', 'chev rtl:-scale-x-100') if to else ''))
    if to:
        return '<a class="row" href="%s">%s</a>' % ('#' if to == '#' else href(to), inner)
    return '<div class="row">%s</div>' % inner

def qr_svg(seed=7, n=25):
    """Decorative QR-like pattern (not a real code). Finder squares + pseudo-random modules."""
    import random
    r = random.Random(seed); cells = []
    def finder(ox, oy):
        for i in range(7):
            for j in range(7):
                if i in (0, 6) or j in (0, 6) or (2 <= i <= 4 and 2 <= j <= 4): cells.append((ox + i, oy + j))
    skip = set()
    for ox, oy in ((0, 0), (n - 7, 0), (0, n - 7)):
        finder(ox, oy)
        for i in range(-1, 8):
            for j in range(-1, 8): skip.add((ox + i, oy + j))
    for i in range(n):
        for j in range(n):
            if (i, j) not in skip and r.random() < .48: cells.append((i, j))
    rects = ''.join('<rect x="%d" y="%d" width="1" height="1"/>' % c for c in cells)
    return '<svg class="qr" viewBox="-1 -1 %d %d" fill="#0F172A" shape-rendering="crispEdges" role="img" aria-hidden="true">%s</svg>' % (n + 2, n + 2, rects)

def screen(sid, title_key, body, group_title=None):
    g, name = [(a[1], a[2]) for a in SCREENS_INDEX if a[0] == sid][0]
    SCREENS.append({'id': sid, 'group': g, 'name': name, 'title': title_key, 'body': body})

def _flags(body):
    m = re.search(r'<footer class="cta">(.*?)</footer>', body, re.S)
    f = ''
    if 'class="tabbar"' in body: f += ' has-tabs'
    if m: f += ' has-cta2' if (m.group(1).count('class="btn') + m.group(1).count('<p ')) > 1 else ' has-cta'
    return f

def page_html(s, lang_default='ar'):
    root = '../../'
    s = dict(s)
    s['body'] = re.sub(r'</header>\s*<!--PROG-->(.*?)<!--/PROG-->', lambda m: m.group(1) + '</header>', s['body'], flags=re.S)
    return ('<!doctype html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<meta name="color-scheme" content="light dark">\n'
            '<title data-i18n="%s">%s</title>\n<link rel="stylesheet" href="%sdist/qzero.css">\n<script src="%sassets/theme.js"></script>\n<script src="%sassets/palette.js"></script>\n</head>\n<body class="app">\n'
            '<a class="skip-link" href="#main" data-i18n="common.skipLink">%s</a>\n<div class="screen%s">\n%s\n%s\n</div>\n'
            '<script src="%sassets/locales/ar.js"></script>\n<script src="%sassets/locales/en.js"></script>\n<script src="%sassets/i18n.js"></script>\n<script src="%sassets/mobile.js"></script>\n</body>\n</html>\n'
            % (s['title'], esc(LOC[s['title']][0]), root, root, root, esc(LOC['common.skipLink'][0]), _flags(s['body']), statusbar(), s['body'], root, root, root, root))
