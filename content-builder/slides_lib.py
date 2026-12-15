#!/usr/bin/env python3
"""slides_lib.py — helpers for editing Google Slides decks through the `gws` CLI.

Ships with the content-builder skill. Import it from a script, or use the CLI:

    python3 slides_lib.py summarize <presentationId>          # every slide: elements, text, fonts, colors
    python3 slides_lib.py summarize <presentationId> 12       # one slide (1-based)
    python3 slides_lib.py render <presentationId> [out_dir]   # thumbnails + contact sheets (6 per sheet)
    python3 slides_lib.py render <presentationId> out 12      # one slide
    python3 slides_lib.py ids <presentationId>                # slide number → objectId

Requires: `gws` (Google Workspace CLI) authenticated as the deck owner, Python 3, Pillow for render.
Coordinates are in points on a 720x405 (16:9) slide unless the deck says otherwise.
"""
import json, subprocess, sys, re, os

E = 12700  # EMU per point

# PLACEHOLDER PALETTE AND FONTS: swap these for your own brand guide's values.
# The names describe a role/hue (dark primary, mid accent, light tint, warm highlight...), not a required color.
NAVY, TEAL, LTEAL, ICE, AMBER, CORAL, WHITE = '#1F3A5F', '#2A7F8F', '#5BB8C9', '#DCEFF3', '#F2A541', '#E8684A', '#FFFFFF'
ELEV, PALE, GREY, SOFT, AMBER_TINT = '#2B4C75', '#F2F8FA', '#8C969B', '#C9D6E8', '#FCEBD5'
HEAD_FONT, BODY_FONT = 'Montserrat', 'Open Sans'  # heading and body fonts (any Google Font works)

BASE = 3000000  # EMU: the base width/height Slides gives every shape created through the API


# ---------- gws plumbing ----------

def gws(*args):
    """Run a gws command and return the parsed JSON (gws prints a keyring line before the JSON)."""
    r = subprocess.run(["gws", *args], capture_output=True, text=True)
    o = r.stdout
    try:
        return json.loads(o[o.index('{'):])
    except Exception:
        print(o[:1500], r.stderr[:1500])
        sys.exit(1)


def get_deck(pid, fields=None):
    p = {"presentationId": pid}
    if fields:
        p["fields"] = fields
    return gws("slides", "presentations", "get", "--params", json.dumps(p))


def get_page(pid, page_id):
    return gws("slides", "presentations", "pages", "get", "--params",
               json.dumps({"presentationId": pid, "pageObjectId": page_id}))


def slide_ids(pid):
    return [s['objectId'] for s in get_deck(pid, "slides.objectId")['slides']]


def batch(pid, reqs, label="batch"):
    """Send a batchUpdate. On error, print the failing request and exit (batches are atomic)."""
    if not reqs:
        return {}
    res = gws("slides", "presentations", "batchUpdate", "--params",
              json.dumps({"presentationId": pid}), "--json", json.dumps({'requests': reqs}))
    if 'error' in res:
        print(label, json.dumps(res['error'])[:1200])
        m = re.search(r'requests\[(\d+)\]', json.dumps(res['error']))
        if m:
            print(json.dumps(reqs[int(m.group(1))])[:600])
        sys.exit(1)
    print(label, 'ok', len(reqs))
    return res


# ---------- small builders ----------

def rgb(h):
    return {'rgbColor': {'red': int(h[1:3], 16) / 255, 'green': int(h[3:5], 16) / 255, 'blue': int(h[5:7], 16) / 255}}


def pt(v):
    return {'magnitude': v, 'unit': 'PT'}


def hexof(c):
    """Color of a solidFill / opaqueColor dict as '#RRGGBB', a theme color name, or None."""
    c = (c or {}).get('color', c or {})
    if 'themeColor' in c:
        return c['themeColor']
    r = c.get('rgbColor')
    return None if r is None else '#%02X%02X%02X' % tuple(round(r.get(k, 0) * 255) for k in ('red', 'green', 'blue'))


def text_of(el):
    return ''.join(te['textRun']['content'] for te in el.get('shape', {}).get('text', {}).get('textElements', []) if 'textRun' in te)


