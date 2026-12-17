# -*- coding: utf-8 -*-
"""Dựng bản "trang con có chuyển động" từ MỘT trang web có sẵn, giữ nguyên trang gốc.

Chạy:  python dung_trang_con.py <trang-goc.html> <file-ra.html> --cau-hinh <trang-con.config.json> [--chinh-chu <chinh-chu.css>] [--ghi-de]

Việc làm: chép trang gốc, chèn 4 khối ngay trước </body> (xem ../GIAO-KEO.md mục 2):
  <style id="fx-css"> lõi + luật sinh từ bộ chọn trong cấu hình · <style id="fx-chinh-chu"> · <script id="fx-cfg"> · <script id="fx-js">
Không sửa byte nào khác của trang gốc; gỡ 4 khối là về y trang cũ.

Hàng rào (thoát mã 2, không ghi gì):
  - file ra trùng trang gốc (so đường dẫn đã chuẩn hoá, kể cả khác chữ hoa / thường, liên kết tắt)
  - file ra đã tồn tại, trừ khi tên có "_nhap" VÀ có cờ --ghi-de (bản đã giao không bao giờ bị ghi đè)
  - trang gốc đã có lớp hiệu ứng (đã dựng rồi)
  - cấu hình sai khuôn; chinh-chu.css chứa </style
  - id của trang con xuất hiện nhiều hơn 1 lần trong trang gốc (trang con sẽ mất khối nội dung)
  - CSP theo mã băm / cấm hẳn: dừng, trừ khi có --them-hash-csp (thêm mã băm vào thẻ meta của BẢN DỰNG, trang gốc không đổi)
  - (V4) trang có NHIỀU thẻ meta CSP, hoặc 1 chỉ thị script / style / default-src khai lặp: dừng (trình duyệt áp mọi thẻ và chỉ dùng chỉ thị đầu)
Giữ nguyên ký tự xuống dòng (CRLF) của trang gốc.
(V4) Trang gốc dẫn tới tệp tương đối (src / href không phải http, data:, #…): in 1 dòng nhắc để bản dựng cạnh trang gốc hoặc chép kèm tệp.
"""
import argparse, base64, hashlib, html, json, os, pathlib, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chung

GOC = pathlib.Path(__file__).resolve().parent.parent


