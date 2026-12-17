# -*- coding: utf-8 -*-
# SVG graphic helpers. All motion is driven by .fig.revealed (CSS) or SMIL.
import sys
for _s in (sys.stdout, sys.stderr):  # V001: in tiếng Việt không hỏng bảng mã trên Windows (cp1252)
    try: _s.reconfigure(encoding='utf-8')
    except Exception: pass
ICONS = {
 'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4"/>',
 'tag': '<path d="M3 12V4h8l10 10-8 8L3 12z"/><circle cx="7.5" cy="7.5" r="1.4"/>',
 'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6l8-3z"/><path d="M9 12l2 2 4-4"/>',
 'chat': '<path d="M4 5h16v11H9l-5 4V5z"/><path d="M8 9h8M8 12h5"/>',
 'store': '<path d="M3 10l2-6h14l2 6M5 10v10h14V10M3 10h18M10 20v-6h4v6"/>',
 'phone': '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
 'home': '<path d="M3 11l9-8 9 8M6 10v10h12V10M10 20v-5h4v5"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
 'factory': '<path d="M3 21V9l6 4V9l6 4V5h6v16H3z"/><path d="M7 17h2M12 17h2M17 17h1"/>',
 'brief': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4h6v3M3 13h18"/>',
 'drop': '<path d="M12 3c4 5 6 8 6 11a6 6 0 01-12 0c0-3 2-6 6-11z"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>',
 'spot': '<circle cx="12" cy="12" r="8"/><circle cx="9" cy="10" r="1"/><circle cx="14" cy="9" r="1"/><circle cx="13" cy="14" r="1"/>',
 'spray': '<path d="M9 9h6v12H9zM10 9V5h4v4M14 6h4M19 4v4"/>',
 'pill': '<path d="M5 13l8-8a4.2 4.2 0 016 6l-8 8a4.2 4.2 0 01-6-6zM9 9l6 6"/>',
 'bottle': '<path d="M9 2h6v3H9zM8 8c0-2 8-2 8 0v12a2 2 0 01-2 2h-4a2 2 0 01-2-2V8zM8 13h4M8 17h4"/>',
 'pot': '<path d="M4 10h16v7a3 3 0 01-3 3H7a3 3 0 01-3-3v-7zM2 10h20M9 6h6M12 6V4"/>',
 'doc': '<path d="M6 2h9l4 4v16H6zM14 2v5h5M9 12h7M9 16h7"/>',
 'gear': '<circle cx="12" cy="12" r="3.2"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M4.9 4.9l2.9 2.9M16.2 16.2l2.9 2.9M19.1 4.9l-2.9 2.9M7.8 16.2l-2.9 2.9"/>',
 'coin': '<circle cx="12" cy="12" r="9"/><path d="M12 7v10M14.5 9.5c0-1.6-5-1.6-5 0s5 1.4 5 3-5 1.6-5 0"/>',
 'box': '<path d="M3 8l9-5 9 5v8l-9 5-9-5V8zM3 8l9 5 9-5M12 13v8"/>',
 'alert': '<path d="M12 3l10 18H2L12 3zM12 10v5M12 18v.5"/>',
 'up': '<path d="M4 17l6-6 4 4 6-8M20 7h-5M20 7v5"/>',
 'qr': '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><path d="M14 14h3v3M21 14v7h-4M14 21v-1"/>',
 'search': '<circle cx="11" cy="11" r="6"/><path d="M16 16l5 5"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.5 3.5-5.5 7-5.5s7 2 7 5.5"/><circle cx="17.5" cy="9" r="2.6"/><path d="M17 14.6c3 0 5 1.7 5 4.4"/>',
 'scale': '<path d="M12 3v18M6 21h12M4 7h16M4 7l-2 6a3 3 0 006 0L6 7M20 7l-2 6a3 3 0 006 0l-2-6" transform="scale(.88) translate(1.5 1)"/>',
}
def hico(name, cls=''):
    return '<svg class="icon %s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, ICONS[name])
def ico(name, x, y, s=28, cls='ss-accent', d=0):
    return '<g transform="translate(%s %s) scale(%.3f)"><g class="ico pop %s" style="--d:%ss">%s</g></g>' % (x, y, s / 24.0, cls, d, ICONS[name])
