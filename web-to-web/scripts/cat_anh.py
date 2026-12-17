# -*- coding: utf-8 -*-
"""Cắt ảnh / font / video / âm thanh nhúng base64 khỏi bản sao để bộ lint đọc được (nó bỏ file lớn).

Cách chạy:  python cat_anh.py <vào.html> <ra.html>
Việc làm:   thay mọi data:(image|font|video|audio)/...;base64,... bằng "data:x". File vào không bị sửa; từ chối khi ra trùng vào.
ĐIỀU KIỆN ĐẠT: ghi được file ra, mã thoát 0 (in dung lượng trước / sau). Sai cách gọi: mã 2.
"""
import argparse, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chung as C


def main():
    C.utf8()
    ap = argparse.ArgumentParser(description='Cắt base64 nhúng khỏi bản sao HTML.')
    ap.add_argument('vao')
    ap.add_argument('ra')
    a = ap.parse_args()
    vao = C.can_file(a.vao, 'file vào')
    ra = C.duong(a.ra)
    if ra == vao:
        C.dung('File ra trùng file vào, từ chối để khỏi ghi đè bản gốc: %s' % ra)
    s = vao.read_text(encoding='utf-8')
    t = re.sub(r'data:(image|font|video|audio)/[a-zA-Z0-9.+-]+;base64,[A-Za-z0-9+/=]+', 'data:x', s)
    ra.parent.mkdir(parents=True, exist_ok=True)
    ra.write_text(t, encoding='utf-8')
    print('trước %d KB, sau %d KB -> %s' % (len(s.encode('utf-8')) // 1024, len(t.encode('utf-8')) // 1024, ra))


if __name__ == '__main__':
    main()
