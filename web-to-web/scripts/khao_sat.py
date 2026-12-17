# -*- coding: utf-8 -*-
"""Khảo sát trang gốc: tìm các phần, bìa, thanh mục, thẻ, số lớn, bảng, thư viện, cỡ chữ, màu; sinh cấu hình nháp.

Cách chạy:  python khao_sat.py <gốc.html> --ra <thư mục>
Ghi vào <thư mục> (BẮT BUỘC truyền --ra; trùng thư mục trang gốc thì tự dùng thư mục con "khao-sat"): khao-sat.md và trang-con.config.nhap.json.
Mở trang ở 1440x900 và 390x780, chờ 3 giây. Không sửa trang gốc, không gọi mạng (request ra ngoài chỉ được ghi nhận).
ĐIỀU KIỆN ĐẠT: tìm được >= 2 phần rõ ràng VÀ cấu hình nháp qua chung.kiem_cau_hinh -> ghi cả 2 file, mã thoát 0.
Trang kiểu tài liệu (số phần < một nửa số h2): in cảnh báo lớn, vẫn ghi khao-sat.md, KHÔNG ghi config, mã 1.
  V4: nếu các h2 cùng cha và có id riêng thì ghi thêm trang-con.config.h2.nhap.json (mỗi h2 một trang) và in lệnh nhom_h2.py để sinh kem
  (hỏi người dùng có muốn chia theo h2 không trước khi giao).
V4: phần cao >= 95% màn hình → cấu hình nháp bật phan.vua_man; nút cố định chỉ hiện ở điện thoại cũng được quét (390px);
trang bán hàng (giá tiền chiếm >= nửa số lớn, tối thiểu 2) → tắt đếm số, chấm nhịp, quầng nền.
Dưới 2 phần: in cảnh báo "TRANG KHÔNG CÓ PHẦN RÕ RÀNG, phải hỏi người dùng cách chia", vẫn ghi khao-sat.md, KHÔNG ghi config, mã thoát 1.
Sai cách gọi / thiếu môi trường: mã 2.
Cấu hình nháp chỉ là gợi ý: người / phiên chính xem lại (nhất là bia, the, tuong_tac_goc: điền tay).
"""
import argparse, collections, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chung as C
from playwright.sync_api import sync_playwright

