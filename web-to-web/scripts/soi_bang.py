# -*- coding: utf-8 -*-
"""So mức tràn ngang của bảng giữa trang gốc và bản đã dựng, từng trang con, từng khung bảng.

Cách chạy:  python soi_bang.py <gốc.html> <mới.html> --cau-hinh <json> [--rong 1440,390]
Khung bảng: bang.khung nếu có; rỗng thì tổ tiên cuộn ngang (overflow-x auto/scroll) gần nhất của từng bang.chon (hoặc table), không có thì phần tử cha.
Mức tràn = scrollWidth - clientWidth của khung. Đo cả các khối trong trang[].kem của trang đó. In số bảng đã đo; trang 0 bảng in rõ "0 bảng".
ĐIỀU KIỆN ĐẠT: ở mọi bảng, mọi cỡ màn hình, mức tràn của bản mới không lớn hơn trang gốc quá 2px, và số khung không ít hơn trang gốc.
Dòng cuối "KẾT QUẢ: ĐẠT" (mã 0) hoặc "KẾT QUẢ: KHÔNG ĐẠT (n)" (mã 1). Sai cách gọi: mã 2.
"""
import argparse, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chung as C
from playwright.sync_api import sync_playwright

JS = """(a) => { const s0 = document.querySelector(a[0]); if (!s0) return null; let fr = [];
  // phần tử của trang con + các khối kem của trang đó (a[3])
  const goc = [s0]; for (const k of (a[3] || [])) for (const e of document.querySelectorAll(k)) goc.push(e);
  // tìm trong khối, tính CẢ chính khối (kem có thể chính là khung bảng / bảng)
  const trong = (s, q) => { const o = []; try { if (s.matches(q)) o.push(s); o.push(...s.querySelectorAll(q)); } catch (e) {} return o; };
  for (const s of goc) {
  if (a[1]) fr.push(...trong(s, a[1]));
  else for (const t of trong(s, a[2] || 'table')) { const tb = t.tagName === 'TABLE' ? t : t.querySelector('table'); if (!tb) continue; let x = tb.parentElement, f = null;
    while (x && x !== document.body) { const o = getComputedStyle(x).overflowX; if (o === 'auto' || o === 'scroll') { f = x; break; } x = x.parentElement; } fr.push(f || tb.parentElement); }
  }
  fr = fr.filter((e, i) => fr.indexOf(e) === i);
  return fr.map(e => e.scrollWidth - e.clientWidth); }"""


def do(b, url, rong, cfg, trang, la_moi):
    ctx = b.new_context(viewport={'width': rong, 'height': 900})
    pg = ctx.new_page()
    pg.goto(url, wait_until='load', timeout=90000)
    pg.wait_for_timeout(cfg.get('cho_tai_ms', 3000) + 2500)
    kq = {}
    bang = cfg.get('bang', {})
    for i, t in enumerate(trang):
        if t['cover']:
            continue
        if la_moi:
            C.mo_trang_fx(pg, i)
            pg.wait_for_timeout(1200)
        kq[t['key']] = pg.evaluate(JS, [t['chon'], bang.get('khung', ''), bang.get('chon', ''), t.get('kem') or []])
    ctx.close()
    return kq


def main():
    C.utf8()
    ap = argparse.ArgumentParser(description='So bảng tràn ngang gốc / mới.')
    ap.add_argument('goc')
    ap.add_argument('moi')
    ap.add_argument('--cau-hinh', required=True)
    ap.add_argument('--rong', default='1440,390')
    a = ap.parse_args()
    goc = C.can_file(a.goc, 'trang gốc')
    moi = C.can_file(a.moi, 'bản mới')
    cfg = C.doc_cau_hinh(a.cau_hinh)
    trang = C.cac_trang(cfg)
    try:
        rongs = [int(x) for x in a.rong.split(',') if x.strip()]
    except ValueError:
        C.dung('--rong phải là các số cách nhau bằng dấu phẩy, vd 1440,390')
    loi = []
    tong_bang = {}
    with sync_playwright() as p:
        b = C.mo_trinh_duyet(p)
        for w in rongs:
            g = do(b, goc.as_uri(), w, cfg, trang, False)
            m = do(b, moi.as_uri(), w, cfg, trang, True)
            print('Màn hình rộng %d px' % w)
            print('%-18s %-6s %-10s %-10s %s' % ('trang', 'khung', 'gốc', 'mới', 'kết luận'))
            for t in trang:
                if t['cover']:
                    continue
                ga, ma = g.get(t['key']), m.get(t['key'])
                if ga is None or ma is None:
                    loi.append('[%d] trang %s: không thấy phần tử "%s" ở %s' % (w, t['key'], t['chon'], 'gốc' if ga is None else 'bản mới'))
                    continue
                if len(ma) < len(ga):
                    loi.append('[%d] trang %s: gốc có %d khung bảng, bản mới chỉ có %d' % (w, t['key'], len(ga), len(ma)))
                tong_bang[w] = tong_bang.get(w, 0) + len(ga)
                if not ga:
                    print('%-18s %s' % (t['key'], '0 bảng (không có gì để so ở trang này)'))
                for k, x in enumerate(ga):
                    y = ma[k] if k < len(ma) else None
                    ok = y is not None and y <= x + 2
                    print('%-18s %-6d %-10s %-10s %s' % (t['key'], k + 1, x, y, 'ok' if ok else 'BẢN MỚI TRÀN HƠN'))
                    if y is not None and not ok:
                        loi.append('[%d] trang %s, bảng %d: tràn %dpx, trang gốc chỉ %dpx' % (w, t['key'], k + 1, y, x))
        b.close()
    for x in loi:
        print(' - ' + x)
    print('đã đo: %s' % ', '.join('%d bảng ở màn hình rộng %d' % (n, w) for w, n in tong_bang.items()) + ('  (0 bảng = chưa đo gì, không phải đạt)' if not any(tong_bang.values()) else ''))
    print('KẾT QUẢ: ' + ('ĐẠT' if not loi else 'KHÔNG ĐẠT (%d)' % len(loi)))
    sys.exit(0 if not loi else 1)


if __name__ == '__main__':
    main()
