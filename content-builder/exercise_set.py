#!/usr/bin/env python3
"""exercise_set.py — build a class exercise set in a Google Slides deck from a JSON spec.

    python3 exercise_set.py spec.json

Creates, right after the slide named in `after`:
  1. the exercise slide (dark background, numbered accent circles, "everyone picks a DIFFERENT company" list)
  2. a printable worksheet (white, open answer areas, master footer covered)
  3. an answer key (palette-styled table; small fonts are fine)

Spec (a worked example of the shape):
{
  "deck": "<presentationId>",
  "after": "<objectId of the slide to insert after>",
  "id": "bizmodel",                       # short slug; element ids are derived from it (letters/digits/_ only)
  "title": "Try it: Business model questions",
  "questions": [["Who pays? Who makes the buying decision?", "The user, a business, or someone else?"], ...],
  "companies": ["Duolingo", "TikTok", ...],   # 5 to 10, at least one B2B where the buyer is not the user
  "prompt": "Everyone at the table picks a DIFFERENT company below:",
  "logo_from": "<objectId of a slide that already carries the logo to reuse>",   # optional
  "worksheet": {"title": "Worksheet: Business model questions", "layout": "rows" | "boxes"},
  "key": {"title": "Six companies, six business models", "sub": "One read of each company.",
          "rows": [["Company", "1. ...", ...], ["Duolingo", "...", ...]], "widths": [76, 82, ...], "fs": 7.5},
  "notes": "speaker notes for the answer key"
}
Run from anywhere; it imports slides_lib.py from its own folder. Colors and fonts come from the
placeholder palette at the top of slides_lib.py; set those to your brand first.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slides_lib import *  # noqa


def blank_layout_for(deck, after_id):
    """The BLANK layout of the master that `after_id` uses (a slide must be created with a layout of its own master)."""
    slide = next(s for s in deck['slides'] if s['objectId'] == after_id)
    lay = next(l for l in deck['layouts'] if l['objectId'] == slide['slideProperties']['layoutObjectId'])
    master = lay['layoutProperties']['masterObjectId']
    for l in deck['layouts']:
        if l['layoutProperties']['masterObjectId'] == master and (l['layoutProperties'].get('name') or '').startswith('BLANK'):
            return l['objectId']
    for l in deck['layouts']:
        if l['layoutProperties']['masterObjectId'] == master and 'blank' in (l['layoutProperties'].get('displayName') or '').lower():
            return l['objectId']
    raise SystemExit('no blank layout on that master; pass one explicitly')


def main(spec):
    pid, after, slug = spec['deck'], spec['after'], spec['id']
    deck = get_deck(pid)
    layout = spec.get('layout') or blank_layout_for(deck, after)
    ex, ws, key = f'ch_{slug}_ex', f'ch_{slug}_ws', f'ch_{slug}_key'
    ids = slide_ids(pid)
    for s in (ex, ws, key):
        if s in ids:
            batch(pid, [{'deleteObject': {'objectId': s}}], f'remove old {s}')
    # 1. create the three slides in order after `after`
    reqs = []
    for k, s in enumerate((ex, ws, key)):
        reqs.append({'createSlide': {'objectId': s, 'insertionIndex': ids.index(after) + 1 + k, 'slideLayoutReference': {'layoutId': layout}}})
    batch(pid, reqs, 'create slides')

    # 2. exercise slide
    b = Builder(ex, ex)
    b.bg(NAVY)
    b.box(43, 27, 470, 49, [R(spec['title'], 26, True, WHITE)])
    if spec.get('logo_from'):
        img = next((e for e in get_page(pid, spec['logo_from'])['pageElements'] if 'image' in e), None)
        if img:
            b.reqs.append({'createImage': {'objectId': ex + '_logo', 'url': img['image']['contentUrl'], 'elementProperties': {
                'pageObjectId': ex, 'size': img['size'], 'transform': img['transform']}}})
    qs = spec['questions']
    pitch = min(59.5, 300 / max(len(qs), 1))
    for i, (q, h) in enumerate(qs):
        y = 94 + i * pitch
        b.box(43, y, 38, 38, kind='ELLIPSE', fill=AMBER)
        b.box(43, y, 38, 38, [R(str(i + 1), 17, True, NAVY)], align='CENTER')
        b.box(97, y - 5, 360, 51, [R(q, 15, True, WHITE), R(h, 12, False, SOFT)])
    cos = spec.get('companies', [])
    if cos:
        oid = b.box(467, 60, 236, 30 + 20 * len(cos), [R(spec.get('prompt', 'Everyone at the table picks a DIFFERENT company below:'), 13, False, AMBER)]
                    + [R(c, 15, True, WHITE) for c in cos], valign='TOP', bullets=True)
        # the prompt line should not carry a bullet
        b.reqs.append({'deleteParagraphBullets': {'objectId': oid, 'textRange': {'type': 'FIXED_RANGE', 'startIndex': 0, 'endIndex': 1}}})
    batch(pid, b.reqs, 'exercise slide')

    # 3. worksheet
    w = spec.get('worksheet', {})
    s = Sheet(ws)
    s.header(w.get('title', 'Worksheet: ' + spec['title'].replace('Try it: ', '')), cos)
    if w.get('layout', 'rows' if len(qs) > 2 else 'boxes') == 'boxes':
        n = len(qs)
        bw = (648 - 12 * (n - 1)) / n
        for i, (q, h) in enumerate(qs):
            s.answer_box(36 + i * (bw + 12), 84, bw, 290, f'{i + 1}. {q}', h)
    else:
        s.question_rows(qs, y0=96, pitch=min(54, 280 / len(qs)))
    batch(pid, s.reqs, 'worksheet')

    # 4. answer key
    k = spec.get('key')
    if k:
        b = Builder(key, key)
        y = b.title(k['title'], sub=k.get('sub'))
        rows = k['rows']
        widths = k.get('widths') or [662 // len(rows[0])] * len(rows[0])
        b.table(rows, y=y - 6, widths=widths, row_h=k.get('row_h', 40), fs=k.get('fs', 7.5))
        batch(pid, b.reqs, 'answer key')
        if spec.get('notes'):
            set_notes(pid, key, spec['notes'])

    ids = slide_ids(pid)
    print('slides:', {s: ids.index(s) + 1 for s in (ex, ws, key)})
    for s in (ex, ws, key):
        thumbnail(pid, s, f'{s}.png')
        print('rendered', f'{s}.png')


if __name__ == '__main__':
    main(json.load(open(sys.argv[1])))