def R(text, size=12, heading=False, color=NAVY, italic=False, link=None, font=None, bold=False):
    """A text run spec for `Builder.box`. heading=True sets HEAD_FONT, otherwise BODY_FONT. Both are REGULAR
    weight (400): bold is never the default on slides. Only slide titles are bold (Builder.title does
    that); pass bold=True otherwise only for a word the prompter wants emphasized."""
    return dict(text=text, size=size, bold=bold, color=color, italic=italic, link=link,
                font=font or (HEAD_FONT if heading else BODY_FONT))


class Builder:
    """Collects batchUpdate requests for one slide. Every created element gets an id `<prefix>_<n>`."""

    def __init__(self, sid, prefix='ch'):
        self.sid, self.prefix, self.reqs, self.n = sid, prefix, [], 0

    def nid(self):
        self.n += 1
        return f'{self.prefix}_{self.n}'

    def text_style(self, oid, s, e, run, cell=None):
        st = {'weightedFontFamily': {'fontFamily': run['font'], 'weight': 700 if run['bold'] else 400},
              'bold': run['bold'], 'italic': run['italic'], 'fontSize': pt(run['size'])}
        f = 'weightedFontFamily,bold,italic,fontSize'
        if run.get('link'):
            st['link'] = {'url': run['link']}
            f += ',link'
        r = {'objectId': oid, 'textRange': {'type': 'FIXED_RANGE', 'startIndex': s, 'endIndex': e}, 'style': st, 'fields': f}
        if cell:
            r['cellLocation'] = cell
        self.reqs.append({'updateTextStyle': r})
        # color and underline go second so a link's defaults do not override them
        r2 = {'objectId': oid, 'textRange': {'type': 'FIXED_RANGE', 'startIndex': s, 'endIndex': e},
              'style': {'foregroundColor': {'opaqueColor': rgb(run['color'])}, 'underline': bool(run.get('link'))},
              'fields': 'foregroundColor,underline'}
        if cell:
            r2['cellLocation'] = cell
        self.reqs.append({'updateTextStyle': r2})

    def set_text(self, oid, paras, align='START', space=0, line=100, indent=0, bullets=False, replace=False, valign=None):
        """paras: list of runs or list of lists of runs (one list per paragraph)."""
        paras = [[p] if isinstance(p, dict) else p for p in paras]
        txt = '\n'.join(''.join(r['text'] for r in p) for p in paras)
        if replace:
            self.reqs.append({'deleteText': {'objectId': oid, 'textRange': {'type': 'ALL'}}})
        self.reqs.append({'insertText': {'objectId': oid, 'text': txt, 'insertionIndex': 0}})
        i = 0
        for p in paras:
            for r in p:
                if r['text']:
                    self.text_style(oid, i, i + len(r['text']), r)
                i += len(r['text'])
            i += 1
        ps = {'alignment': align, 'spaceAbove': pt(space), 'lineSpacing': line, 'spacingMode': 'NEVER_COLLAPSE'}
        if indent:
            ps.update(indentStart=pt(indent), indentEnd=pt(indent), indentFirstLine=pt(indent))
        self.reqs.append({'updateParagraphStyle': {'objectId': oid, 'textRange': {'type': 'ALL'}, 'style': ps, 'fields': ','.join(ps)}})
        if bullets:
            self.reqs.append({'createParagraphBullets': {'objectId': oid, 'textRange': {'type': 'ALL'}, 'bulletPreset': 'BULLET_DISC_CIRCLE_SQUARE'}})
            # bullets reset spacing, so apply it again
            self.reqs.append({'updateParagraphStyle': {'objectId': oid, 'textRange': {'type': 'ALL'},
                              'style': {'spaceAbove': pt(space), 'spaceBelow': pt(0), 'lineSpacing': line, 'spacingMode': 'NEVER_COLLAPSE'},
                              'fields': 'spaceAbove,spaceBelow,lineSpacing,spacingMode'}})
        if valign:
            self.reqs.append({'updateShapeProperties': {'objectId': oid, 'shapeProperties': {'contentAlignment': valign}, 'fields': 'contentAlignment'}})

    def box(self, x, y, w, h, paras=None, kind='TEXT_BOX', fill=None, alpha=None, outline=None, ow=1,
            valign='MIDDLE', align='START', space=0, indent=0, bullets=False, rot=False):
        """Create a shape (default a text box) at x,y with size w,h in points. Big round rectangles become
        rectangles: Slides scales the corner radius with the shape, and large ones look bubbly.
        rot=True rotates the box -90 degrees (reads bottom to top) for a vertical axis label."""
        oid = self.nid()
        if kind == 'ROUND_RECTANGLE' and min(w, h) > 130:
            kind = 'RECTANGLE'
        tr = {'scaleX': 1, 'scaleY': 1, 'translateX': x, 'translateY': y, 'unit': 'PT'}
        if rot:
            tr = {'scaleX': 0, 'scaleY': 0, 'shearX': 1, 'shearY': -1, 'translateX': x, 'translateY': y + w, 'unit': 'PT'}
        self.reqs.append({'createShape': {'objectId': oid, 'shapeType': kind, 'elementProperties': {
            'pageObjectId': self.sid, 'size': {'width': pt(w), 'height': pt(h)}, 'transform': tr}}})
        sp = {'contentAlignment': valign}
        f = ['contentAlignment']
        if outline:
            sp['outline'] = {'outlineFill': {'solidFill': {'color': rgb(outline)}}, 'weight': pt(ow)}
            f += ['outline.outlineFill.solidFill.color', 'outline.weight']
        else:
            sp['outline'] = {'propertyState': 'NOT_RENDERED'}
            f.append('outline.propertyState')
        if fill:
            sp['shapeBackgroundFill'] = {'solidFill': {'color': rgb(fill), 'alpha': 1 if alpha is None else alpha}}
            f += ['shapeBackgroundFill.solidFill.color', 'shapeBackgroundFill.solidFill.alpha']
        elif kind != 'TEXT_BOX':
            sp['shapeBackgroundFill'] = {'propertyState': 'NOT_RENDERED'}
            f.append('shapeBackgroundFill.propertyState')
        self.reqs.append({'updateShapeProperties': {'objectId': oid, 'shapeProperties': sp, 'fields': ','.join(f)}})
        if paras:
            self.set_text(oid, paras, align=align, space=space, indent=indent, bullets=bullets)
        return oid

    def line(self, x, y, w, h, color=NAVY, weight=1.5, start='NONE', end='NONE', dash='SOLID'):
        """A straight line from (x,y) to (x+w,y+h). Arrows: 'FILL_ARROW'. Either w or h may be 0."""
        oid = self.nid()
        self.reqs.append({'createLine': {'objectId': oid, 'lineCategory': 'STRAIGHT', 'elementProperties': {
            'pageObjectId': self.sid, 'size': {'width': pt(w), 'height': pt(h)},
            'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': x, 'translateY': y, 'unit': 'PT'}}}})
        self.reqs.append({'updateLineProperties': {'objectId': oid, 'lineProperties': {
            'lineFill': {'solidFill': {'color': rgb(color)}}, 'weight': pt(weight), 'startArrow': start, 'endArrow': end, 'dashStyle': dash},
            'fields': 'lineFill.solidFill.color,weight,startArrow,endArrow,dashStyle'}})
        return oid

    def bg(self, color):
        self.reqs.append({'updatePageProperties': {'objectId': self.sid, 'pageProperties': {
            'pageBackgroundFill': {'solidFill': {'color': rgb(color)}}}, 'fields': 'pageBackgroundFill.solidFill.color'}})

    def place(self, el, x, y, w, h):
        """Move and resize an EXISTING element (dict from get_page). Scale is relative to its raw size."""
        w0 = el['size']['width']['magnitude']
        h0 = el['size']['height']['magnitude']
        self.reqs.append({'updatePageElementTransform': {'objectId': el['objectId'], 'applyMode': 'ABSOLUTE', 'transform': {
            'scaleX': w * E / w0, 'scaleY': h * E / h0, 'translateX': x * E, 'translateY': y * E, 'unit': 'EMU'}}})

    def delete(self, oid):
        self.reqs.append({'deleteObject': {'objectId': oid}})

    # ----- composite pieces for teaching decks -----

    def title(self, text, el=None, color=NAVY, size=24, sub=None, sub_color=NAVY, bar=True):
        """Standard content-slide title: HEAD_FONT bold (the one bold text on a slide) at (29,16) 662x40, amber bar under it, optional subtitle.
        Pass the existing TITLE placeholder element to restyle it in place (keeps the slide's outline entry)."""
        h = 40
        if el:
            self.place(el, 29, 16, 662, h)
            oid = el['objectId']
            self.reqs.append({'updateShapeProperties': {'objectId': oid, 'shapeProperties': {
                'contentAlignment': 'MIDDLE', 'autofit': {'autofitType': 'NONE'}}, 'fields': 'contentAlignment,autofit.autofitType'}})
            self.set_text(oid, [R(text, size, True, color, bold=True)], replace=True)
        else:
            self.box(29, 16, 662, h, [R(text, size, True, color, bold=True)])
        if bar:
            self.box(36, 16 + h + 4, 48, 4, kind='RECTANGLE', fill=AMBER)
        y = 16 + h + 14
        if sub:
            self.box(29, y, 662, 34, [R(sub, 12, False, sub_color)], valign='TOP')
            y += 38
        return y

    def card(self, x, y, w, h, head, help=None, fill=ICE, head_size=12, text_color=NAVY):
        """A filled card with a HEAD_FONT (regular weight) heading and optional helper line, text inside the shape."""
        paras = [R(head, head_size, True, text_color)]
        if help:
            paras.append(R(help, 10, False, text_color))
        return self.box(x, y, w, h, paras, kind='ROUND_RECTANGLE', fill=fill, indent=8, space=2)

    def table(self, rows, x=29, y=98, widths=None, header_h=26, row_h=40, fs=7.5, label_col=True, oid=None):
        """A palette-styled table: dark header, ice first column, alternating pale rows, white borders.
        rows: list of lists of strings, first row is the header. Small fonts are fine for answer keys."""
        T = oid or self.nid()
        widths = widths or [662 // len(rows[0])] * len(rows[0])
        self.reqs.append({'createTable': {'objectId': T, 'rows': len(rows), 'columns': len(widths), 'elementProperties': {
            'pageObjectId': self.sid, 'size': {'width': pt(sum(widths)), 'height': pt(header_h + row_h * (len(rows) - 1))},
            'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': x, 'translateY': y, 'unit': 'PT'}}}})
        for c, w in enumerate(widths):
            self.reqs.append({'updateTableColumnProperties': {'objectId': T, 'columnIndices': [c], 'tableColumnProperties': {'columnWidth': pt(w)}, 'fields': 'columnWidth'}})
        self.reqs.append({'updateTableRowProperties': {'objectId': T, 'rowIndices': [0], 'tableRowProperties': {'minRowHeight': pt(header_h)}, 'fields': 'minRowHeight'}})
        self.reqs.append({'updateTableRowProperties': {'objectId': T, 'rowIndices': list(range(1, len(rows))), 'tableRowProperties': {'minRowHeight': pt(row_h)}, 'fields': 'minRowHeight'}})
        for r, row in enumerate(rows):
            for c, t in enumerate(row):
                loc = {'rowIndex': r, 'columnIndex': c}
                hd, lab = r == 0, (c == 0 and label_col)
                fill = NAVY if hd else (ICE if lab else (PALE if r % 2 == 0 else WHITE))
                self.reqs.append({'updateTableCellProperties': {'objectId': T, 'tableRange': {'location': loc, 'rowSpan': 1, 'columnSpan': 1},
                                  'tableCellProperties': {'tableCellBackgroundFill': {'solidFill': {'color': rgb(fill)}}, 'contentAlignment': 'MIDDLE'},
                                  'fields': 'tableCellBackgroundFill.solidFill.color,contentAlignment'}})
                if t:
                    self.reqs.append({'insertText': {'objectId': T, 'cellLocation': loc, 'text': t, 'insertionIndex': 0}})
                    head = hd or lab  # header row and label column: HEAD_FONT, regular weight (no bold by default)
                    self.reqs.append({'updateTextStyle': {'objectId': T, 'cellLocation': loc, 'textRange': {'type': 'ALL'}, 'style': {
                        'weightedFontFamily': {'fontFamily': HEAD_FONT if head else BODY_FONT, 'weight': 400}, 'bold': False,
                        'fontSize': pt(fs + 0.5 if head else fs), 'foregroundColor': {'opaqueColor': rgb(WHITE if hd else NAVY)}},
                        'fields': 'weightedFontFamily,bold,fontSize,foregroundColor'}})
                    self.reqs.append({'updateParagraphStyle': {'objectId': T, 'cellLocation': loc, 'textRange': {'type': 'ALL'}, 'style': {'lineSpacing': 95}, 'fields': 'lineSpacing'}})
        self.reqs.append({'updateTableBorderProperties': {'objectId': T, 'borderPosition': 'ALL', 'tableBorderProperties': {
            'tableBorderFill': {'solidFill': {'color': rgb(WHITE)}}, 'weight': pt(1.5), 'dashStyle': 'SOLID'},
            'fields': 'tableBorderFill.solidFill.color,weight,dashStyle'}})
        return T