def luat_tu_cau_hinh(c):
    """Sinh phần CSS phụ thuộc bộ chọn của trang. Dùng :is() để nhận cả bộ chọn có dấu phẩy."""
    m = c.get('mau', {})
    r = ['html.fx-on { --fx-a: %s; --fx-b: %s; --fx-surface: %s; --fx-ink: %s; --fx-line: %s; }' % (
        m.get('nhan', '#2563eb'), m.get('phu', '#06b6d4'), m.get('nen_noi', '#ffffff'), m.get('chu', '#0f172a'), m.get('vien', 'rgba(15, 23, 42, .12)'))]
    sec = c['phan']['chon']
    r.append('html.fx-on :is(%s):not(.fx-cur):not(.fx-cur-anc):not(.fx-cur :is(%s)) { display: none !important; }' % (sec, sec))
    # --fx-day: lõi đo chiều cao thanh cố định đáy (nút "Mua ngay"…) để cuộn hết vẫn thấy thẻ cuối
    r.append('html.fx-on :is(%s) { padding-bottom: calc(120px + var(--fx-day, 0px)); }' % (c['phan'].get('dem_day') or 'body'))
    if c['phan'].get('vua_man'):
        # phần cao 100vh: phần đang mở co vào vùng nhìn thấy (--fx-vua do lõi đo); nội dung dài hơn thì phần tự dài ra
        vm = c['phan']['vua_man']
        # V4.1: danh sách id thì chỉ các phần đó bị kéo cao bằng màn hình (phần ngắn không bị kéo giãn, khoảng trống không phình ra ở màn rộng)
        sec_vm = ', '.join('[id="%s"]' % i.replace('"', '') for i in vm) if isinstance(vm, list) else sec
        r.append('html.fx-on.fx-vua :is(%s).fx-cur { height: auto !important; min-height: var(--fx-vua, 100vh) !important; max-height: none !important; box-sizing: border-box; }' % sec_vm)
    kem = [s for t in c['trang'] for s in (t.get('kem') or [])]
    if kem:
        r.append('html.fx-on :is(%s):not(.fx-cur-kem) { display: none !important; }' % ', '.join(kem))
    b = c.get('bia')
    if b:
        r.append('html.fx-on:not(.fx-first) :is(%s) { display: none !important; }' % b['chon'])
        if b.get('an_kem'):
            r.append('html.fx-on.fx-first :is(%s) { display: none !important; }' % ', '.join(b['an_kem']))
        if b.get('can_giua'):
            # v3.10: chừa đáy 84 px cho thanh nút nổi (#fx-ctl cao ~48 px, cách đáy 18 px): bìa căn giữa từng bị thanh nút
            # đè nút của trang gốc ở đáy bìa (vd "Tự chạy so sánh", chấm mù 17/11)
            r.append('html.fx-on.fx-first :is(%s) { display: flex; flex-direction: column; justify-content: center; min-height: calc(100vh - %dpx); padding-bottom: max(84px, var(--fx-pb-bia, 0px)); box-sizing: border-box; }'
                     % (b['chon'], int(b.get('tru_cao', 120))))
            r.append('html.fx-on.fx-first :is(%s) > * { width: 100%%; }' % b['chon'])
    nav = (c.get('thanh_muc') or {}).get('lien_ket')
    if nav:
        r.append('html.fx-on :is(%s).fx-active { background: var(--fx-a); color: #fff !important; }' % nav)
    if c.get('the'):
        r.append('html.fx-on :is(%s) { transition: transform .25s ease, box-shadow .25s ease; }' % c['the'])
        r.append('html.fx-on :is(%s):hover { transform: translateY(-3px); }' % c['the'])
    return '\n'.join(r)


def _phan_tich_csp(h):
    """Trả None nếu không có meta CSP, không thì dict: meta (chuỗi thẻ gốc), attr (đoạn content=...), nhay, csp (đã giải mã), chi_thi (list [ten, [giá trị]])."""
    ms = list(re.finditer(r'<meta[^>]+http-equiv\s*=\s*["\']?Content-Security-Policy["\']?[^>]*>', h, re.I))
    if not ms:
        return None
    if len(ms) > 1:
        # nhiều chính sách: trình duyệt áp CẢ HAI (giao nhau); lệnh dựng chỉ sửa được 1 thẻ → lớp hiệu ứng có thể bị chặn im lặng
        chung.dung('Trang gốc có %d thẻ meta Content-Security-Policy. Trình duyệt áp cùng lúc mọi thẻ, lệnh dựng chỉ xử lý được 1 thẻ: '
                   'lớp hiệu ứng có thể bị chặn mà không báo. Gộp thành 1 thẻ meta (hỏi người dùng trước khi sửa trang gốc) rồi dựng lại.' % len(ms))
    m = ms[0]
    n = re.search(r'content\s*=\s*(["\'])(.*?)\1', m.group(0), re.I | re.S)
    csp = html.unescape(n.group(2)) if n else ''
    chi_thi, thay = [], set()
    for doan in csp.split(';'):
        tu = doan.split()
        if tu:
            ten = tu[0].lower()
            if ten in thay and ten in ('default-src', 'script-src', 'script-src-elem', 'style-src', 'style-src-elem'):
                # trình duyệt chỉ dùng chỉ thị ĐẦU, bỏ các lần sau: đọc sai thì dựng ra bản có lớp bị chặn
                chung.dung('Thẻ meta CSP của trang gốc khai "%s" hơn 1 lần (trình duyệt chỉ dùng lần đầu, bỏ các lần sau). '
                           'Lệnh dựng không đoán chỉ thị nào có hiệu lực: sửa thẻ meta còn 1 lần (hỏi người dùng trước) rồi dựng lại.' % ten)
            thay.add(ten)
            chi_thi.append([ten, tu[1:]])
    return {'meta': m.group(0), 'attr': n.group(0) if n else '', 'nhay': n.group(1) if n else '"', 'csp': csp, 'chi_thi': chi_thi}


