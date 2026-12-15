#!/usr/bin/env python3
"""lucid_drawio.py: write an exercise frame as a compressed draw.io file, for import into Lucidspark.

    SCALE=2.4 python3 lucid_drawio.py        # writes exercise_frame.drawio in the current folder

Example content: an assumptions-mapping frame (important/unimportant x known/unknown, with
desirable/viable/feasible note banks). Keep the helpers (rect, text, sticky, arrow) and replace the
section marked EXAMPLE CONTENT with your own frame. Colors are a placeholder palette; swap them for
your brand. See content-builder.md section 8 for the import steps.
"""
import base64, os, zlib
from xml.sax.saxutils import escape

# PLACEHOLDER PALETTE: swap for your brand's colors.
NAVY, ICE, PALE, TEAL, AMBER, LT, TINT, YEL = '#1F3A5F', '#DCEFF3', '#F2F8FA', '#2A7F8F', '#F2A541', '#5BB8C9', '#FCEBD5', '#FFE58A'
cells, n = [], [1]
S = float(os.environ.get('SCALE', '1'))


def nid():
    n[0] += 1
    return 'c%d' % n[0]


def rect(x, y, w, h, fill=PALE, stroke='none', sw=2, text='', size=24, color=NAVY, align='center', valign='middle', rounded=0, bold=False):
    st = f'rounded={rounded};whiteSpace=wrap;html=1;shadow=0;fillColor={fill};strokeColor={stroke};strokeWidth={sw*S:.0f};fontColor={color};fontSize={size*S:.0f};align={align};verticalAlign={valign};spacing=12;'
    if bold:
        st += 'fontStyle=1;'
    cells.append(f'<mxCell id="{nid()}" value="{escape(text, {chr(34): "&quot;"})}" style="{st}" vertex="1" parent="1"><mxGeometry x="{int(x*S)}" y="{int(y*S)}" width="{int(w*S)}" height="{int(h*S)}" as="geometry"/></mxCell>')


def text(t, x, y, w, size, align='left', bold=False, h=None):
    st = f'text;html=1;whiteSpace=wrap;fontColor={NAVY};fontSize={size*S:.0f};align={align};verticalAlign=top;strokeColor=none;fillColor=none;'
    if bold:
        st += 'fontStyle=1;'
    cells.append(f'<mxCell id="{nid()}" value="{escape(t, {chr(34): "&quot;"})}" style="{st}" vertex="1" parent="1"><mxGeometry x="{int(x*S)}" y="{int(y*S)}" width="{int(w*S)}" height="{int((h or size * 1.6)*S)}" as="geometry"/></mxCell>')


def sticky(x, y, w, fill):
    h = round(w * 0.65)
    rect(x, y, w, h, fill=fill, stroke='none', size=18)


def arrow(x1, y1, x2, y2):
    st = f'endArrow=block;endFill=1;endSize={12*S:.0f};strokeColor={NAVY};strokeWidth={8*S:.0f};html=1;'
    cells.append(f'<mxCell id="{nid()}" style="{st}" edge="1" parent="1"><mxGeometry relative="1" as="geometry"><mxPoint x="{int(x1*S)}" y="{int(y1*S)}" as="sourcePoint"/><mxPoint x="{int(x2*S)}" y="{int(y2*S)}" as="targetPoint"/></mxGeometry></mxCell>')


# ---------- EXAMPLE CONTENT: replace from here to the end marker with your own frame ----------
# frame
rect(0, 0, 2600, 1500, fill='#ffffff', stroke='#D5DDE0', sw=2)
text('Exercise: Assumptions mapping', 0, -50, 1200, 26, bold=True)
text('Assumptions mapping for your product', 60, 60, 1900, 44, bold=True)
text('Do this for your product. Copy this frame for your team. Write one assumption per note, as specific as you can, then drag every note onto the map. Argue about where each one goes: the conversation is the point.', 60, 150, 2050, 22, h=70)

