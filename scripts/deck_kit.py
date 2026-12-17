# -*- coding: utf-8 -*-
"""deck_kit: bộ khung dựng deck. Script nội dung chỉ cần `from deck_kit import *`,
gọi slide(...) cho từng slide rồi build(out_path, title). Xem examples/."""
import sys
for _s in (sys.stdout, sys.stderr):  # V001: in tiếng Việt không hỏng bảng mã trên Windows (cp1252)
    try: _s.reconfigure(encoding='utf-8')
    except Exception: pass
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gfx import *
slides = []
# v3.3: dòng bản quyền ghim ở trang mở đầu. Đổi cho cả deck: deck_kit.COPYRIGHT = '...', hoặc biến môi trường DECK_COPYRIGHT.
# Tắt: slide(..., cover=True, copyright=False) hoặc DECK_COPYRIGHT='' (chuỗi rỗng).
COPYRIGHT = os.environ.get('DECK_COPYRIGHT', '© 2026 Agent Video Gbe AI Hub')
def slide(sec, short, cat, h, sub, body, cover=False, copyright=None):
    """copyright (chỉ dùng khi cover=True): None = lấy COPYRIGHT, chuỗi = dùng chuỗi đó, False hoặc '' = không ghi.
    Thân slide đã có sẵn dòng bản quyền (class="copy" hoặc đúng chuỗi đó) thì không ghi thêm lần hai."""
    n = len(slides) + 1; num = sec.split(' ')[0]
    tag = '<div class="section-tag step-item"><span class="num">%s</span><span class="cat">%s</span></div>' % (num, cat)
    ht = 'h1' if cover else 'h2'
    subh = '<p class="slide-subtitle step-item">%s</p>' % sub if sub else ''
    cp = ''
    if cover:
        txt = COPYRIGHT if copyright is None else copyright
        if txt and txt not in body and 'class="copy' not in body:
            cp = '<p class="copy step-item">%s</p>' % txt
    slides.append('<section class="slide%s" id="s%d" data-num="%02d" data-section-vi="%s" data-title-vi="%s">\n<div class="slide-scroll"><div class="slide-frame"><header class="slide-head"><div class="slide-idx" aria-hidden="true">%02d</div>%s<%s class="slide-title step-item">%s</%s>%s</header><div class="slide-body">%s%s</div></div></div></section>' % (
        ' cover' if cover else '', n, n, sec, short, n, tag, ht, h, ht, subh, body, cp))
def path_text(s, cmd=False, block=False):
    """v3.3: đường dẫn, lệnh, tên file trong HTML (không dùng trong SVG). Truyền chữ thô: & < > tự đổi, dấu \\ _ " giữ nguyên văn.
    Chữ đơn cách, nền nhạt, ngắt dòng ở bất kỳ ký tự nào (không tràn ngang trên điện thoại).
    cmd=True: tô màu nhấn (lệnh cần gõ). block=True: đứng riêng 1 dòng, khung rộng hết thẻ."""
    import html as _h
    return '<code class="mono-path%s%s">%s</code>' % (' cmd' if cmd else '', ' block' if block else '', _h.escape(s, quote=False))
def cmd_text(s, block=False):
    """Lệnh cần gõ (vd tao-video-ban-hang): như path_text nhưng tô màu nhấn."""
    return path_text(s, True, block)
ICON = {'ok': ('✓', 'ic-ok'), 'no': ('✕', 'ic-no'), 'go': ('→', 'ic-go')}
def li(items, kind='ok'):
    out = '<ul class="check-list">'
    for it in items:
        k = kind
        if isinstance(it, tuple): k, it = it
        ch, cl = ICON[k]
        out += '<li class="step-item"><span class="check-icon %s">%s</span><span>%s</span></li>' % (cl, ch, it)
    return out + '</ul>'
def card(title, meta='', body='', note='', stamp=None, cls='', icon=None):
    s = '<div class="glass-card step-item %s">' % cls
    head = '<div class="card-title">%s</div>' % title + ('<div class="card-meta">%s</div>' % meta if meta else '')
    s += ('<div class="card-head"><span class="card-ico">%s</span><div>%s</div></div>' % (hico(icon), head)) if icon else head
    s += body
    if stamp: s += '<span class="stamp stamp-%s">%s</span>' % stamp
    if note: s += '<div class="card-note">%s</div>' % note
    return s + '</div>'
