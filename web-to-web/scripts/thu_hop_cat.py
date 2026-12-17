# -*- coding: utf-8 -*-
"""Thử bản đã dựng trong "hộp cát" như khi đăng lên web thật: tiêu đề Content-Security-Policy: sandbox allow-scripts allow-popups
(origin mờ, không localStorage). File được phục vụ qua page.route (không mở cổng mạng thật), đi hết các trang ở pc + dt.

Cách chạy:  python thu_hop_cat.py <mới.html> <thư mục ảnh> --cau-hinh <json> [--cho-phep-thieu <chuỗi con URL> ...] [--cho-mang]
Mặc định mọi request ra ngoài (CDN, font...) bị trả 404 để không gọi mạng; --cho-mang cho đi qua mạng thật (khi trang cần thư viện CDN).
ĐIỀU KIỆN ĐẠT (mỗi cỡ màn hình): không pageerror; không console error; không response >= 400 (trừ URL khớp --cho-phep-thieu; lỗi console "Failed to load resource" tương ứng được trừ theo số lượng);
tệp cục bộ nằm cạnh trang (chart.umd.js, ảnh, video trong thư mục con) được phục vụ thật (200), không cho thoát ra ngoài thư mục trang;
số trang đi được bằng ArrowRight = số trang cấu hình (kể cả bìa); trang nào cũng có >= 1 .fx-up; tràn ngang <= 2px.
Dòng cuối "KẾT QUẢ: ĐẠT" (mã 0) hoặc "KẾT QUẢ: KHÔNG ĐẠT (n)" (mã 1). Sai cách gọi: mã 2.
"""
import argparse, mimetypes, os, pathlib, sys, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chung as C
from playwright.sync_api import sync_playwright

GOC_GIA = 'http://thu-hop-cat.test/tri-thuc/'
U = GOC_GIA + 'bao-cao'
HDR = {'Content-Type': 'text/html; charset=utf-8', 'Content-Security-Policy': 'sandbox allow-scripts allow-popups',
       'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer'}
JS_TRANG = """(a) => { const l = [...document.querySelectorAll(a[0])]; const de = document.documentElement;
  // bìa có thể gồm nhiều khối, và khối không có thẻ thì chính nó mang lớp fx-up: đếm cả khối lẫn con của nó
  const up = l.reduce((n, t) => n + t.querySelectorAll('.fx-up').length + (t.classList.contains('fx-up') ? 1 : 0), 0);
  return { key: window.__fx ? window.__fx.pages[window.__fx.cur()].key : null, up: l.length ? up : -1, tran: de.scrollWidth - innerWidth }; }"""