_SEQ = [0]
def _uid():
    _SEQ[0] += 1; return _SEQ[0]
def fmt_vn(v, dec):
    s = '%.*f' % (dec, abs(v))
    parts = s.split('.')
    ip = parts[0]
    if len(ip) > 3:
        groups = []
        while len(ip) > 3:
            groups.append(ip[-3:])
            ip = ip[:-3]
        groups.append(ip)
        parts[0] = '.'.join(reversed(groups))
    return (parts[0] + ',' + parts[1]) if len(parts) > 1 else parts[0]
def sweep(x=0, y=0, w=440, h=280, dur=5.6, begin=1.4):
    """Dải sáng phản chiếu kính lướt chậm (nền nhẹ, không thay cho chuyển động dữ liệu)."""
    i = _uid()
    return ('<defs><linearGradient id="swg%d"><stop offset="0" class="sw-stop0"/><stop offset=".5" class="sw-stop1"/><stop offset="1" class="sw-stop0"/></linearGradient>'
            '<clipPath id="swc%d"><rect x="%s" y="%s" width="%s" height="%s"/></clipPath></defs>'
            '<g clip-path="url(#swc%d)" class="sweep"><rect y="%s" width="%d" height="%s" fill="url(#swg%d)">'
            '<animate attributeName="x" from="%d" to="%d" dur="%ss" begin="%ss" repeatCount="indefinite"/></rect></g>') % (
            i, i, x, y, w, h, i, y, int(w * .35), h, i, x - int(w * .35), x + w, dur, begin)
def pulse_dot(x, y, r=5.5, cls='sf-accent', d=1.0, wave=None):
    """v4.0: chấm nhịp đập kèm 2 vòng sonar viền mảnh (hollow ring, tối đa ~22px), không đè mờ chữ số."""
    ss = (wave or cls).replace('sf-', 'ss-'); rs = max(2.2, min(4.2, 22.0 / max(r, 3.0)))
    s = '<circle cx="%.1f" cy="%.1f" r="%s" class="pop %s pulse" style="--d:%ss"/>' % (x, y, r, cls, d)
    for k in ('', ' rw2'):
        s += '<circle cx="%.1f" cy="%.1f" r="%s" class="ring-wave %s%s" style="--d:%ss;--rs:%.2f"/>' % (x, y, r, ss, k, d, rs)
    return s
def fig(inner, h=280, cap='', w=440, cls='', live=True):
    """Khung hình SVG. live=True: thêm dải quét nền lặp lại."""
    import re
    plain = re.sub('<[^>]+>', '', cap).replace('"', '')
    # v3.10: data-k = tên hàm đã gọi fig (vbars, flow_steps, hoặc hàm vẽ riêng của script nội dung) để build() cảnh báo
    # khi một kiểu hình lặp quá nhiều slide (chấm mù 17/11: 1 khuôn lặp 12-18 slide bị trừ điểm nặng)
    try: k = sys._getframe(1).f_code.co_name
    except Exception: k = ''
    k = re.sub(r'[^\w-]', '', k if k and not k.startswith('<') else 'tu-ve')
    return '<figure class="fig step-item %s" data-k="%s"><svg data-live="1" viewBox="0 0 %d %d" role="img" aria-label="%s">%s%s</svg>%s</figure>' % (
        cls, k, w, h, plain or 'Hình minh họa', inner, sweep(0, 0, w, h) if live else '', '<figcaption>%s</figcaption>' % cap if cap else '')
def tx(x, y, s, size=13, anc='start', cls='', d=0, wt=500):
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" font-weight="%s" class="fade %s" style="--d:%ss">%s</text>' % (x, y, size, anc, wt, cls, d, s)
def ct(x, y, to, dec=1, suf='%', pre='', size=14, anc='middle', cls='', cd=0):
    txt = fmt_vn(to, dec)
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" font-weight="800" class="count mono %s" data-to="%s" data-dec="%d" data-suf="%s" data-pre="%s" data-cd="%d">%s%s%s%s</text>' % (
        x, y, size, anc, cls, to, dec, suf, pre, cd, pre, '−' if to < 0 else '', txt, suf)