def grid(n, *c): return '<div class="cards-grid cols-%d">%s</div>' % (n, ''.join(c))
def duo(a, b, cls=''): return '<div class="duo %s"><div class="duo-a">%s</div><div class="duo-b">%s</div></div>' % (cls, a, b)
def cnt(to, dec=1, suf='%', pre=''):
    txt = fmt_vn(to, dec)
    return '<span class="count" data-to="%s" data-dec="%d" data-suf="%s" data-pre="%s">%s%s%s%s</span>' % (to, dec, suf, pre, pre, '−' if to < 0 else '', txt, suf)
def kpi(val, label, cls=''): return '<div class="kpi step-item %s"><div class="kpi-val">%s</div><div class="kpi-label">%s</div></div>' % (cls, val, label)
def kpis(*k): return '<div class="kpi-row">%s</div>' % ''.join(k)
def bar(label, val, mx, cls=''):
    return '<div class="hbar step-item"><div class="hbar-label">%s</div><div class="hbar-track"><div class="hbar-fill %s" style="--w:%.1f%%"></div></div><div class="hbar-val">%s</div></div>' % (label, cls, val / mx * 100, cnt(val))
def note(t, cls=''): return '<div class="callout step-item %s">%s</div>' % (cls, t)
def numlist(items):
    return '<ol class="num-list">' + ''.join('<li class="step-item"><span class="n">%d</span><div><b>%s</b>%s</div></li>' % (i + 1, a, '<span>%s</span>' % b if b else '') for i, (a, b) in enumerate(items)) + '</ol>'
def tiles(items, cols=3):
    return '<div class="tiles t%d">' % cols + ''.join('<div class="tile step-item"><span class="tile-ico">%s</span><b>%s</b><span>%s</span></div>' % (hico(i), a, b) for i, a, b in items) + '</div>'
def groups(keep, tryy, drop):
    def g(t, cls, items, k): return '<div class="grp %s step-item"><div class="grp-t">%s</div>%s</div>' % (cls, t, li(items, k))
    return '<div class="grps">' + g('Giữ, dồn vốn', 'g-keep', keep, 'ok') + g('Thử có giới hạn', 'g-try', tryy, 'go') + g('Bỏ', 'g-drop', drop, 'no') + '</div>'

def dbar(label, base, stress):
    lo, hi = -6.0, 40.0; z = (0 - lo) / (hi - lo) * 100
    def seg(v, cls):
        w = abs(v) / (hi - lo) * 100; left = z if v >= 0 else z - w
        return '<div class="db-fill %s %s" style="left:%.2f%%;width:%.2f%%"></div>' % (cls, 'neg' if v < 0 else '', left, w)
    return ('<div class="dbar step-item"><div class="db-label">%s</div><div class="db-tracks"><div class="db-track">%s<span class="db-zero" style="left:%.2f%%"></span></div><div class="db-track">%s<span class="db-zero" style="left:%.2f%%"></span></div></div><div class="db-vals"><span>%s</span><span class="%s">%s</span></div></div>') % (
        label, seg(base, 'f-muted'), z, seg(stress, 'f-danger' if stress < 0 else 'f-accent'), z, cnt(base), 'v-neg' if stress < 0 else 'v-pos', cnt(stress))
def zrow(name, src, a, c, pos, now, hl=''):
    mk = '<span class="z-mark" style="--p:%d%%"></span>' % pos if pos is not None else ''
    return '<div class="zrow step-item %s"><div class="z-k">%s<small>%s</small></div><div class="z-bar"><div class="zone"><i class="za"></i><i class="zb"></i><i class="zc"></i>%s</div><div class="z-ends"><span>%s</span><span>%s</span></div></div><div class="z-now">%s</div></div>' % (hl, name, src, mk, a, c, now)

def compact(html):
    """Bọc phần thân slide nhiều chữ để thu nhỏ khoảng cách và cỡ chữ."""
    return '<div class="compact">%s</div>' % html