# ---------- slide-level operations ----------

def clear_slide(b, page, keep_title=True, keep_kinds=()):
    """Delete every element on a page except the TITLE placeholder and any kinds listed (e.g. 'table','image').
    Returns (title_element_or_None, kept_elements)."""
    title, kept = None, []
    for el in page.get('pageElements', []):
        if keep_title and el.get('shape', {}).get('placeholder', {}).get('type') in ('TITLE', 'CENTERED_TITLE'):
            title = el
        elif any(k in el for k in keep_kinds):
            kept.append(el)
        else:
            b.delete(el['objectId'])
    return title, kept


def new_slide(pid, sid, layout_id, after_id=None):
    """Create a blank slide with the given layout and (optionally) move it right after another slide.
    Returns the requests; run them first in their own batch, then build content in a second batch."""
    reqs = [{'createSlide': {'objectId': sid, 'slideLayoutReference': {'layoutId': layout_id}}}]
    if after_id:
        ids = slide_ids(pid)
        reqs.append({'updateSlidesPosition': {'slideObjectIds': [sid], 'insertionIndex': ids.index(after_id) + 1}})
    return reqs


def clone_title_slide(pid, src_id, new_id, keep_ids, after_id=None):
    """Duplicate a slide that has a good title/bar/subtitle, keep only the elements in keep_ids
    (a dict old_id -> suffix), delete the rest. Returns requests. Element ids become f'{new_id}_{suffix}'."""
    page = get_page(pid, src_id)
    m = {src_id: new_id}
    for i, el in enumerate(page['pageElements']):
        m[el['objectId']] = f"{new_id}_{keep_ids.get(el['objectId'], 'x%d' % i)}"
    reqs = [{'duplicateObject': {'objectId': src_id, 'objectIds': m}}]
    for old, new in m.items():
        if old != src_id and old not in keep_ids:
            reqs.append({'deleteObject': {'objectId': new}})
    if after_id:
        ids = slide_ids(pid)
        reqs.append({'updateSlidesPosition': {'slideObjectIds': [new_id], 'insertionIndex': ids.index(after_id) + 1}})
    return reqs


