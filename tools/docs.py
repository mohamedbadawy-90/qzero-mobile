#!/usr/bin/env python3
"""Generates docs/SCREENS.md (screen map with the links between screens) from the built pages."""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import SCREENS_INDEX, ROOT
ar = json.load(open(os.path.join(ROOT, 'tools/locales/ar.json'))); en = json.load(open(os.path.join(ROOT, 'tools/locales/en.json')))
G = {'start': 'البداية والتسجيل', 'home': 'الرئيسية', 'appts': 'الحجز والمواعيد', 'doctors': 'الدكاترة والعيادات', 'guide': 'أعراضي', 'chat': 'الرسايل والملاحظات', 'points': 'نقاطي', 'profile': 'ملفي الطبي', 'requests': 'طلبات الوصول', 'family': 'العيلة', 'settings': 'الإعدادات والخصوصية', 'link': 'الموافقة بالرابط (ويب)', 'states': 'الحالات'}
by_path = {'%s/%s' % (g, n): sid for sid, g, n in SCREENS_INDEX}
out = ['# خريطة الشاشات (%d شاشة)\n' % len(SCREENS_INDEX), 'مولّدة تلقائياً من الصفحات (`python3 tools/docs.py`). العمود الأخير: الشاشات اللي تفتح من هذه الشاشة.\n']
cur = None; n = 0
for sid, g, name in SCREENS_INDEX:
    if g != cur:
        cur = g; out.append('\n## %s\n\n| # | الشاشة | الملف | EN | يودّي إلى |\n|---|---|---|---|---|' % G[g])
    n += 1
    html = open(os.path.join(ROOT, 'screens', g, name + '.html')).read()
    title_key = re.search(r'<title data-i18n="([^"]+)"', html).group(1)
    links = []
    for h in re.findall(r'href="\.\./([^"/]+/[^"]+)\.html"', html):
        t = by_path.get(h)
        if t and t != sid and t not in links: links.append(t)
    out.append('| %d | %s | `screens/%s/%s.html` | %s | %s |' % (n, ar[title_key].split(' · ')[0], g, name, en[title_key].split(' · ')[0], '، '.join('`%s`' % l for l in links) or '-'))
open(os.path.join(ROOT, 'docs/SCREENS.md'), 'w').write('\n'.join(out) + '\n')
print('docs/SCREENS.md written')