def shot(img_path, cap='', cls='', max_h=None):
    """v4.1: chèn ảnh chụp màn hình thật nhúng base64 (không gọi mạng) kèm khung thẻ và chú thích gọn."""
    import base64, html as _h
    if str(img_path).startswith('data:'):
        src = img_path
    else:
        ext = os.path.splitext(img_path)[1].lower().lstrip('.')
        mime = {'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'png': 'image/png', 'webp': 'image/webp'}.get(ext, 'image/jpeg')
        src = 'data:%s;base64,%s' % (mime, base64.b64encode(open(img_path, 'rb').read()).decode('ascii'))
    st = ' style="width:auto;max-width:100%%;max-height:%dpx;margin:0 auto"' % max_h if max_h else ''
    ec = _h.escape(cap, quote=True)
    return '<figure class="step-item shot %s"><img src="%s" alt="%s"%s>%s</figure>' % (
        cls, src, ec, st, ('<figcaption>%s</figcaption>' % cap) if cap else '')

SHELL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'deck-shell.html')
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts')
THEME_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'themes')
# v3.12: 11 kiến trúc theme khác biệt hoàn toàn (gbe-cam gốc + 10 kiến trúc chọn lọc từ 3 repo GitHub trong assets/themes/*.css).
THEMES = {
    'gbe-cam':         'auto',
    'split-keynote':   'light',
    'neural-cockpit':  'dark',
    'magazine-cover':  'light',
    'arch-whitepaper': 'light',
    'cyber-terminal':  'dark',
    'sketch-board':    'light',
    'risk-audit':      'light',
    'zine-brutal':     'light',
    'luxury-atelier':  'dark',
    'story-timeline':  'light',
}
def reset_slides():
    """Xoá danh sách slide hiện tại để dựng tiếp deck khác trong cùng 1 script."""
    slides.clear()
def themes_css():
    """v3.11: gom toàn bộ file CSS trong assets/themes/ để nhúng thẳng vào 1 file HTML (hỗ trợ đổi theme live offline)."""
    if not os.path.isdir(THEME_DIR): return ''
    parts = []
    for fn in sorted(os.listdir(THEME_DIR)):
        if fn.endswith('.css'):
            parts.append(open(os.path.join(THEME_DIR, fn), encoding='utf-8').read())
    return chr(10).join(parts)
def font_css():
    """V025: @font-face nhúng base64 woff2 (chỉ Latin + tiếng Việt) từ assets/fonts/, deck mở không cần mạng.
    Phông biến thiên (nhiều độ đậm cùng 1 file) chỉ nhúng 1 lần với font-weight dạng khoảng."""
    import base64, json
    man = json.load(open(os.path.join(FONT_DIR, 'fonts.json'), encoding='utf-8')); groups = {}
    for m in man: groups.setdefault((m['family'], m['file'], m['subset'], m['unicode_range']), []).append(m['weight'])
    css = []
    for (fam, f, sub, ur), ws in groups.items():
        path = os.path.join(FONT_DIR, f)
        if not os.path.exists(path): raise SystemExit('Thiếu file phông %s trong assets/fonts/' % f)
        b64 = base64.b64encode(open(path, 'rb').read()).decode('ascii')
        wt = str(ws[0]) if len(ws) == 1 else '%d %d' % (min(ws), max(ws))
        css.append("@font-face{font-family:'%s';font-style:normal;font-weight:%s;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}" % (fam, wt, b64, ur))
    return chr(10).join(css)
