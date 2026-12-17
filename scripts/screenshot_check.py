# -*- coding: utf-8 -*-
"""Chụp mọi slide và tự dò lỗi bố cục + chuyển động. Cần: pip install playwright pillow
Trình duyệt (v3.3, tự dò theo thứ tự): biến CHROME_PATH (nếu có) -> Chromium của Playwright (playwright install chromium)
-> Chrome hoặc Edge cài ở đường dẫn chuẩn (Windows, macOS, Linux). Không thấy cái nào thì báo lỗi tiếng Việt, mã 2.
Chạy: python3 screenshot_check.py <file.html> <thư_mục_ảnh>
Chạy 4 tổ hợp: máy tính 1280x720 (giao diện tối) và điện thoại 390x780 (giao diện sáng), mỗi cái ở 2 chế độ
"giảm chuyển động của hệ điều hành": BẬT (reduce, giống Windows tắt hiệu ứng hoạt hình) và TẮT (no-preference).
Chế độ được khai rõ cho Playwright, vì Playwright tự ghi đè thành no-preference nếu không khai.
LỖI (đếm vào kết quả, thoát mã 1):
  - tràn dọc trên máy tính 1280x720: nội dung slide cao hơn khung. Trên điện thoại 390x780 slide dày chữ phải vuốt xuống
    (cuộn trong slide, không mất nội dung) nên mặc định chỉ ghi chú; đặt PHONE_STRICT=1 để coi là LỖI
  - tràn ngang; nhãn SVG ra ngoài khung hoặc chồng nhau; lỗi JS; bất kỳ yêu cầu mạng ra ngoài nào (phải 0, phông đã nhúng)
  - chuyển động lặp quá nhỏ: trong vùng hình (khung của mọi .slide.active .fig) số điểm ảnh đổi trong 0,8 giây phải
    >= MIN_LOOP_PCT % diện tích vùng hình (mặc định 0,25 với độ nhạy v > 8). Dải quét nền (sweep) bị ẩn khi đo nên không được tính.
v3.3, đo lại slide sát ngưỡng: máy bận (vd chạy nhiều deck cùng lúc) làm số đo chao. Slide đo được dưới
MIN_LOOP_PCT x REMEASURE_MARGIN (mặc định 1,25) được đo lại sau khi 4 tổ hợp chạy xong, lần lượt từng
tổ hợp một (1 trình duyệt mỗi lúc): slide trượt ngưỡng đo lại tối đa 2 lần, slide đạt sát ngưỡng đo lại 1 lần.
Lấy lần cao nhất, ô đó có dấu * và được kê rõ ở dòng "Đo lại". Ngưỡng KHÔNG đổi. Vẫn nên chạy lần lượt từng deck.
Biến môi trường: CHROME_PATH, MIN_LOOP_PCT (mặc định 0.25), OVERFLOW_TOL (mặc định 4 px), PHONE_STRICT (mặc định 0),
REMEASURE_MARGIN (mặc định 1.25; đặt 0 để tắt đo lại)."""
import sys
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding='utf-8')
    except Exception: pass
import asyncio, io, os, shutil
from PIL import Image, ImageChops
MIN_LOOP_PCT = float(os.environ.get("MIN_LOOP_PCT", "0.25"))
OVERFLOW_TOL = int(os.environ.get("OVERFLOW_TOL", "4"))
PHONE_STRICT = os.environ.get("PHONE_STRICT", "0") == "1"  # 1: tràn dọc trên điện thoại cũng là LỖI
REMEASURE_MARGIN = float(os.environ.get("REMEASURE_MARGIN", "1.25"))
GAP_MS = 800
def changed(a, b):
    d = ImageChops.difference(Image.open(io.BytesIO(a)).convert("L"), Image.open(io.BytesIO(b)).convert("L")).point(lambda v: 255 if v > 8 else 0)
    return d.histogram()[255], d.size[0] * d.size[1]