def set_notes(pid, sid, text, append=False):
    """Write speaker notes on a slide (replaces unless append=True)."""
    p = get_page(pid, sid)
    nid = p['slideProperties']['notesPage']['notesProperties']['speakerNotesObjectId']
    old = ''.join(te['textRun']['content'] for e in p['slideProperties']['notesPage']['pageElements'] if e['objectId'] == nid
                  for te in e.get('shape', {}).get('text', {}).get('textElements', []) if 'textRun' in te)
    reqs = []
    if old.strip() and not append:
        reqs.append({'deleteText': {'objectId': nid, 'textRange': {'type': 'ALL'}}})
        old = ''
    idx = max(len(old) - 1, 0) if old else 0
    reqs.append({'insertText': {'objectId': nid, 'text': ('\n\n' if old.strip() else '') + text, 'insertionIndex': idx}})
    return batch(pid, reqs, 'notes')


# ---------- worksheets (print) ----------

class Sheet(Builder):
    """A printable worksheet: white background, thin outlines, master footer covered, no fills that eat ink.
    Build it on a slide created from a BLANK layout of the deck's master."""

    def __init__(self, sid, prefix=None, footer_y=382):
        super().__init__(sid, prefix or sid)
        self.bg(WHITE)
        self.box(0, 0, 720, 6, kind='RECTANGLE', fill=WHITE)              # covers a master's top rule
        self.box(0, footer_y, 720, 405 - footer_y, kind='RECTANGLE', fill=WHITE)  # covers a master's footer band

    def header(self, title, companies=(), label='Circle your company:', fs=8.5):
        # Every worksheet title starts with "Worksheet:" so the prompter can search a deck for them.
        if not title.startswith('Worksheet:'):
            title = 'Worksheet: ' + title
        self.box(29, 14, 440, 30, [R(title, 19, True, bold=True)])   # titles are the one bold text
        self.line(36, 46, 648, 0, NAVY, 1.5)
        self.box(472, 14, 40, 30, [R('Name', 9, True)])
        self.line(506, 38, 178, 0, GREY, 0.75)
        if companies:
            self.box(29, 52, 110, 22, [R(label, 9, True)])
            x = 138
            for c in companies:
                w = max(52, len(c) * 4.8 + 18)
                self.box(x, 55, w, 16, [R(c, fs, False)], kind='ROUND_RECTANGLE', outline=GREY, ow=0.75, align='CENTER')
                x += w + 5
            if x > 690:
                print(f'warning: company chips run to x={x:.0f}pt; shorten names or drop one')
        return 84 if companies else 60

    def answer_box(self, x, y, w, h, head, help=None):
        """An open box (no writing lines: the prompter found lines inside boxes too busy)."""
        self.box(x, y, w, h, kind='RECTANGLE', outline=NAVY, ow=1)
        paras = [R(head, 11.5, True)] + ([R(help, 9, False)] if help else [])
        self.box(x + 6, y + 4, w - 12, 40, paras, valign='TOP')

    def question_rows(self, questions, y0=96, pitch=54, x=36, w=648):
        """Rows of numbered questions with dividers and open space to the right of each."""
        for i, (q, h) in enumerate(questions):
            y = y0 + i * pitch
            self.line(x, y, w, 0, NAVY, 0.75)
            self.box(x - 7, y + 3, 250, pitch - 4, [R(f'{i + 1}. {q}', 10.5, True), R(h, 8.5, False)], valign='TOP')
        self.line(x, y0 + len(questions) * pitch, w, 0, NAVY, 0.75)


