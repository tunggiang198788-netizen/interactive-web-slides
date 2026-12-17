# -*- coding: utf-8 -*-
"""Máy kiểm chính: bản đã dựng (mới) so với trang gốc, theo cấu hình trang con.

Cách chạy:  python kiem_trang_con.py <gốc.html> <mới.html> <thư mục ảnh> --cau-hinh <json> [--nhanh]
Chạy 4 tổ hợp: (pc 1440x900, dt 390x780) x (giảm chuyển động reduce, no-preference). --nhanh: chỉ pc + no-preference.
Mỗi tổ hợp: lỗi JS / tệp hỏng; trang bìa (fx-first, không phần nào fx-cur, không tràn ngang (chỉ lỗi khi tràn hơn trang gốc cùng cỡ màn hình quá 2px), nút nổi không đè thanh ghim, chữ bìa y gốc); ở MỌI trang nút nổi không đè
phần tử fixed / sticky nào của trang gốc; sau mỗi tuong_tac_goc: .fx-up không tụt dưới 50% và chữ phần đang mở khớp trang gốc (cùng bấm); in nhãn "đã so: N ký tự, B bảng, D biểu đồ";
đi từng trang bằng ArrowRight (đúng 1 phần fx-cur, __fx.cur(), nhãn, tràn ngang, chữ y gốc ở đỉnh và ở đáy, thẻ không còn mờ, tiêu đề không gãy
thêm dòng, chuyển động lặp có chạy ở CẢ 2 chế độ giảm chuyển động, nút prev / next vô hiệu đúng ở 2 đầu); SỐ BIỂU ĐỒ (ECharts / Chart.js / SVG)
y gốc sau khi tải và sau từng thao tác tuong_tac_goc; (chỉ pc) các thao tác tuong_tac_goc còn chạy và được gắn lại hiệu ứng.
Thêm 1 lượt "đứng yên" (pc, lớp fx-still): chữ y gốc và LỚP THÊM không còn chuyển động (V4: chuyển động riêng của trang gốc được giữ, không tính lỗi).
V4 thêm: cuộn hết đáy mà nút nổi / thanh cố định đáy vẫn đè hộp cuối của trang → lỗi; biểu đồ có dữ liệu mà cỡ 0 ở trang đang mở (gốc vẫn hiện) → lỗi;
phạm vi đếm bảng / biểu đồ / SVG = chính trang + khối kem, tính cả chính root (kem là khung bảng, phần là thẻ h2).
ĐIỀU KIỆN ĐẠT: không có lỗi nào ở mọi bước; dòng cuối "KẾT QUẢ: ĐẠT", mã thoát 0. Có lỗi: "KẾT QUẢ: KHÔNG ĐẠT (n)", mã 1. Sai cách gọi: mã 2.
Ảnh chụp từng trang lưu ở <thư mục ảnh>.
"""
import argparse, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chung as C
from playwright.sync_api import sync_playwright

JS_CHU = "(s) => { const l = [...document.querySelectorAll(s)]; return l.length ? l.map(e => e.innerText).join('\\n') : null; }"
JS_DONG = """(s) => { const e = document.querySelector(s), h = e && (e.matches('h1,h2') ? e : e.querySelector('h1,h2')); if (!h) return 0; const cs = getComputedStyle(h);
  let lh = parseFloat(cs.lineHeight); if (isNaN(lh)) lh = parseFloat(cs.fontSize) * 1.2; return Math.round(h.getBoundingClientRect().height / lh); }"""
JS_TRANG = """(a) => { const phan = a[0], chon = a[1]; const cur = [...document.querySelectorAll(phan)].filter(e => e.classList.contains('fx-cur'));
  const tr = document.querySelector(chon), de = document.documentElement, lab = document.querySelector('#fx-ctl .fx-lab');
  const dis = k => { const x = document.querySelector('#fx-ctl button[data-fx="' + k + '"]'); return x ? (x.disabled || x.hasAttribute('disabled') || x.getAttribute('aria-disabled') === 'true') : null; };
  return { n: cur.length, dung: !!tr && cur.length === 1 && cur[0] === tr, cur: window.__fx ? window.__fx.cur() : null,
    b: lab && lab.querySelector('b') ? lab.querySelector('b').innerText : null, span: lab && lab.querySelector('span') ? lab.querySelector('span').innerText : null,
    tran: de.scrollWidth - innerWidth, prev: dis('prev'), next: dis('next'), first: de.classList.contains('fx-first'), up: tr ? tr.querySelectorAll('.fx-up').length : -1 }; }"""
