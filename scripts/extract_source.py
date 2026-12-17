# -*- coding: utf-8 -*-
"""Trích nội dung nguồn ra thư mục <ra>/ trước khi viết deck. Chạy: python3 extract_source.py <file_hoặc_url> <thư_mục_ra>
Tạo: text.txt (chữ người đọc thấy), data-*.json (khối dữ liệu nhúng trong HTML nếu có), bao-cao.txt (tóm tắt độ đủ).
- .md .txt: đọc thẳng.  - .pdf: pdftotext, nếu thiếu thì pypdf.  - .docx: đọc XML trong file.
- .html / URL: MỞ BẰNG TRÌNH DUYỆT để chạy JavaScript rồi mới lấy chữ (nhiều báo cáo dựng nội dung bằng JS,
  đọc tĩnh sẽ gần như rỗng), đồng thời tách mọi <script type="application/json"> ra file riêng. Ưu tiên số trong JSON."""
import sys
for _s in (sys.stdout, sys.stderr):  # V001: in tiếng Việt không hỏng bảng mã trên Windows (cp1252)
    try: _s.reconfigure(encoding='utf-8')
    except Exception: pass
import os, re, sys, json, html, zipfile, subprocess, asyncio
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); notes = []
def save(name, s): open(os.path.join(OUT, name), 'w', encoding='utf-8').write(s)
def static_text(h):
    h = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', h, flags=re.S)
    t = re.sub(r'<br\s*/?>|</(p|div|li|tr|h\d|section|td|th)>', '\n', h); t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\n{2,}', '\n', '\n'.join(' '.join(l.split()) for l in t.split('\n')))
async def render(url):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        cp = os.environ.get('CHROME_PATH')
        if cp and not os.path.isfile(cp): cp = None
        if not cp:  # v3.10: như screenshot_check, máy thiếu Chromium của Playwright thì tự dò Chrome / Edge cài sẵn
            try: own = p.chromium.executable_path
            except Exception: own = ''
            if not (own and os.path.isfile(own)):
                for base in filter(None, [os.environ.get(e) for e in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA')]):
                    for rel in (('Google', 'Chrome', 'Application', 'chrome.exe'), ('Microsoft', 'Edge', 'Application', 'msedge.exe')):
                        f = os.path.join(base, *rel)
                        if not cp and os.path.isfile(f): cp = f
        b = await (p.chromium.launch(executable_path=cp, args=['--no-sandbox']) if cp else p.chromium.launch())
        pg = await b.new_page(); await pg.goto(url, wait_until='networkidle'); await pg.wait_for_timeout(1500)
        t, raw = await pg.evaluate('document.body.innerText'), await pg.content(); await b.close(); return t, raw
low = SRC.lower()
if low.startswith('http') or low.endswith(('.html', '.htm')):
    url = SRC if low.startswith('http') else 'file://' + os.path.abspath(SRC)
    raw0 = '' if low.startswith('http') else open(SRC, encoding='utf-8', errors='ignore').read()
    try:
        text, raw = asyncio.run(render(url))
    except Exception as e:
        notes.append('KHÔNG mở được bằng trình duyệt (%s). Chỉ có chữ đọc tĩnh, có thể thiếu nội dung dựng bằng JS.' % e)
        text, raw = static_text(raw0), raw0
    st = len(static_text(raw0 or raw))
    if raw0 and st < 0.3 * len(text): notes.append('Trang dựng nội dung bằng JavaScript: đọc tĩnh chỉ được %d ký tự, mở trình duyệt được %d ký tự.' % (st, len(text)))
    for k, m in enumerate(re.finditer(r'<script([^>]*type="application/(?:ld\+)?json"[^>]*)>(.*?)</script>', raw0 or raw, re.S)):
        try:
            idm = re.search(r'id="([^"]+)"', m.group(1)); obj = json.loads(m.group(2)); name = 'data-%s.json' % (idm.group(1) if idm else k)
            save(name, json.dumps(obj, ensure_ascii=False, indent=1)); notes.append('Có khối dữ liệu nhúng: %s (%d ký tự). Lấy số từ đây, không gõ lại tay.' % (name, len(m.group(2))))
        except Exception: pass
elif low.endswith('.pdf'):
    try: text = subprocess.run(['pdftotext', '-layout', SRC, '-'], capture_output=True, text=True, check=True).stdout
    except Exception:
        from pypdf import PdfReader; text = '\n'.join((pg.extract_text() or '') for pg in PdfReader(SRC).pages)
    if len(text.strip()) < 200: notes.append('PDF gần như không có chữ: có thể là bản scan, cần OCR trước.')
elif low.endswith('.docx'):
    x = zipfile.ZipFile(SRC).read('word/document.xml').decode('utf-8')
    text = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'</w:p>', '\n', x)))
else:
    text = open(SRC, encoding='utf-8', errors='ignore').read()
save('text.txt', text)
nums = re.findall(r'\d[\d.,]*', text)
notes.insert(0, 'Chữ lấy được: %d ký tự, %d con số.' % (len(text), len(nums)))
if len(text) < 500: notes.append('CẢNH BÁO: quá ít chữ. Dừng lại kiểm nguồn, không viết deck từ nguồn rỗng.')
save('bao-cao.txt', '\n'.join(notes)); print('\n'.join(notes))
