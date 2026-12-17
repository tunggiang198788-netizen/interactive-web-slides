# -*- coding: utf-8 -*-
"""Phần dùng chung của bộ web-to-web: đầu ra UTF-8, tìm trình duyệt, đọc + kiểm cấu hình trang con.
Giao kèo đầy đủ: ../GIAO-KEO.md. Không gọi mạng."""
import json, os, pathlib, re, sys

MA_DAT, MA_KHONG_DAT, MA_SAI_GOI = 0, 1, 2


def utf8():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass


def dung(loi, ma=MA_SAI_GOI):
    print('LỖI: ' + loi, file=sys.stderr)
    sys.exit(ma)


def tim_chrome():
    """Trả đường dẫn Chrome / Edge, hoặc None để Playwright dùng Chromium của nó."""
    c = os.environ.get('CHROME_PATH')
    if c:
        if os.path.isfile(c):
            return c
        dung('CHROME_PATH trỏ tới file không có: ' + c)
    ung = [r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
           os.path.expandvars(r'%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe'),
           r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
           '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser']
    for u in ung:
        if os.path.isfile(u):
            return u
    return None


def mo_trinh_duyet(p):
    """p = đối tượng sync_playwright đã mở. Trả browser; không mở được thì báo lỗi tiếng Việt và thoát mã 2."""
    c = tim_chrome()
    try:
        return p.chromium.launch(executable_path=c, args=['--no-sandbox']) if c else p.chromium.launch(args=['--no-sandbox'])
    except Exception as e:
        dung('Không mở được trình duyệt (%s). Cài Chrome, hoặc đặt CHROME_PATH tới chrome.exe, hoặc chạy "python -m playwright install chromium".'
             % str(e).splitlines()[0][:160])


_CAM = re.compile(r'[{}<;]')
_KHOA = {
    None: {'ten', 'phan', 'trang', 'bia', 'thanh_muc', 'ghim_tren', 'the', 'dau_phan', 'o_so_phan', 'so_lon', 'bang', 'go_emoji', 'bieu_do', 'mau',
           'nen_quang', 'cham_nhip', 'tuong_tac_goc', 'cho_tai_ms'},
    'phan': {'chon', 'dem_day', 'vua_man'}, 'bia': {'chon', 'ten', 'nhan', 'an_kem', 'can_giua', 'tru_cao'}, 'thanh_muc': {'lien_ket'},
    'so_lon': {'chon', 'co_toi_thieu', 'dem'}, 'bang': {'chon', 'khung', 'khong_gay_nhan'},
    'bieu_do': {'ve_lai', 'co_chu_toi_thieu', 'doi_chu', 'hien_du_ten_truc', 'le_trai_tu_dong'}, 'mau': {'nhan', 'phu', 'nen_noi', 'chu', 'vien'},
}


def _loi_schema(c):
    """Có module jsonschema thì kiểm theo ../cau-hinh.schema.json, trả danh sách lỗi tiếng Việt kèm đường dẫn trường.
    Trả None nếu không có module (hoặc không đọc được schema): khi đó dùng kiểm tay."""
    try:
        import jsonschema
        sch = json.loads((pathlib.Path(__file__).resolve().parent.parent / 'cau-hinh.schema.json').read_text(encoding='utf-8-sig'))
        vd = jsonschema.Draft202012Validator(sch)
    except Exception:
        return None
    ra = []
    for e in sorted(vd.iter_errors(c), key=lambda x: [str(p) for p in x.absolute_path]):
        vet = '.'.join(str(p) for p in e.absolute_path) or 'cấu hình'
        v = e.validator
        if v == 'required':
            m = 'thiếu trường bắt buộc (%s)' % e.message.split(' is a required')[0].strip("'")
        elif v == 'additionalProperties':
            m = 'có trường lạ: %s' % e.message.split(' were unexpected')[0].split(' was unexpected')[0]
        elif v == 'type':
            m = 'sai kiểu dữ liệu (cần %s)' % e.schema.get('type')
        elif v == 'pattern':
            m = 'chứa ký tự không cho phép (bộ chọn CSS không được có { } < ;)'
        elif v in ('minimum', 'maximum', 'minItems', 'maxItems', 'minLength', 'maxLength'):
            m = 'giá trị ngoài giới hạn (%s = %s)' % (v, e.schema.get(v))
        elif v == 'anyOf':
            m = 'cần id hoặc chon'
        else:
            m = e.message[:120]
        ra.append('%s: %s' % (vet, m))
    return ra