from playwright.async_api import async_playwright
F = 'file://' + os.path.abspath(sys.argv[1]).replace('\\', '/'); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
JS = r"""() => {
  const out = [];
  document.querySelectorAll('.slide.active .fig svg').forEach((svg, fi) => {
    const sb = svg.getBoundingClientRect();
    const ts = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => ({t: t.textContent.trim().slice(0, 30), b: t.getBoundingClientRect()}));
    ts.forEach(a => { if (a.b.left < sb.left - 4 || a.b.right > sb.right + 4) out.push('hình ' + (fi + 1) + ': nhãn ra ngoài khung "' + a.t + '"'); });
    for (let i = 0; i < ts.length; i++) for (let j = i + 1; j < ts.length; j++) {
      const a = ts[i].b, b = ts[j].b;
      const w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (w > 3 && h > 3 && w * h > 0.25 * Math.min(a.width * a.height, b.width * b.height)) out.push('hình ' + (fi + 1) + ': nhãn chồng "' + ts[i].t + '" / "' + ts[j].t + '"');
    }
  });
  const tb = document.querySelector('.top-chrome .tc-badge');
  if (tb && tb.offsetParent && tb.getBoundingClientRect().height > 34) out.push('thanh đỉnh: badge số trang bị xuống 2 dòng');
  const s = document.querySelector('.slide.active .slide-scroll');
  return {issues: out, sh: s.scrollHeight, ch: s.clientHeight, sw: document.documentElement.scrollWidth};
}"""

def browser_candidates():
    """Chrome / Edge ở đường dẫn cài chuẩn (Windows trước), rồi macOS, Linux."""
    c = []
    for env in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA', 'PROGRAMW6432'):
        b = os.environ.get(env)
        if b:
            c += [os.path.join(b, 'Google', 'Chrome', 'Application', 'chrome.exe'),
                  os.path.join(b, 'Microsoft', 'Edge', 'Application', 'msedge.exe'),
                  os.path.join(b, 'Chromium', 'Application', 'chrome.exe')]
    c += [r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
          r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
          '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
          '/Applications/Chromium.app/Contents/MacOS/Chromium']
    for name in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge', 'msedge'):
        w = shutil.which(name)
        if w: c.append(w)
    seen = []
    for x in c:
        if x not in seen: seen.append(x)
    return seen

def pick_browser(p):
    """Trả về (đường dẫn hoặc None = Chromium của Playwright, mô tả). Không thấy gì thì thoát mã 2 kèm hướng dẫn."""
    cp = os.environ.get('CHROME_PATH')
    if cp:
        if os.path.isfile(cp): return cp, 'CHROME_PATH=%s' % cp
        print('Cảnh báo: CHROME_PATH trỏ tới "%s" nhưng không có file này; thử tìm trình duyệt khác.' % cp)
    try:
        own = p.chromium.executable_path
        if own and os.path.isfile(own): return None, 'Chromium của Playwright'
    except Exception:
        pass
    for c in browser_candidates():
        if os.path.isfile(c): return c, c
    print('LỖI: không tìm thấy trình duyệt để chụp slide.\n'
          '  Đã thử: biến CHROME_PATH, Chromium của Playwright, Chrome và Edge ở các thư mục cài đặt chuẩn.\n'
          '  Cách sửa (chọn 1): chạy "python -m playwright install chromium",\n'
          '  hoặc cài Google Chrome / Microsoft Edge, hoặc đặt CHROME_PATH trỏ tới file chrome.exe / msedge.exe trên máy.')
    sys.exit(2)

async def open_page(b, w, h, scheme, mode, errs):
    pg = await b.new_page(viewport={'width': w, 'height': h}, color_scheme=scheme, reduced_motion=mode)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('request', lambda rq: None if rq.url.split(':', 1)[0] in ('file', 'data', 'blob', 'about') else errs.append('yêu cầu mạng ra ngoài: ' + rq.url[:80]))  # V025: deck phải mở được khi không mạng
    await pg.goto(F)
    got = await pg.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches")
    if got != (mode == 'reduce'): errs.append('Chrome không nhận chế độ giảm chuyển động %s' % mode)
    await pg.add_style_tag(content='.fig .sweep{display:none!important}')  # dải quét nền không tính là chuyển động
    return pg

