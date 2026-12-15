// miro_runner.js — build exercise frames on a Miro board from inside the browser.
// Paste this file first, then each frame spec you write (see the spec shape at the bottom).
//
// No Miro API token needed. Open the board in Chrome (signed in with edit rights), then run this
// file's contents in the page through a browser JavaScript tool (or the DevTools console). It
// uses the page's own `window.miro.board` SDK.
//
// Usage, one call at a time (each browser JS call must finish inside ~40 s):
//   1. paste this whole file once                      → defines window.CH
//   2. CH.frame('amap')                                 → creates the empty frame and zooms to it
//   3. CH.create('amap', 25)  … repeat until i == total → creates up to N items per call
//   4. CH.attach('amap', 12)  … repeat until j == total → attaches items to the frame, 12 per call
//   4b. CH.group('amap')                               → only for specs that use o.g (grouped items)
//   5. CH.zoomAll()                                     → view the frames you built
// Attaching only works while the WHOLE frame is on screen (set the viewport wider than a double-width frame), and only once the items have settled, so
// attach in a second pass, never right after creating. Do not run two calls at once: a call
// that timed out on your side is still running in the page; wait for CH.busy to be false.
// If the board shows "Reconnecting…", stop, wait, reload the page, re-paste this file, and
// re-scan with CH.scan(name, frameId) to find loose items before attaching again.
//
// Frame coordinates are relative to the frame's top-left; frames are 2600 x 1500 board units
// unless the spec sets w or h (e.g. w: 5200 for a double-width frame).
// Positions (cx, cy) below put the frames in two rows well below y = 3000; move them if the
// board already has content there (CH.emptyRow(y) checks a row).