def kiem_cau_hinh(c):
    """Trả danh sách lỗi (rỗng = hợp lệ). Có jsonschema thì kiểm theo ../cau-hinh.schema.json, không thì kiểm tay (bám cùng schema).
    V4: cả hai đường đều kiểm thêm cú pháp bộ chọn (ngoặc [ ] ( ) và nháy phải đóng đủ); kiểm tay không bao giờ văng lỗi Python."""
    ls = _loi_schema(c)
    if ls is None:
        try:
            ls = _kiem_tay(c)
        except Exception as e:  # kiểu dữ liệu lạ lọt qua (vd "kem": 42): báo lỗi tiếng Việt, không in traceback
            ls = ['cấu hình: có trường sai kiểu dữ liệu, không đọc được (%s: %s)' % (type(e).__name__, str(e)[:80])]
    else:
        ls = ls + _chi_mot(c)
        # schema không kiểm được trùng khoá trang: kiểm thêm (kiểm tay đã có sẵn)
        thay = set()
        for k, t in enumerate(c.get('trang') if isinstance(c, dict) and isinstance(c.get('trang'), list) else []):
            if isinstance(t, dict):
                kh = khoa_trang(t, k)
                if kh in thay:
                    ls.append('trang[%d]: trùng trang "%s"' % (k, kh))
                thay.add(kh)
    try:
        ls += _loi_cu_phap(c)
    except Exception:
        pass
    return ls


def _hong_cu_phap(s):
    """Bộ chọn CSS hỏng cú pháp thấy được không cần trình duyệt: ngoặc [ ] ( ) lệch, nháy chưa đóng, kết thúc bằng , > + ~. Trả lý do hoặc ''."""
    if not isinstance(s, str) or not s.strip():
        return ''
    st, nhay = [], ''
    for ch in s:
        if nhay:
            if ch == nhay:
                nhay = ''
            continue
        if ch in '"\'':
            nhay = ch
        elif ch in '[(':
            st.append(ch)
        elif ch in '])':
            if not st or st.pop() != {']': '[', ')': '('}[ch]:
                return 'ngoặc đóng thừa hoặc sai loại'
    if nhay:
        return 'nháy chưa đóng'
    if st:
        return 'ngoặc %s chưa đóng' % st[-1]
    if re.search(r'[,>+~]\s*$', s) or re.match(r'\s*,', s) or ',,' in re.sub(r'\s+', '', s):
        return 'thiếu bộ chọn quanh dấu , > + ~'
    return ''


def _loi_cu_phap(c):
    if not isinstance(c, dict):
        return []
    ds = []

    def them(v, ten):
        if isinstance(v, str):
            ly = _hong_cu_phap(v)
            if ly:
                ds.append('%s: bộ chọn CSS sai cú pháp (%s): %s' % (ten, ly, v[:60]))
    ph = c.get('phan') if isinstance(c.get('phan'), dict) else {}
    them(ph.get('chon'), 'phan.chon'); them(ph.get('dem_day'), 'phan.dem_day')
    for k, t in enumerate(c.get('trang') if isinstance(c.get('trang'), list) else []):
        if isinstance(t, dict):
            them(t.get('chon'), 'trang[%d].chon' % k)
            for j, s in enumerate(t.get('kem') if isinstance(t.get('kem'), list) else []):
                them(s, 'trang[%d].kem[%d]' % (k, j))
    b = c.get('bia') if isinstance(c.get('bia'), dict) else {}
    them(b.get('chon'), 'bia.chon')
    for j, s in enumerate(b.get('an_kem') if isinstance(b.get('an_kem'), list) else []):
        them(s, 'bia.an_kem[%d]' % j)
    for t in ('ghim_tren', 'the', 'dau_phan', 'o_so_phan'):
        them(c.get(t), t)
    for nhom, ds_t in (('thanh_muc', ('lien_ket',)), ('so_lon', ('chon',)), ('bang', ('chon', 'khung'))):
        d = c.get(nhom) if isinstance(c.get(nhom), dict) else {}
        for t in ds_t:
            them(d.get(t), '%s.%s' % (nhom, t))
    for k, t in enumerate(c.get('tuong_tac_goc') if isinstance(c.get('tuong_tac_goc'), list) else []):
        if isinstance(t, dict):
            them(t.get('bam'), 'tuong_tac_goc[%d].bam' % k)
            m = t.get('mong') if isinstance(t.get('mong'), dict) else {}
            them(m.get('co'), 'tuong_tac_goc[%d].mong.co' % k)
    return ds