JS_KHAO_SAT = r"""() => {
  const R = {};
  const okId = s => /^[A-Za-z0-9_-]+$/.test(s), okClass = c => /^[A-Za-z_][\w-]*$/.test(c) && !c.startsWith('fx-');
  const util = c => /^(p|px|py|pt|pb|pl|pr|m|mx|my|mt|mb|ml|mr|w|h|min|max|text|bg|border|rounded|flex|grid|gap|shadow|space|items|justify|font|leading|tracking|col|row|overflow|relative|absolute|block|inline|hidden|opacity|z|top|left|right|bottom|transition|duration|ring|backdrop)(-|$)/.test(c);
  const vis = e => { const r = e.getBoundingClientRect(), cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const uniq = s => { try { return document.querySelectorAll(s).length === 1; } catch (e) { return false; } };
  const sach = t => (t || '').replace(/\p{Extended_Pictographic}|️|‍/gu, '').replace(/\s+/g, ' ').trim();
  function sel(el) {
    if (el === document.body) return 'body';
    if (el.id && okId(el.id) && uniq('#' + el.id)) return '#' + el.id;
    const tag = el.tagName.toLowerCase(), cls = [...el.classList].filter(okClass);
    const cands = [...cls.map(c => tag + '.' + c), ...cls.map(c => '.' + c), tag];
    if (cls.length > 1) cands.unshift(tag + '.' + cls.slice(0, 2).join('.'));
    for (const c of cands) if (uniq(c)) return c;
    const p = el.parentElement; if (!p || p === document.documentElement) return tag;
    return sel(p) + ' > ' + tag + ':nth-child(' + ([...p.children].indexOf(el) + 1) + ')';
  }
  const parseC = s => { const m = (s || '').match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return { r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1 }; };
  const hex = c => c.a >= 0.99 ? '#' + [c.r, c.g, c.b].map(x => Math.round(x).toString(16).padStart(2, '0')).join('') : 'rgba(' + [Math.round(c.r), Math.round(c.g), Math.round(c.b), Math.round(c.a * 100) / 100].join(',') + ')';
  const hsl = c => { const r = c.r / 255, g = c.g / 255, b = c.b / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2; let h = 0, s = 0;
    if (mx !== mn) { const d = mx - mn; s = l > 0.5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r ? (g - b) / d + (g < b ? 6 : 0) : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; } return [h, s, l]; };
  const top = (o, n) => Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, n || 5);
  const pick = o => { const all = top(o, 30), nu = all.filter(x => !util(x[0])); return (nu.length ? nu : all)[0]; };

  R.tieu_de = document.title; R.viewport = [innerWidth, innerHeight];
  // ---- 1. Các phần
  let best = null;
  for (const p of [document.body, ...document.body.querySelectorAll('*')]) {
    if (['SCRIPT', 'STYLE', 'NAV', 'HEAD', 'svg'].includes(p.tagName) || p.closest('svg')) continue;
    const g = {};
    for (const c of p.children) { if (!c.id || !['SECTION', 'ARTICLE', 'DIV', 'ASIDE', 'MAIN'].includes(c.tagName)) continue; if (c.getBoundingClientRect().height < 30) continue; (g[c.tagName] = g[c.tagName] || []).push(c); }
    for (const t in g) { const n = g[t].length; if (n < 2) continue; const sc = n * 10 + (t === 'SECTION' || t === 'ARTICLE' ? 5 : 0); if (!best || sc > best.sc) best = { sc, p, t, list: g[t] }; }
  }
  R.phan = null;
  if (best) {
    const tag = best.t.toLowerCase(); let cs = sel(best.p) + ' > ' + tag;
    if (document.querySelectorAll(cs).length !== best.list.length) cs = sel(best.p) + ' > ' + tag + '[id]';
    R.phan = { chon: cs, khop: document.querySelectorAll(cs).length, cha: sel(best.p), cha_la_body: best.p === document.body,
      ds: best.list.map(s => { const h = s.querySelector('h1,h2,h3'); return { id: s.id, tieu_de: sach(h ? h.innerText : '').slice(0, 80), cao: Math.round(s.getBoundingClientRect().height) }; }) };
  }
  // ---- 1a. Trang kiểu tài liệu: đếm h2 trong khối nội dung chính (h2 nằm trong cùng 1 phần chỉ tính 1 lần cho phần đó)
  { const chinh = document.querySelector('main, article, [role="main"]') || document.body;
    const h2 = [...chinh.querySelectorAll('h2')].filter(h => !h.closest('nav, footer, aside, header, svg') && vis(h) && (h.id || sach(h.innerText)));
    const lst = best ? best.list : [], trongPhan = new Set(); let ngoaiPhan = 0;
    for (const h of h2) { const s = lst.find(x => x.contains(h)); if (s) trongPhan.add(s); else ngoaiPhan++; }
    R.h2 = { tong_tho: h2.length, quy_doi: ngoaiPhan + trongPhan.size, so_phan: lst.length };
    // V4: dữ liệu để sinh cấu hình chia theo h2 (nhom_h2.py): h2 cùng cha, id riêng, cha không còn h2 nào khác
    const cha = h2.length ? h2[0].parentElement : null;
    if (cha && cha !== document.documentElement && h2.every(h => h.parentElement === cha)) {
      const truoc = [...cha.children].slice(0, [...cha.children].indexOf(h2[0])).filter(x => !['SCRIPT', 'STYLE', 'LINK', 'META', 'TEMPLATE', 'NOSCRIPT'].includes(x.tagName));
      const muc = [...document.querySelectorAll('nav a[href^="#"]')].filter(a => h2.some(h => a.getAttribute('href') === '#' + h.id));
      R.h2.nhom = { cha: sel(cha), du: [...cha.children].filter(x => x.tagName === 'H2').length === h2.length,
        id_ok: h2.every(h => okId(h.id) && document.querySelectorAll('[id="' + h.id + '"]').length === 1),
        ds: h2.map(h => ({ id: h.id, tieu_de: sach(h.innerText).slice(0, 80) })), co_bia: truoc.some(x => vis(x)), muc: muc.length >= 2 }; } }
  if (!best) return R;
  const secs = best.list, ids = new Set(secs.map(s => s.id)), inSec = e => secs.some(s => s.contains(e));
  // v3.10: chỉ phần cao xấp xỉ 1 màn (95%-130%); phần dài nhiều màn không cần kéo cao, mà sau khi chỉnh chữ co lại thì bị phình khoảng trống
  const vh = innerHeight; R.phan_cao_man = secs.filter(s => { const hh = s.getBoundingClientRect().height; return hh >= 0.95 * vh && hh <= 1.3 * vh; }).map(s => s.id);
  // ---- 1b. Khối nằm ngoài các phần (anh em cùng cha với các phần, rồi anh em của khối chứa chúng, vd khối .mo đứng trước main)
  R.ngoai = []; const ngEl = [];
  { const kids = [...best.p.children], i0 = kids.indexOf(secs[0]), i1 = kids.indexOf(secs[secs.length - 1]), cha = best.p === document.body ? 'body' : sel(best.p);
    kids.forEach((e, k) => {
      if (secs.includes(e) || ['SCRIPT', 'STYLE', 'LINK', 'META', 'TEMPLATE', 'NOSCRIPT'].includes(e.tagName)) return;
      if (best.p === document.body && ['HEADER', 'FOOTER', 'NAV'].includes(e.tagName)) return;
      const cs = getComputedStyle(e); if (cs.position === 'fixed' || cs.position === 'sticky') return;
      const r = e.getBoundingClientRect(); if (r.height <= 20 || !vis(e)) return;
      const tag = e.tagName.toLowerCase(); let chon = null;
      for (const c of [...[...e.classList].filter(okClass).map(c => tag + '.' + c), tag]) { const q = cha + ' > ' + c; try { const m = document.querySelectorAll(q); if (m.length === 1 && m[0] === e) { chon = q; break; } } catch (x) {} }
      if (!chon) chon = cha + ' > ' + tag + ':nth-child(' + (k + 1) + ')';
      const pos = k < i0 ? 'truoc' : (k > i1 ? 'sau' : 'giua'); let truoc_id = '';
      if (pos === 'giua') for (let j = k - 1; j >= 0; j--) if (secs.includes(kids[j])) { truoc_id = kids[j].id; break; }
      R.ngoai.push({ chon, pos, cao: Math.round(r.height), truoc_id, chu: sach(e.innerText).slice(0, 50) }); ngEl.push(e);
    }); }
  for (let a = best.p; a !== document.body && a.parentElement; a = a.parentElement) {
    const par = a.parentElement, kids2 = [...par.children], ia = kids2.indexOf(a);
    kids2.forEach((e, k) => {
      if (e === a || ['SCRIPT', 'STYLE', 'LINK', 'META', 'TEMPLATE', 'NOSCRIPT'].includes(e.tagName)) return;
      if (par === document.body && ['HEADER', 'FOOTER', 'NAV'].includes(e.tagName)) return;
      const cs = getComputedStyle(e); if (cs.position === 'fixed' || cs.position === 'sticky') return;
      const r = e.getBoundingClientRect(); if (r.height <= 20 || !vis(e)) return;
      R.ngoai.push({ chon: sel(e), pos: k < ia ? 'truoc' : 'sau', cao: Math.round(r.height), truoc_id: '', chu: sach(e.innerText).slice(0, 50) }); ngEl.push(e);
    });
  }
  // ---- 2. Bìa
  let bia = null; const hd = document.querySelector('body > header');
  const blk = e => !['SCRIPT', 'STYLE', 'LINK', 'META', 'TEMPLATE'].includes(e.tagName);
  const fix = e => ['sticky', 'fixed'].includes(getComputedStyle(e).position);
  // Ưu tiên khối hero đứng ngay trước khối chứa các phần; không chọn thanh dính / cố định hoặc khối cao dưới 120px (thanh đầu trang)
  { let a = best.p === document.body ? secs[0] : best.p;
    outer: while (a && a !== document.body) { let s = a.previousElementSibling; while (s) { if (blk(s) && !fix(s) && s.getBoundingClientRect().height >= 120) { bia = s; break outer; } s = s.previousElementSibling; } a = a.parentElement; } }
  if (!bia && hd && !hd.contains(best.p) && !fix(hd) && hd.getBoundingClientRect().height >= 120) bia = hd;
  const ft = document.querySelector('body > footer');
  const ghimEl = [...document.body.querySelectorAll('*')].find(e => { if (e.closest('svg') || (bia && bia.contains(e)) || inSec(e)) return false; const cs = getComputedStyle(e);
    if (cs.position !== 'sticky' && cs.position !== 'fixed') return false; const r = e.getBoundingClientRect();
    return vis(e) && r.width >= innerWidth * 0.6 && r.height < 200 && (cs.position === 'fixed' ? r.top <= 5 : cs.top !== 'auto'); });
  // sau_bia: thanh ghim nằm SAU khối bìa trong DOM → ở trang bìa nó tụt xuống đáy bìa, phải ẩn kèm (bia.an_kem)
  R.ghim = ghimEl ? { sel: sel(ghimEl), cao: Math.round(ghimEl.getBoundingClientRect().height),
    sau_bia: !!(bia && !bia.contains(ghimEl) && !ghimEl.contains(bia) && (bia.compareDocumentPosition(ghimEl) & Node.DOCUMENT_POSITION_FOLLOWING)) } : null;
  if (bia) R.ngoai = R.ngoai.filter((x, i) => { const e = ngEl[i]; return !(e === bia || bia.contains(e) || e.contains(bia)); });
  // ---- 2b. Phần tử cố định: nút sát đáy màn hình, thanh bên cố định (lõi V3 tự né)
  R.codinh = [];
  for (const e of document.body.querySelectorAll('*')) {
    if (e.closest('svg') || inSec(e) || (bia && bia.contains(e))) continue; const cs = getComputedStyle(e); if (cs.position !== 'fixed' || !vis(e)) continue;
    const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue;
    if (r.bottom >= innerHeight - 140 && r.top >= innerHeight * 0.5) R.codinh.push({ sel: sel(e), loai: 'nút / thanh sát đáy' });
    else if (r.height >= innerHeight * 0.6 && r.width < innerWidth * 0.4 && (r.left <= 5 || r.right >= innerWidth - 5)) R.codinh.push({ sel: sel(e), loai: 'thanh bên cố định' }); }
  R.codinh = R.codinh.slice(0, 5);
  // nhieu_cot: bìa là lưới / hàng nhiều cột → không ép căn giữa (can_giua biến bìa thành 1 cột, vỡ bố cục hai cột)
  if (bia) { const h1 =bia.querySelector('h1,h2'); const csb = getComputedStyle(bia);
    const cot = (csb.gridTemplateColumns || '').split(' ').filter(x => x && x !== 'none').length;
    const nhieu = (csb.display === 'grid' && cot >= 2) || (csb.display === 'flex' && (csb.flexDirection || '').indexOf('column') !== 0 && bia.children.length >= 2);
    R.bia = { sel: sel(bia), tieu_de: sach(h1 ? h1.innerText : document.title).slice(0, 80), cao: Math.round(bia.getBoundingClientRect().height), nhieu_cot: nhieu,
      an_kem: [best.p === document.body ? R.phan.chon : R.phan.cha].concat(ft && !ft.contains(bia) ? ['body > footer'] : []) }; }
  // ---- 3. Thanh mục
  let links = [...document.querySelectorAll('a[href^="#"]')].filter(a => { try { return ids.has(decodeURIComponent(a.getAttribute('href').slice(1))); } catch (e) { return false; } });
  const ngoai = links.filter(a => !inSec(a)); if (ngoai.length >= 2) links = ngoai;
  // ưu tiên link nằm trong <nav> (không lấy cả nút kêu gọi ở hero trỏ cùng phần)
  { let bestHit = null; for (const nav of document.querySelectorAll('nav')) { const hit = links.filter(a => nav.contains(a)); if (hit.length >= 2 && (!bestHit || hit.length > bestHit.length)) bestHit = hit; } if (bestHit) links = bestHit; }
  R.muc = null;
  if (links.length >= 2) {
    let a = links[0].parentElement, chon = 'a[href^="#"]', n = 0; const set = new Set(links);
    for (let d = 0; a && a !== document.documentElement && d < 6; d++, a = a.parentElement) {
      const s = sel(a) + ' a'; let m; try { m = [...document.querySelectorAll(s)]; } catch (e) { continue; }
      if (links.every(l => m.includes(l))) {
        const s2 = sel(a) + ' a[href^="#"]', m2 = [...document.querySelectorAll(s2)];
        if (m.length === links.length) { chon = s; n = m.length; } else if (m2.length === links.length && links.every(l => m2.includes(l))) { chon = s2; n = m2.length; } else { chon = s; n = m.length; }
        break; }
    }
    R.muc = { chon, trung: links.length, khop: document.querySelectorAll(chon).length };
  }
  // ---- 4. Thẻ + tiêu đề phần + ô số
  const cls = {}, bgs = {}, bds = {}; let nbox = 0;
  const nenTrang = (() => { for (const e of [document.body, document.documentElement]) { const c = parseC(getComputedStyle(e).backgroundColor); if (c && c.a > 0) return c; } return { r: 255, g: 255, b: 255, a: 1 }; })();
  const phang = c => c.a >= 0.99 ? c : { r: c.r * c.a + nenTrang.r * (1 - c.a), g: c.g * c.a + nenTrang.g * (1 - c.a), b: c.b * c.a + nenTrang.b * (1 - c.a), a: 1 };
  for (const s of secs) for (const e of s.querySelectorAll('*')) {
    if (e.closest('svg') || ['TD', 'TH', 'TR', 'TBODY', 'THEAD', 'TFOOT', 'TABLE', 'BUTTON', 'INPUT', 'SELECT', 'TEXTAREA'].includes(e.tagName)) continue;
    const r = e.getBoundingClientRect(); if (r.width < 160 || r.height < 60 || r.height > 600) continue;
    const cs = getComputedStyle(e), par = getComputedStyle(e.parentElement);
    const vien = ['Top', 'Right', 'Bottom', 'Left'].every(k => parseFloat(cs['border' + k + 'Width']) > 0 && cs['border' + k + 'Style'] !== 'none' && (parseC(cs['border' + k + 'Color']) || { a: 0 }).a > 0);
    const bg = parseC(cs.backgroundColor), nen = bg && bg.a > 0 && cs.backgroundColor !== par.backgroundColor, bong = cs.boxShadow !== 'none';
    if (!(vien || nen || bong)) continue;
    nbox++; for (const c of e.classList) if (okClass(c)) cls[c] = (cls[c] || 0) + 1;
    if (bg && bg.a >= 0.03) { const f = phang(bg); bgs[hex(f)] = (bgs[hex(f)] || 0) + 1; }  // nền mờ (alpha >= 0.03) vẫn tính, trộn lên nền trang thành màu đặc
    if (vien) { const bc = parseC(cs.borderTopColor); if (bc) bds[hex(bc)] = (bds[hex(bc)] || 0) + 1; }
  }
  const pt = pick(cls); R.the = { chon: pt ? '.' + pt[0] : '', so: pt ? pt[1] : 0, tong_hop: nbox, ung_vien: top(cls, 6) };
  // v3.10: gộp mọi loại thẻ có >= 3 khối (tối đa 5 lớp, bỏ lớp tiện ích). Chấm mù 17/11: bản chỉ khai 1 lớp thẻ (.shot) gần như đứng yên,
  // bản khai đủ loại khối (.kpi, .panel, .stat, …) có chấm sáng chạy qua thẻ ở hầu hết trang con.
  if (pt) { const gop = top(cls, 12).filter(x => x[1] >= 3 && !util(x[0])).slice(0, 5).map(x => '.' + x[0]); if (!gop.includes('.' + pt[0])) gop.unshift('.' + pt[0]); R.the.gop = gop.join(', '); }
  const dau = secs.map(s => s.firstElementChild).filter(Boolean); R.dau_phan = '';
  // không đề xuất bộ chọn khớp chính khung bọc cả phần (phần tử chiếm > 80% chiều cao phần, hoặc khung còn bọc một khối tiêu đề thấp hơn bên trong)
  if (dau.length === secs.length && !dau.some((e, k) => e.getBoundingClientRect().height > 0.8 * secs[k].getBoundingClientRect().height)) { let ch = null; for (const e of dau) { const c = new Set([...e.classList].filter(okClass)); ch = ch === null ? c : new Set([...ch].filter(x => c.has(x))); }
    const ch2 = ch ? new Set([...ch].filter(x => !util(x))) : null;
    if (ch2 && ch2.size) { let dauEl = dau; const c0 = [...ch2][0]; R.dau_phan = '.' + c0;
      const heads = dau.map(e => e.querySelector('h1, h2, h3'));
      if (heads.every(Boolean)) { const hops = heads.map(h => h.parentElement);
        if (hops.every((p, i) => p && p !== dau[i] && p.getBoundingClientRect().height < dau[i].getBoundingClientRect().height * 0.6)) {
          let chh = null; for (const e of hops) { const c = new Set([...e.classList].filter(x => okClass(x) && !util(x))); chh = chh === null ? c : new Set([...chh].filter(x => c.has(x))); }
          if (chh && chh.size) { R.dau_phan = '.' + [...chh][0]; dauEl = hops; } } }
      const so = dauEl.map(e => [...e.querySelectorAll('*')].find(x => !x.children.length && /^\d{1,3}$/.test((x.textContent || '').trim()))).filter(Boolean);
      const sc = {}; for (const x of so) for (const c of x.classList) if (okClass(c)) sc[c] = (sc[c] || 0) + 1; const p2 = pick(sc); R.o_so_phan = p2 && !util(p2[0]) && p2[1] >= Math.max(2, secs.length / 2) ? '.' + p2[0] : ''; } }
  // ---- 5. Số lớn
  const nc = {}; let nn = 0, gia = 0;
  for (const s of secs) for (const e of s.querySelectorAll('*')) {
    if (e.children.length || e.closest('svg')) continue; const t = (e.textContent || '').trim(); if (!t || t.length > 36 || !/\d/.test(t)) continue;
    if (parseFloat(getComputedStyle(e).fontSize) < 19 || !vis(e)) continue; nn++;
    if (/\d[\d.,\s]*(?:đ|₫|vnd|vnđ)(?![\p{L}])/iu.test(t)) gia++; for (const c of e.classList) if (okClass(c)) nc[c] = (nc[c] || 0) + 1; }
  const ps = pick(nc); R.so_lon = { chon: ps && ps[1] >= 2 ? '.' + ps[0] : '', so: nn, ung_vien: top(nc, 5), gia: gia };
  // ---- 6. Bảng
  const tbs = [...document.querySelectorAll('table')], fr = [];
  const khung = t => { let a = t.parentElement; while (a && a !== document.body) { const o = getComputedStyle(a).overflowX; if (o === 'auto' || o === 'scroll') return a; a = a.parentElement; } return null; };
  R.bang = { so: tbs.length, ds: tbs.map((t, i) => { const f = khung(t); if (f) fr.push(f); return { i, khung: f ? sel(f) : null, tran: f ? f.scrollWidth - f.clientWidth : Math.max(0, t.scrollWidth - t.parentElement.clientWidth) }; }) };
  const fc = {}; for (const f of fr) for (const c of f.classList) if (okClass(c)) fc[c] = (fc[c] || 0) + 1; const pf = pick(fc);
  R.bang.khung = fr.length ? (pf ? '.' + pf[0] : sel(fr[0])) : '';
  // ---- 7. Thư viện
  let tw = 0; for (const e of document.body.querySelectorAll('[class]')) { for (const c of e.classList) if (/^(text|bg|p|px|py|m|flex|grid|rounded|gap|border)-/.test(c)) { tw++; break; } }
  R.thuvien = { echarts: !!window.echarts, chartjs: !!window.Chart, tailwind: !!window.tailwind || [...document.scripts].some(s => /tailwind/i.test(s.src)) || tw >= 40, tailwind_lop: tw,
    canvas: document.querySelectorAll('canvas').length, svg_lon: [...document.querySelectorAll('svg')].filter(s => s.getBoundingClientRect().height > 100).length };
  // ---- 8. Cỡ chữ, emoji
  // (do bằng JS_CO_CHU ở phía Python)
  // ---- 9. Màu
  const bodyBg = (() => { for (const e of [document.body, document.documentElement]) { const c = parseC(getComputedStyle(e).backgroundColor); if (c && c.a > 0) return hex(c); } return '#ffffff'; })();
  const acc = {};
  for (const e of [...document.querySelectorAll('a,button,[role="button"],nav *,[class*="btn"],[class*="button"]')].slice(0, 4000)) {
    if (!vis(e)) continue; const cs = getComputedStyle(e);
    for (const k of ['color', 'backgroundColor', 'borderTopColor']) { const c = parseC(cs[k]); if (!c || c.a < 0.5) continue; const [h, s, l] = hsl(c); if (s >= 0.35 && l >= 0.15 && l <= 0.85) { const x = hex(c); acc[x] = (acc[x] || 0) + 1; } } }
  const ac = top(acc, 6); let phu = null;
  if (ac.length) { const h0 = hsl(parseC('rgb(' + parseInt(ac[0][0].slice(1, 3), 16) + ',' + parseInt(ac[0][0].slice(3, 5), 16) + ',' + parseInt(ac[0][0].slice(5, 7), 16) + ')'))[0];
    for (const [x] of ac.slice(1)) { const h = hsl({ r: parseInt(x.slice(1, 3), 16), g: parseInt(x.slice(3, 5), 16), b: parseInt(x.slice(5, 7), 16) })[0]; const d = Math.abs(h - h0); if (Math.min(d, 360 - d) >= 25) { phu = x; break; } } }
  const nb = top(bgs, 1), bd = top(bds, 1), tc = parseC(getComputedStyle(document.body).color);
  R.mau = { nen_body: bodyBg, chu: tc ? hex(tc) : '', nhan: ac.length ? ac[0][0] : '', phu: phu || '', nen_noi: nb.length ? nb[0][0] : bodyBg, vien: bd.length ? bd[0][0] : '', ung_vien_nhan: ac };
  // biến màu CSS khai ở :root / html + có nút đổi giao diện sáng / tối không (để cấu hình nháp dùng var(--ten) thay mã màu cứng)
  // có luật CSS .light-mode / .dark / [data-theme] cũng coi như trang đổi được sáng / tối
  { const ten = new Set(); let coRuleTheme = false;
    const duyet = rules => { for (const r of rules) { if (!r.selectorText && r.cssRules) { try { duyet(r.cssRules); } catch (e) {} } else if (r.style) { if (/^(:root|html)(\s*,|\s*$|\s*\{)/.test(r.selectorText || '')) { for (const p of r.style) if (p.startsWith('--')) ten.add(p); } if (/\.(light|dark)(-mode|-theme)?\b|\[data-theme/i.test(r.selectorText || '')) coRuleTheme = true; } } };
    for (const sh of document.styleSheets) { try { duyet(sh.cssRules); } catch (e) {} }
    const goi = [...ten].filter(n => /^--[A-Za-z0-9_-]+$/.test(n)), loc = re => goi.filter(n => re.test(n.toLowerCase()));
    const nenUu = loc(/panel|surface|card/);
    R.bien = { nen: [...nenUu, ...loc(/bg|nen/).filter(n => !nenUu.includes(n))], chu: loc(/text|chu|ink/), vien: loc(/border|vien|line/) };
    R.nut_theme = coRuleTheme || [...document.querySelectorAll('button,[role="button"],a,label')].some(e => (e.innerText || '').length <= 30 &&
      /\b(theme|dark|light|dark-?mode|light-?mode|giao-?dien)\b|giao diện|(chế độ|nền|đổi)\s*(tối|sáng)|sáng\s*[\/|-]\s*tối|tối\s*[\/|-]\s*sáng/i.test([e.id, typeof e.className === 'string' ? e.className : '', e.getAttribute('aria-label') || '', e.title || '', e.innerText || ''].join(' '))); }
  R.tran_trang = document.documentElement.scrollWidth - innerWidth;
  return R;
}"""