def line(x1, y1, x2, y2, cls='axis', d=0):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" class="%s" style="--d:%ss"/>' % (x1, y1, x2, y2, cls, d)
def rect(x, y, w, h, cls, d=0, rx=4):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%s" class="%s" style="--d:%ss"/>' % (x, y, w, h, rx, cls, d)
def path(dd, cls, d=0, extra=''):
    # v3.4: nét đứt chạy (dash-flow) KHÔNG được gắn pathLength="1": dasharray 6 8 tính theo độ dài 1
    # thành khúc dài gấp 6 lần cả gạch → gạch bật / tắt ~1,5 lần/giây như tia chớp (Giang chê 16/11/2026).
    # Bỏ pathLength thì nét đứt tính bằng px thật, trôi êm ~22 px/giây.
    pl = '' if 'dash-flow' in cls.split() else ' pathLength="1"'
    return '<path d="%s"%s class="%s" style="--d:%ss" %s/>' % (dd, pl, cls, d, extra)
def mover(pth, dur=3, begin=0, r=4.5, cls='sf-accent'):
    """v4.0: chấm chạy dọc đường kiểu sao chổi sắc nét (1 quầng sáng nhẹ + 1 tâm rõ, bỏ vòng radar to bệt)."""
    hr = round(r * 1.9, 1)
    halo = '<circle r="%s" class="%s mv-halo"><animateMotion dur="%ss" begin="%ss" repeatCount="indefinite" path="%s"/></circle>' % (hr, cls, dur, begin, pth)
    core = '<circle r="%s" class="%s mv"><animateMotion dur="%ss" begin="%ss" repeatCount="indefinite" path="%s"/></circle>' % (r, cls, dur, begin, pth)
    return halo + core

def vbars(items, mx, neg=0, w=440, h=260, top=44, bot=44, x0=24, x1=416, cap='', size=15, extra=''):
    ph = (h - top - bot) / float(mx + neg); base = top + mx * ph
    slot = (x1 - x0) / float(len(items)); bw = min(64, slot * .52)
    s = line(x0, base, x1, base)
    for i, it in enumerate(items):
        lab, v, cls = it[0], it[1], it[2]
        dec = it[3] if len(it) > 3 else 1; suf = it[4] if len(it) > 4 else '%'; pre = it[5] if len(it) > 5 else ''
        cx = x0 + slot * (i + .5); d = .15 + i * .22; hh = abs(v) * ph
        if v >= 0:
            s += rect(cx - bw / 2, base - hh, bw, hh, 'gy ' + cls, d, 6); s += ct(cx, base - hh - 9, v, dec, suf, pre, size, cd=int(d * 1000))
        else:
            s += rect(cx - bw / 2, base, bw, hh, 'gy neg ' + cls, d, 6); s += ct(cx, base + hh + 18, v, dec, suf, pre, size, cls='t-dan', cd=int(d * 1000))
        ly = (h - bot + 20) if v >= 0 or True else 0
        for j, part in enumerate(lab.split('|')):
            s += tx(cx, ly + j * 15 + (hh + 8 if v < 0 else 0), part, 12, 'middle', 't-mut', d)
    im = max(range(len(items)), key=lambda i: items[i][1])
    if items[im][1] > 0:
        cxm = x0 + slot * (im + .5); wc = items[im][2] if str(items[im][2]).startswith('sf-') else 'sf-accent'
        hm = items[im][1] * ph; s += pulse_dot(cxm, base - hm + (8 if hm >= 20 else 0), 4.5, 'sf-text', 1.2 + im * .22, wave=wc.split()[0])
    return fig(s + extra, h, cap, w)

def donut(cx, cy, r, v, cls, d=0, sw=14, orbit=True):
    arc = '<circle cx="%s" cy="%s" r="%s" pathLength="100" class="arc %%s" stroke-width="%s" style="--v:%s;--d:%ss" transform="rotate(-90 %s %s)"/>' % (cx, cy, r, sw, v, d, cx, cy)
    s = ('<circle cx="%s" cy="%s" r="%s" class="ring" stroke-width="%s"/>' % (cx, cy, r, sw) + arc % (cls + ' halo') + arc % cls)
    if orbit:
        ro = r + sw / 2.0 + 5
        s += '<circle cx="%s" cy="%s" r="%.1f" class="orbit ss-line" style="--d:%ss"/>' % (cx, cy, ro, d)
        s += mover('M%s,%.1f a%.1f,%.1f 0 1,1 0,%.1f a%.1f,%.1f 0 1,1 0,%.1f' % (cx, cy - ro, ro, ro, 2 * ro, ro, ro, -2 * ro), 6.5, d + .9, 3.2, cls.replace('ss-', 'sf-'))
    return s