# ---------- reading and rendering ----------

def summarize(pid, only=None):
    """Print each slide's elements: kind, geometry, text with font/size/color. `only` is a 1-based slide number."""
    d = get_deck(pid)
    lay = {l['objectId']: l['layoutProperties'].get('displayName') for l in d.get('layouts', [])}
    print(d.get('title'), d['pageSize'], len(d['slides']), 'masters', [m['masterProperties'].get('displayName') for m in d.get('masters', [])])

    def walk(el, ind=1):
        t = el.get('transform', {}); s = el.get('size', {})
        w = s.get('width', {}).get('magnitude', 0) * t.get('scaleX', 1) / E
        h = s.get('height', {}).get('magnitude', 0) * t.get('scaleY', 1) / E
        x = t.get('translateX', 0) / E; y = t.get('translateY', 0) / E
        kind = [k for k in ('shape', 'table', 'image', 'line', 'elementGroup', 'sheetsChart', 'video', 'wordArt') if k in el][0]
        pre = '  ' * ind + f"{el['objectId']} {kind} x={x:.0f} y={y:.0f} w={w:.0f} h={h:.0f}"
        if kind == 'shape':
            sh = el['shape']; sp = sh.get('shapeProperties', {}); bf = sp.get('shapeBackgroundFill', {})
            print(pre, sh.get('shapeType'), 'ph=' + str(sh.get('placeholder', {}).get('type')), 'fill', hexof(bf.get('solidFill')), bf.get('propertyState'))
            for te in sh.get('text', {}).get('textElements', []):
                if 'paragraphMarker' in te and 'bullet' in te['paragraphMarker']:
                    print('  ' * ind + '   (bullet)')
                if 'textRun' in te and te['textRun']['content'].strip():
                    st = te['textRun']['style']
                    print('  ' * ind + '   T', repr(te['textRun']['content'][:120]), st.get('fontFamily'), st.get('fontSize', {}).get('magnitude'),
                          'b' if st.get('bold') else '', 'i' if st.get('italic') else '', hexof(st.get('foregroundColor', {}).get('opaqueColor')),
                          'LINK' if st.get('link') else '')
        elif kind == 'table':
            tb = el['table']
            print(pre, tb['rows'], 'x', tb['columns'], 'cols', [round(c['columnWidth']['magnitude'] / E) for c in tb['tableColumns']])
            for row in tb['tableRows']:
                print('  ' * ind + '   ', ' | '.join(''.join(te['textRun']['content'] for te in c.get('text', {}).get('textElements', []) if 'textRun' in te).strip() for c in row['tableCells'])[:300])
        elif kind == 'elementGroup':
            print(pre)
            for c in el['elementGroup']['children']:
                walk(c, ind + 1)
        else:
            print(pre, json.dumps(el[kind])[:120])

    for i, s in enumerate(d['slides']):
        if only and i + 1 != only:
            continue
        bg = s['pageProperties'].get('pageBackgroundFill', {})
        print(f"\n== slide {i + 1} {s['objectId']} layout={lay.get(s['slideProperties'].get('layoutObjectId'))} bg={hexof(bg.get('solidFill'))} {bg.get('propertyState')}")
        for el in s.get('pageElements', []):
            walk(el)
        for el in s['slideProperties'].get('notesPage', {}).get('pageElements', []):
            tx = text_of(el).strip()
            if tx:
                print('  NOTES:', repr(tx[:400]))


