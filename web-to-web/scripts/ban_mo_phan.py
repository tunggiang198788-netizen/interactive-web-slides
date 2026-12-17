# -*- coding: utf-8 -*-
"""Tạo bản sao của trang đã dựng, mở thẳng vào 1 trang con (để bộ soát giao diện đo từng trang, không chỉ trang bìa).

Cách chạy:  python ban_mo_phan.py <mới.html> <thư mục ra> <key> [<key> ...]
Việc làm:   mỗi key (id của trang con, hoặc p<số> với trang chọn bằng bộ chọn) ra 1 thư mục con <ra>/<key>/trang.html; chèn một đoạn script
            đặt location.hash ngay trước thẻ script id="fx-js" (nhận cả thẻ có nonce / thuộc tính khác; chép nonce sang script chèn;
            trang CSP theo mã băm thì thêm mã băm đoạn chèn vào thẻ meta của BẢN SAO). Chỉ chèn khi trang chưa có hash.
            Cũng in địa chỉ <file>#<key>: mở bằng địa chỉ này thì không cần đoạn chèn (lõi tự đọc hash).
ĐIỀU KIỆN ĐẠT: mọi key đều ra file, mã thoát 0. Không thấy thẻ script id="fx-js" (trang chưa được dựng) hoặc key sai dạng: mã thoát 2.
"""
import argparse, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chung as C
import dung_trang_con as D

MOC = re.compile(r'<script\b[^>]*\bid\s*=\s*["\']?fx-js["\']?[^>]*>', re.I)  # thẻ fx-js, kể cả khi có nonce / thuộc tính khác


def main():
    C.utf8()
    ap = argparse.ArgumentParser(description='Bản sao mở thẳng vào 1 trang con.')
    ap.add_argument('moi')
    ap.add_argument('ra')
    ap.add_argument('key', nargs='+')
    a = ap.parse_args()
    src = C.can_file(a.moi, 'trang đã dựng').read_bytes().decode('utf-8')
    m = MOC.search(src)
    if not m:
        C.dung('Không thấy thẻ script id="fx-js" trong trang: trang chưa được dựng bằng dung_trang_con.py?')
    nonce = re.search(r'\bnonce\s*=\s*["\']?([A-Za-z0-9+/=_-]+)', m.group(0), re.I)
    tn = ' nonce="%s"' % nonce.group(1) if nonce else ''
    ra = C.duong(a.ra)
    for k in a.key:
        if not re.fullmatch(r'[A-Za-z0-9_-]+', k):
            C.dung('Key sai dạng (chỉ chữ không dấu, số, gạch): %s' % k)
        d = ra / k
        d.mkdir(parents=True, exist_ok=True)
        nd = "if(!location.hash)history.replaceState(null,'',%s)" % json.dumps('#' + k)
        moi = src[:m.start()] + '<script%s>%s</script>' % (tn, nd) + src[m.start():]
        if not nonce and D._phan_tich_csp(src):
            # CSP theo mã băm / cấm hẳn: thêm mã băm của đoạn chèn vào thẻ meta của BẢN SAO này (bản dựng gốc không đổi)
            ns, nc, hs, hc = D.nonce_cua_trang(src, True)
            if hs:
                meta_moi, _ = D.sua_meta_csp(src, [D.sha256_b64(nd)], [])
                moi = moi.replace(D._phan_tich_csp(src)['meta'], meta_moi, 1)
        with open(d / 'trang.html', 'w', encoding='utf-8', newline='') as f:
            f.write(moi)
        print('ok', k, '->', d / 'trang.html', '(địa chỉ mở thẳng: %s#%s)' % ((d / 'trang.html').as_uri(), k))


if __name__ == '__main__':
    main()