JS_BIA = """(a) => { const phan = a[0], ghim = a[1], de = document.documentElement, ctl = document.querySelector('#fx-ctl'); let dep = false;
  if (ghim && ctl) { const c = ctl.getBoundingClientRect(); for (const g of document.querySelectorAll(ghim)) { const r = g.getBoundingClientRect(); if (!r.width || !r.height) continue;
    if (r.left < c.right && r.right > c.left && r.top < c.bottom && r.bottom > c.top) dep = true; } }
  const x = document.querySelector('#fx-ctl button[data-fx="prev"]');
  return { first: de.classList.contains('fx-first'), n: [...document.querySelectorAll(phan)].filter(e => e.classList.contains('fx-cur')).length, tran: de.scrollWidth - innerWidth,
    y: scrollY, de: dep, ctl: !!ctl, cur: window.__fx ? window.__fx.cur() : null, prev: x ? (x.disabled || x.hasAttribute('disabled') || x.getAttribute('aria-disabled') === 'true') : null }; }"""
JS_MO = """(a) => { const r = document.querySelector(a[0]); if (!r || !a[1]) return -1; let n = 0;
  for (const e of r.querySelectorAll(a[1])) { if (!e.getClientRects().length) continue; const b = e.getBoundingClientRect(); if (!(b.top < innerHeight && b.bottom > 0)) continue;
    let o = 1, x = e; while (x) { o *= parseFloat(getComputedStyle(x).opacity); if (x === r) break; x = x.parentElement; } if (o < 0.99) n++; } return n; }"""
JS_CHUA_MO = """(a) => { const s = document.querySelector(a[1]), e = document.querySelector(a[0]); return !!(s && e && s.contains(e)); }"""
JS_DAU = """(a) => { const r = document.querySelector(a[0]); const ctl = document.querySelector('#fx-ctl'); if (!r) return null;
  const h = r.matches('h1,h2,h3') ? r : r.querySelector('h1,h2,h3'); let de = false, hb = null;
  if (h && ctl) { const x = h.getBoundingClientRect(), c = ctl.getBoundingClientRect(); hb = [Math.round(x.top), Math.round(x.bottom)];
    de = x.width > 0 && x.height > 0 && c.width > 0 && x.left < c.right && x.right > c.left && x.top < c.bottom && x.bottom > c.top; }
  return { top: r.getBoundingClientRect().top, vh: innerHeight, y: scrollY, de: de, h: hb }; }"""
JS_KEM = """(l) => l.map(s => { const m = [...document.querySelectorAll(s)]; return { n: m.length, hien: m.filter(e => e.getClientRects().length > 0 && e.getBoundingClientRect().height > 0).length,
  cls: m.filter(e => e.classList.contains('fx-cur-kem')).length, chu: m.map(e => e.innerText).join('\\n') }; })"""
JS_DEP_CODINH = """() => { const ctl = document.querySelector('#fx-ctl'); if (!ctl) return []; const c = ctl.getBoundingClientRect(); const out = [];
  for (const e of document.body.querySelectorAll('*')) {
    if (e.closest('#fx-ctl, #fx-prog, #fx-aura')) continue;
    const cs = getComputedStyle(e); if (cs.position !== 'fixed' && cs.position !== 'sticky') continue;
    // v3.10: hàng tiêu đề bảng dính (th / thead sticky) nằm trong nội dung, không phải thanh cố định đáy (trước báo KHÔNG ĐẠT giả)
    if (cs.position === 'sticky' && e.closest('table')) continue;
    if (cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) === 0) continue;
    const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue;
    if (r.left < c.right && r.right > c.left && r.top < c.bottom && r.bottom > c.top) {
      out.push(e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + [...e.classList].slice(0, 2).map(x => '.' + x).join('') + ' (' + cs.position + ')'); } }
  return out.slice(0, 3); }"""
# đếm bảng / biểu đồ trong phạm vi chung của trang (root + kem, tính cả chính root): a = [pham_vi(t), bang.chon]
JS_DEM = """(a) => { """ + C.JS_GOM + """ const rs = gom(a[0]); if (!rs.length) return { bang: 0, bd: 0 };
  const bang = new Set(trong(rs, 'table')); if (a[1]) trong(rs, a[1]).forEach(x => bang.add(x));
  let bd = trong(rs, '[_echarts_instance_]').length;
  for (const cv of trong(rs, 'canvas')) { try { if (window.Chart && window.Chart.getChart && window.Chart.getChart(cv)) bd++; } catch (e) {} }
  for (const s of trong(rs, 'svg')) { if (s.closest('#fx-ctl, #fx-prog, #fx-aura')) continue; if (s.getBoundingClientRect().height >= 60) bd++; }
  return { bang: bang.size, bd: bd }; }"""