async def measure(pg):
    """% điểm ảnh đổi trong vùng hình: 3 khung cách nhau 0,8 giây -> 2 cửa sổ liên tiếp, lấy trung bình
    (đo 1 cặp khung dễ hụt do pha của chu kỳ: 2 khung cách 0,8 giây có thể rơi đúng 2 điểm đối xứng quanh đỉnh)."""
    figs = await pg.query_selector_all('.slide.active .fig')
    FR = [[await f.screenshot() for f in figs]]
    for _ in range(2): await pg.wait_for_timeout(GAP_MS); FR.append([await f.screenshot() for f in figs])
    wins = []
    for A, B in ((FR[0], FR[1]), (FR[1], FR[2])):
        px = area = 0
        for a, c in zip(A, B):
            p_, a_ = changed(a, c); px += p_; area += a_
        wins.append((100.0 * px / area) if area else 0.0)
    return sum(wins) / len(wins), min(wins), len(figs)

async def goto_slide(pg, s, n, fresh=False):
    if fresh:  # đo lại: rời sang slide khác rồi quay về để hiệu ứng chạy lại từ đầu như lần đo đầu
        await pg.evaluate("location.hash='#s%d'" % (s + 1 if s < n else s - 1)); await pg.wait_for_timeout(400)
    await pg.evaluate("location.hash='#s%d'" % s); await pg.wait_for_timeout(3800)

async def run_combo(b, dev, w, h, scheme, mode, errs):
    """Chạy 1 tổ hợp (thiết bị x chế độ). Trả về {số slide: {pct, sh, ch, sw, issues}}."""
    pg = await open_page(b, w, h, scheme, mode, errs)
    n = await pg.evaluate("document.querySelectorAll('.slide').length"); res = {}
    for s in range(1, n + 1):
        await goto_slide(pg, s, n)
        await pg.screenshot(path=os.path.join(OUT, '%s-%s-%02d.png' % (dev, 'reduce' if mode == 'reduce' else 'thuong', s)))
        r = await pg.evaluate(JS)
        r['pct'], r['wmin'], r['nfig'] = await measure(pg); r['tries'] = [r['pct']]; res[s] = r
    await pg.close(); return res

def fmt(v): return ('%.2f' % v).replace('.', ',') + '%'

