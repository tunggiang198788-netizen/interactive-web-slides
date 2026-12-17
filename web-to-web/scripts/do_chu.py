# -*- coding: utf-8 -*-
"""Bảng cỡ chữ của 1 hoặc 2 trang: cỡ px -> số ký tự hiện ra, phần trăm, và tổng phần trăm chữ dưới 13px. Chỉ để đọc.

Cách chạy:  python do_chu.py <trang.html> [<trang2.html>] [--cau-hinh <json>] [--rong 1440]
Có --cau-hinh: đo từng trang con (bìa + các phần) rồi cộng lại, đúng chữ đang hiện ở mỗi trang (trang đã dựng thì mở từng trang bằng window.__fx.show).
Không có: đo toàn bộ chữ đang hiện của trang ở trạng thái vừa tải.
ĐIỀU KIỆN ĐẠT: không có (chỉ để đọc); luôn mã thoát 0 trừ khi sai cách gọi (mã 2).
"""
import argparse, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chung as C
from playwright.sync_api import sync_playwright


def do(b, f, cfg, rong):
    ctx = b.new_context(viewport={'width': rong, 'height': 900})
    pg = ctx.new_page()
    pg.goto(C.url_file(f), wait_until='load', timeout=90000)
    pg.wait_for_timeout((cfg.get('cho_tai_ms', 3000) if cfg else 3000) + 2500)
    tot = {'px': {}, 'tong': 0, 'nho': 0, 'emoji': 0, 'bang': 0}
    print('[%s]' % f.name)

    def cong(r):
        for k, v in r['px'].items():
            tot['px'][k] = tot['px'].get(k, 0) + v
        for k in ('tong', 'nho', 'emoji'):
            tot[k] += r[k]
    if not cfg:
        r = pg.evaluate(C.JS_CO_CHU, None)
        tot['bang'] += r.get('bang', 0)
        cong(r)
    else:
        co_fx = pg.evaluate('!!window.__fx')
        for i, t in enumerate(C.cac_trang(cfg)):
            if co_fx:
                C.mo_trang_fx(pg, i)
                pg.wait_for_timeout(1500)
            r = pg.evaluate(C.JS_CO_CHU, [t['chon']] + list(t.get('kem') or []))  # phần tử của trang + các khối kem của trang đó
            tot['bang'] += r.get('bang', 0)
            print('  trang %-16s %d ký tự, %s' % (t['key'], r['tong'], '%d bảng' % r.get('bang', 0) if r.get('bang') else '0 bảng'))
            cong(r)
    ctx.close()
    return tot


def main():
    C.utf8()
    ap = argparse.ArgumentParser(description='Bảng cỡ chữ.')
    ap.add_argument('trang', nargs='+')
    ap.add_argument('--cau-hinh')
    ap.add_argument('--rong', type=int, default=1440)
    a = ap.parse_args()
    if len(a.trang) > 2:
        C.dung('Chỉ nhận 1 hoặc 2 trang.')
    cfg = C.doc_cau_hinh(a.cau_hinh) if a.cau_hinh else None
    files = [C.can_file(t, 'trang') for t in a.trang]
    with sync_playwright() as p:
        b = C.mo_trinh_duyet(p)
        kq = [do(b, f, cfg, a.rong) for f in files]
        b.close()
    cs = sorted({int(k) for r in kq for k in r['px']}, reverse=True)
    print('Bảng cỡ chữ (px -> số ký tự hiện, %% tổng) ở màn hình rộng %d' % a.rong)
    print('%-8s' % 'px' + ''.join('%-34s' % f.name[:32] for f in files))
    for c in cs:
        dong = '%-8s' % (str(c) + ('  <13' if c < 13 else ''))
        for r in kq:
            n = r['px'].get(str(c), 0)
            dong += '%-34s' % ('%d  (%.1f%%)' % (n, 100.0 * n / r['tong']) if r['tong'] else '0')
        print(dong)
    print('%-8s' % 'TỔNG' + ''.join('%-34s' % ('%d ký tự' % r['tong']) for r in kq))
    print('%-8s' % 'dưới13' + ''.join('%-34s' % ('%d  (%.1f%%)' % (r['nho'], 100.0 * r['nho'] / r['tong'] if r['tong'] else 0)) for r in kq))
    print('%-8s' % 'emoji' + ''.join('%-34s' % str(r['emoji']) for r in kq))
    print('%-8s' % 'bảng' + ''.join('%-34s' % ('%d bảng' % r['bang'] if r['bang'] else '0 bảng') for r in kq))


if __name__ == '__main__':
    main()