JS_TRAN_BANG = r"""() => [...document.querySelectorAll('table')].map(t => { let a = t.parentElement, f = null;
  while (a && a !== document.body) { const o = getComputedStyle(a).overflowX; if (o === 'auto' || o === 'scroll') { f = a; break; } a = a.parentElement; }
  return f ? f.scrollWidth - f.clientWidth : Math.max(0, t.scrollWidth - t.parentElement.clientWidth); })"""

# nút / thanh cố định sát đáy chỉ hiện khi màn hẹp (vd "Mua ngay" chỉ display ở max-width 700px): quét thêm ở 390px
JS_CODINH_DT = r"""() => [...document.body.querySelectorAll('*')].filter(e => {
  const cs = getComputedStyle(e);
  if (cs.position !== 'fixed' || cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) === 0) return false;
  const r = e.getBoundingClientRect();
  return r.width > innerWidth * 0.3 && r.height > 8 && r.bottom >= innerHeight - 4 && r.top > innerHeight * 0.5;
}).slice(0, 4).map(e => {
  const cls = String(e.className || '').trim().split(/\s+/).filter(Boolean).slice(0, 2);
  return { sel: e.id ? '#' + e.id : e.tagName.toLowerCase() + cls.map(c => '.' + c).join(''), loai: 'nút / thanh sát đáy (chỉ hiện khi màn hẹp)' };
})"""