# số .fx-up của trang đang mở: trong phần, chính phần (phần là thẻ h2) và trong khối kem đang hiện
JS_CUR_UP = """(phan) => { const c = [...document.querySelectorAll(phan)].filter(e => e.classList.contains('fx-cur'));
  const kem = document.querySelectorAll('.fx-cur-kem.fx-up, .fx-cur-kem .fx-up').length;
  return [c.length, c[0] ? c[0].querySelectorAll('.fx-up').length + (c[0].classList.contains('fx-up') ? 1 : 0) + kem : -1]; }"""
# cuộn hết đáy: nút nổi #fx-ctl hoặc thanh cố định / dính ở nửa dưới màn đè hộp cuối của trang (thẻ cuối, không chỉ tiêu đề). a = [pham_vi(t), the]
JS_DAY_CHE = """(a) => { """ + C.JS_GOM + """ const rs = gom(a[0]); if (!rs.length) return [];
  const vh = innerHeight, hien = e => { const r = e.getBoundingClientRect(), cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0; };
  let hop = a[1] ? trong(rs, a[1]) : [];
  if (!hop.length) { const xuong = (e, d) => { const r = e.getBoundingClientRect(); if (d < 3 && r.height > 0.8 * vh && e.children.length) return [...e.children].flatMap(x => xuong(x, d + 1)); return [e]; };
    hop = rs.flatMap(r => [...r.children].filter(x => !['SCRIPT', 'STYLE', 'TEMPLATE'].includes(x.tagName))).flatMap(e => xuong(e, 0)); }
  hop = hop.filter(e => hien(e) && !/fixed|sticky/.test(getComputedStyle(e).position) && !e.closest('#fx-ctl, #fx-prog, #fx-aura') && !e.classList.contains('fx-rail'));
  const che = []; const ctl = document.querySelector('#fx-ctl'); if (ctl && hien(ctl)) che.push([ctl, '#fx-ctl']);
  for (const e of document.body.querySelectorAll('*')) { if (e.closest('#fx-ctl, #fx-prog, #fx-aura') || rs.some(r => r.contains(e))) continue;
    const cs = getComputedStyle(e); if (cs.position !== 'fixed' && cs.position !== 'sticky') continue; if (!hien(e)) continue;
    if (cs.position === 'sticky' && e.closest('table')) continue;
    const r = e.getBoundingClientRect(); if (r.top > vh * 0.5 && r.width >= 4 && r.height >= 4) che.push([e, e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + [...e.classList].slice(0, 2).map(x => '.' + x).join('')]); }
  const out = [];
  for (const h of hop) { const b = h.getBoundingClientRect(); if (b.bottom < vh * 0.5 || b.top > vh) continue;
    for (const [e, ten] of che) { if (e.contains(h) || h.contains(e)) continue; const c = e.getBoundingClientRect();
      const w = Math.min(b.right, c.right) - Math.max(b.left, c.left), hh = Math.min(b.bottom, c.bottom, vh) - Math.max(b.top, c.top);
      if (w > 2 && hh > 2) out.push({ hop: h.tagName.toLowerCase() + [...h.classList].filter(x => !x.startsWith('fx-')).slice(0, 2).map(x => '.' + x).join(''), ai: ten, dt: Math.round(w * hh) }); } }
  return out.slice(0, 3); }"""
# đứng yên: số chuyển động của LỚP THÊM còn chạy (phải 0) và của riêng trang gốc (được phép, chỉ ghi nhận)
JS_CHAY = """() => { let fx = 0, rieng = 0; if (!document.getAnimations) return { fx: 0, rieng: 0, khong_do: true };
  for (const an of document.getAnimations()) { if (an.playState !== 'running') continue; const t = an.effect && an.effect.target; if (!t) continue;
    const ten = an.animationName || an.transitionProperty || '';
    if (/^fx[A-Z]/.test(ten) || (t.closest && t.closest('#fx-ctl, #fx-prog, #fx-aura, .fx-live, .fx-rail'))) fx++; else rieng++; }
  return { fx: fx, rieng: rieng }; }"""


def chu_ky(pg, cfg):
    r = pg.evaluate(C.JS_CHU_KY_BIEU_DO, C.pham_vi_bd(cfg))
    tong = len(r['echarts']) + len(r['chartjs']) + len(r['svg'])
    return C.chuan_hoa_cay(r, cfg), tong