def main():
    C.utf8()
    ap = argparse.ArgumentParser(description='Thử bản dựng trong hộp cát CSP.')
    ap.add_argument('moi')
    ap.add_argument('anh')
    ap.add_argument('--cau-hinh', required=True)
    ap.add_argument('--cho-phep-thieu', action='append', default=[], help='chuỗi con URL được phép trả >= 400 (nhắc lại được nhiều lần)')
    ap.add_argument('--cho-mang', action='store_true', help='cho request ra ngoài đi qua mạng thật')
    a = ap.parse_args()
    f = C.can_file(a.moi, 'bản mới')
    anh = C.duong(a.anh)
    anh.mkdir(parents=True, exist_ok=True)
    cfg = C.doc_cau_hinh(a.cau_hinh)
    trang = C.cac_trang(cfg)
    body = f.read_bytes()
    cho = cfg.get('cho_tai_ms', 3000)
    loi = []

    thu_muc = f.parent.resolve()

    def tep_canh_trang(url):
        """URL thuộc gốc giả mà tệp tương ứng nằm trong thư mục của trang (chặn .. thoát ra ngoài) thì trả (nội dung, content-type), không thì None."""
        if not url.startswith(GOC_GIA):
            return None
        rel = urllib.parse.unquote(urllib.parse.urlsplit(url).path[len('/tri-thuc/'):])
        if not rel or '\x00' in rel:
            return None
        try:
            # v3.10: so theo đường dẫn chữ (normpath), không resolve(): thư mục liên kết (junction / symlink) cạnh trang,
            # vd `thanhtuu-evidence`, trước bị trả 404. `..` thoát ra ngoài vẫn bị chặn.
            p = pathlib.Path(os.path.normpath(str(thu_muc / rel)))
            p.relative_to(thu_muc)
        except Exception:
            return None
        if not p.is_file():
            return None
        return p.read_bytes(), (mimetypes.guess_type(p.name)[0] or 'application/octet-stream')

    def xu_ly(r):
        tep = tep_canh_trang(r.request.url) if r.request.url != U else None
        if r.request.url == U:
            r.fulfill(status=200, headers=HDR, body=body)
        elif tep:
            r.fulfill(status=200, headers={'Content-Type': tep[1]}, body=tep[0])
        elif a.cho_mang and not r.request.url.startswith('http://thu-hop-cat.test/'):
            r.continue_()
        else:
            r.fulfill(status=404, body='khong co')
    with sync_playwright() as p:
        b = C.mo_trinh_duyet(p)
        for kc in ('pc', 'dt'):
            L = lambda s: loi.append('[%s] %s' % (kc, s))
            ctx = b.new_context(viewport=C.CO_MAN_HINH[kc])
            pg = ctx.new_page()
            errs, cons, thieu, da_cho = [], [], [], []
            pg.route('**/*', xu_ly)
            pg.on('pageerror', lambda e: errs.append(str(e)[:220]))
            pg.on('console', lambda m: cons.append(m.text[:200]) if m.type == 'error' else None)
            def khi_tra(r):
                if r.status >= 400:
                    if any(x in r.url for x in a.cho_phep_thieu):
                        da_cho.append(r.url)
                    else:
                        thieu.append('%d %s' % (r.status, r.url[-70:]))
            pg.on('response', khi_tra)
            pg.goto(U, wait_until='load', timeout=60000)
            pg.wait_for_timeout(cho + 2000)
            print('%s origin: %s | lớp html: %s' % (kc, pg.evaluate('origin'), pg.evaluate('document.documentElement.className')[:80]))
            (anh / ('hop-cat-%s-0.png' % kc)).write_bytes(pg.screenshot())
            thay = []
            if not pg.evaluate('!!window.__fx'):
                L('không có window.__fx: lõi chưa chạy trong hộp cát')
            else:
                for i, t in enumerate(trang):
                    if i > 0:
                        pg.keyboard.press('ArrowRight')
                    pg.wait_for_timeout(1800)
                    s = pg.evaluate(JS_TRANG, [t['chon']])
                    if s['key'] and s['key'] not in thay:
                        thay.append(s['key'])
                    if s['up'] < 1:
                        L('trang %s: không có .fx-up nào' % t['key'])
                    if s['tran'] > 2:
                        L('trang %s: tràn ngang %dpx' % (t['key'], s['tran']))
                    if i in (1, len(trang) - 1):
                        (anh / ('hop-cat-%s-%02d.png' % (kc, i))).write_bytes(pg.screenshot())
                    print('%s trang %d/%d %-16s | đang ở %s | .fx-up %d | tràn %d' % (kc, i + 1, len(trang), t['key'], s['key'], s['up'], s['tran']))
                if len(thay) != len(trang):
                    L('đi được %d trang, cấu hình có %d: %s' % (len(thay), len(trang), thay))
            if errs:
                L('lỗi JS: %s' % errs[:3])
            # lỗi "Failed to load resource" do URL đã cho phép thiếu sinh ra thì không tính (console không có URL nên trừ theo số lượng)
            tai_hong = [x for x in cons if 'Failed to load resource' in x]
            cons = [x for x in cons if 'Failed to load resource' not in x] + tai_hong[:max(0, len(tai_hong) - len(da_cho))]
            if cons:
                L('lỗi console: %s' % sorted(set(cons))[:3])
            if thieu:
                L('response >= 400: %s' % sorted(set(thieu))[:5])
            print('%s LỖI JS %d | CONSOLE %d | TẢI HỎNG %d' % (kc, len(errs), len(cons), len(thieu)))
            ctx.close()
        b.close()
    for x in loi:
        print(' - ' + x)
    print('KẾT QUẢ: ' + ('ĐẠT' if not loi else 'KHÔNG ĐẠT (%d)' % len(loi)))
    sys.exit(0 if not loi else 1)


if __name__ == '__main__':
    main()