def mini_donut(v, cls, lines, dec=1, pre=''):
    s = donut(56, 56, 38, v, cls, .1, 12) + ct(56, 61, v, dec, '%', pre, 16)
    for j, l in enumerate(lines): s += tx(108, 44 + j * 17, l, 12.5, 'start', 't-mut' if j else '', .3, 700 if j == 0 else 500)
    return fig(s, 112, ' '.join(lines), 240, 'mini')
def mini_vb(items, mx, neg=0, cap=''):
    return vbars(items, mx, neg, w=240, h=132, top=26, bot=30, x0=10, x1=230, cap='', size=13).replace('class="fig step-item ', 'class="fig step-item mini ')
def ranges(items, axmax, ticks, cap='', unit='k'):
    x0, x1 = 20, 420; sc = (x1 - x0) / float(axmax); h = 46 + len(items) * 44
    s = ''
    for t in ticks:
        x = x0 + t * sc; s += line(x, 14, x, h - 26, 'grid') + tx(x, h - 8, ('%s%s' % (t, unit)) if t < 1000 else ('%s triệu' % str(t / 1000.0).replace('.', ',').replace(',0', '')), 11, 'middle', 't-dim')
    for i, (lab, lo, hi, cls) in enumerate(items):
        y = 30 + i * 44; d = .2 + i * .2
        s += tx(x0, y - 5, lab, 12.5, 'start', '', d, 600)
        if hi is None:
            s += '<circle cx="%.1f" cy="%s" r="8" class="pop %s" style="--d:%ss"/>' % (x0 + lo * sc, y + 9, cls, d)
        else:
            s += rect(x0 + lo * sc, y, (min(hi, axmax) - lo) * sc, 18, 'gx ' + cls, d, 9)
            if hi > axmax: s += tx(x1 + 2, y + 14, '→', 14, 'end', 't-acc', d + .4, 800)
    lab, lo, hi, cls = items[0]
    s += pulse_dot(x0 + (min(hi, axmax) if hi else lo) * sc, 39, 5, 'sf-text', 1.2)
    return fig(s, h, cap)

def hbars(rows, mx, labw=176, rowh=27, cap='', w=440, valw=None, extra=''):
    """Thanh ngang. rows: (nhãn, giá trị, lớp màu, chữ giá trị). Thanh lớn nhất có chấm nhịp đập.
    v4.1: tự ước độ rộng nhãn giá trị dài nhất để không bao giờ tràn ra ngoài khung SVG."""
    max_vt = max((len(str(it[3])) for it in rows), default=6)
    pad_r = valw if valw is not None else max(96, int(max_vt * 7.4) + 18)
    span = max(84, w - labw - pad_r)
    s = ''; x0 = labw; im = max(range(len(rows)), key=lambda i: rows[i][1])
    for i, (lab, v, c, vt) in enumerate(rows):
        y = 8 + i * rowh; d = .1 + i * .07; ww = max(v / float(mx) * span, 3) if v > 0 else 3
        # v3.10: nhãn dài tách dòng bằng '|' như vbars, flow_steps (trước in nguyên dấu '|')
        parts = lab.split('|'); k = len(parts)
        for j, part in enumerate(parts):
            s += tx(0, y + 14 + (j - (k - 1) / 2.0) * 14.5, part, 11.5, 'start', '', d, 600)  # v4.2: bước 12 làm chồng dấu tiếng Việt
        s += rect(x0, y + 3, span, 15, 'fade sf-ghost', 0, 5) + rect(x0, y + 3, ww, 15, 'gx ' + c, d, 5)
        s += tx(x0 + ww + 8, y + 15, vt, 11.5, 'start', 't-mut', d + .3, 800)
        if i == im: s += pulse_dot(x0 + max(ww - 7, 4), y + 10.5, 3.8, 'sf-text', d + .9, wave=c.split()[0] if c.startswith('sf-') else 'sf-accent')
    return fig(s + extra, 14 + len(rows) * rowh, cap, w)