def so_bieu_do(g, m, cfg, L, luc):
    a, ta = chu_ky(g, cfg)
    b, tb = chu_ky(m, cfg)
    d = C.so_json(a, b)
    if d:
        L('số biểu đồ khác (%s) ở %s: gốc %s / mới %s' % (luc, d[0], d[1], d[2]))
    return ta + tb


# Nhãn phạm vi: số đã so ở tổ hợp chạy đầu tiên (để "0" không bị hiểu là đạt). Điền trong kiem_to_hop.
DEM = {'chu': 0, 'bang': 0, 'bd': 0, 'xong': False}


def kiem_dep(m, key, L):
    for mo_ta in m.evaluate(JS_DEP_CODINH):
        L('trang %s: nút nổi đè thanh cố định %s' % (key, mo_ta))


def lay_moc(g, cfg, trang):
    moc, dong = {}, {}
    for t in trang:
        txt = g.evaluate(JS_CHU, t['chon'])
        moc[t['key']] = None if txt is None else C.chuan_hoa_chu(txt, cfg)
        if not t['cover']:
            dong[t['key']] = g.evaluate(JS_DONG, t['chon'])
    return moc, dong


def kem_goc(g, cfg, trang):
    kq = {}
    for t in trang:
        if t.get('kem'):
            kq[t['key']] = [C.chuan_hoa_chu(x['chu'], cfg) for x in g.evaluate(JS_KEM, t['kem'])]
    return kq


def kiem_kem(m, trang, mo_key, kem_g, cfg, L, doi_chu_kem):
    """Khối kem: ở trang chứa chúng phải hiện + fx-cur-kem + chữ y gốc; ở trang khác phải ẩn."""
    for t in trang:
        if not t.get('kem'):
            continue
        r = m.evaluate(JS_KEM, t['kem'])
        for k, sel in enumerate(t['kem']):
            x = r[k]
            if t['key'] == mo_key:
                if x['n'] == 0:
                    L('trang %s: kem "%s" không khớp phần tử nào' % (t['key'], sel))
                    continue
                if x['hien'] != x['n']:
                    L('trang %s: kem "%s": %d/%d khối đang ẩn (phải hiện)' % (t['key'], sel, x['n'] - x['hien'], x['n']))
                if x['cls'] != x['n']:
                    L('trang %s: kem "%s": %d/%d khối thiếu lớp fx-cur-kem' % (t['key'], sel, x['n'] - x['cls'], x['n']))
                d = C.so_chu(kem_g[t['key']][k], C.chuan_hoa_chu(x['chu'], cfg))
                if d:
                    L('trang %s: chữ của kem "%s" khác trang gốc, %s' % (t['key'], sel, d))
            elif x['hien'] > 0:
                L('trang %s: kem của trang %s ("%s") vẫn hiện ở trang này (phải ẩn)' % (mo_key, t['key'], sel))