def _chi_mot(c):
    tr = c.get('trang') if isinstance(c, dict) else None
    return ['trang[%d]: chỉ dùng một trong hai (id hoặc chon), đang có cả hai' % k
            for k, t in enumerate(tr if isinstance(tr, list) else []) if isinstance(t, dict) and t.get('id') and t.get('chon')]


def _kiem_tay(c):
    loi = []

    def chon(v, ten, rong=False):
        if not isinstance(v, str) or (not rong and not v.strip()) or len(v) > 300 or _CAM.search(v):
            loi.append('%s: phải là bộ chọn CSS (chuỗi%s, không chứa { } < ;)' % (ten, '' if rong else ' không rỗng'))

    def khoa(d, nhom, ten):
        if not isinstance(d, dict):
            loi.append('%s: phải là khối { }' % ten)
            return False
        la = set(d) - _KHOA[nhom]
        if la:
            loi.append('%s: có trường lạ %s' % (ten, sorted(la)))
        return True

    if not khoa(c, None, 'cấu hình'):
        return loi
    if not isinstance(c.get('ten'), str) or not c.get('ten'):
        loi.append('ten: thiếu tên trang')
    if khoa(c.get('phan'), 'phan', 'phan'):
        chon(c['phan'].get('chon'), 'phan.chon')
        if 'dem_day' in c['phan']:
            chon(c['phan']['dem_day'], 'phan.dem_day', True)
    tr = c.get('trang')
    if not isinstance(tr, list) or not 2 <= len(tr) <= 60:
        loi.append('trang: cần danh sách từ 2 đến 60 trang con')
    else:
        thay = set()
        for k, t in enumerate(tr):
            ten = 'trang[%d]' % k
            if not isinstance(t, dict) or set(t) - {'id', 'chon', 'ten', 'nhan', 'kem'}:
                loi.append(ten + ': chỉ nhận id, chon, ten, nhan, kem')
                continue
            if not isinstance(t.get('ten'), str) or not t.get('ten'):
                loi.append(ten + ': thiếu ten')
            if 'id' in t:
                if not isinstance(t['id'], str) or not re.fullmatch(r'[A-Za-z0-9_-]+', t['id']):
                    loi.append(ten + '.id: chỉ gồm chữ không dấu, số, gạch')
            elif 'chon' in t:
                chon(t['chon'], ten + '.chon')
            else:
                loi.append(ten + ': cần id hoặc chon')
            if 'kem' in t and not isinstance(t['kem'], list):
                loi.append(ten + '.kem: phải là danh sách bộ chọn ["…"]')
            for j, s in enumerate(t['kem'] if isinstance(t.get('kem'), list) else []):
                chon(s, '%s.kem[%d]' % (ten, j))
            if 'nhan' in t and (not isinstance(t['nhan'], str) or len(t['nhan']) > 40):
                loi.append(ten + '.nhan: phải là chữ, tối đa 40 ký tự')
            if isinstance(t.get('ten'), str) and len(t['ten']) > 80:
                loi.append(ten + '.ten: tối đa 80 ký tự')
            kh = khoa_trang(t, k)
            if kh in thay:
                loi.append(ten + ': trùng trang "%s"' % kh)
            thay.add(kh)
    if 'bia' in c and khoa(c['bia'], 'bia', 'bia'):
        chon(c['bia'].get('chon'), 'bia.chon')
        if not isinstance(c['bia'].get('ten'), str) or not c['bia'].get('ten'):
            loi.append('bia.ten: thiếu tên trang bìa')
        ak = c['bia'].get('an_kem', [])
        if not isinstance(ak, list) or len(ak) > 8:
            loi.append('bia.an_kem: phải là danh sách tối đa 8 bộ chọn')
        for k, s in enumerate(ak if isinstance(ak, list) else []):
            chon(s, 'bia.an_kem[%d]' % k)
    if 'thanh_muc' in c and khoa(c['thanh_muc'], 'thanh_muc', 'thanh_muc'):
        chon(c['thanh_muc'].get('lien_ket', ''), 'thanh_muc.lien_ket', True)
    for t in ('ghim_tren', 'the', 'dau_phan', 'o_so_phan'):
        if t in c:
            chon(c[t], t, True)
    if 'so_lon' in c and khoa(c['so_lon'], 'so_lon', 'so_lon'):
        chon(c['so_lon'].get('chon', ''), 'so_lon.chon', True)
    if 'bang' in c and khoa(c['bang'], 'bang', 'bang'):
        for t in ('chon', 'khung'):
            chon(c['bang'].get(t, ''), 'bang.' + t, True)
    if 'bieu_do' in c and khoa(c['bieu_do'], 'bieu_do', 'bieu_do'):
        d = c['bieu_do'].get('doi_chu', {})
        if not isinstance(d, dict) or any(not isinstance(a, str) or not isinstance(b, str) for a, b in d.items()):
            loi.append('bieu_do.doi_chu: phải là khối "chữ thô": "chữ hiện"')
    if 'mau' in c and khoa(c['mau'], 'mau', 'mau'):
        for t, v in c['mau'].items():
            if not isinstance(v, str) or not v.strip() or len(v) > 80 or _CAM.search(v):
                loi.append('mau.%s: phải là màu CSS' % t)
    ttg = c.get('tuong_tac_goc', [])
    if not isinstance(ttg, list) or len(ttg) > 12:
        loi.append('tuong_tac_goc: phải là danh sách tối đa 12 thao tác')
        ttg = []
    for k, t in enumerate(ttg):
        ten = 'tuong_tac_goc[%d]' % k
        if not isinstance(t, dict) or set(t) - {'ten', 'mo_trang', 'bam', 'cho_ms', 'mong'}:
            loi.append(ten + ': chỉ nhận ten, mo_trang, bam, cho_ms, mong')
            continue
        chon(t.get('bam'), ten + '.bam')
        m = t.get('mong', {})
        if not isinstance(m, dict) or set(m) - {'trang_dang_mo', 'co'}:
            loi.append(ten + '.mong: chỉ nhận trang_dang_mo, co')
        elif 'co' in m:
            chon(m['co'], ten + '.mong.co')
    # --- phần thêm V3 ---
    loi += _chi_mot(c)
    for k, t in enumerate(tr if isinstance(tr, list) else []):
        if isinstance(t, dict) and isinstance(t.get('kem'), list) and len(t['kem']) > 6:
            loi.append('trang[%d].kem: tối đa 6 khối (đang có %d)' % (k, len(t['kem'])))
    # số: đúng kiểu và trong giới hạn của schema (vd cho_tai_ms 999999 là vô lý: máy kiểm chờ hàng chục phút)
    def ks(d, t, ten, lo, hi):
        if isinstance(d, dict) and t in d:
            v = d[t]
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not lo <= v <= hi:
                loi.append('%s: phải là số từ %s đến %s' % (ten, lo, hi))
    ks(c, 'cho_tai_ms', 'cho_tai_ms', 0, 20000)
    ks(c.get('bia'), 'tru_cao', 'bia.tru_cao', 0, 600)
    ks(c.get('so_lon'), 'co_toi_thieu', 'so_lon.co_toi_thieu', 10, 80)
    ks(c.get('bieu_do'), 'co_chu_toi_thieu', 'bieu_do.co_chu_toi_thieu', 0, 24)
    for k, t in enumerate(ttg):
        ks(t, 'cho_ms', 'tuong_tac_goc[%d].cho_ms' % k, 0, 10000)
        if isinstance(t, dict):
            for f in ('ten', 'mo_trang'):
                if f in t and not isinstance(t[f], str):
                    loi.append('tuong_tac_goc[%d].%s: phải là chữ' % (k, f))
    def kb(d, t, ten):
        if isinstance(d, dict) and t in d and not isinstance(d[t], bool):
            loi.append('%s: phải là đúng/sai (true hoặc false)' % ten)
    for t in ('go_emoji', 'nen_quang', 'cham_nhip'):
        kb(c, t, t)
    vm = c.get('phan', {}).get('vua_man') if isinstance(c.get('phan'), dict) else None
    if vm is not None and not isinstance(vm, bool) and not (isinstance(vm, list) and vm and all(isinstance(x, str) and x for x in vm)):
        loi.append('phan.vua_man: phải là true / false, hoặc danh sách id các phần cao bằng màn hình (vd ["cac-buoc"])')
    kb(c.get('bia'), 'can_giua', 'bia.can_giua'); kb(c.get('bang'), 'khong_gay_nhan', 'bang.khong_gay_nhan')
    kb(c.get('so_lon'), 'dem', 'so_lon.dem')
    for t in ('ve_lai', 'hien_du_ten_truc', 'le_trai_tu_dong'):
        kb(c.get('bieu_do'), t, 'bieu_do.' + t)
    return loi


