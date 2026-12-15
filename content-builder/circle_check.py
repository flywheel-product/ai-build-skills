#!/usr/bin/env python3
"""circle_check.py: are the digits centred in the small numbered circles?

    python3 circle_check.py <deckId>              # every slide
    python3 circle_check.py <deckId> 15 16        # slide numbers
    python3 circle_check.py <deckId> ch_intro     # slide ids

Renders each slide's LARGE thumbnail (about 2.2 px per pt), finds every small amber circle (30 to 90 px wide,
round, mostly amber/orange, the placeholder AMBER in slides_lib.py) that holds dark text.
If your accent color is not amber, change the AMBER and DARK pixel tests below to match it, and prints the text's offset from the circle's centre in px.
Anything past 2 px is flagged. Google Slides' default 0.1 in text padding pushes a digit off-centre in any circle
under about 30 pt; the API cannot set padding, so the fix is in the editor (see content-builder.md §7).
Needs Python 3 with Pillow, numpy and scipy, and gws on the PATH."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slides_lib import thumbnail, slide_ids
from PIL import Image
import numpy as np
from scipy import ndimage

AMBER = lambda r, g, b: (r > 200) & (g > 120) & (g < 200) & (b < 120)
DARK = lambda r, g, b: (r < 90) & (g < 110) & (b < 130)


def check(pid, sid, out_dir):
    f = thumbnail(pid, sid, os.path.join(out_dir, sid + '.png'))
    im = np.array(Image.open(f).convert('RGB')).astype(int)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    amber, dark = AMBER(r, g, b), DARK(r, g, b)
    lab, _ = ndimage.label(amber | dark)
    rows = []
    for k, sl in enumerate(ndimage.find_objects(lab), 1):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if not (30 < w < 90 and abs(w - h) < 6):
            continue
        comp = lab[sl] == k
        if amber[sl][comp].mean() < 0.5:
            continue
        d = dark[sl] & comp
        if d.sum() < 20:
            continue
        ys, xs = np.where(d)
        dx = (xs.min() + xs.max()) / 2 - (w - 1) / 2
        dy = (ys.min() + ys.max()) / 2 - (h - 1) / 2
        rows.append((sl[1].start, sl[0].start, dx, dy))
    return rows


if __name__ == '__main__':
    pid = sys.argv[1]
    ids = slide_ids(pid)
    want = sys.argv[2:] or ids
    out = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'circle_check')
    os.makedirs(out, exist_ok=True)
    bad = 0
    for w in want:
        sid = ids[int(w) - 1] if w.isdigit() else w
        rows = check(pid, sid, out)
        if not rows:
            continue
        flags = ['%+.1f,%+.1f%s' % (dx, dy, ' <<' if max(abs(dx), abs(dy)) > 2 else '') for _, _, dx, dy in rows]
        bad += sum(1 for _, _, dx, dy in rows if max(abs(dx), abs(dy)) > 2)
        print('slide %d %s: %s' % (ids.index(sid) + 1, sid, ' | '.join(flags)))
    print('%d circle(s) off-centre by more than 2 px' % bad)