async def main():
    bad = 0; errs = []
    combos = [('may-tinh', 1280, 720, 'dark'), ('dien-thoai', 390, 780, 'light')]; modes = ['reduce', 'no-preference']
    keys = [(d, m) for d in combos for m in modes]
    async with async_playwright() as p:
        cp, desc = pick_browser(p); print('Trình duyệt dùng để chụp: %s' % desc, flush=True)
        async def launch():
            return await (p.chromium.launch(executable_path=cp, args=['--no-sandbox']) if cp else p.chromium.launch())
        async def one(d, m):
            # mỗi tổ hợp 1 trình duyệt riêng: tab chung bị Chrome hạ nhịp khi không ở trước, làm đo chuyển động sai
            b = await launch()
            try: return await run_combo(b, d[0], d[1], d[2], d[3], m, errs)
            finally: await b.close()
        outs = await asyncio.gather(*[one(d, m) for d, m in keys])
        R = {(d[0], m): o for (d, m), o in zip(keys, outs)}; n = len(R[(combos[0][0], 'reduce')])
        # v3.3: đo lại slide sát hoặc dưới ngưỡng, lần lượt từng tổ hợp (máy đỡ bận hơn lúc 4 tổ hợp chạy song song)
        if REMEASURE_MARGIN > 0:
            for d, m in keys:
                near = [s for s in range(1, n + 1) if R[(d[0], m)][s]['nfig'] and R[(d[0], m)][s]['pct'] < MIN_LOOP_PCT * REMEASURE_MARGIN]
                if not near: continue
                b = await launch()
                try:
                    pg = await open_page(b, d[1], d[2], d[3], m, errs)
                    for s in near:
                        r = R[(d[0], m)][s]
                        for _ in range(2 if r['pct'] < MIN_LOOP_PCT else 1):
                            await goto_slide(pg, s, n, fresh=True); v, _w, _n = await measure(pg); r['tries'].append(v)
                            if v >= MIN_LOOP_PCT * REMEASURE_MARGIN: break
                        r['pct'] = max(r['tries'])
                    await pg.close()
                finally: await b.close()
    redo = []
    for dev, w, h, _ in combos:
        print('\nChuyển động lặp, %% diện tích vùng hình đổi trong 0,8 giây (cần ≥ %g%%), %s %dx%d' % (MIN_LOOP_PCT, dev, w, h))
        print('slide | giảm chuyển động BẬT | giảm chuyển động TẮT')
        for s in range(1, n + 1):
            cells = []
            for m, lab in (('reduce', 'BẬT'), ('no-preference', 'TẮT')):
                r = R[(dev, m)][s]; v = r['pct']; star = '*' if len(r['tries']) > 1 else ' '
                cells.append('%6.2f%%%s%s' % (v, star, '' if v >= MIN_LOOP_PCT else '  LỖI'))
                if v < MIN_LOOP_PCT: bad += 1
                if len(r['tries']) > 1:
                    redo.append('slide %d %s giảm chuyển động %s: %s, lấy cao nhất %s%s' % (s, dev, lab, ' → '.join(fmt(x) for x in r['tries']), fmt(v), '' if v >= MIN_LOOP_PCT else ' (vẫn dưới ngưỡng)'))
            print('%5d | %-20s | %s' % (s, cells[0], cells[1]))
    if redo:
        print('\nĐo lại (dấu *; slide sát hoặc dưới %s, đo lại sau khi 4 tổ hợp xong, lấy lần cao nhất, ngưỡng giữ %s):' % (fmt(MIN_LOOP_PCT * REMEASURE_MARGIN), fmt(MIN_LOOP_PCT)))
        for x in redo: print('  ' + x)
    print()
    seen = set(); scroll_note = {}
    for dev, w, h, _ in combos:
        for m, lab in (('reduce', 'giảm chuyển động BẬT'), ('no-preference', 'giảm chuyển động TẮT')):
            for s in range(1, n + 1):
                r = R[(dev, m)][s]
                if r['nfig'] == 0: print('LỖI slide %d %s (%s): không có hình .fig' % (s, dev, lab)); bad += 1
                if r['sh'] > r['ch'] + OVERFLOW_TOL:
                    msg = 'tràn dọc %s %dx%d (%s): slide %d, nội dung cao %d > khung %d (thừa %d px)' % (dev, w, h, lab, s, r['sh'], r['ch'], r['sh'] - r['ch'])
                    if dev == 'may-tinh' or PHONE_STRICT: print('LỖI ' + msg + ' → thu gọn hoặc tách slide'); bad += 1
                    else: scroll_note.setdefault(s, r['sh'] - r['ch'])
                if r['sw'] > w: print('LỖI tràn ngang %s (%s): slide %d' % (dev, lab, s)); bad += 1
                for x in r['issues']:
                    k = (dev, s, x)
                    if k not in seen: seen.add(k); print('LỖI slide %d %s %s' % (s, dev, x)); bad += 1
    if scroll_note: print('Ghi chú: điện thoại %dx%d có %d/%d slide phải vuốt xuống (cuộn trong slide, không bị cắt; đặt PHONE_STRICT=1 để coi là LỖI): %s' % (390, 780, len(scroll_note), n, ', '.join('%d(+%dpx)' % kv for kv in sorted(scroll_note.items()))))
    errs = sorted(set(errs)); print('Lỗi JS / yêu cầu mạng ra ngoài:', errs or 'không (0 yêu cầu ra ngoài)'); bad += len(errs)
    print('KẾT QUẢ:', 'ĐẠT' if not bad else 'KHÔNG ĐẠT (%d lỗi), sửa rồi chạy lại' % bad); sys.exit(1 if bad else 0)
asyncio.run(main())