def khoa_trang(t, k):
    """Khoá của 1 trang con: id nếu có, không thì p<số thứ tự>. Trùng với window.__fx.pages[].key."""
    return t['id'] if isinstance(t, dict) and t.get('id') else 'p%d' % (k + 1)


def doc_cau_hinh(duong_dan):
    p = pathlib.Path(duong_dan).resolve()
    if not p.is_file():
        dung('Không thấy file cấu hình: %s' % p)
    try:
        c = json.loads(p.read_text(encoding='utf-8-sig'))
    except Exception as e:
        dung('File cấu hình không phải JSON hợp lệ: %s' % e)
    loi = kiem_cau_hinh(c)
    if loi:
        dung('Cấu hình sai %d chỗ:\n  - %s' % (len(loi), '\n  - '.join(loi)))
    return c


def cac_trang(c):
    """Danh sách trang theo đúng thứ tự lõi dùng: bìa (nếu có) rồi các trang con. Mỗi mục: {key, ten, nhan, cover, chon}."""
    ds = []
    if c.get('bia'):
        ds.append({'key': 'fx-bia', 'ten': c['bia']['ten'], 'nhan': c['bia'].get('nhan', 'Trang bìa'), 'cover': True, 'chon': c['bia']['chon']})
    for k, t in enumerate(c['trang']):
        ds.append({'key': khoa_trang(t, k), 'ten': t['ten'], 'nhan': t.get('nhan', ''), 'cover': False, 'kem': list(t.get('kem') or []),
                   'chon': t.get('chon') or '[id="%s"]' % t['id']})
    return ds