def nonce_cua_trang(h, them_hash=False):
    """Trang gốc có thẻ meta Content-Security-Policy thì script / style chèn thêm sẽ bị trình duyệt chặn IM LẶNG nếu không hợp lệ.
    Trả (nonce cho script, nonce cho style, cần hash cho script, cần hash cho style); nonce '' = không cần.
    CSP theo mã băm hoặc cấm hẳn: có them_hash thì báo "cần hash" (sửa bản dựng sau), không thì dừng."""
    pt = _phan_tich_csp(h)
    if not pt:
        return '', '', False, False
    chi_thi = {t: g for t, g in pt['chi_thi']}

    def lay(*ten):
        for t in ten:
            if t in chi_thi:
                gt = chi_thi[t]
                nonce = [g[7:-1] for g in gt if g.lower().startswith("'nonce-") and g.endswith("'")]
                if nonce:
                    return nonce[0], False
                bam = any(g.lower().startswith(("'sha256-", "'sha384-", "'sha512-")) for g in gt)
                if "'unsafe-inline'" in [g.lower() for g in gt] and not bam:
                    return '', False
                if them_hash:
                    return '', True
                chung.dung('Trang gốc có thẻ meta Content-Security-Policy không cho chèn thêm %s (%s: %s).\n'
                           'Lớp hiệu ứng sẽ bị trình duyệt chặn. Chạy lại với --them-hash-csp để thêm mã băm vào bản dựng '
                           '(trang gốc không đổi); nếu không, phải sửa thẻ meta của trang gốc: hỏi người dùng trước.'
                           % ('script' if 'script' in t else 'style', t, ' '.join(gt) or '(rỗng)'))
        return '', False

    ns, hs = lay('script-src-elem', 'script-src', 'default-src')
    nc, hc = lay('style-src-elem', 'style-src', 'default-src')
    return ns, nc, hs, hc


def sha256_b64(noi_dung):
    return "'sha256-%s'" % base64.b64encode(hashlib.sha256(noi_dung.encode('utf-8')).digest()).decode('ascii')


def sua_meta_csp(h, hash_script, hash_style):
    """Trả (thẻ meta mới, số mã băm đã thêm). hash_* là list chuỗi dạng 'sha256-...' (kèm nháy đơn)."""
    pt = _phan_tich_csp(h)
    chi_thi = [[t, list(g)] for t, g in pt['chi_thi']]
    ten = [t for t, _ in chi_thi]
    them = 0

    def them_vao(ds, hashes, kieu):
        nonlocal them
        if not hashes:
            return
        for t in ds:
            if t in ten:
                chi_thi[ten.index(t)][1].extend(hashes)
                them += len(hashes)
                return
        if 'default-src' in ten:
            chi_thi.append([kieu, list(chi_thi[ten.index('default-src')][1]) + hashes])
            ten.append(kieu)
            them += len(hashes)

    them_vao(['script-src-elem', 'script-src'], hash_script, 'script-src')
    them_vao(['style-src-elem', 'style-src'], hash_style, 'style-src')
    csp = '; '.join('%s %s' % (t, ' '.join(g)) if g else t for t, g in chi_thi)
    gt = html.escape(csp, quote=False)
    if pt['nhay'] == "'":
        gt = gt.replace("'", '&#39;')
    attr_moi = 'content=%s%s%s' % (pt['nhay'], gt, pt['nhay'])
    return pt['meta'].replace(pt['attr'], attr_moi, 1), them