def kiem_to_hop(b, kc, giam, goc_url, moi_url, cfg, trang, anh, loi, ra_tin):
    vp = C.CO_MAN_HINH[kc]
    nhan = '%s/%s' % (kc, 'giảm' if giam == 'reduce' else 'thường')
    tiento = '%s-%s' % (kc, 'giam' if giam == 'reduce' else 'thuong')
    L = lambda s: loi.append('[%s] %s' % (nhan, s))
    cho = cfg.get('cho_tai_ms', 3000)
    phan = cfg['phan']['chon']
    gctx = b.new_context(viewport=vp, reduced_motion=giam)
    g = gctx.new_page()
    g.goto(goc_url, wait_until='load', timeout=90000)
    g.wait_for_timeout(cho + 2500)
    moc, dong_goc = lay_moc(g, cfg, trang)
    kem_g = kem_goc(g, cfg, trang)
    tran_goc = max(0, g.evaluate('document.documentElement.scrollWidth - innerWidth'))  # trang gốc vốn tràn bao nhiêu thì bản dựng được tràn bấy nhiêu (+2px)
    dem_nay = {'chu': 0, 'bang': 0, 'bd': 0}
    bang_sel = (cfg.get('bang') or {}).get('chon', '')
    for t in trang:
        if moc[t['key']] is None:
            L('trang gốc không có phần tử "%s" (trang "%s")' % (t['chon'], t['ten']))
    mctx = b.new_context(viewport=vp, reduced_motion=giam)
    m = mctx.new_page()
    ev = C.Nghe(m)
    m.goto(moi_url, wait_until='load', timeout=90000)
    m.wait_for_timeout(cho + 2500)
    if not m.evaluate("document.documentElement.classList.contains('fx-on') && !!window.__fx"):
        L('lớp hiệu ứng không chạy (thường do thẻ meta CSP của trang gốc chặn script chèn thêm, hoặc cấu hình không khớp phần nào); console error: %s; lỗi JS: %s'
          % (sorted(set(ev.console))[:5] or 'không có', ev.js[:3] or 'không có'))
        mctx.close(); gctx.close()
        return
    keys = m.evaluate('window.__fx.pages.map(p => p.key)')
    if keys != [t['key'] for t in trang]:
        L('window.__fx.pages khác cấu hình: %s / mong %s' % (keys, [t['key'] for t in trang]))
    cover = trang[0] if trang[0]['cover'] else None
    ghim = cfg.get('ghim_tren', '')
    # --- bìa
    if cover:
        bi = m.evaluate(JS_BIA, [phan, ghim if kc == 'pc' else ''])
        (anh / ('%s-bia.png' % tiento)).write_bytes(m.screenshot())
        if not bi['first']:
            L('bìa: thiếu html.fx-first')
        if bi['n']:
            L('bìa: còn %d phần đang fx-cur' % bi['n'])
        if bi['tran'] > tran_goc + 2:
            L('bìa: tràn ngang %dpx (trang gốc cùng cỡ màn hình tràn %dpx)' % (bi['tran'], tran_goc))
        kiem_dep(m, 'bìa', L)
        if bi['y'] > 2:
            L('bìa: scrollY = %d' % bi['y'])
        if bi['de']:
            L('bìa: nút nổi #fx-ctl đè lên thanh ghim "%s"' % ghim)
        if bi['cur'] != 0:
            L('bìa: __fx.cur() = %s, mong 0' % bi['cur'])
        if bi['prev'] is not True:
            L('bìa: nút prev chưa bị vô hiệu')
        kiem_kem(m, trang, 'fx-bia', kem_g, cfg, L, None)
        d = C.so_chu(moc[cover['key']], C.chuan_hoa_chu(m.evaluate(JS_CHU, cover['chon']), cfg))
        if d:
            L('bìa: chữ khác trang gốc, %s' % d)
        n_chu = len(moc[cover['key']] or '')
        dem_nay['chu'] += n_chu
        ra_tin('%s bìa: đã so %d ký tự' % (nhan, n_chu))
    # --- số biểu đồ sau khi tải
    tong_bd = so_bieu_do(g, m, cfg, L, 'sau khi tải')
    # --- đi từng trang
    cuoi = len(trang) - 1
    for i, t in enumerate(trang):
        if t['cover']:
            continue
        if i > 0:
            m.keyboard.press('ArrowRight')
        m.wait_for_timeout(3300)
        s = m.evaluate(JS_TRANG, [phan, t['chon']])
        if s['cur'] != i:
            L('trang %s: __fx.cur() = %s, mong %d (bấm phím không sang đúng trang; dùng __fx.show tiếp)' % (t['key'], s['cur'], i))
            C.mo_trang_fx(m, i)
            m.wait_for_timeout(3300)
            s = m.evaluate(JS_TRANG, [phan, t['chon']])
        if not s['dung']:
            L('trang %s: phải có đúng 1 phần fx-cur và đó là "%s" (đang có %d)' % (t['key'], t['chon'], s['n']))
        if t['nhan'] and C.gon(s['b']) != C.gon(t['nhan']):
            L('trang %s: nhãn nút nổi "%s" khác nhan "%s"' % (t['key'], s['b'], t['nhan']))
        if C.gon(s['span']) != C.gon(t['ten']):
            L('trang %s: tên ở nút nổi "%s" khác ten "%s"' % (t['key'], s['span'], t['ten']))
        dau = m.evaluate(JS_DAU, [t['chon']])
        if dau and dau['y'] <= 2:
            if dau['top'] > 0.6 * dau['vh']:
                L('trang %s: phần đang mở nằm dưới màn hình đầu (mép trên %dpx / cao màn hình %d; có khối ngoài phần chưa khai vào bia / kem)' % (t['key'], dau['top'], dau['vh']))
            if dau['de']:
                L('trang %s: nút nổi che tiêu đề phần (khung tiêu đề y %s)' % (t['key'], dau['h']))
        kiem_kem(m, trang, t['key'], kem_g, cfg, L, None)
        # biểu đồ có dữ liệu mà mất hình (canvas / khung ECharts cỡ 0) ở trang đang mở, trong khi trang gốc vẫn hiện
        hg, hm = g.evaluate(C.JS_BD_HIEN, C.pham_vi(t)), m.evaluate(C.JS_BD_HIEN, C.pham_vi(t))
        if len(hg) == len(hm):
            mat = [k + 1 for k in range(len(hg)) if hg[k] and not hm[k]]
            if mat:
                L('trang %s: biểu đồ thứ %s có dữ liệu nhưng không hiện (cỡ 0), trang gốc vẫn hiện' % (t['key'], ', '.join(map(str, mat))))
        elif hm.count(True) < hg.count(True):
            L('trang %s: số biểu đồ đang hiện ít hơn trang gốc (%d / gốc %d)' % (t['key'], hm.count(True), hg.count(True)))
        if s['tran'] > tran_goc + 2:
            L('trang %s: tràn ngang %dpx (trang gốc cùng cỡ màn hình tràn %dpx)' % (t['key'], s['tran'], tran_goc))
        kiem_dep(m, t['key'], L)
        if i == 0 and s['prev'] is not True:
            L('trang %s: là trang đầu mà nút prev chưa vô hiệu' % t['key'])
        if i == cuoi and s['next'] is not True:
            L('trang %s: là trang cuối mà nút next chưa vô hiệu' % t['key'])
        s1 = m.screenshot()
        m.wait_for_timeout(800)
        s2 = m.screenshot()
        md = C.khac_anh_pct(s1, s2)
        (anh / ('%s-%02d-%s.png' % (tiento, i, t['key']))).write_bytes(s2)
        if md < 0.02:
            L('trang %s: không thấy chuyển động lặp (%.3f%% điểm ảnh đổi, cần >= 0,02%%)' % (t['key'], md))
        d1 = C.so_chu(moc[t['key']], C.chuan_hoa_chu(m.evaluate(JS_CHU, t['chon']), cfg))
        if d1:
            L('trang %s: chữ / số khác trang gốc, %s' % (t['key'], d1))
        dong = m.evaluate(JS_DONG, t['chon'])
        if dong > max(2, dong_goc.get(t['key'], 0)):
            L('trang %s: tiêu đề gãy %d dòng (gốc %d)' % (t['key'], dong, dong_goc.get(t['key'], 0)))
        m.evaluate('window.scrollTo(0, document.documentElement.scrollHeight)')
        # v3.10: khối hiện dần trễ tối đa 10 x 45 ms + 620 ms = 1,07 s; chờ 0,9 s làm lỗi chập chờn "thẻ còn mờ"
        m.wait_for_timeout(1400)
        mo = m.evaluate(JS_MO, [t['chon'], cfg.get('the', '')])
        d2 = C.so_chu(moc[t['key']], C.chuan_hoa_chu(m.evaluate(JS_CHU, t['chon']), cfg))
        if d2:
            L('trang %s (cuộn xuống đáy): chữ khác trang gốc, %s' % (t['key'], d2))
        if mo > 0:
            L('trang %s (cuộn xuống đáy): còn %d thẻ trong khung nhìn có độ mờ < 0,99' % (t['key'], mo))
        for x in m.evaluate(JS_DAY_CHE, [C.pham_vi(t), cfg.get('the', '')]):
            L('trang %s (cuộn xuống đáy): %s đè hộp cuối "%s" (%d px²), cuộn hết vẫn bị che' % (
                t['key'], 'nút nổi #fx-ctl' if x['ai'] == '#fx-ctl' else 'thanh cố định ' + x['ai'], x['hop'], x['dt']))
        m.evaluate('window.scrollTo(0, 0)')
        n_chu = len(moc[t['key']] or '')
        dm = g.evaluate(JS_DEM, [C.pham_vi(t), bang_sel])
        dem_nay['chu'] += n_chu; dem_nay['bang'] += dm['bang']; dem_nay['bd'] += dm['bd']
        ra_tin('%s trang %d/%d %-16s | tràn %d (gốc %d) | hiện dần %d | lặp %.2f%% | chữ y gốc %s | thẻ mờ ở đáy %s | đã so: %d ký tự, %d bảng, %d biểu đồ' % (
            nhan, i + 1, len(trang), t['key'], s['tran'], tran_goc, s['up'], md, 'có' if not (d1 or d2) else 'KHÔNG', mo if mo >= 0 else 'n/a',
            n_chu, dm['bang'], dm['bd']))
    if not DEM['xong']:
        DEM.update(dem_nay); DEM['xong'] = True
    # --- tương tác trang gốc (chỉ pc)
    if kc == 'pc':
        for op in cfg.get('tuong_tac_goc') or []:
            ten = op.get('ten', op['bam'])
            try:
                if op.get('mo_trang'):
                    k = next((j for j, t in enumerate(trang) if t['key'] == op['mo_trang']), None)
                    if k is None:
                        L('tương tác "%s": mo_trang "%s" không có trong danh sách trang' % (ten, op['mo_trang']))
                        continue
                    C.mo_trang_fx(m, k)
                else:
                    k = next((j for j, t in enumerate(trang) if not t['cover'] and m.evaluate(JS_CHUA_MO, [op['bam'], t['chon']])), None)
                    if k is None and m.evaluate("document.documentElement.classList.contains('fx-first')"):
                        k = next(j for j, t in enumerate(trang) if not t['cover'])
                    if k is not None:
                        C.mo_trang_fx(m, k)
                m.wait_for_timeout(1800)
                cho_ms = op.get('cho_ms', 700)
                up_truoc = m.evaluate(JS_CUR_UP, phan)[1]  # số .fx-up đo ngay trước khi bấm
                C.bam(m, op['bam'], cho_ms + 800)
                try:
                    C.bam(g, op['bam'], cho_ms)
                except Exception as e:
                    L('tương tác "%s": trang GỐC không bấm được "%s" (%s)' % (ten, op['bam'], str(e).splitlines()[0][:80]))
                mong = op.get('mong') or {}
                n_cur, n_up = m.evaluate(JS_CUR_UP, phan)
                if n_cur != 1:
                    L('tương tác "%s": sau khi bấm có %d phần fx-cur (phải đúng 1)' % (ten, n_cur))
                if mong.get('trang_dang_mo'):
                    tt = next((t for t in trang if t['key'] == mong['trang_dang_mo']), None)
                    if tt is None or not m.evaluate("(s) => { const e = document.querySelector(s); return !!e && e.classList.contains('fx-cur'); }", tt['chon']):
                        L('tương tác "%s": trang đang mở không phải "%s"' % (ten, mong['trang_dang_mo']))
                if mong.get('co') and not m.evaluate('(s) => !!document.querySelector(s)', mong['co']):
                    L('tương tác "%s": không thấy phần tử mong đợi "%s"' % (ten, mong['co']))
                if n_up < 1:
                    L('tương tác "%s": trang đang mở không còn .fx-up (hiệu ứng chưa gắn lại sau khi trang tự vẽ lại)' % ten)
                elif up_truoc > 0 and n_up < 0.5 * up_truoc:
                    L('tương tác "%s": số .fx-up của trang đang mở tụt từ %d xuống %d (dưới 50%%: hiệu ứng chỉ gắn lại một phần sau khi trang tự vẽ lại)' % (ten, up_truoc, n_up))
                # chữ của phần đang mở: bản dựng so với trang gốc, CẢ HAI đã bấm cùng thao tác
                m.wait_for_timeout(2500)
                kc_cur = m.evaluate('window.__fx.cur()')
                if isinstance(kc_cur, int) and 0 <= kc_cur < len(trang) and not trang[kc_cur]['cover']:
                    tt = trang[kc_cur]
                    tg = g.evaluate(JS_CHU, tt['chon'])
                    tm = m.evaluate(JS_CHU, tt['chon'])
                    dd = C.so_chu(None if tg is None else C.chuan_hoa_chu(tg, cfg), None if tm is None else C.chuan_hoa_chu(tm, cfg))
                    if dd:
                        L('tương tác "%s": chữ của trang %s sau khi cùng bấm khác trang gốc, %s' % (ten, tt['key'], dd))
                tong_bd += so_bieu_do(g, m, cfg, L, 'sau thao tác "%s"' % ten)
                ra_tin('%s tương tác "%s": fx-cur=%d, .fx-up=%d' % (nhan, ten, n_cur, n_up))
            except Exception as e:
                L('tương tác "%s": lỗi khi chạy (%s)' % (ten, str(e).splitlines()[0][:120]))
    if tong_bd == 0:
        ra_tin('%s: không có biểu đồ, bỏ qua bước so số biểu đồ' % nhan)
    if ev.console:
        L('console error: %s' % sorted(set(ev.console))[:3])
    if ev.js:
        L('lỗi JS: %s' % ev.js[:3])
    if ev.hong:
        L('tệp tải hỏng: %s' % sorted(set(ev.hong))[:3])
    mctx.close()
    gctx.close()