# ---------------------------------------------------------------------------------------------------------------------
# Phần thêm cho bộ kiểm (dùng chung giữa kiem_trang_con, thu_hop_cat, soi_bang, so_bo_cuc, do_chu, khao_sat).
# ---------------------------------------------------------------------------------------------------------------------
import io  # noqa: E402

CO_MAN_HINH = {'pc': {'width': 1440, 'height': 900}, 'dt': {'width': 390, 'height': 780}}
_EMOJI = re.compile('[\U0001F000-\U0001FAFF☀-➿⭐⬆️‍]')

INIT_DUNG_YEN = ("(function(){function b(){document.documentElement.classList.add('fx-still')}"
                 "if(document.documentElement){b()}else{var o=new MutationObserver(function(){if(document.documentElement){b();o.disconnect()}});"
                 "o.observe(document,{childList:true})}})()")


def duong(p):
    return pathlib.Path(p).expanduser().resolve()


def can_file(p, ten='file'):
    d = duong(p)
    if not d.is_file():
        dung('Không thấy %s: %s' % (ten, d))
    return d


def url_file(p):
    return duong(p).as_uri()


def gon(t):
    """Chữ thường, gộp khoảng trắng."""
    return re.sub(r'\s+', ' ', t or '').strip().lower()


def chuan_hoa_chu(t, cfg, thuong=True):
    """Chuẩn hoá chữ khi so gốc với mới: bỏ emoji (nếu go_emoji), thay các cặp bieu_do.doi_chu, chữ thường, gộp khoảng trắng."""
    t = t or ''
    if cfg.get('go_emoji'):
        t = _EMOJI.sub('', t)
    for k, v in (cfg.get('bieu_do', {}).get('doi_chu') or {}).items():
        if k:
            t = t.replace(k, v)
    t = re.sub(r'\s+', ' ', t).strip()
    return t.lower() if thuong else t