def trang_id(i):
    return {'id': i} if re.fullmatch(r'[A-Za-z0-9_-]+', i or '') else {'chon': '[id="%s"]' % i}


def ban_hang(R):
    """Trang bán hàng: giá tiền chiếm >= nửa số chỗ có số lớn, tối thiểu 2 (bảng điều khiển có 1 thẻ "đ" không tính)."""
    so = R.get('so_lon') or {}
    return so.get('gia', 0) >= max(2, so.get('so', 0) // 2)


def cau_hinh_h2(R, ten_file):
    """V4: cấu hình gốc chia theo h2 (mỗi h2 một trang, chưa có kem) để nhom_h2.py sinh kem. None nếu h2 không đủ điều kiện."""
    nh = (R.get('h2') or {}).get('nhom')
    if not nh or not nh.get('du') or not nh.get('id_ok') or len(nh.get('ds') or []) < 2 or len(nh['ds']) > 60:
        return None
    n = len(nh['ds'])
    cfg = {'ten': R.get('tieu_de') or ten_file, 'phan': {'chon': nh['cha'] + ' > h2'},
           'trang': [{'id': h['id'], 'ten': (h['tieu_de'] or h['id'])[:80], 'nhan': 'Phần %d / %d' % (k + 1, n)} for k, h in enumerate(nh['ds'])]}
    if nh.get('co_bia'):
        # các khối đứng trước h2 đầu tiên (cùng cha) làm trang bìa
        cfg['bia'] = {'chon': nh['cha'] + ' > :not(h2):not(h2 ~ *):not(script):not(style)', 'ten': R.get('tieu_de') or 'Trang bìa', 'nhan': 'Trang bìa'}
    if nh.get('muc'):
        cfg['thanh_muc'] = {'lien_ket': 'nav a[href^="#"]'}
    if R.get('ghim'):
        cfg['ghim_tren'] = R['ghim']['sel']
    cfg['so_lon'] = {'dem': False}
    cfg['cham_nhip'] = False
    cfg['cho_tai_ms'] = 3000
    return cfg if not C.kiem_cau_hinh(cfg) else None


def dung_cau_hinh(R, ten_file):
    n = len(R['phan']['ds'])
    cfg = {'ten': R['tieu_de'] or ten_file, 'phan': {'chon': R['phan']['chon']}, 'trang': []}
    if not R['phan']['cha_la_body']:
        cfg['phan']['dem_day'] = R['phan']['cha']
    if R.get('phan_cao_man'):
        # phần cao bằng màn hình: phần đang mở co vào vùng nhìn thấy (không bị thanh ghim / nút nổi che đáy).
        # V4.1: chỉ khai ĐÚNG các phần cao bằng màn hình (danh sách id); bật cho mọi phần thì phần ngắn bị kéo cao, khoảng trống phình ra ở màn rộng.
        ids_ds = [s['id'] for s in R['phan']['ds'] if s.get('id')]
        cm = [i for i in R['phan_cao_man'] if i in ids_ds]
        cfg['phan']['vua_man'] = True if (len(cm) == len(ids_ds) or len(cm) != len(R['phan_cao_man'])) else cm
    for k, s in enumerate(R['phan']['ds']):
        t = trang_id(s['id'])
        t['ten'] = (s['tieu_de'] or s['id'])[:80]
        t['nhan'] = 'Phần %d / %d' % (k + 1, n)
        cfg['trang'].append(t)
    if R.get('bia'):
        tru = int(min(600, (R['ghim']['cao'] if R.get('ghim') else 0) + 100))
        cfg['bia'] = {'chon': R['bia']['sel'], 'ten': R['bia']['tieu_de'] or R['tieu_de'] or 'Trang bìa', 'nhan': 'Trang bìa',
                      'an_kem': R['bia']['an_kem'], 'can_giua': not R['bia'].get('nhieu_cot'), 'tru_cao': tru}
    ng = R.get('ngoai') or []
    truoc = [x['chon'] for x in ng if x['pos'] == 'truoc']
    if truoc:
        bia = cfg.get('bia') or {'ten': R['tieu_de'] or 'Trang bìa', 'nhan': 'Trang bìa'}
        cu = [bia['chon']] if bia.get('chon') else []
        bia['chon'] = ', '.join(cu + [x for x in truoc if x not in cu])
        if ',' in bia['chon']:  # bìa nhiều khối: căn giữa từng khối sẽ vỡ → không căn
            bia['can_giua'] = False
            bia.pop('tru_cao', None)
        else:  # V4.1: bìa 1 khối (vd header.hero) vẫn căn giữa theo chiều dọc; trước đây luôn tắt nên bìa dính lên đầu trang ở màn cao
            bia.setdefault('can_giua', True)
            bia.setdefault('tru_cao', int(min(600, (R['ghim']['cao'] if R.get('ghim') else 0) + 100)))
        bia['an_kem'] = [R['phan']['chon']] + [x for x in bia.get('an_kem', []) if x == 'body > footer']
        cfg['bia'] = bia
    # thanh ghim nằm sau bìa trong DOM: ở trang bìa nó tụt xuống lơ lửng ở đáy bìa → ẩn kèm khi ở bìa
    if cfg.get('bia') and (R.get('ghim') or {}).get('sau_bia'):
        ak = cfg['bia'].setdefault('an_kem', [])
        if R['ghim']['sel'] not in ak and len(ak) < 8:
            ak.append(R['ghim']['sel'])
    for x in ng:
        if x['pos'] == 'truoc':
            continue
        if x['pos'] == 'sau':
            t = cfg['trang'][-1]
        else:
            k = next((j for j, s in enumerate(R['phan']['ds']) if s['id'] == x['truoc_id']), None)
            t = cfg['trang'][k] if k is not None else None
        if t is not None:
            t.setdefault('kem', []).append(x['chon'])
    if R.get('muc'):
        cfg['thanh_muc'] = {'lien_ket': R['muc']['chon']}
    if R.get('ghim'):
        cfg['ghim_tren'] = R['ghim']['sel']
    if R['the']['chon']:
        cfg['the'] = R['the'].get('gop') or R['the']['chon']
    if R.get('dau_phan'):
        cfg['dau_phan'] = R['dau_phan']
    if R.get('o_so_phan'):
        cfg['o_so_phan'] = R['o_so_phan']
    if R['so_lon']['chon']:
        cfg['so_lon'] = {'chon': R['so_lon']['chon'], 'co_toi_thieu': 19}
    if R['bang']['so']:
        cfg['bang'] = {'chon': 'table', 'khung': R['bang']['khung'], 'khong_gay_nhan': False}
    if R['emoji'] > 0:
        cfg['go_emoji'] = True
    tv = R['thuvien']
    if tv['echarts'] or tv['chartjs'] or tv['svg_lon'] or tv['canvas']:
        cfg['bieu_do'] = {'ve_lai': True}
    m = {k: v for k, v in (('nhan', R['mau']['nhan']), ('phu', R['mau']['phu']), ('nen_noi', R['mau']['nen_noi']), ('chu', R['mau']['chu']), ('vien', R['mau']['vien'])) if v}
    bien = R.get('bien') or {}
    if R.get('nut_theme') and bien:  # trang có nút đổi giao diện: màu thanh nút nổi bám biến màu của trang để đổi sáng / tối vẫn đúng
        for k, ds, fb in (('nen_noi', bien.get('nen'), R['mau']['nen_noi']), ('chu', bien.get('chu'), R['mau']['chu']), ('vien', bien.get('vien'), R['mau']['vien'])):
            if ds:
                m[k] = 'var(%s%s)' % (ds[0], ', ' + fb if fb else '')
    if m:
        cfg['mau'] = m
    if ban_hang(R):  # trang bán hàng: số tiền không chạy đếm, không chấm nhịp, không quầng nền kiểu báo cáo
        cfg.setdefault('so_lon', {})['dem'] = False
        cfg['cham_nhip'] = False
        cfg['nen_quang'] = False
    cfg['cho_tai_ms'] = 3000
    return cfg


def sua_cho_hop_le(cfg):
    """Gỡ trường tuỳ chọn nào bị kiem_cau_hinh chê; trả (cfg, danh sách đã gỡ, lỗi còn lại)."""
    gỡ = []
    for _ in range(6):
        loi = C.kiem_cau_hinh(cfg)
        if not loi:
            return cfg, gỡ, []
        xong = True
        for l in loi:
            k = re.split(r'[.\[:]', l)[0]
            if k in cfg and k not in ('ten', 'phan', 'trang'):
                gỡ.append(k + ' (' + l[:90] + ')')
                del cfg[k]
                xong = False
        if xong:
            break
    return cfg, gỡ, C.kiem_cau_hinh(cfg)


def main():
    C.utf8()
    ap = argparse.ArgumentParser(description='Khảo sát trang gốc, sinh khao-sat.md và cấu hình nháp.')
    ap.add_argument('goc')
    ap.add_argument('--ra', required=True, help='thư mục ghi khao-sat.md và trang-con.config.nhap.json (bắt buộc)')
    a = ap.parse_args()
    goc = C.can_file(a.goc, 'trang gốc')
    ra = C.duong(a.ra)
    if ra == goc.parent:
        ra = goc.parent / 'khao-sat'
        print('Thư mục --ra trùng thư mục trang gốc: tự dùng thư mục con "khao-sat" (%s) để không ghi lẫn vào trang gốc.' % ra)
    ra.mkdir(parents=True, exist_ok=True)
    ngoai = collections.Counter()
    with sync_playwright() as p:
        b = C.mo_trinh_duyet(p)
        ctx = b.new_context(viewport=C.CO_MAN_HINH['pc'])
        pg = ctx.new_page()

        def dem(r):
            u = r.url
            if not re.match(r'(file|data|blob|about):', u):
                ngoai[re.sub(r'^\w+://([^/]+).*$', r'\1', u)] += 1
        pg.on('request', dem)
        pg.goto(goc.as_uri(), wait_until='load', timeout=90000)
        pg.wait_for_timeout(3000)
        R = pg.evaluate(JS_KHAO_SAT)
        R['co'] = pg.evaluate(C.JS_CO_CHU, None)
        R['emoji'] = R['co']['emoji']
        tran_pc = pg.evaluate(JS_TRAN_BANG)
        ctx.close()
        ctx2 = b.new_context(viewport=C.CO_MAN_HINH['dt'])
        p2 = ctx2.new_page()
        p2.goto(goc.as_uri(), wait_until='load', timeout=90000)
        p2.wait_for_timeout(3000)
        tran_dt = p2.evaluate(JS_TRAN_BANG)
        tran_trang_dt = p2.evaluate('document.documentElement.scrollWidth - innerWidth')
        codinh_dt = p2.evaluate(JS_CODINH_DT)
        b.close()
    if R.get('phan'):  # trang không có phần thì không cảnh báo nút cố định
        da_sel = {x['sel'] for x in (R.get('codinh') or [])}
        for x in codinh_dt:
            if x['sel'] not in da_sel:
                R.setdefault('codinh', []).append(x)
    txt = goc.read_text(encoding='utf-8', errors='replace')
    b64 = sum(len(m) for m in re.findall(r';base64,[A-Za-z0-9+/=]+', txt))
    L = ['# Khảo sát trang gốc: %s' % goc.name, '', '- Tên trang: %s' % (R.get('tieu_de') or '(không có)'),
         '- Dung lượng file: %.2f MB; base64 nhúng: %.2f MB' % (goc.stat().st_size / 1048576, b64 / 1048576), '']
    ph = R.get('phan')
    L.append('## 1. Các phần')
    if not ph:
        L += ['**TRANG KHÔNG CÓ PHẦN RÕ RÀNG, phải hỏi người dùng cách chia** (không tìm thấy khối cha nào có >= 2 con có id).', '']
    else:
        L += ['Bộ chọn đề xuất `phan.chon`: `%s` (khớp %d phần tử, tìm được %d phần).' % (ph['chon'], ph['khop'], len(ph['ds'])), '',
              '| # | id | tiêu đề | cao px |', '|---|---|---|---|']
        L += ['| %d | %s | %s | %d |' % (k + 1, s['id'], s['tieu_de'] or '-', s['cao']) for k, s in enumerate(ph['ds'])]
        L.append('')
        if len(ph['ds']) < 2:
            L += ['**TRANG KHÔNG CÓ PHẦN RÕ RÀNG, phải hỏi người dùng cách chia** (dưới 2 phần).', '']
    if ph and len(ph['ds']) >= 2:
        L += ['## 2. Khối đầu trang (ứng viên bìa)']
        if R.get('bia'):
            L += ['- Khối: `%s`, cao %d px, tiêu đề: %s' % (R['bia']['sel'], R['bia']['cao'], R['bia']['tieu_de']), '- Ẩn khi ở bìa (`an_kem`): %s' % ', '.join('`%s`' % x for x in R['bia']['an_kem'])]
        else:
            L.append('- Không thấy khối đầu trang rõ ràng: bỏ `bia` (trang mở thẳng ở phần 1) hoặc hỏi người dùng.')
        L += ['', '## 2a. Cảnh báo bố cục']
        cb = []
        cao_man = R.get('phan_cao_man') or []
        if cao_man:
            cb.append('phần cao bằng màn hình (%s): cấu hình nháp khai `phan.vua_man` (V4.1: danh sách id đúng các phần này, không bật cho cả trang) '
                      'để phần đang mở co vào vùng nhìn thấy, không bị thanh ghim / nút nổi che đáy (con dùng `height: 100%%` thì xem lại)' % ', '.join(cao_man[:8]))
        if R.get('codinh'):
            cb.append('lõi V4 tự né thanh này: %s' % '; '.join('`%s` (%s)' % (x['sel'], x['loai']) for x in R['codinh']))
        if ban_hang(R):
            cb.append('trang bán hàng (thấy %d / %d chỗ số lớn là giá tiền): cấu hình nháp đặt `so_lon.dem = false`, `cham_nhip = false`, `nen_quang = false` để số tiền không chạy đếm, bỏ quầng kiểu báo cáo'
                      % (R['so_lon']['gia'], R['so_lon'].get('so', 0)))
        if (R.get('ghim') or {}).get('sau_bia') and R.get('bia'):
            cb.append('thanh ghim `%s` nằm sau khối bìa: cấu hình nháp thêm nó vào `bia.an_kem` (không thì tụt xuống đáy trang bìa)' % R['ghim']['sel'])
        if R.get('nut_theme') and (R.get('bien') or {}).get('nen'):
            cb.append('trang có nút đổi giao diện: màu thanh nút nổi trong cấu hình nháp dùng `var(--tên-biến)` thay mã màu cứng')
        L += ['- ' + x for x in cb] or ['- Không có.']
        for x in cb:
            print('LƯU Ý: ' + x)
        L += ['', '## 2b. Khối nằm ngoài các phần']
        if R['ngoai']:
            L += ['| vị trí | bộ chọn | cao px | chữ đầu |', '|---|---|---|---|']
            L += ['| %s | `%s` | %d | %s |' % ({'truoc': 'TRƯỚC phần đầu', 'giua': 'GIỮA (sau phần %s)' % x['truoc_id'], 'sau': 'SAU phần cuối'}[x['pos']], x['chon'], x['cao'], x['chu'] or '-') for x in R['ngoai']]
            L.append('- CẢNH BÁO: khối ngoài phần phải khai vào bia / kem, không thì nút nổi che tiêu đề.')
            print('CẢNH BÁO: khối ngoài phần phải khai vào bia / kem, không thì nút nổi che tiêu đề (%d khối)' % len(R['ngoai']))
        else:
            L.append('- Không có.')
        L += ['', '## 2c. Chính sách bảo mật nội dung (CSP)']
        mts = re.findall(r'<meta[^>]+http-equiv\s*=\s*["\']?Content-Security-Policy["\']?[^>]*>', txt, re.I)
        if not mts:
            L.append('- Không có thẻ meta CSP.')
        else:
            ct = mts[0].replace('&#39;', "'").replace('&apos;', "'").replace('&quot;', '"')
            L.append('- CÓ thẻ meta CSP: nonce: %s; mã băm: %s; unsafe-inline: %s. %s' % (
                'có' if re.search(r"'nonce-", ct) else 'không', 'có' if re.search(r"'sha(256|384|512)-", ct) else 'không', 'có' if "'unsafe-inline'" in ct else 'không',
                '(Lệnh dựng tự xử lý nonce và unsafe-inline; CSP theo mã băm hoặc cấm hẳn thì chạy lệnh dựng với `--them-hash-csp`, chỉ thêm mã băm vào BẢN DỰNG.)'))
            if len(mts) > 1:
                L.append('- **CÓ %d thẻ meta CSP**: lệnh dựng sẽ dừng (trình duyệt áp mọi thẻ cùng lúc). Gộp thành 1 thẻ (hỏi người dùng) rồi mới dựng.' % len(mts))
                print('CẢNH BÁO: trang có %d thẻ meta CSP, lệnh dựng sẽ dừng; phải gộp thành 1 thẻ (hỏi người dùng)' % len(mts))
        L += ['', '## 3. Thanh mục và thanh ghim']
        L.append('- Liên kết mục lục: %s' % ('`%s` (%d liên kết trỏ đúng phần; bộ chọn khớp %d phần tử)' % (R['muc']['chon'], R['muc']['trung'], R['muc']['khop']) if R.get('muc') else 'không có'))
        L.append('- Thanh ghim trên đầu (`ghim_tren`): %s' % ('`%s`, cao %d px' % (R['ghim']['sel'], R['ghim']['cao']) if R.get('ghim') else 'không có'))
        L += ['', '## 4. Thẻ, tiêu đề phần, số lớn']
        L.append('- Thẻ (`the`): `%s` (%d phần tử; tổng %d khối có hộp). Ứng viên: %s' % (R['the']['chon'] or '(không rõ)', R['the']['so'], R['the']['tong_hop'], ', '.join('%s×%d' % tuple(x) for x in R['the']['ung_vien']) or '-'))
        L.append('- Tiêu đề phần (`dau_phan`): `%s`; ô số thứ tự (`o_so_phan`): `%s`' % (R.get('dau_phan') or '(không chung lớp)', R.get('o_so_phan') or '-'))
        L.append('- Số lớn (`so_lon.chon`): `%s` (%d chỗ có số, chữ >= 19px). Ứng viên: %s' % (R['so_lon']['chon'] or '(để lõi tự dò)', R['so_lon']['so'], ', '.join('%s×%d' % tuple(x) for x in R['so_lon']['ung_vien']) or '-'))
        L += ['', '## 5. Bảng', '- Số bảng: %d; khung cuộn ngang (`bang.khung`): `%s`' % (R['bang']['so'], R['bang']['khung'] or '(không có)')]
        if R['bang']['so']:
            L += ['', '| bảng | khung | tràn @1440 | tràn @390 |', '|---|---|---|---|']
            for t in R['bang']['ds']:
                L.append('| %d | %s | %s | %s |' % (t['i'] + 1, t['khung'] or '(không khung)', tran_pc[t['i']] if t['i'] < len(tran_pc) else '?', tran_dt[t['i']] if t['i'] < len(tran_dt) else '?'))
        L.append('- Tràn ngang cả trang ở 390: %d px' % tran_trang_dt)
        tv = R['thuvien']
        L += ['', '## 6. Thư viện và tệp ngoài',
              '- ECharts: %s; Chart.js: %s; Tailwind: %s (%d phần tử dùng lớp kiểu tiện ích); canvas: %d; svg cao > 100px: %d' % (
                  'có' if tv['echarts'] else 'không', 'có' if tv['chartjs'] else 'không', 'có' if tv['tailwind'] else 'không', tv['tailwind_lop'], tv['canvas'], tv['svg_lon']),
              '- Tệp ngoài (không phải file:/data:): %s' % (', '.join('%s×%d' % tuple(x) for x in ngoai.most_common()) or 'không có')]
        co = R['co']
        L += ['', '## 7. Cỡ chữ (ký tự đang hiện, 1440 px)', '', '| px | số ký tự | % |', '|---|---|---|']
        for k in sorted(co['px'], key=lambda x: -int(x)):
            L.append('| %s | %d | %.1f%% |' % (k, co['px'][k], 100.0 * co['px'][k] / max(1, co['tong'])))
        L += ['', '- Chữ dưới 13px: %d / %d ký tự = %.1f%%' % (co['nho'], co['tong'], 100.0 * co['nho'] / max(1, co['tong'])), '- Emoji trong chữ hiện: %d' % co['emoji']]
        m = R['mau']
        L += ['', '## 8. Màu', '- Nền body: %s; chữ: %s; nền thẻ: %s; viền thẻ: %s' % (m['nen_body'], m['chu'], m['nen_noi'], m['vien'] or '-'),
              '- Màu nhấn đoán: %s; màu phụ đoán: %s. Ứng viên: %s' % (m['nhan'] or '-', m['phu'] or '-', ', '.join('%s×%d' % tuple(x) for x in m['ung_vien_nhan']) or '-')]
    # config
    cfg, da_go, loi = None, [], []
    ma = 0
    h2 = R.get('h2') or {}
    h2_loi = h2.get('quy_doi', 0) >= 2 and h2.get('so_phan', 0) < h2['quy_doi'] / 2
    if h2_loi:
        canh_bao = ('TRANG KIỂU TÀI LIỆU: %d tiêu đề h2 nhưng chỉ %d phần. Hỏi người dùng có muốn chia mỗi h2 một trang con không'
                    % (h2['quy_doi'], h2.get('so_phan', 0)))
        L += ['', '## 1b. Trang kiểu tài liệu', '**' + canh_bao + '**',
              '(Đếm h2 trong khối nội dung chính; nhiều h2 nằm trong cùng một phần chỉ tính một lần cho phần đó.)']
        c_h2 = cau_hinh_h2(R, goc.stem)
        if c_h2:
            f_h2 = ra / 'trang-con.config.h2.nhap.json'
            f_ra = ra / 'trang-con.config.nhap.json'
            f_h2.write_text(json.dumps(c_h2, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            lenh = 'python "%s" "%s" --cau-hinh "%s" --ra "%s"' % (pathlib.Path(__file__).resolve().parent / 'nhom_h2.py', goc, f_h2, f_ra)
            L += ['', 'Chia theo h2 làm được: %d h2 cùng cha `%s`, id riêng. Đã ghi cấu hình gốc `%s` (mỗi h2 một trang%s).'
                  % (len(c_h2['trang']), R['h2']['nhom']['cha'], f_h2.name, ', khối trước h2 đầu làm bìa' if c_h2.get('bia') else ''),
                  'Người dùng đồng ý chia theo h2 thì chạy (sinh `kem` cho từng h2, trang gốc không đổi):', '', '    ' + lenh]
            canh_bao += '\nChia theo h2 làm được. Người dùng đồng ý thì chạy:\n  ' + lenh
        else:
            L.append('- Chưa tự chia theo h2 được (h2 không cùng cha, thiếu id, hoặc id trùng): hỏi người dùng cách chia.')
        print('=' * 70 + '\n' + canh_bao + '\n' + '=' * 70)
    if ph and len(ph['ds']) >= 2 and not h2_loi:
        cfg = dung_cau_hinh(R, goc.stem)
        cfg, da_go, loi = sua_cho_hop_le(cfg)
        L += ['', '## 9. Cấu hình nháp', 'File `trang-con.config.nhap.json` (điền tay thêm: `tuong_tac_goc`, `bieu_do.doi_chu`; xem lại `bia`, `the`).']
        if da_go:
            L.append('- Đã gỡ trường không hợp lệ: ' + '; '.join(da_go))
        if loi:
            L += ['- **Cấu hình nháp còn sai, KHÔNG ghi**: ' + '; '.join(loi)]
            ma = 1
        else:
            (ra / 'trang-con.config.nhap.json').write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    else:
        L += ['', '## 9. Cấu hình nháp', 'Không ghi cấu hình: chưa có cách chia phần rõ ràng. **Phải hỏi người dùng cách chia.**']
        ma = 1
    if h2_loi:
        ma = 1
    md = '\n'.join(L) + '\n'
    (ra / 'khao-sat.md').write_text(md, encoding='utf-8')
    print(md)
    if not (ph and len(ph['ds']) >= 2) and not h2_loi:
        print('CẢNH BÁO: TRANG KHÔNG CÓ PHẦN RÕ RÀNG, phải hỏi người dùng cách chia')
    print('Đã ghi: %s' % (ra / 'khao-sat.md') + ('' if ma else ' và %s' % (ra / 'trang-con.config.nhap.json')))
    sys.exit(ma)


if __name__ == '__main__':
    main()