def thumbnail(pid, page_id, out):
    """Download one slide's LARGE thumbnail to `out` (png)."""
    r = gws("slides", "presentations", "pages", "getThumbnail", "--params",
            json.dumps({"presentationId": pid, "pageObjectId": page_id, "thumbnailProperties.thumbnailSize": "LARGE"}))
    subprocess.run(["curl", "-s", "-o", out, r['contentUrl']], check=True)
    return out


def render(pid, out_dir='render', only=None):
    """Thumbnails for every slide (or one), plus contact sheets of six. Look at them before saying a change is done."""
    os.makedirs(out_dir, exist_ok=True)
    ids = slide_ids(pid)
    todo = [(only, ids[only - 1])] if only else list(enumerate(ids, 1))
    files = []
    for n, sid in todo:
        f = os.path.join(out_dir, f'slide{n:03d}.png')
        thumbnail(pid, sid, f)
        files.append((n, f))
        print('rendered', n, sid)
    if only:
        return files
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print('Pillow not installed; skipping contact sheets')
        return files
    for k in range(0, len(files), 6):
        chunk = files[k:k + 6]
        s = Image.new('RGB', (1600, 450 * 3), 'grey')
        for j, (n, f) in enumerate(chunk):
            im = Image.open(f).convert('RGB').resize((800, 450))
            ImageDraw.Draw(im).text((4, 4), str(n), fill='red')
            s.paste(im, ((j % 2) * 800, (j // 2) * 450))
        out = os.path.join(out_dir, f'sheet{k // 6 + 1:02d}.png')
        s.save(out)
        print('sheet', out)
    return files


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('summarize', 'render', 'ids'):
        print(__doc__)
        sys.exit(0)
    if a[0] == 'summarize':
        summarize(a[1], int(a[2]) if len(a) > 2 else None)
    elif a[0] == 'render':
        render(a[1], a[2] if len(a) > 2 else 'render', int(a[3]) if len(a) > 3 else None)
    else:
        for i, s in enumerate(slide_ids(a[1]), 1):
            print(i, s)