def chuan_hoa_cay(x, cfg):
    """Chuẩn hoá mọi chuỗi trong cây JSON (dùng cho số biểu đồ): bỏ emoji, thay doi_chu, gộp khoảng trắng; không đổi hoa / thường."""
    if isinstance(x, str):
        return chuan_hoa_chu(x, cfg, thuong=False)
    if isinstance(x, list):
        return [chuan_hoa_cay(i, cfg) for i in x]
    if isinstance(x, dict):
        return {k: chuan_hoa_cay(v, cfg) for k, v in x.items()}
    return x


def so_chu(a, b):
    """Mô tả chỗ đầu tiên 2 chuỗi khác nhau (rỗng nếu giống)."""
    if a == b:
        return ''
    if a is None or b is None:
        return 'một bên không có (gốc=%s, mới=%s)' % ('có' if a is not None else 'không', 'có' if b is not None else 'không')
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    return 'khác từ ký tự %d: gốc «%s» / mới «%s» (dài %d / %d)' % (k, a[max(0, k - 12):k + 28], b[max(0, k - 12):k + 28], len(a), len(b))


def so_json(a, b, vet='$'):
    """Trả None nếu 2 cây JSON y hệt, không thì (đường dẫn, giá trị a, giá trị b) của chỗ khác đầu tiên."""
    if type(a) != type(b) and not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        return (vet, repr(a)[:80], repr(b)[:80])
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                return (vet + '.' + str(k), repr(a.get(k, '<thiếu>'))[:80], repr(b.get(k, '<thiếu>'))[:80])
            r = so_json(a[k], b[k], vet + '.' + str(k))
            if r:
                return r
        return None
    if isinstance(a, list):
        for k in range(min(len(a), len(b))):
            r = so_json(a[k], b[k], '%s[%d]' % (vet, k))
            if r:
                return r
        if len(a) != len(b):
            return (vet + '.length', str(len(a)), str(len(b)))
        return None
    if isinstance(a, float) or isinstance(b, float):
        return None if abs(a - b) < 1e-6 else (vet, repr(a), repr(b))
    return None if a == b else (vet, repr(a)[:80], repr(b)[:80])


def khac_anh_pct(a, b, nguong=12):
    """% điểm ảnh khác nhau (độ xám lệch > nguong) giữa 2 ảnh PNG dạng bytes."""
    from PIL import Image, ImageChops
    A = Image.open(io.BytesIO(a)).convert('L')
    B = Image.open(io.BytesIO(b)).convert('L')
    if A.size != B.size:
        return 100.0
    h = ImageChops.difference(A, B).point(lambda v: 255 if v > nguong else 0).histogram()
    return 100.0 * h[255] / (A.size[0] * A.size[1])


class Nghe:
    """Gom lỗi JS, tệp tải hỏng, console error của 1 trang."""
    def __init__(self, page, bo_aborted=True):
        self.js, self.hong, self.console = [], [], []
        page.on('pageerror', lambda e: self.js.append(str(e)[:220]))
        page.on('requestfailed', lambda r: self.hong.append(r.url[-70:] + ' ' + str(r.failure)[:40])
                if not (bo_aborted and 'ERR_ABORTED' in str(r.failure)) else None)
        page.on('console', lambda m: self.console.append(m.text[:200]) if m.type == 'error' else None)


def bam(page, sel, cho_ms=700):
    """Bấm phần tử đầu tiên khớp sel (cuộn tới, bấm thật; không được thì bấm bằng JS), rồi chờ cho_ms."""
    loc = page.locator(sel).first
    try:
        loc.scroll_into_view_if_needed(timeout=3000)
        loc.click(timeout=4000)
    except Exception:
        loc.evaluate('e => e.click()', timeout=3000)
    page.wait_for_timeout(cho_ms)


def mo_trang_fx(page, k):
    page.evaluate('(k) => window.__fx && window.__fx.show(k)', k)