# the map
gx, gy, gw, gh = 380, 300, 1180, 980
for qx, qy in ((0, 0), (1, 0), (0, 1), (1, 1)):
    rect(gx + qx * (gw / 2 + 5), gy + qy * (gh / 2 + 5), gw / 2 - 5, gh / 2 - 5, fill=TINT if (qx, qy) == (1, 0) else PALE)
for head, body, qx, qy in (('Important and known', 'Check against your plan', 0, 0), ('Important and unknown', 'Test these first', 1, 0), ('Unimportant and known', 'Defer', 0, 1), ('Unimportant and unknown', 'Explore later', 1, 1)):
    text(f'<b>{head}</b>: {body}', gx + qx * (gw / 2 + 5) + 25, gy + qy * (gh / 2 + 5) + 20, gw / 2 - 60, 20)
arrow(335, gy + gh, 335, gy)
arrow(gx, gy + gh + 45, gx + gw, gy + gh + 45)
text('Important', 140, gy + 10, 160, 22, align='right')
text('Unimportant', 140, gy + gh - 30, 160, 22, align='right')
text('Known', gx, gy + gh + 80, 140, 22)
text('Unknown', gx + gw - 140, gy + gh + 80, 140, 22, align='right')
rect(40, gy + gh / 2 - 60, 250, 120, fill=ICE, text='How much does it matter if we are wrong?', size=20, bold=True)
rect(gx + gw / 2 - 330, gy + gh + 80, 660, 70, fill=ICE, text='How sure are we?', size=20, bold=True)

# the notes card
rect(1640, 300, 900, 840, fill=PALE, stroke=NAVY)
text('Write these, then drag them onto the map', 1670, 335, 840, 26, bold=True)
text('One assumption per note. Copy a note if you need more.', 1670, 395, 840, 18)
lenses = [('Desirable', 'Do they want this?', AMBER, NAVY, '#FFB366'), ('Viable', 'Should we do this?', LT, NAVY, '#C8E6A0'), ('Feasible', 'Can we do this?', NAVY, '#ffffff', '#A9C9F5'), ('Other', 'What else sinks it?', YEL, NAVY, '#FFF59D')]
for i, (name, q, fill, fg, sfill) in enumerate(lenses):
    x = 1670 + i * 212
    rect(x, 455, 200, 70, fill=fill, text=f'<b>{name}</b><br>{q}', size=15, color=fg)
    for j in range(4):
        sticky(x, 545 + j * 148, 200, sfill)

# test first
rect(1640, 1180, 900, 260, fill=PALE, stroke=NAVY)
text('Test first', 1670, 1215, 260, 24, bold=True)
text('Pick one note from the top right. What is the cheapest test, and what result would change your mind?', 1670, 1270, 260, 16, h=150)
cells.append(f'<mxCell id="{nid()}" value="Drag your top-right note here" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor={AMBER};strokeWidth={3*S:.0f};dashed=1;dashPattern=12 8;fontColor={TEAL};fontSize={18*S:.0f};fontStyle=2;align=center;verticalAlign=middle;" vertex="1" parent="1"><mxGeometry x="{int(1960*S)}" y="{int(1210*S)}" width="{int(550*S)}" height="{int(200*S)}" as="geometry"/></mxCell>')

# ---------- end of EXAMPLE CONTENT ----------

model = (f'<mxGraphModel dx="1400" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{int(2700*S)}" pageHeight="{int(1600*S)}" math="0" shadow="0"><root>'
         '<mxCell id="0"/><mxCell id="1" parent="0"/>' + ''.join(cells) + '</root></mxGraphModel>')
# draw.io's own export format: the <diagram> body is the model, URI-encoded, raw-deflated, then base64.
# Lucid imports an uncompressed body as a single empty box, so always compress.
from urllib.parse import quote
co = zlib.compressobj(9, zlib.DEFLATED, -15)
body = base64.b64encode(co.compress(quote(model, safe="~()*!.'").encode()) + co.flush()).decode()
xml = ('<mxfile host="app.diagrams.net" agent="drawio" type="device">'
       '<diagram name="Exercise frame" id="frame1">' + body + '</diagram></mxfile>')
open('exercise_frame.drawio', 'w').write(xml)
print(len(cells), 'cells -> exercise_frame.drawio')