(() => {
  // PLACEHOLDER PALETTE: swap for your brand's colors.
  const C = { NAVY: '#1F3A5F', ICE: '#DCEFF3', PALE: '#F2F8FA', TEAL: '#2A7F8F', AMBER: '#F2A541', LT: '#5BB8C9', GREY: '#D5DDE0' };
  const W = 2600, H = 1500;

  function spec() {
    const L = [];
    return {
      L,
      text(t, x, y, w, size, o = {}) { L.push(['text', { content: t, x: x + w / 2, y, width: w, style: { fontSize: size, color: o.color || C.NAVY, textAlign: o.align || 'left' } }]); },
      shape(t, x, y, w, h, o = {}) {
        L.push(['shape', Object.assign({ content: t || '', shape: o.shape || 'rectangle', x: x + w / 2, y: y + h / 2, width: w, height: h,
          style: Object.assign({ fillColor: o.fill || C.PALE, borderColor: o.border || C.NAVY, borderWidth: o.bw ?? 2, color: o.color || C.NAVY, fontSize: o.size || 24, textAlign: o.align || 'center', textAlignVertical: 'middle' }, o.dash ? { borderStyle: 'dashed' } : {}) },
          o.rot ? { rotation: o.rot } : {}, o.g ? { g: o.g } : {})]);
      },
      // rectangle stickies are about 0.65 as tall as they are wide
      sticky(t, x, y, w, o = {}) { L.push(['sticky', { content: t || '', shape: 'rectangle', x: x + w / 2, y: y + w * 0.326, width: w, style: { fillColor: o.fill || 'light_yellow', textAlign: 'center', textAlignVertical: 'middle' } }]); },
      card(x, y, w, h, head, help) { this.shape('', x, y, w, h); this.text('<p><strong>' + head + '</strong></p>', x + 30, y + 50, w - 60, 30); if (help) this.text('<p>' + help + '</p>', x + 30, y + 105, w - 60, 22); },
      header(title, instr) { this.text('<p><strong>' + title + '</strong></p>', 60, 80, 1900, 64); this.text('<p>' + instr + '</p>', 60, 180, 2050, 26); },  // no "Team and product name" sticky: teams copy the frame instead
    };
  }

  const F = {};

  // ---------- the runner ----------
  const S = {};
  const CH = {
    C, F, S, busy: false,
    async frame(name, cx, cy) {
      const f = F[name]; const B = spec(); f.build(B);
      const x = cx ?? f.cx, y = cy ?? f.cy;
      const w = f.w || W, h = f.h || H;
      const fr = await miro.board.createFrame({ title: f.title, x, y, width: w, height: h, style: { fillColor: '#ffffff' } });
      S[name] = { fid: fr.id, L: B.L, i: 0, ids: [], gs: {}, j: 0, ox: x - w / 2, oy: y - h / 2 };
      miro.board.viewport.zoomTo(fr);   // not awaited: in a background tab the zoom animation may never resolve
      return { frame: fr.id, total: B.L.length };
    },
    async create(name, count = 25) {
      if (CH.busy) return 'busy'; CH.busy = true;
      try { const s = S[name], t0 = Date.now(), errs = []; let n = 0;
        while (s.i < s.L.length && n < count && Date.now() - t0 < 25000) {
          const [k, p] = s.L[s.i]; const q = Object.assign({}, p, { x: p.x + s.ox, y: p.y + s.oy }); delete q.g;
          try { const it = k === 'text' ? await miro.board.createText(q) : k === 'shape' ? await miro.board.createShape(q) : await miro.board.createStickyNote(q); s.ids.push(it.id); if (p.g) (s.gs[p.g] = s.gs[p.g] || []).push(it.id); }
          catch (e) { errs.push(s.i + ':' + String(e.message).slice(0, 90)); }
          s.i++; n++; }
        return { i: s.i, total: s.L.length, errs, ms: Date.now() - t0 };
      } finally { CH.busy = false; }
    },
    async attach(name, count = 12) {
      if (CH.busy) return 'busy'; CH.busy = true;
      try { const s = S[name], t0 = Date.now(), errs = []; let n = 0;
        while (s.j < s.ids.length && n < count && Date.now() - t0 < 22000) {
          try { const it = await miro.board.getById(s.ids[s.j]); const f = await miro.board.getById(s.fid); if (!it.parentId) await f.add(it); }
          catch (e) { errs.push(String(e.message).slice(0, 60)); }
          s.j++; n++; }
        const f = await miro.board.getById(s.fid);
        return { j: s.j, total: s.ids.length, kids: (f.childrenIds || []).length, errs: errs.slice(0, 2), ms: Date.now() - t0 };
      } finally { CH.busy = false; }
    },
    // group items that share a g key (o.g on a shape), so they drag as one. Run after attach.
    async group(name) { const s = S[name]; let n = 0; for (const k in s.gs) { const items = []; for (const id of s.gs[k]) items.push(await miro.board.getById(id)); await miro.board.group({ items }); n++; } return n; },
    // after a reload: find items lying inside a frame that are not attached to it
    async scan(name, fid) {
      const f = await miro.board.getById(fid); const L = f.x - f.width / 2, R = f.x + f.width / 2, T = f.y - f.height / 2, Bm = f.y + f.height / 2; const ids = [];
      for (const type of ['shape', 'text', 'sticky_note']) { const its = await miro.board.get({ type }); for (const i of its) if (!i.parentId && i.x > L && i.x < R && i.y > T && i.y < Bm) ids.push(i.id); }
      S[name] = Object.assign(S[name] || {}, { fid, ids, j: 0 }); miro.board.viewport.zoomTo(f); return ids.length;
    },
    async frames() { return (await miro.board.get({ type: 'frame' })).map(f => ({ id: f.id, title: f.title, x: Math.round(f.x), y: Math.round(f.y), kids: (f.childrenIds || []).length })); },
    async emptyRow(y, h = H) { const its = await miro.board.get({ type: 'frame' }); return !its.some(f => Math.abs(f.y - y) < (f.height + h) / 2); },
    async zoomAll() { const fr = (await miro.board.get({ type: 'frame' })).filter(f => /^Exercise:/.test(f.title)); let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (const f of fr) { a = Math.min(a, f.x - f.width / 2); c = Math.max(c, f.x + f.width / 2); b = Math.min(b, f.y - f.height / 2); d = Math.max(d, f.y + f.height / 2); } miro.board.viewport.set({ viewport: { x: a - 100, y: b - 100, width: c - a + 200, height: d - b + 200 } }); return fr.length; },
  };
  window.CH = CH;
  return 'CH ready: ' + Object.keys(F).join(', ');
  // A spec adds itself with: window.CH.F.<name> = { title, cx, cy, w?, h?, build(B) {...} }
  // Example (paste after this file):
  //   CH.F.amap = { title: 'Exercise: Assumptions mapping', cx: 1300, cy: 4000, build(B) {
  //     B.header('Assumptions mapping for your product', 'Copy this frame for your team. One assumption per note.');
  //     B.card(60, 300, 1180, 980, 'The map', 'Important vs unimportant, known vs unknown');
  //     B.shape('Drag your top-right note here', 1640, 1180, 900, 260, { fill: '#ffffff', border: CH.C.AMBER, bw: 3, dash: true, color: CH.C.TEAL, size: 22 });
  //   } };
})();
