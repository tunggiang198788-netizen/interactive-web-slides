# -*- coding: utf-8 -*-
"""So bố cục 2 BẢN ĐÃ DỰNG (vd bản cũ và bản dựng bằng bộ mới) ở trạng thái đứng yên (lớp fx-still, pc 1440x900).

Cách chạy:  python so_bo_cuc.py <a.html> <b.html> --cau-hinh <json> [--sai-so 2]
Đi từng trang chỉ bằng phím ArrowRight (bản cũ có thể không có window.__fx), chờ 3500 ms. Lấy khung (x, y, rộng, cao so với trang, làm tròn) của:
phần đang mở (bìa: khối bìa), mọi thẻ (cấu hình "the") đang thấy trong đó (tối đa 80), tiêu đề h1-h3, mọi table, canvas, svg cao >= 60.
ĐIỀU KIỆN ĐẠT: ở mọi trang, số khối và loại khối giống nhau, và khối nào cũng lệch không quá --sai-so px (mặc định 2) ở cả 4 số.
In tối đa 15 khối lệch. Dòng cuối "KẾT QUẢ: ĐẠT" (mã 0) hoặc "KẾT QUẢ: KHÔNG ĐẠT (n)" (mã 1). Sai cách gọi: mã 2.
"""
import argparse, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chung as C
from playwright.sync_api import sync_playwright

JS = """(a) => { const s = document.querySelector(a[0]); const out = []; if (!s) return null;
  const ok = e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden';
  const add = (k, e) => { const r = e.getBoundingClientRect(); if (r.width <= 0 && r.height <= 0) return; out.push([k, Math.round(r.left + scrollX), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height)]); };
  add('phan', s);
  if (a[1]) { let n = 0; for (const e of s.querySelectorAll(a[1])) { if (ok(e) && n < 80) { add('the', e); n++; } } }
  for (const e of s.querySelectorAll('h1,h2,h3')) if (ok(e)) add('tieude', e);
  for (const e of s.querySelectorAll('table')) if (ok(e)) add('bang', e);
  for (const e of s.querySelectorAll('canvas')) if (ok(e)) add('canvas', e);
  for (const e of s.querySelectorAll('svg')) if (ok(e) && e.getBoundingClientRect().height >= 60 && !e.closest('#fx-ctl')) add('svg', e);
  return out; }"""


def do(b, f, cfg, trang):
    ctx = b.new_context(viewport=C.CO_MAN_HINH['pc'])
    ctx.add_init_script(C.INIT_DUNG_YEN)
    pg = ctx.new_page()
    pg.goto(f.as_uri(), wait_until='load', timeout=90000)
    pg.wait_for_timeout(cfg.get('cho_tai_ms', 3000) + 2500)
    kq = []
    for i, t in enumerate(trang):
        if i > 0:
            pg.keyboard.press('ArrowRight')
        pg.wait_for_timeout(3500)
        pg.evaluate('window.scrollTo(0, 0)')
        pg.wait_for_timeout(200)
        kq.append(pg.evaluate(JS, [t['chon'], cfg.get('the', '')]))
    ctx.close()
    return kq


def main():
    C.utf8()
    ap = argparse.ArgumentParser(description='So bố cục 2 bản đã dựng.')
    ap.add_argument('a')
    ap.add_argument('b')
    ap.add_argument('--cau-hinh', required=True)
    ap.add_argument('--sai-so', type=float, default=2)
    a = ap.parse_args()
    fa, fb = C.can_file(a.a, 'bản a'), C.can_file(a.b, 'bản b')
    cfg = C.doc_cau_hinh(a.cau_hinh)
    trang = C.cac_trang(cfg)
    with sync_playwright() as p:
        br = C.mo_trinh_duyet(p)
        ka, kb = do(br, fa, cfg, trang), do(br, fb, cfg, trang)
        br.close()
    loi, lech, tong_khoi = [], [], 0
    for i, t in enumerate(trang):
        A, B = ka[i], kb[i]
        if A is None or B is None:
            loi.append('trang %s: không thấy phần tử "%s" ở bản %s' % (t['key'], t['chon'], 'a' if A is None else 'b'))
            continue
        tong_khoi += len(A)
        if len(A) != len(B) or [x[0] for x in A] != [x[0] for x in B]:
            dem = lambda L: ', '.join('%s×%d' % (k, sum(1 for x in L if x[0] == k)) for k in sorted({x[0] for x in L}))
            loi.append('trang %s: số khối khác: a [%s] / b [%s]' % (t['key'], dem(A), dem(B)))
            continue
        for k, (x, y) in enumerate(zip(A, B)):
            d = max(abs(x[j] - y[j]) for j in range(1, 5))
            if d > a.sai_so:
                lech.append('trang %s, khối %d (%s): a %s / b %s, lệch %dpx' % (t['key'], k + 1, x[0], x[1:], y[1:], d))
        print('trang %-16s %d khối so xong' % (t['key'], len(A)))
    for x in lech[:15]:
        loi.append(x)
    if len(lech) > 15:
        loi.append('... và %d khối lệch nữa' % (len(lech) - 15))
    nloi = len(loi) - min(len(lech), 15) - (1 if len(lech) > 15 else 0) + len(lech)
    for x in loi:
        print(' - ' + x)
    print('Tổng %d khối đã so, %d khối lệch quá %s px' % (tong_khoi, len(lech), a.sai_so))
    print('KẾT QUẢ: ' + ('ĐẠT' if not loi else 'KHÔNG ĐẠT (%d)' % nloi))
    sys.exit(0 if not loi else 1)


if __name__ == '__main__':
    main()
