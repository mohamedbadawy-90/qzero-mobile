#!/usr/bin/env python3
"""Generates the SAMPLE doctor avatars (flat illustrations, not photos) into assets/doctors/.
Replace them with the doctors' real photos (same file names or URLs). Square 1:1, face centred."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets/doctors'); os.makedirs(OUT, exist_ok=True)

def svg(bg, skin, hair_back, hair_front, scrub, extra=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160" role="img" aria-hidden="true">
<rect width="160" height="160" fill="{bg}"/>
{hair_back}
<path d="M18 160c0-30 22-46 62-48s62 18 62 48z" fill="#fff"/>
<path d="M58 113 80 142 102 113z" fill="{scrub}"/>
<rect x="70" y="92" width="20" height="24" rx="8" fill="{skin}"/>
<circle cx="80" cy="72" r="28" fill="{skin}"/>
{hair_front}
<circle cx="70" cy="74" r="2.6" fill="#0F172A"/><circle cx="90" cy="74" r="2.6" fill="#0F172A"/>
<path d="M72 85q8 6 16 0" stroke="#0F172A" stroke-width="2.4" stroke-linecap="round" fill="none"/>
<path d="M56 120c-2 16 6 26 24 26s26-10 24-26" stroke="#64748B" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="104" cy="142" r="5" fill="#64748B"/>
{extra}</svg>
'''
A = {
 'sara':  svg('#E9E2D8', '#E8BE98', '<circle cx="80" cy="38" r="15" fill="#2B2118"/>', '<path d="M52 70c0-22 12-34 28-34s28 12 28 34c-6-14-16-20-28-20s-22 6-28 20z" fill="#2B2118"/>', '#5B6472'),
 'tarek': svg('#E4DCD1', '#D9A47A', '', '<path d="M52 68c0-20 12-32 28-32s28 12 28 32c-4-10-12-14-28-14s-24 4-28 14z" fill="#1F1A17"/>', '#475161',
              '<path d="M60 82c2 16 10 22 20 22s18-6 20-22c-6 6-12 8-20 8s-14-2-20-8z" fill="#1F1A17" opacity=".85"/>'),
 'heba':  svg('#EAE3DA', '#F1C9A5', '<path d="M44 100c-4-40 10-66 36-66s40 26 36 66c-8 14-20 22-36 22s-28-8-36-22z" fill="#334155"/>', '<path d="M54 70c0-14 10-24 26-24s26 10 26 24c0 18-12 28-26 28S54 88 54 70z" fill="#F1C9A5"/>', '#5B6472'),
 'mona':  svg('#E1D9CE', '#C98F66', '<path d="M46 110c-8-44 6-76 34-76s42 32 34 76c-6 8-18 8-34 8s-28 0-34-8z" fill="#3B2A20"/>', '<path d="M54 66c4-14 14-22 26-22s22 8 26 22c-8-8-16-10-26-10s-18 2-26 10z" fill="#3B2A20"/>', '#475161'),
}
for k, v in A.items():
    open(os.path.join(OUT, k + '.svg'), 'w').write(v)
print('avatars:', ', '.join(A))