def kiem_dung_yen(b, goc_url, moi_url, cfg, trang, loi, ra_tin):
    vp = C.CO_MAN_HINH['pc']
    L = lambda s: loi.append('[pc/đứng yên] %s' % s)
    cho = cfg.get('cho_tai_ms', 3000)
    gctx = b.new_context(viewport=vp)
    g = gctx.new_page()
    g.goto(goc_url, wait_until='load', timeout=90000)
    g.wait_for_timeout(cho + 2500)
    moc, _ = lay_moc(g, cfg, trang)
    kem_g = kem_goc(g, cfg, trang)
    gctx.close()
    mctx = b.new_context(viewport=vp)
    mctx.add_init_script(C.INIT_DUNG_YEN)
    m = mctx.new_page()
    m.goto(moi_url, wait_until='load', timeout=90000)
    m.wait_for_timeout(cho + 2500)
    if not m.evaluate("document.documentElement.classList.contains('fx-still')"):
        L('html không có lớp fx-still')
    for i, t in enumerate(trang):
        if i > 0:
            m.keyboard.press('ArrowRight')
        m.wait_for_timeout(700)
        d = C.so_chu(moc[t['key']], C.chuan_hoa_chu(m.evaluate(JS_CHU, t['chon']), cfg))
        if d:
            L('trang %s: chữ khác trang gốc, %s' % (t['key'], d))
        s1 = m.screenshot()
        m.wait_for_timeout(600)
        md = C.khac_anh_pct(s1, m.screenshot())
        # V4: đứng yên chỉ dừng chuyển động của LỚP THÊM. Điểm ảnh còn đổi chỉ vì chuyển động riêng của trang gốc thì không phải lỗi
        ch = m.evaluate(JS_CHAY)
        if ch['fx'] > 0:
            L('trang %s: lớp thêm vẫn còn %d chuyển động khi đứng yên (phải 0)' % (t['key'], ch['fx']))
        elif md >= 0.02 and not ch['rieng'] > 0:
            L('trang %s: vẫn còn chuyển động khi đứng yên (%.3f%% điểm ảnh đổi, phải < 0,02%%)' % (t['key'], md))
        ra_tin('pc/đứng yên trang %d/%d %-16s | đổi %.3f%%%s | chữ y gốc %s' % (
            i + 1, len(trang), t['key'], md, ' (chuyển động riêng của trang gốc: %d)' % ch['rieng'] if ch['rieng'] > 0 else '', 'có' if not d else 'KHÔNG'))
    mctx.close()