def tep_tuong_doi(h):
    """Các src / href trỏ tới tệp tương đối (không phải http(s):, //, data:, blob:, mailto:, javascript:, #…). Trả list không trùng, theo thứ tự gặp."""
    ra = []
    for m in re.finditer(r'\b(?:src|href)\s*=\s*(["\'])([^"\']+)\1', h, re.I):
        u = html.unescape(m.group(2)).strip()
        # v3.10: bỏ cả chuỗi mẫu JS có `${...}` / `{{...}}` ở giữa (trước in NHẮC `./thanhtuu-evidence/${...}` như một tệp thật)
        if not u or u.startswith(('#', '//', '{', '$')) or '${' in u or '{{' in u or re.match(r'[A-Za-z][A-Za-z0-9+.-]*:', u):
            continue
        if u not in ra:
            ra.append(u)
    return ra


def doan_id_trung(h, c):
    """Danh sách (id, số lần) của các trang[].id xuất hiện làm thuộc tính id nhiều hơn 1 lần."""
    ra = []
    for t in c['trang']:
        i = t.get('id')
        if not i:
            continue
        e = re.escape(i)
        n = len(re.findall(r'\sid\s*=\s*(?:"%s"|\'%s\'|%s(?=[\s>/]))' % (e, e, e), h, re.I))
        if n > 1:
            ra.append((i, n))
    return ra