# ---- Phạm vi chung của 1 trang con (V4): root của trang + mọi khối kem; tìm phần tử trong phạm vi tính CẢ CHÍNH root
# (kem có thể chính là khung bảng / SVG; phần chia theo h2 thì root là chính thẻ h2). Dùng cho so chữ, bảng, SVG, biểu đồ.
# Ghép đầu thân hàm JS: "(a) => { " + JS_GOM + " ... }". gom(list bộ chọn) -> list phần tử; trong(roots, bộ chọn) -> list phần tử.
JS_GOM = r"""const gom = l => { const out = []; for (const s of [].concat(l || [])) { if (!s) continue; let m = []; try { m = document.querySelectorAll(s); } catch (e) {} for (const e of m) if (!out.includes(e)) out.push(e); } return out; };
  const trong = (roots, s) => { const out = new Set(); for (const r of roots) { try { if (r.matches(s)) out.add(r); r.querySelectorAll(s).forEach(e => out.add(e)); } catch (e) {} } return [...out]; };
"""


def pham_vi(t):
    """Danh sách bộ chọn phạm vi của 1 trang (mục của cac_trang): chính trang + các khối kem."""
    return [t['chon']] + list(t.get('kem') or [])


def pham_vi_bd(cfg):
    """Phạm vi so SVG của cả trang: mọi phần + mọi kem + bìa (SVG ngoài các vùng này không so)."""
    l = [cfg['phan']['chon']] + [s for t in cfg['trang'] for s in (t.get('kem') or [])]
    if cfg.get('bia'):
        l.append(cfg['bia']['chon'])
    return l


# Biểu đồ có hiện thật không (V4): mỗi canvas Chart.js / khung ECharts trong phạm vi -> true nếu cỡ hiển thị > 0.
# Gọi: page.evaluate(JS_BD_HIEN, pham_vi(t)); so gốc với bản dựng theo thứ tự: gốc hiện mà bản dựng không → biểu đồ mất hình.
JS_BD_HIEN = r"""(pv) => { """ + JS_GOM + r"""
  const roots = gom(pv), out = [], hien = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  for (const e of trong(roots, 'canvas, [_echarts_instance_]')) {
    if (e.tagName === 'CANVAS') { let ch = null; try { ch = window.Chart && window.Chart.getChart && window.Chart.getChart(e); } catch (x) {} if (!ch || e.closest('[_echarts_instance_]')) continue; }
    out.push(hien(e)); }
  return out; }"""