def main():
    C.utf8()
    ap = argparse.ArgumentParser(description='Kiểm bản đã dựng so với trang gốc.')
    ap.add_argument('goc')
    ap.add_argument('moi')
    ap.add_argument('anh')
    ap.add_argument('--cau-hinh', required=True)
    ap.add_argument('--nhanh', action='store_true', help='chỉ chạy pc + no-preference')
    a = ap.parse_args()
    goc = C.can_file(a.goc, 'trang gốc')
    moi = C.can_file(a.moi, 'bản mới')
    anh = C.duong(a.anh)
    anh.mkdir(parents=True, exist_ok=True)
    cfg = C.doc_cau_hinh(a.cau_hinh)
    trang = C.cac_trang(cfg)
    to_hop = [('pc', 'no-preference')] if a.nhanh else [('pc', 'no-preference'), ('pc', 'reduce'), ('dt', 'no-preference'), ('dt', 'reduce')]
    loi = []

    def ra_tin(s):
        print(s, flush=True)
    with sync_playwright() as p:
        b = C.mo_trinh_duyet(p)
        for kc, giam in to_hop:
            try:
                kiem_to_hop(b, kc, giam, goc.as_uri(), moi.as_uri(), cfg, trang, anh, loi, ra_tin)
            except Exception as e:
                loi.append('[%s/%s] lỗi khi chạy máy kiểm: %s' % (kc, giam, str(e).splitlines()[0][:160]))
        try:
            kiem_dung_yen(b, goc.as_uri(), moi.as_uri(), cfg, trang, loi, ra_tin)
        except Exception as e:
            loi.append('[pc/đứng yên] lỗi khi chạy máy kiểm: %s' % str(e).splitlines()[0][:160])
        b.close()
    for x in loi:
        print(' - ' + x)
    print('đã so: %d ký tự, %d bảng, %d biểu đồ (đếm ở tổ hợp chạy đầu tiên; 0 nghĩa là chưa so gì, không phải đạt)' % (DEM['chu'], DEM['bang'], DEM['bd']))
    print('KẾT QUẢ: ' + ('ĐẠT' if not loi else 'KHÔNG ĐẠT (%d)' % len(loi)))
    sys.exit(0 if not loi else 1)


if __name__ == '__main__':
    main()