def main():
    chung.utf8()
    ap = argparse.ArgumentParser(description='Dựng bản trang con có chuyển động từ một trang web có sẵn (giữ nguyên trang gốc).')
    ap.add_argument('goc'); ap.add_argument('ra')
    ap.add_argument('--cau-hinh', required=True)
    ap.add_argument('--chinh-chu', default='')
    ap.add_argument('--them-hash-csp', action='store_true', help='trang gốc có CSP theo mã băm: thêm mã băm các khối chèn vào thẻ meta của BẢN DỰNG')
    ap.add_argument('--ghi-de', action='store_true', help='chỉ có tác dụng với file ra có "_nhap" trong tên')
    a = ap.parse_args()

    goc = pathlib.Path(a.goc).resolve(); ra = pathlib.Path(a.ra).resolve()
    if not goc.is_file():
        chung.dung('Không thấy trang gốc: %s' % goc)
    if os.path.normcase(str(goc)) == os.path.normcase(str(ra)) or (ra.exists() and os.path.samefile(goc, ra)):
        chung.dung('File ra trùng trang gốc. Trang gốc không bao giờ bị ghi đè: chọn tên khác.')
    if ra.exists():
        if not ('_nhap' in ra.name and a.ghi_de):
            chung.dung('File ra đã có: %s\nBản đã giao không ghi đè: đặt tên mới (_v2, _v3…). Bản nháp thì tên phải có "_nhap" và thêm --ghi-de.' % ra)
    if not ra.parent.is_dir():
        chung.dung('Chưa có thư mục chứa file ra: %s' % ra.parent)

    c = chung.doc_cau_hinh(a.cau_hinh)
    css_rieng = ''
    if a.chinh_chu:
        p = pathlib.Path(a.chinh_chu).resolve()
        if not p.is_file():
            chung.dung('Không thấy file chỉnh chữ: %s' % p)
        css_rieng = p.read_text(encoding='utf-8-sig')
        if '</style' in css_rieng.lower() or '<script' in css_rieng.lower():
            chung.dung('chinh-chu.css chỉ được chứa CSS (đang có </style hoặc <script).')

    h = goc.read_bytes().decode('utf-8')  # giữ nguyên CRLF
    for dau in ('id="fx-js"', 'id="fx-css"', 'id="fx-cfg"'):
        if dau in h:
            chung.dung('Trang này đã có lớp hiệu ứng (%s). Hãy dựng từ trang gốc.' % dau)
    i = h.rfind('</body>')
    if i < 0:
        chung.dung('Không thấy </body> trong trang gốc.')

    for i_, n_ in doan_id_trung(h, c):
        chung.dung('id %s xuất hiện %d lần, trang con sẽ mất khối nội dung; sửa cấu hình dùng `chon` chỉ khớp 1 phần tử.' % (i_, n_))

    css = (GOC / 'lop' / 'fx.css').read_text(encoding='utf-8')
    js = (GOC / 'lop' / 'fx.js').read_text(encoding='utf-8')
    if '</script' in js.lower() or '</style' in css.lower():
        chung.dung('Lõi lop/ hỏng: chứa thẻ đóng.')
    cfg = json.dumps(c, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/').replace('<!--', '<\\!--')
    ns, nc, hs, hc = nonce_cua_trang(h, a.them_hash_csp)
    for x in (ns, nc):
        if x and not re.fullmatch(r'[A-Za-z0-9+/=_-]+', x):
            chung.dung('Nonce trong thẻ meta CSP của trang gốc có ký tự lạ, không dùng được.')
    ts = ' nonce="%s"' % ns if ns else ''
    tc = ' nonce="%s"' % nc if nc else ''
    nd_css = '\n' + css + '\n/* luật sinh từ cấu hình */\n' + luat_tu_cau_hinh(c) + '\n'
    nd_chu = '\n' + css_rieng + '\n'
    nd_js = '\n' + js + '\n'
    them = ('\n<style id="fx-css"' + tc + '>' + nd_css + '</style>\n'
            '<style id="fx-chinh-chu"' + tc + '>' + nd_chu + '</style>\n'
            '<script id="fx-cfg" type="application/json">' + cfg + '</script>\n'
            '<script id="fx-js"' + ts + '>' + nd_js + '</script>\n')
    moi = h[:i] + them + h[i:]
    meta_moi = meta_cu = None
    so_hash = 0
    if hs or hc:
        meta_cu = _phan_tich_csp(h)['meta']
        meta_moi, so_hash = sua_meta_csp(h, [sha256_b64(nd_js)] if hs else [], [sha256_b64(nd_css), sha256_b64(nd_chu)] if hc else [])
        if meta_moi != meta_cu:
            moi = moi.replace(meta_cu, meta_moi, 1)
    # tự kiểm: bỏ phần chèn thêm (và khôi phục thẻ meta gốc nếu đã thêm mã băm) phải ra lại đúng trang gốc, so từng ký tự (không chuẩn hoá xuống dòng)
    kt = moi.replace(meta_moi, meta_cu, 1) if meta_moi and meta_moi != meta_cu else moi
    if kt.replace(them, '', 1) != h:
        chung.dung('Tự kiểm hỏng: bản dựng không khớp trang gốc sau khi bỏ lớp.')
    with open(ra, 'w', encoding='utf-8', newline='') as f:
        f.write(moi)
    n = len(chung.cac_trang(c))
    print('Đã ghi %s' % ra)
    if so_hash:
        print('Đã thêm %d mã băm vào thẻ meta CSP của BẢN DỰNG (trang gốc không đổi).' % so_hash)
    if ns or nc:
        print('Trang gốc có thẻ meta CSP dùng nonce: lớp hiệu ứng mượn đúng nonce của trang (không sửa thẻ meta).')
    print('%d KB (trang gốc %d KB + lớp hiệu ứng %d KB) · %d trang con%s' % (
        len(moi.encode('utf-8')) // 1024, len(h.encode('utf-8')) // 1024, len(them.encode('utf-8')) // 1024, n, ' (kể cả trang bìa)' if c.get('bia') else ''))
    tg = tep_tuong_doi(h)
    if tg:
        print('NHẮC: trang gốc dẫn tới %d tệp tương đối (vd %s). %s' % (
            len(tg), ', '.join(tg[:3]), 'Bản dựng đang nằm cùng thư mục nên vẫn tìm thấy; chuyển đi nơi khác thì chép kèm các tệp đó.'
            if ra.parent == goc.parent else 'Bản dựng KHÔNG cùng thư mục trang gốc: chép kèm các tệp đó cạnh bản dựng, không thì hỏng ảnh / script.'))
    print('Bước tiếp: python kiem_trang_con.py "%s" "%s" <thư mục ảnh> --cau-hinh "%s"' % (goc, ra, pathlib.Path(a.cau_hinh).resolve()))


if __name__ == '__main__':
    main()
