# -*- coding: utf-8 -*-
"""Kiểm cứng deck trước khi báo xong. Chạy: python3 validate_deck.py <file.html>. Thoát mã 1 nếu có lỗi.
Luật cứng: MỌI slide phải có (1) ít nhất 1 hình SVG trong fig(...), (2) ít nhất 1 chuyển động LẶP gắn với số liệu,
(3) ít nhất 3 phần tử hiện dần. Dải quét nền (sweep) không được tính là chuyển động lặp."""
import sys
for _s in (sys.stdout, sys.stderr):  # V001: in tiếng Việt không hỏng bảng mã trên Windows (cp1252)
    try: _s.reconfigure(encoding='utf-8')
    except Exception: pass
import re, sys
from html.parser import HTMLParser
h = open(sys.argv[1], encoding='utf-8').read(); errs = []
LOOP = ['animateMotion', 'pulse', 'ring-wave', 'orbit', 'dash-flow', 'blink', 'spin', 'z-mark', 'repeatCount="indefinite"', 'class="gy', 'class="gx', ' gy ', ' gx ']
ids = [int(x) for x in re.findall(r'<section class="slide[^"]*" id="s(\d+)"', h)]
if ids != list(range(1, len(ids) + 1)): errs.append('id slide không liên tục: %s' % ids)
secs = re.findall(r'<section.*?</section>', h, re.S)
for i, s in enumerate(secs, 1):
    op = s[:s.index('>')]
    if 'data-section-vi="' not in op or 'data-title-vi="' not in op: errs.append('slide %d thiếu data-section-vi / data-title-vi' % i)
    if s.count('step-item') < 3: errs.append('slide %d có dưới 3 phần tử hiện dần' % i)
    if 'class="fig' not in s: errs.append('slide %d KHÔNG có hình SVG (fig). Mọi slide bắt buộc có biểu đồ hoặc sơ đồ' % i)
    body = re.sub(r'<g clip-path="url\(#swc\d+\)" class="sweep">.*?</g>', '', s, flags=re.S)
    if not any(k in body for k in LOOP): errs.append('slide %d KHÔNG có chuyển động lặp gắn số liệu (mover, pulse_dot, orbit, dash-flow...)' % i)
    # v3.4: nét đứt chạy + pathLength → gạch bật/tắt như tia chớp (Giang chê 16/11/2026)
    nflash = len([t for t in re.findall(r'<[a-z]+\b[^>]*>', s) if re.search(r'class="[^"]*\bdash-flow\b', t) and 'pathLength' in t])
    if nflash: errs.append('slide %d có %d gạch nét đứt chạy (dash-flow) mang pathLength → gạch chớp như tia chớp. Dựng lại bằng gfx.path bản 3.4, không tự viết pathLength cho dash-flow' % (i, nflash))
for t in ['TODO', 'Lorem', '[XX]', '{{', 'NSLIDE']:
    if t in h: errs.append('còn chuỗi giữ chỗ: %s' % t)
if h.count('class="slide cover active"') + h.count('class="slide active"') != 1: errs.append('phải có đúng 1 slide active lúc mở')
for need in ['@keyframes glow', 'data-live', '.ring-wave.rw2', 'prefers-color-scheme: dark', ':root[data-theme="dark"]', 'id="motionBtn"', 'html.no-motion', 'breatheY', '.compact .row', 'mv-halo']:
    if need not in h: errs.append('khung cũ, thiếu: %s (dùng deck-shell.html bản v4.0)' % need)
if 'fill-opacity: .55' in h:
    errs.append('khung cũ dùng sóng đĩa đặc fill-opacity: .55 che dữ liệu (dựng lại bằng deck-shell.html v4.0)')
if 'prefers-reduced-motion: reduce' in h: errs.append('khung còn tự tắt hiệu ứng theo cài đặt máy (prefers-reduced-motion). Máy Windows tắt "hiệu ứng hoạt hình" sẽ thấy deck đứng im')
# V025: deck phải tự đủ, không tải gì từ mạng (phông nhúng base64)
Q = r"""["']?"""
for pat, why in [(r'<link[^>]+href=' + Q + r'https?:', 'thẻ <link> tải từ mạng'), (r'<script[^>]+src=' + Q + r'https?:', 'thẻ <script src> tải từ mạng'),
                 (r'url\(\s*' + Q + r'https?:', 'CSS url() tải từ mạng'), (r'@import', '@import CSS'), (r'<(?:img|iframe|source|video|audio)[^>]+src=' + Q + r'https?:', 'ảnh/khung/media tải từ mạng'),
                 (r'fonts\.(?:googleapis|gstatic)\.com', 'còn tham chiếu Google Fonts')]:
    if re.search(pat, h): errs.append('deck gọi ra ngoài (%s). Phông phải nhúng base64 woff2 bằng deck_kit.build' % why)
if 'data:font/woff2;base64' not in h: errs.append('chưa nhúng phông (thiếu @font-face data:font/woff2). Dựng lại bằng deck_kit.build với assets/fonts/')
VOID = {'meta', 'link', 'br', 'img', 'input', 'hr', 'circle', 'rect', 'line', 'path', 'polygon', 'animatemotion', 'animate', 'animatetransform', 'stop'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st = []; s.err = []
    def handle_starttag(s, t, a):
        if t not in VOID: s.st.append(t)
    def handle_startendtag(s, t, a): pass
    def handle_endtag(s, t):
        if t in VOID: return
        if not s.st or s.st[-1] != t: s.err.append('thẻ đóng lệch </%s> ở dòng %d' % (t, s.getpos()[0]))
        else: s.st.pop()
p = P(); p.feed(h); errs += p.err[:5]
if p.st: errs.append('thẻ chưa đóng: %s' % p.st[-5:])
if errs:
    print('KHÔNG ĐẠT (%d lỗi):' % len(errs)); [print(' -', e) for e in errs]; sys.exit(1)
print('ĐẠT: %d slide, mọi slide có hình và chuyển động lặp, %d KB' % (len(ids), len(h) // 1024))
