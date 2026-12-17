# -*- coding: utf-8 -*-
"""V4 (gốc từ bản thử của Codex): chia trang kiểu tài liệu theo h2. Sinh `kem` cho từng h2 = các khối anh em đứng sau nó tới trước h2 kế tiếp.
Không bọc, không sửa DOM gốc (listener và quan hệ cha con của trang giữ nguyên); lõi nhận chính h2 làm đầu phần.

Chạy:  python nhom_h2.py <gốc.html> --cau-hinh <config gốc h2> --ra <config mới>
  config gốc h2: phan.chon khớp đúng các h2 (vd "article > h2"), trang[] = id của từng h2 theo thứ tự DOM; khao_sat.py tự ghi file này
  (trang-con.config.h2.nhap.json) khi gặp trang kiểu tài liệu. Bìa (nếu có) khai trong config gốc.
Chỉ nhận các h2 có id duy nhất, cùng cha, khai đủ và đúng thứ tự DOM; có chữ trần giữa các h2 thì từ chối (không tự giấu nội dung).
File ra phải là file mới, không tự ghi đè. Cấu hình sinh ra tắt đếm số và chấm nhịp (tài liệu đọc).
ĐIỀU KIỆN ĐẠT: in "KẾT QUẢ: ĐẠT …", mã 0. Không nhóm được / sai cách gọi: lời tiếng Việt, mã 2.
Giới hạn: ranh giới nhóm không tự cập nhật khi trang gốc thêm h2 mới lúc chạy.
"""
import argparse, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chung as C
from playwright.sync_api import sync_playwright

JS = r"""c => {
  const hs = [...document.querySelectorAll(c.phan.chon)];
  if (hs.length < 2 || hs.length !== c.trang.length) throw Error('Số h2 phải bằng số trang cấu hình và từ 2 trở lên');
  const cha = hs[0].parentElement;
  hs.forEach((h,i) => {
    if (h.tagName !== 'H2' || h.parentElement !== cha || !/^[A-Za-z0-9_-]+$/.test(h.id) || h.id !== c.trang[i].id || document.querySelectorAll('[id="'+h.id+'"]').length !== 1)
      throw Error('Mỗi trang phải dùng id h2 duy nhất, cùng cha, đúng thứ tự DOM');
  });
  if ([...cha.querySelectorAll(':scope > h2')].length !== hs.length) throw Error('Cấu hình bỏ sót h2 cùng cha');
  if ([...cha.childNodes].some(n=>n.nodeType===3 && n.textContent.trim())) throw Error('Có chữ trần giữa h2: chưa hỗ trợ; không tự giấu nội dung');
  return hs.map((h,i) => {
    let s = '[id="'+h.id+'"] ~ :not(h2):not(script):not(style)';
    if(hs[i+1]) s += ':not([id="'+hs[i+1].id+'"] ~ *)';
    return document.querySelectorAll(s).length ? [s] : [];
  });
}"""


def main():
    C.utf8()
    ap = argparse.ArgumentParser(description='Chia trang tài liệu theo h2: sinh kem cho từng h2 (trang gốc không đổi).')
    ap.add_argument('goc'); ap.add_argument('--cau-hinh', required=True); ap.add_argument('--ra', required=True)
    a = ap.parse_args(); src = C.can_file(a.goc, 'trang gốc'); dst = C.duong(a.ra)
    if dst.exists():
        C.dung('File ra đã có: %s — chọn tên mới (không ghi đè).' % dst)
    c = C.doc_cau_hinh(a.cau_hinh)
    with sync_playwright() as p:
        b = C.mo_trinh_duyet(p); pg = b.new_page()
        pg.route('http://**/*', lambda r: r.abort()); pg.route('https://**/*', lambda r: r.abort())
        try:
            pg.goto(src.as_uri(), timeout=30000); pg.wait_for_timeout(c.get('cho_tai_ms', 3000))
            groups = pg.evaluate(JS, c)
        except Exception as e:
            b.close()
            C.dung('Không nhóm được h2: ' + str(e).splitlines()[0])
        b.close()
    for t, kem in zip(c['trang'], groups):
        t['kem'] = kem
    c.setdefault('so_lon', {})['dem'] = False
    c['cham_nhip'] = False
    loi = C.kiem_cau_hinh(c)
    if loi:
        C.dung('Cấu hình sinh ra sai %d chỗ:\n  - %s' % (len(loi), '\n  - '.join(loi)))
    dst.write_text(json.dumps(c, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Đã ghi %s' % dst)
    print('KẾT QUẢ: ĐẠT — đã nhóm %d h2 bằng kem; trang gốc không đổi' % len(groups))


if __name__ == '__main__':
    main()