# Chữ ký số biểu đồ của TOÀN trang (chữ vẽ trên canvas không nằm trong innerText). Gọi: page.evaluate(JS_CHU_KY_BIEU_DO, pham_vi_bd(cfg))
# ECharts / Chart.js: cả trang. SVG: chỉ trong phạm vi (phần + kem + bìa), tính cả SVG là chính khối kem.
JS_CHU_KY_BIEU_DO = r"""(pv) => { """ + JS_GOM + r"""
  const roots = pv ? gom(pv) : null, trongPV = e => !roots || roots.some(r => r === e || r.contains(e));
  const out = { echarts: [], chartjs: [], svg: [] };
  const dat = d => { if (d == null) return d; if (Array.isArray(d)) return d.map(dat);
    if (typeof d === 'object') { const r = {}; if ('name' in d) r.name = d.name; if ('value' in d) r.value = dat(d.value); return r; } return d; };
  const lst = a => Array.isArray(a) ? a : (a ? [a] : []);
  const truc = a => lst(a).map(x => (x.data || []).map(d => (d && typeof d === 'object') ? (d.value != null ? d.value : d.name) : d));
  for (const dom of document.querySelectorAll('[_echarts_instance_]')) {
    let inst = null; try { inst = window.echarts && window.echarts.getInstanceByDom(dom); } catch (e) {}
    if (!inst) { out.echarts.push({ loi: 'khong_doc_duoc' }); continue; }
    const o = inst.getOption() || {};
    out.echarts.push({ series: lst(o.series).map(s => ({ type: s.type, name: s.name, data: dat(s.data) })), x: truc(o.xAxis), y: truc(o.yAxis),
      legend: lst(o.legend).map(l => (l && l.data || []).map(d => (d && typeof d === 'object') ? d.name : d)) });
  }
  if (window.Chart && window.Chart.getChart) {
    for (const c of document.querySelectorAll('canvas')) {
      let ch = null; try { ch = window.Chart.getChart(c); } catch (e) {}
      if (ch) out.chartjs.push(JSON.parse(JSON.stringify({ labels: ch.data.labels || [], datasets: (ch.data.datasets || []).map(d => ({ label: d.label, data: d.data })) })));
    }
  }
  const nb = v => { if (v == null) return ''; v = String(v).trim(); return /^-?[\d.]+$/.test(v) ? String(Math.round(parseFloat(v) * 100) / 100) : v; };
  for (const svg of document.querySelectorAll('svg')) {
    // chỉ bỏ SVG của chính lớp thêm (#fx-*); không loại theo lớp fx- vì SVG của trang cũng nhận fx-cur-kem / fx-up / fx-ico
    if (svg.closest('#fx-ctl, #fx-prog, #fx-aura')) continue;
    if (!trongPV(svg)) continue;
    let h = svg.getBoundingClientRect().height;
    if (!h) { const vb = (svg.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number); h = parseFloat(svg.getAttribute('height')) || vb[3] || 0; }
    if (h < 60) continue;
    const chu = [...svg.querySelectorAll('text')].map(t => t.textContent.replace(/\s+/g, ' ').trim());
    const hinh = [];
    for (const e of svg.querySelectorAll('rect,circle,line,polyline,polygon,path')) {
      const g = n => nb(e.getAttribute(n)), t = e.tagName.toLowerCase();
      if (t === 'rect') hinh.push(['rect', g('x'), g('y'), g('width'), g('height')]);
      else if (t === 'circle') hinh.push(['circle', g('cx'), g('cy'), g('r')]);
      else if (t === 'line') hinh.push(['line', g('x1'), g('y1'), g('x2'), g('y2')]);
      else if (t === 'path') hinh.push(['path', (e.getAttribute('d') || '').replace(/\s+/g, ' ').trim()]);
      else hinh.push([t, (e.getAttribute('points') || '').replace(/\s+/g, ' ').trim()]);
    }
    out.svg.push({ chu: chu, hinh: hinh });
  }
  return out;
}"""

# Bảng cỡ chữ. Gọi: page.evaluate(JS_CO_CHU, scope_css_hoac_None) -> {px:{"16": số ký tự}, tong, nho (ký tự < 13px), emoji}
JS_CO_CHU = r"""(scope) => {
  // scope: null (cả trang) | 1 bộ chọn (phần tử đầu tiên) | mảng bộ chọn (MỌI phần tử khớp của từng bộ chọn: trang con + khối kem); bang = số bảng trong đó
  const roots = !scope ? [document.body] : Array.isArray(scope) ? scope.flatMap(s => [...document.querySelectorAll(s)]) : [document.querySelector(scope)].filter(Boolean);
  // <details> đang đóng: chỉ đếm chữ của <summary>, cùng một quy tắc ở trang gốc và bản dựng (V4)
  const dong = e => { const d = e.closest('details:not([open])'); if (!d) return false; const s = e.closest('summary'); return !(s && s.parentElement === d); };
  const px = {}; let tong = 0, nho = 0, emoji = 0; const thay = new Set(); const bangs = new Set();
  if (!roots.length) return { px, tong, nho, emoji, bang: 0, thieu: true };
  for (const root of roots) {
  root.querySelectorAll('table').forEach(x => bangs.add(x)); if (root.tagName === 'TABLE') bangs.add(root);
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    if (thay.has(n)) continue; thay.add(n);
    const t = n.nodeValue.replace(/\s+/g, ' ').trim(); if (!t) continue;
    const e = n.parentElement; if (!e || e.closest('script,style,noscript,#fx-ctl,#fx-prog') || dong(e)) continue;
    if (!e.getClientRects().length) continue; const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const f = parseFloat(cs.fontSize); const k = String(Math.round(f)); px[k] = (px[k] || 0) + t.length; tong += t.length; if (f < 13) nho += t.length;
    emoji += (t.match(/\p{Extended_Pictographic}/gu) || []).length;
  }
  }
  return { px, tong, nho, emoji, bang: bangs.size };
}"""