def build(out_path, title, footer='', theme='gbe-cam', mode=None):
    """Ghép slide vào khung, nhúng phông + 11 theme, ghi file HTML đơn. Trả về số slide."""
    if theme not in THEMES:
        raise SystemExit('Theme lạ: %s (chọn trong: %s)' % (theme, ', '.join(THEMES.keys())))
    def_mode = mode if mode in ('light', 'dark', 'auto') else THEMES[theme]
    n = len(slides)
    html = open(SHELL, encoding='utf-8').read()
    base_t = title.split('—')[0].strip()
    short_t = (base_t[:40].rsplit(' ', 1)[0].rstrip(' ,·&-+') + '…') if len(base_t) > 40 else base_t
    html = (html
            .replace('{{STYLE}}', theme)
            .replace('{{MODE}}', def_mode)
            .replace('{{TITLE}}', title)
            .replace('{{TITLE_SHORT}}', short_t)
            .replace('{{SLIDES}}', chr(10).join(slides))
            .replace('{{N}}', str(n))
            .replace('NSLIDE', str(n)))
    html = html.replace('class="slide cover" id="s1"', 'class="slide cover active" id="s1"')
    if 'class="slide cover active" id="s1"' not in html:
        html = html.replace('class="slide" id="s1"', 'class="slide active" id="s1"')
    html = html.replace('/*{{THEMES}}*/', themes_css())
    html = html.replace('/*{{FONTS}}*/', font_css())  # nhúng phông sau cùng để base64 không bị các lệnh thay chữ ở trên đụng tới
    open(out_path, 'w', encoding='utf-8').write(html)
    print('Đã ghi %s: %d slide, theme=%s (%s), %d KB (v4.1, phông đã nhúng, không gọi mạng)' % (out_path, n, theme, def_mode, len(html) // 1024))
    for c in canh_bao(): print('Cảnh báo:', c)
    return n

def canh_bao():
    """v3.10: cảnh báo in lúc dựng (không phải máy kiểm, không mở trình duyệt). Rút từ 2 vòng chấm mù 17/11:
    một kiểu hình lặp nhiều slide, slide dày chữ dễ tràn / đè, slide không có hình."""
    out = []; kinds = []
    for i, s in enumerate(slides, 1):
        ks = re.findall(r'<figure class="fig[^"]*" data-k="([^"]*)"', s)
        kinds.append(ks[0] if ks else '')
        body = re.sub(r'<svg.*?</svg>', ' ', s, flags=re.S)
        chu = len(' '.join(re.sub(r'<[^>]+>', ' ', body).split()))
        # v4.2 (Giang chê 16/12/2026): lưu đồ khung rộng (viewBox ≥ 520) nhét vào cột hẹp duo-wide bị bóp chữ li ti
        m = re.search(r'<div class="duo duo-wide"><div class="duo-a">.*?viewBox="0 0 (\d+) ', s, flags=re.S)
        if m and int(m.group(1)) >= 520:
            out.append('slide %d đặt hình rộng %s vào cột hẹp duo-wide: lưu đồ bị bóp nhỏ, dùng duo(hình, chữ, \'duo-fig\') hoặc đặt hình riêng một hàng.' % (i, m.group(1)))
        # v4.2 (Neon soát 16/12): hình hẹp đứng một hàng riêng phình to đẩy khối dưới khỏi màn; tiles 1 cột ≥ 5 ô trong duo tràn dọc
        mf = re.search(r'<div class="slide-body"><figure class="fig[^"]*"[^>]*><svg data-live="1" viewBox="0 0 (\d+) ', s)
        if mf and int(mf.group(1)) <= 460 and '<div class="tiles' in s:
            out.append('slide %d đặt hình khung %s một hàng riêng phía trên khối ô: hình phình to đẩy ô xuống, dùng khung rộng thấp (w ≥ 800) hoặc đưa vào duo.' % (i, mf.group(1)))
        for tm in re.finditer(r'<div class="tiles t1">(.*?)</div></div>', s, flags=re.S):
            if tm.group(1).count('class="tile ') >= 5 and 'class="duo' in s:
                out.append('slide %d có tiles 1 cột ≥ 5 ô trong duo: dễ tràn dọc, đổi sang card + li hoặc tiles 2 cột.' % i); break
        if chu > 650 and 'class="compact"' not in s:
            out.append('slide %d có %d ký tự chữ mà chưa bọc compact(...): dễ tràn dọc hoặc chữ lọt ngoài thẻ, nên compact hoặc tách slide.' % (i, chu))
    n = len(slides)
    dem = {}
    for k in kinds:
        if k and k != 'tu-ve': dem[k] = dem.get(k, 0) + 1
    for k, c in sorted(dem.items(), key=lambda x: -x[1]):
        if n >= 8 and c > max(4, n // 3) and k != 'flow_steps':
            out.append('kiểu hình "%s" dùng ở %d/%d slide: deck nhìn một khuôn, đổi bớt sang kiểu khác hợp nội dung (tra references/graphic-catalog.md).' % (k, c, n))
    if dem.get('flow_steps', 0) > max(5, n // 3):
        out.append('flow_steps dùng ở %d/%d slide: chỉ dùng cho danh sách CÓ THỨ TỰ; danh sách ngang hàng dùng ô, cây, nhánh.' % (dem['flow_steps'], n))
    i = 0
    while i < n:
        j = i
        while j + 1 < n and kinds[j + 1] and kinds[j + 1] == kinds[i] and kinds[i] != 'tu-ve': j += 1
        if j - i + 1 >= 4: out.append('slide %d-%d liền nhau cùng kiểu hình "%s": xen kiểu khác.' % (i + 1, j + 1, kinds[i]))
        i = j + 1
    return out