def dbars_svg(rows, lo=-6.0, hi=40.0, cap='', labw=170, unit='%'):
    """Thanh hai chiều quanh 0: rows = (nhãn, cơ sở, khi xấu đi). Thanh xấu đi âm tô đỏ, chấm nhịp đập ở thanh lỗ nặng nhất."""
    w = 440; span = w - labw - 70; z = labw + (0 - lo) / (hi - lo) * span; sc = span / (hi - lo); s = ''
    worst = min(range(len(rows)), key=lambda i: rows[i][2])
    for i, (lab, b, st) in enumerate(rows):
        y = 10 + i * 40; d = .15 + i * .15
        s += tx(0, y + 18, lab, 11.5, 'start', '', d, 600)
        for k, (v, c) in enumerate([(b, 'sf-muted'), (st, 'sf-danger' if st < 0 else 'sf-accent')]):
            yy = y + 4 + k * 14; x = z if v >= 0 else z + v * sc
            s += rect(x, yy, abs(v) * sc, 11, ('gx ' if v >= 0 else 'gx neg ') + c, d + k * .2, 3)
            s += tx(w, yy + 10, ('%.1f' % v).replace('.', ',').replace('-', '−') + unit, 11.5, 'end', 't-dan' if v < 0 else ('t-acc' if k else 't-mut'), d + .4, 800)
        if i == worst and st < 0: s += pulse_dot(z + st * sc, y + 23.5, 4, 'sf-danger', d + 1)
    s += line(z, 4, z, 10 + len(rows) * 40, 'axis')
    return fig(s, 16 + len(rows) * 40, cap)

def flow_steps(labels, cap='', h=98, cls='ss-accent', w=None):
    """v4.1: tự nới rộng khung 520–620 đơn vị và co cỡ chữ chặt theo độ dài thật để chữ tiếng Việt 2 dòng không bao giờ dính nhau."""
    import re as _re
    L = max([len(_re.sub('<[^>]+>|&[a-z#0-9]+;', 'x', p)) for l in labels for p in l.split('|')] or [1])
    n = len(labels)
    if w is None: w = 600 if (n >= 5 or L >= 16) else 520
    x0, x1, y = 48, w - 48, 32; st = (x1 - x0) / float(max(n - 1, 1))
    s = path('M%d,%d L%d,%d' % (x0, y, x1, y), 'draw %s sw3' % cls, .1)
    s += path('M%d,%d L%d,%d' % (x0, y, x1, y), '%s dash-flow' % cls, 0) + mover('M%d,%d L%d,%d' % (x0, y, x1, y), 3.8, 1.0, 4.5)
    fsd = max(8.5, min(11.5, (st - 18) / (0.64 * L)))
    fsm = max(9.5, min(13.5, (st - 10) / (0.66 * L)))
    for i, l in enumerate(labels):
        x = x0 + i * st; d = .18 + i * .12
        s += ('<circle cx="%.1f" cy="%d" r="12" class="pop sf-accent" style="--d:%.2fs"/>' % (x, y, d)) + tx(x, y + 4.5, str(i + 1), 12, 'middle', 't-on fs-num', d + .08, 800)
        for j, part in enumerate(l.split('|')):
            rong = len(_re.sub('<[^>]+>|&[a-z#0-9]+;', 'x', part)) * 0.64 * fsd
            anc, xx = 'middle', x
            if i == 0 and rong / 2 > x0 - 4: anc, xx = 'start', 4
            elif i == n - 1 and rong / 2 > (w - x1) - 4: anc, xx = 'end', w - 4
            s += tx(xx, y + 29 + j * 15.5, part, round(fsd, 1), anc, 't-mut fs-lab', d + .1, 600).replace('style="--d:', 'style="--fsm:%.1fpx;--d:' % fsm, 1)
    return fig(pulse_dot(x1, y, 10, 'sf-accent', 1.2) + s, h, cap, w)
