/* web-to-web V4 · lõi hiệu ứng dùng chung. Đọc cấu hình ở <script id="fx-cfg" type="application/json">.
   Không chứa tên lớp của trang nào. Giao kèo với bộ kiểm: ../GIAO-KEO.md (mục 3). */
(function () {
  var cfgEl = document.getElementById('fx-cfg'); if (!cfgEl) return;
  var C; try { C = JSON.parse(cfgEl.textContent); } catch (e) { return; }
  var root = document.documentElement;
  function $(s, el) { try { return s ? (el || document).querySelector(s) : null; } catch (e) { return null; } }
  function $$(s, el) { try { return s ? Array.prototype.slice.call((el || document).querySelectorAll(s)) : []; } catch (e) { return []; } }
  var SEC = C.phan.chon, CARD = C.the || '', BIA = C.bia || null, NAV = (C.thanh_muc && C.thanh_muc.lien_ket) || '';
  var NUM = (C.so_lon && C.so_lon.chon) || '', NUM_MIN = (C.so_lon && C.so_lon.co_toi_thieu) || 19;
  var BD = C.bieu_do || {}, BANG = C.bang || {}, DOI = BD.doi_chu || {}, DOI_K = Object.keys(DOI), MINF = BD.co_chu_toi_thieu || 0;
  var VE_LAI = BD.ve_lai !== false;
  // so_lon.dem = false: không chạy đếm từ 0 (trang bán hàng: giá hiện "0 đ" là sai); cham_nhip = false: không đặt chấm nhịp ở góc thẻ
  var DEM = !(C.so_lon && C.so_lon.dem === false), DOT = C.cham_nhip !== false;
  // phan.vua_man = true: phần đang mở co vào vùng nhìn thấy (cao màn trừ thanh ghim trên, trừ nút nổi, trừ thanh cố định đáy)
  var VUA = !!(C.phan && (C.phan.vua_man === true || (Array.isArray(C.phan.vua_man) && C.phan.vua_man.length)));  // V4.1: true = mọi phần, mảng id = chỉ các phần đó (CSS do lệnh dựng sinh theo id)
  var PAGES = [], cur = 0, timers = [], rafs = [], io = null, nNum = 0, nDot = 0, sig = [null, null, 0], ctl, started = false;
  // số cũ theo vị trí ô số trong trang: gắn lại sau thao tác lọc (KEEP) thì đếm từ số cũ sang số mới, không về 0
  var OLD = {}, KEEP = false, numPos = 0;

  // khối kèm: khối nằm ngoài các phần nhưng chỉ hiện cùng 1 trang con (khai ở trang[].kem)
  var KEM = []; C.trang.forEach(function (t) { (t.kem || []).forEach(function (s) { KEM.push(s); }); });
  function kemOf(p) { var out = []; (p.kem || []).forEach(function (s) { $$(s).forEach(function (e) { out.push(e); }); }); return out; }
  function elOf(p) { return p.cover ? $(BIA.chon) : (p.chon ? $(p.chon) : document.getElementById(p.id)); }
  function still() { return root.classList.contains('fx-still'); }
  function idxOf(key) { for (var k = 0; k < PAGES.length; k++) if (PAGES[k].key === key) return k; return -1; }
  function hashKey() { try { return decodeURIComponent(location.hash.slice(1)); } catch (e) { return location.hash.slice(1); } }
  // địa chỉ #x: x là 1 trang, hoặc 1 phần tử nằm trong 1 trang → [số trang, phần tử cần cuộn tới]
  function pageOfHash(h) {
    if (!h) return null;
    var k = idxOf(h); if (k >= 0) return [k, null];
    var t = document.getElementById(h); if (!t) return null;
    for (k = 0; k < PAGES.length; k++) {
      var el = elOf(PAGES[k]); if (el && el !== t && el.contains(t)) return [k, t];
      if (kemOf(PAGES[k]).some(function (e) { return e === t || e.contains(t); })) return [k, t];  // phần tử nằm trong khối kèm của trang
    }
    return null;
  }

  function collect() {
    var ps = [];
    if (BIA && $(BIA.chon)) ps.push({ key: 'fx-bia', ten: BIA.ten, nhan: BIA.nhan || 'Trang bìa', cover: true });
    C.trang.forEach(function (t, k) {
      var p = { key: t.id || 'p' + (k + 1), id: t.id, chon: t.chon, ten: t.ten, nhan: t.nhan || '', cover: false, kem: t.kem || [] };
      if (elOf(p)) ps.push(p);
    });
    return ps;
  }

  // ---- số chạy đếm, giữ đúng kiểu viết số của trang gốc (9.857 · 29,9K · 377,33 Tr)
  function parseTok(t) {
    // kiểu Anh / Mỹ nhiều nhóm nghìn: 1,250,000 · 12,345.6
    if (/^\d{1,3}(,\d{3})+(\.\d+)?$/.test(t)) { var pi = t.indexOf('.'); return { v: parseFloat(t.replace(/,/g, '')), dec: pi >= 0 ? t.length - pi - 1 : 0, sep: '.', grp: true, gs: ',' }; }
    var ci = t.lastIndexOf(','), dec = ci >= 0 ? t.length - ci - 1 : 0, grp = /^\d{1,3}(\.\d{3})+(,\d+)?$/.test(t);
    if (ci < 0 && t.indexOf('.') >= 0 && !grp) { var di = t.lastIndexOf('.'); return { v: parseFloat(t), dec: t.length - di - 1, sep: '.', grp: false }; }
    return { v: parseFloat(t.replace(/\./g, '').replace(',', '.')), dec: dec, sep: ',', grp: grp };
  }
  function fmt(x, p) {
    var a = x.toFixed(p.dec).split('.'); if (p.grp) a[0] = a[0].replace(/\B(?=(\d{3})+(?!\d))/g, p.gs || '.');
    return a[0] + (p.dec ? p.sep + a[1] : '');
  }
  // bắt phép gán nodeValue của trang gốc trong lúc đang đếm (kể cả gán đúng chuỗi lõi vừa vẽ, vd "0 đ"): lõi ghi qua setNV, trang ghi thì thôi đếm
  var NV_DESC = null; try { NV_DESC = Object.getOwnPropertyDescriptor(Node.prototype, 'nodeValue'); } catch (e) {}
  var fxWrite = false;
  function setNV(node, val) { fxWrite = true; try { node.nodeValue = val; } finally { fxWrite = false; } }
  function trackNV(node) {
    if (!NV_DESC || !NV_DESC.get || !NV_DESC.set) return;
    try {
      Object.defineProperty(node, 'nodeValue', { configurable: true,
        get: function () { return NV_DESC.get.call(this); },
        set: function (v) { if (!fxWrite) { this.__fxSrc = null; this.__fxLast = null; } NV_DESC.set.call(this, v); } });
    } catch (e) {}
  }
  function untrackNV(node) { try { if (Object.prototype.hasOwnProperty.call(node, 'nodeValue')) delete node.nodeValue; } catch (e) {} }
  function countUp(el, delay, key) {
    var nodes = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), n;
    while ((n = w.nextNode())) { if (/\d/.test(n.nodeValue) && !/[\/:→]/.test(n.nodeValue)) nodes.push(n); }
    nodes.forEach(function (node, ni) {
      var src = node.nodeValue, toks = [], re = /\d[\d.,]*\d|\d/g, m;
      while ((m = re.exec(src))) toks.push({ i: m.index, s: m[0], p: parseTok(m[0]) });
      if (!toks.length || toks.some(function (k) { return !isFinite(k.p.v); })) return;
      // lần đầu: đếm từ 0. Gắn lại sau thao tác lọc: đếm từ số cũ cùng vị trí sang số mới; số không đổi thì giữ nguyên, không đếm lại
      var nk = key + ':' + ni, old = OLD[nk], now = toks.map(function (k) { return k.p.v; });
      OLD[nk] = now;
      var from = KEEP && old && old.length === now.length ? old : null;
      if (from && from.every(function (v, j) { return v === now[j]; })) return;
      var t0 = null, dur = 1300;
      function draw(k) {
        var out = '', pos = 0;
        toks.forEach(function (tk, j) { var a = from ? from[j] : 0; out += src.slice(pos, tk.i) + fmt(a + (tk.p.v - a) * k, tk.p); pos = tk.i + tk.s.length; });
        node.__fxLast = out + src.slice(pos); setNV(node, node.__fxLast);
      }
      trackNV(node);
      node.__fxSrc = src;
      draw(0);
      timers.push(setTimeout(function () {
        function step(ts) {
          // trang gốc tự đổi số giữa lúc đang đếm (bấm lọc…) → thôi đếm, giữ số mới của trang, không ghi đè số cũ
          if (!node.__fxSrc || node.nodeValue !== node.__fxLast) { node.__fxSrc = null; untrackNV(node); return; }
          if (t0 === null) t0 = ts; var k = Math.min(1, (ts - t0) / dur); k = 1 - Math.pow(1 - k, 3);
          if (k >= 1) { setNV(node, src); node.__fxSrc = null; untrackNV(node); return; }
          draw(k); rafs.push(requestAnimationFrame(step));
        }
        rafs.push(requestAnimationFrame(step));
      }, delay));
    });
  }
  // dừng mọi thứ đang chạy dở và trả chữ số về nguyên văn gốc
  function stopAll() {
    timers.forEach(clearTimeout); rafs.forEach(cancelAnimationFrame); timers = []; rafs = [];
    $$('.fx-num').forEach(function (el) {
      var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), n;
      while ((n = w.nextNode())) { if (n.__fxSrc) { if (n.nodeValue === n.__fxLast) setNV(n, n.__fxSrc); n.__fxSrc = null; } untrackNV(n); }
      el.classList.remove('fx-num');
    });
    $$('.fx-draw').forEach(undraw);
  }

  function near(e) { var r = e.getBoundingClientRect(); return r.height > 0 && r.top < window.innerHeight * 1.15; }
  function textBox(e) { try { var g = document.createRange(); g.selectNodeContents(e); return g.getBoundingClientRect(); } catch (x) { return e.getBoundingClientRect(); } }
  // "có hộp": có viền, bóng hoặc nền → coi như thẻ khi cấu hình không khai bộ chọn thẻ
  function isBox(e) {
    if (!e || e.nodeType !== 1 || e.offsetWidth < 160 || e.offsetHeight < 60 || e.offsetHeight > 600) return false;
    var cs = getComputedStyle(e);
    return parseFloat(cs.borderTopWidth) > 0 || cs.boxShadow !== 'none' || (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' && cs.backgroundColor !== 'transparent');
  }
  function cardsIn(scope) {
    if (CARD) return $$(CARD, scope);
    var out = [];
    Array.prototype.forEach.call(scope.children, function (ch) {
      if (isBox(ch)) out.push(ch);
      if (ch.children.length >= 2 && /grid|flex/.test(getComputedStyle(ch).display)) Array.prototype.forEach.call(ch.children, function (g) { if (out.length < 60) out.push(g); });
    });
    return out;
  }
  function cardOf(e, scope) {
    if (CARD) return e.closest(CARD);
    for (var p = e.parentElement; p && p !== scope && p !== document.body; p = p.parentElement) if (isBox(p)) return p;
    return null;
  }

  function bars(scope, base) {
    var b = base || 0;
    $$('[style*="width"]', scope).slice(0, 400).forEach(function (e) {
      if (!/%/.test(e.style.width) || e.children.length || e.classList.contains('fx-bar') || e.closest('svg')) return;
      e.style.setProperty('--fx-i', Math.min(b++, 30)); e.classList.add('fx-bar');
      if (e.offsetHeight <= 10 && getComputedStyle(e).position === 'static') e.classList.add('fx-shine');
    });
  }

  // ---- dọn chữ (chạy lại mỗi lần trang gốc vẽ lại): gỡ emoji làm biểu tượng, nhãn ngắn trong bảng không gãy dòng
  var EMO = /[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B50}\u{2B06}\u{FE0F}\u{200D}]/gu;
  var EMO_W = /[  ]*[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B50}\u{2B06}\u{FE0F}\u{200D}]+[  ]*/gu;
  function tidy(scope) {
    if (!scope) return;
    if (C.go_emoji) {
      var w = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT, null), n, hit = [];
      while ((n = w.nextNode())) { if (EMO.test(n.nodeValue)) hit.push(n); EMO.lastIndex = 0; }
      hit.forEach(function (t) {
        var p = t.parentNode; if (p && /^(SCRIPT|STYLE|TEXTAREA|PRE|CODE)$/.test(p.nodeName)) return;
        // chỉ gỡ emoji và khoảng trắng dính liền nó; khoảng trắng đầu / cuối của đoạn chữ giữ nguyên (không thì "· 61" thành "·61")
        var s = t.nodeValue, a = /^\s*/.exec(s)[0], b = s.length > a.length ? /\s*$/.exec(s)[0] : '';
        t.nodeValue = a + s.slice(a.length, s.length - b.length).replace(EMO_W, function (m, i, all) {
          return (i === 0 || i + m.length === all.length || !/^[  ]|[  ]$/.test(m)) ? '' : ' ';
        }) + b;
        // cách cũ (cắt cả khoảng trắng cuối đoạn, đã bỏ): [  ]+(?=\S)/, '').replace(/(\S)[  ]+$/, '$1');
      });
    }
    if (BANG.khong_gay_nhan) {
      var tb = BANG.chon || 'table';
      $$(tb + ' td span, ' + tb + ' td a', scope).slice(0, 1500).forEach(function (e) { if (!e.children.length && e.textContent.length <= 20) e.classList.add('fx-nowrap'); });
    }
  }

  // ---- biểu đồ ECharts: chữ tối thiểu, đổi nhãn thô, lề trái tự lấy (đều theo cấu hình; mặc định không đụng)
  function doi(s) { for (var i = 0; i < DOI_K.length; i++) if (s.indexOf(DOI_K[i]) >= 0) s = s.split(DOI_K[i]).join(DOI[DOI_K[i]]); return s; }
  function tune(o) {
    if (MINF || DOI_K.length) (function walk(x) {
      if (!x || typeof x !== 'object') return;
      if (Array.isArray(x)) { for (var i = 0; i < x.length; i++) { if (typeof x[i] === 'string') x[i] = doi(x[i]); else walk(x[i]); } return; }
      for (var k in x) {
        var v = x[k];
        if (k === 'fontSize' && typeof v === 'number' && MINF && v < MINF) x[k] = MINF;
        else if (typeof v === 'string') { if (DOI_K.length) x[k] = doi(v); }
        else if (v && typeof v === 'object') walk(v);
      }
    })(o);
    if (BD.le_trai_tu_dong) [].concat(o.grid || []).forEach(function (g) { if (g && typeof g.left === 'number' && g.left >= 100) { g.left = 12; g.containLabel = true; } });
    return o;
  }
  // ---- biểu đồ SVG vẽ tay: nét vẽ dần, cột / thanh mọc. Chỉ đổi style tạm, không đổi thuộc tính hình (số của hình giữ nguyên)
  function undraw(e) {
    e.classList.remove('fx-draw');
    var o = e.__fxDash; if (!o) return;
    e.style.strokeDasharray = o[0]; e.style.strokeDashoffset = o[1]; e.style.transition = o[2]; e.__fxDash = null;
  }
  function svgFx(sec) {
    $$('.fx-vbar, .fx-hbar, .fx-peak', sec).forEach(function (e) { e.classList.remove('fx-vbar', 'fx-hbar', 'fx-peak'); });
    if (!VE_LAI || still()) return;
    $$('svg', sec).slice(0, 12).forEach(function (svg) {
      var box = svg.getBoundingClientRect(); if (box.height < 60 || box.width < 120 || svg.closest('#fx-ctl')) return;
      void svg.getBoundingClientRect();
      // cột / thanh: các rect cùng màu, cùng chân (cột đứng) hoặc cùng mép trái (thanh ngang), từ 3 cái trở lên
      var groups = {};
      $$('rect', svg).slice(0, 200).forEach(function (r) {
        var b; try { b = r.getBBox(); } catch (x) { return; }
        if (b.width < 2 || b.height < 2 || (b.width > box.width * .9 && b.height > box.height * .9)) return;
        var f = getComputedStyle(r).fill; (groups[f] = groups[f] || []).push({ e: r, b: b });
      });
      Object.keys(groups).forEach(function (f) {
        var g = groups[f]; if (g.length < 3) return;
        function spread(fn) { var v = g.map(fn); return Math.max.apply(null, v) - Math.min.apply(null, v); }
        var vert = spread(function (q) { return q.b.y + q.b.height; }) < 1.5, hori = !vert && spread(function (q) { return q.b.x; }) < 1.5;
        if (!vert && !hori) return;
        var top = g[0];
        g.forEach(function (q, k) {
          q.e.style.setProperty('--fx-i', Math.min(k, 24)); q.e.classList.add(vert ? 'fx-vbar' : 'fx-hbar');
          if ((vert ? q.b.height : q.b.width) > (vert ? top.b.height : top.b.width)) top = q;
        });
        top.e.classList.add('fx-peak');
      });
      // nét không tô (đường xu hướng): vẽ dần 1 lần rồi trả style về như cũ
      $$('path, polyline, line', svg).slice(0, 40).forEach(function (p, k) {
        var cs = getComputedStyle(p), len = 0;
        if (cs.stroke === 'none' || (p.tagName !== 'line' && cs.fill !== 'none') || cs.strokeDasharray !== 'none') return;
        try { len = p.getTotalLength(); } catch (x) { return; }
        if (!(len > 120)) return;
        p.__fxDash = [p.style.strokeDasharray, p.style.strokeDashoffset, p.style.transition];
        p.classList.add('fx-draw');
        p.style.transition = 'none'; p.style.strokeDasharray = len + ' ' + len; p.style.strokeDashoffset = len;
        void p.getBoundingClientRect();
        p.style.transition = 'stroke-dashoffset 1.2s cubic-bezier(.22, 1, .36, 1) ' + (0.35 + Math.min(k, 6) * 0.12) + 's'; p.style.strokeDashoffset = '0';
        timers.push(setTimeout(function () { undraw(p); }, 2600 + Math.min(k, 6) * 120));
      });
    });
  }
  function charts(sec) {
    if (window.echarts && window.echarts.getInstanceByDom) $$('[_echarts_instance_]', sec).forEach(function (dom, k) {
      var ch = window.echarts.getInstanceByDom(dom); if (!ch) return;
      try {
        ch.resize(); var o = tune(ch.getOption());
        if (BD.hien_du_ten_truc) {
          // biểu đồ thanh ngang nhiều dòng: hiện đủ tên mọi dòng, nới cao khung để tên không dính nhau
          var yc = [].concat(o.yAxis || []).filter(function (a) { return a && a.type === 'category' && a.data && a.data.length; });
          if (yc.length) {
            yc.forEach(function (a) { a.axisLabel = a.axisLabel || {}; a.axisLabel.interval = 0; });
            var need = yc[0].data.length * 25 + 70; if (dom.clientHeight < need) { dom.style.height = need + 'px'; ch.resize(); }
          }
        }
        if (still()) { o.animation = false; ch.setOption(o, true); return; }
        if (!VE_LAI) { if (MINF || DOI_K.length || BD.le_trai_tu_dong || BD.hien_du_ten_truc) ch.setOption(o, true); return; }
        timers.push(setTimeout(function () { try { ch.clear(); ch.setOption(o, true); } catch (e) {} }, 120 + k * 160));
      } catch (e) {}
    });
    if (window.Chart && window.Chart.getChart) $$('canvas', sec).forEach(function (cv, k) {
      var c = window.Chart.getChart(cv); if (!c) return;
      // đứng yên: biểu đồ tạo lúc phần còn ẩn phải lấy đúng cỡ ngay, không chạy hoạt hình
      if (still()) { try { c.options.animation = false; c.resize(); c.update('none'); c.stop(); } catch (e) {} return; }
      // biểu đồ tạo lúc phần còn ẩn (cỡ 0): lấy lại cỡ trước khi vẽ lại, không thì mất hình
      if (!VE_LAI) { try { c.resize(); c.update('none'); } catch (e) {} return; }
      timers.push(setTimeout(function () { try { c.resize(); c.reset(); c.update(); } catch (e) {} }, 120 + k * 160));
    });
    svgFx(sec);
  }

  // góc trên phải của thẻ đang có chữ, số, icon, biểu đồ → không đặt chấm ở đó (chấm không được che số)
  function cornerBusy(card) {
    var cr = card.getBoundingClientRect();
    return $$('*', card).some(function (k) {
      var media = /^(svg|canvas|img|video)$/i.test(k.tagName);
      if (!media && (k.children.length || !k.textContent.trim() || k.closest('svg'))) return false;
      var r = media ? k.getBoundingClientRect() : textBox(k);
      return r.width > 0 && r.right > cr.right - 40 && r.left < cr.right - 4 && r.top < cr.top + 34 && r.bottom > cr.top + 4;
    });
  }
  // màu xám / đen / trắng / trong suốt → không lấy làm màu chấm (dùng màu nhấn của trang)
  function gray(col) {
    var m = /rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?/.exec(col || ''); if (!m) return true;
    if (m[4] !== undefined && parseFloat(m[4]) < 0.5) return true;
    return Math.max(+m[1], +m[2], +m[3]) - Math.min(+m[1], +m[2], +m[3]) < 40;
  }
  function addDot(card, colorFrom) {
    if (!DOT || !card || $('.fx-live', card) || cornerBusy(card)) return;
    if (getComputedStyle(card).position === 'static') card.style.position = 'relative';
    var dot = document.createElement('span'); dot.className = 'fx-live'; dot.setAttribute('aria-hidden', 'true'); dot.style.setProperty('--fx-i', nDot++);
    if (colorFrom && !gray(colorFrom)) dot.style.setProperty('--fx-c', colorFrom);
    card.appendChild(dot);
  }
  function numEls(scope) {
    if (NUM) return $$(NUM, scope);
    return $$('*', scope).slice(0, 1500).filter(function (e) {
      return !e.children.length && e.textContent.length <= 36 && /\d/.test(e.textContent) && !/^(SCRIPT|STYLE|OPTION|TEXT|TSPAN)$/i.test(e.tagName) && !e.closest('svg');
    });
  }
  function nums(scope) {
    if (!scope) return;
    numEls(scope).forEach(function (e) {
      if (nNum >= 60 || e.classList.contains('fx-num') || !/\d/.test(e.textContent) || e.textContent.length > 36 || e.closest('table') || e.closest('.fx-num') || e.closest('#fx-ctl')) return;
      if (parseFloat(getComputedStyle(e).fontSize) < NUM_MIN || !e.getClientRects().length) return;
      if (NUM && $$(NUM, e).some(function (k) { return parseFloat(getComputedStyle(k).fontSize) >= NUM_MIN; })) return;
      if (!still() && DEM) { e.classList.add('fx-num'); countUp(e, 160 + Math.min(nNum, 14) * 70, (PAGES[cur] ? PAGES[cur].key : '') + ':' + (numPos++)); }
      nNum++;
      var card = cardOf(e, scope);
      if (card && nDot < 12 && card.offsetHeight < 260) {
        var bar = $('[style*="width"]', card);
        addDot(card, bar ? getComputedStyle(bar).backgroundColor : getComputedStyle(e).color);
      }
    });
  }
  // gắn hiện dần lên 1 khối. .fx-up đặt cả animation, sẽ xoá chuyển động riêng của trang gốc → khối đã có animation riêng thì bỏ qua
  function ganLen(e, i) {
    if (!e || e.classList.contains('fx-up') || e.classList.contains('fx-rail')) return false;
    var ten = ''; try { ten = getComputedStyle(e).animationName || ''; } catch (x) {}
    if (ten && ten !== 'none') return false;
    e.style.setProperty('--fx-i', Math.min(i, 26)); e.classList.add('fx-up'); return true;
  }
  // khối đầu trang của trang gốc (chỉ hiện ở trang bìa): thẻ hiện dần, số chạy đếm, ô icon nổi nhẹ
  function hero() {
    var hs = $$(BIA.chon), h = hs[0]; if (!h) return;
    var cs = [];
    hs.forEach(function (x) {
      tidy(x); $$('.fx-up', x).forEach(function (e) { e.classList.remove('fx-up'); }); x.classList.remove('fx-up');
      var c1 = cardsIn(x); if (!c1.length) c1 = [x];   // khối bìa không có thẻ (bìa tài liệu, bìa nhiều khối): cả khối hiện dần
      cs = cs.concat(c1);
    });
    void h.offsetWidth;
    cs.forEach(function (e, k) { ganLen(e, k); });
    cs.forEach(function (card) {
      $$('svg', card).slice(0, 3).forEach(function (s, k) {
        var box = s.parentElement;
        if (box && box !== card && box.offsetWidth >= 30 && box.offsetWidth <= 64 && box.offsetHeight <= 64) { box.classList.add('fx-ico'); box.style.setProperty('--fx-i', k); }
      });
    });
    hs.forEach(function (x) { bars(x); nums(x); });
    sig = [h, h.firstElementChild, cs.length];
  }
  function dress(sec) {
    stopAll(); if (io) io.disconnect();
    tidy(sec); tidy($(C.ghim_tren));
    $$('.fx-up, .fx-bar', sec).forEach(function (e) { e.classList.remove('fx-up', 'fx-bar'); });
    void sec.offsetWidth; nNum = 0; nDot = 0; numPos = 0;
    var i = 0;
    // 1. tiêu đề phần: đường ray + chấm chạy, ô số phần toả sáng. Phần là chính 1 tiêu đề (trang tài liệu chia theo h2, nội dung ở kem): tiêu đề đó làm đầu phần
    var laTieuDe = /^H[1-6]$/.test(sec.tagName);
    var head = laTieuDe ? sec : (C.dau_phan ? $(C.dau_phan, sec) : sec.firstElementChild);
    if (head && !laTieuDe && !C.dau_phan && head.offsetHeight > 220) head = $('h1, h2, h3', sec);
    if (head && !$('.fx-rail', head)) {
      head.classList.add('fx-head'); var rail = document.createElement(laTieuDe ? 'span' : 'div'); rail.className = 'fx-rail'; rail.setAttribute('aria-hidden', 'true'); rail.innerHTML = '<i></i>'; head.appendChild(rail);
      var no = $(C.o_so_phan, head);
      if (no) { no.classList.add('fx-no'); if (!no.textContent.trim() && !no.children.length) no.style.display = 'none'; }  // ô chỉ chứa emoji đã gỡ → không để ô rỗng
    }
    // 2. khối đang thấy trên màn hình: hiện dần theo thứ tự; khối nằm dưới để dành tới lúc cuộn tới
    var later = [];
    function up(e) { if (e.classList.contains('fx-up') || e.classList.contains('fx-rail')) return; if (!near(e)) { later.push(e); return; } if (ganLen(e, i)) i++; }
    if (laTieuDe) { sec.classList.remove('fx-up'); up(sec); }
    Array.prototype.forEach.call(sec.children, function (e) { if (near(e)) up(e); });
    cardsIn(sec).forEach(up);
    $$('table tbody tr', sec).slice(0, 400).forEach(up);
    // 3. thanh mọc ra + 4. số lớn chạy đếm, chấm nhịp đập (phần đang thấy)
    $$('.fx-up', sec).forEach(function (e) { bars(e); });
    if (head) nums(head);
    $$('.fx-up', sec).forEach(nums);
    // trang ít thẻ số: đặt chấm nhịp ở góc các thẻ đang thấy, chỉ khi góc đó còn trống
    if (nDot < 4) cardsIn(sec).forEach(function (card) {
      if (nDot >= 6 || !card.classList.contains('fx-up') || card.offsetHeight < 80 || card.offsetWidth < 200) return;
      if (CARD && $(CARD, card)) return;
      var col = getComputedStyle(card).borderTopColor, side = getComputedStyle(card).borderLeftColor;
      addDot(card, col && col !== side ? col : '');
    });
    // 5. khối nằm dưới: cuộn tới đâu hiện tới đó
    if ('IntersectionObserver' in window && later.length) {
      var q = 0, qt = null;
      io = new IntersectionObserver(function (es) {
        es.forEach(function (en) {
          if (!en.isIntersecting) return; var e = en.target; io.unobserve(e);
          ganLen(e, Math.min(q++, 10)); bars(e, q); nums(e);
          clearTimeout(qt); qt = setTimeout(function () { q = 0; }, 140);
        });
      }, { rootMargin: '0px 0px -5% 0px' });
      later.forEach(function (e) { io.observe(e); });
    }
    // 6. biểu đồ vẽ lại từ đầu
    charts(sec);
    sig = [sec, sec.firstElementChild, $$('.fx-up', sec).length];
  }

  function show(k, keepScroll, scrollTo) {
    cur = Math.max(0, Math.min(PAGES.length - 1, k)); var p = PAGES[cur], el = elOf(p);
    // phần lồng nhau: phần cha chứa phần đang mở mang fx-cur-anc để luật ẩn không giấu mất nó
    $$(SEC).forEach(function (s) { s.classList.toggle('fx-cur', !p.cover && s === el); s.classList.toggle('fx-cur-anc', !p.cover && !!el && s !== el && s.contains(el)); });
    var ke = p.cover ? [] : kemOf(p);
    if (KEM.length) $$(KEM.join(', ')).forEach(function (e) { e.classList.toggle('fx-cur-kem', ke.indexOf(e) >= 0); });
    root.classList.toggle('fx-first', !!p.cover);
    $$(NAV).forEach(function (a) {
      var on = !p.cover && a.getAttribute('href') === '#' + p.key; a.classList.toggle('fx-active', on);
      if (on && a.parentNode) { try { a.parentNode.scrollLeft = a.offsetLeft - a.parentNode.clientWidth / 2 + a.offsetWidth / 2; } catch (e) {} }
    });
    $('#fx-prog i').style.width = ((cur + 1) / PAGES.length * 100) + '%';
    $('.fx-lab b', ctl).textContent = p.nhan || ''; $('.fx-lab span', ctl).textContent = p.ten;
    $('[data-fx="prev"]', ctl).disabled = cur === 0; $('[data-fx="next"]', ctl).disabled = cur === PAGES.length - 1;
    if (!keepScroll) window.scrollTo(0, 0);
    // liên kết trỏ vào giữa phần: giữ đúng địa chỉ của phần tử đó, không đổi thành id của trang
    try { history.replaceState(null, '', p.cover ? location.href.split('#')[0] : '#' + (scrollTo && scrollTo.id ? scrollTo.id : p.key)); } catch (e) {}
    placeCtl();
    if (p.cover) { stopAll(); if (io) io.disconnect(); nNum = 0; nDot = 0; numPos = 0; tidy($(C.ghim_tren)); hero(); return; }
    if (el) dress(el);
    // khối kèm của trang (nằm ngoài phần): hiện dần sau cùng, thanh và số cũng chạy
    ke.forEach(function (e, k) { e.classList.remove('fx-up'); void e.offsetWidth; ganLen(e, 8 + k); bars(e); nums(e); });
    if (scrollTo && scrollTo.getBoundingClientRect) {
      try {
        // đo theo offsetTop (không tính transform của .fx-up đang chạy): scrollIntoView đo lúc khối còn dịch xuống 22px,
        // hết hiệu ứng thì đích trượt lên, lọt dưới thanh ghim
        var le = 0, gh = $(C.ghim_tren), y = 0, n = scrollTo;
        if (gh && /fixed|sticky/.test(getComputedStyle(gh).position)) le = gh.offsetHeight + 8;  // chừa thanh ghim
        while (n) { y += n.offsetTop || 0; n = n.offsetParent; }
        window.scrollTo(0, Math.max(0, y - le));
      } catch (e) {}
    }
  }

  // phan.vua_man: phần đang mở co vào vùng nhìn thấy = từ mép trên của phần (đã tính thanh ghim nằm trong dòng) tới trên nút nổi
  // (nút nổi đã tự nâng lên trên thanh cố định đáy). Thanh ghim fixed đè lên phần thì trừ thêm phần bị đè.
  function fitH() {
    if (!VUA || !ctl) return;
    var p = PAGES[cur], el = p && !p.cover ? elOf(p) : null;
    if (!el) { root.classList.remove('fx-vua'); return; }
    try {
      var top = Math.max(0, el.getBoundingClientRect().top + (window.scrollY || window.pageYOffset || 0)), c = ctl.getBoundingClientRect();
      var h = c.top - 8 - top, gh = $(C.ghim_tren);
      if (gh && getComputedStyle(gh).position === 'fixed') { var gr = gh.getBoundingClientRect(); if (gr.top <= 4 && gr.bottom > top) h -= gr.bottom - top; }
      root.style.setProperty('--fx-vua', Math.max(240, Math.round(h)) + 'px'); root.classList.add('fx-vua');
    } catch (e) {}
  }

  // thanh nút nổi tự né: thanh cố định ở đáy (nút "Mua ngay"…) → nâng lên trên nó; thanh bên cố định trái / phải → căn giữa vùng nội dung
  function placeCtl() {
    if (!ctl) return;
    var vw = innerWidth, vh = innerHeight, L = 0, R = vw, B = 0;
    $$('*', document.body).slice(0, 4000).forEach(function (e) {
      if (e === ctl || ctl.contains(e) || /^fx-(prog|aura)$/.test(e.id) || e.closest('#fx-prog,#fx-aura')) return;
      var cs = getComputedStyle(e);
      // thanh dính (sticky) chỉ tính khi dính ở đáy (bottom khác auto); phần tử đang ẩn (ngăn kéo đóng…) không tính
      if (cs.position !== 'fixed' && !(cs.position === 'sticky' && cs.bottom !== 'auto')) return;
      if (cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) === 0) return;
      var r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
      // nút / thanh gần đáy (kể cả cách đáy vài chục px): rộng > 30% màn, hoặc hẹp mà nằm vùng giữa (0,3–0,7 bề ngang) nơi đặt nút nổi
      if (r.bottom >= vh - 140 && r.top > vh * 0.5 && (r.width > vw * 0.3 || (r.right > vw * 0.3 && r.left < vw * 0.7))) B = Math.max(B, vh - r.top);
      else if (cs.position === 'fixed' && r.left <= 2 && r.height > vh * 0.6 && r.width < vw * 0.4) L = Math.max(L, r.right);
      else if (cs.position === 'fixed' && r.right >= vw - 2 && r.height > vh * 0.6 && r.width < vw * 0.4) R = Math.min(R, r.left);
    });
    if (B) ctl.style.bottom = (B + 10) + 'px'; else ctl.style.removeProperty('bottom');
    if (L || R < vw) ctl.style.left = Math.round((L + R) / 2) + 'px'; else ctl.style.removeProperty('left');
    // chừa thêm đáy trang bằng chiều cao thanh cố định đáy (luật dem_day dùng biến này), để cuộn hết vẫn thấy thẻ cuối
    root.style.setProperty('--fx-day', (B ? B + 10 : 0) + 'px');
    fitH();
  }

  function start(force) {
    if (started) return true;
    PAGES = collect(); if (PAGES.length < 2) return false;
    var thieu = C.trang.filter(function (t) { return !PAGES.some(function (p) { return !p.cover && p.id === t.id && p.chon === t.chon; }); });
    if (thieu.length && !force) return false;
    if (thieu.length) try { console.warn('[fx] thiếu trang sau 5 giây: ' + thieu.map(function (t) { return t.id || t.chon; }).join(', ')); } catch (e) {}
    started = true;
    if (C.nen_quang !== false) { var aura = document.createElement('div'); aura.id = 'fx-aura'; aura.setAttribute('aria-hidden', 'true'); aura.innerHTML = '<i></i><i></i>'; document.body.insertBefore(aura, document.body.firstChild); }
    var prog = document.createElement('div'); prog.id = 'fx-prog'; prog.innerHTML = '<i></i>'; document.body.appendChild(prog);
    ctl = document.createElement('div'); ctl.id = 'fx-ctl'; ctl.setAttribute('role', 'navigation'); ctl.setAttribute('aria-label', 'Chuyển trang');
    ctl.innerHTML = '<button type="button" data-fx="prev" title="Trang trước (phím ←)" aria-label="Trang trước">←</button><div class="fx-lab" aria-live="polite"><b></b><span></span></div>' +
      '<button type="button" data-fx="replay" title="Chạy lại hiệu ứng" aria-label="Chạy lại hiệu ứng">↻</button><button type="button" data-fx="next" title="Trang sau (phím →)" aria-label="Trang sau"><em>Trang sau</em><span>→</span></button>';
    document.body.appendChild(ctl);
    var h0 = pageOfHash(hashKey());
    root.classList.add('fx-on'); if (PAGES[0].cover && !(h0 && h0[0] > 0)) root.classList.add('fx-first');
    if (C.go_emoji) tidy(document.body);

    ctl.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || b.disabled) return;
      if (b.dataset.fx === 'prev') show(cur - 1); else if (b.dataset.fx === 'next') show(cur + 1); else show(cur, true);
    });
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]'); if (!a) return;
      var raw = a.getAttribute('href').slice(1), h; try { h = decodeURIComponent(raw); } catch (er) { h = raw; }  // "#%ZZ" không làm lỗi trang
      var hit = pageOfHash(h); if (!hit) return;
      e.preventDefault(); show(hit[0], false, hit[1]);
    }, true);
    document.addEventListener('keydown', function (e) {
      var t = e.target || {};
      if (e.altKey || e.ctrlKey || e.metaKey || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName || '') || t.isContentEditable) return;
      if (e.key === 'ArrowRight' || e.key === 'PageDown') { e.preventDefault(); show(cur + 1); }
      else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); show(cur - 1); }
    });
    var rt = null; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(placeCtl, 150); });
    window.addEventListener('hashchange', function () { var hit = pageOfHash(hashKey()); if (hit && (hit[0] !== cur || hit[1])) show(hit[0], false, hit[1]); });
    // điện thoại: vuốt ngang để qua trang (bỏ qua khi vuốt trong bảng cuộn ngang, biểu đồ, ô nhập)
    var sx = 0, sy = 0, sok = false;
    function hscroll(e) { for (; e && e !== document.body; e = e.parentElement) { if (e.scrollWidth > e.clientWidth + 4 && /auto|scroll/.test(getComputedStyle(e).overflowX)) return true; if (/^(CANVAS|INPUT|TEXTAREA|SELECT|VIDEO)$/.test(e.tagName) || e.hasAttribute('_echarts_instance_')) return true; } return false; }
    document.addEventListener('touchstart', function (e) { var t = e.touches[0]; sx = t.clientX; sy = t.clientY; sok = e.touches.length === 1 && !hscroll(e.target); }, { passive: true });
    document.addEventListener('touchend', function (e) {
      if (!sok) return; var t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
      if (Math.abs(dx) > 80 && Math.abs(dy) < 40) show(cur + (dx < 0 ? 1 : -1));
    }, { passive: true });

    // trang gốc vẽ lại nội dung (lọc, đổi giao diện…) → gắn lại lớp hiệu ứng cho trang đang mở
    var mt = null, reN = 0, reT = 0;
    // van an toàn: TỰ gắn lại quá 6 lần trong 3 giây (không có thao tác của người xem) thì thôi (không để số chạy đếm bị khởi động lại mãi, kẹt ở 0).
    // Người xem bấm / gõ / đổi ô chọn → đặt lại van: bấm lọc qua lại nhiều lần vẫn được gắn lại.
    ['click', 'keydown', 'input', 'change'].forEach(function (ev) { window.addEventListener(ev, function () { reN = 0; }, true); });
    function redo() {
      var now = Date.now(); if (now - reT > 3000) { reN = 0; reT = now; } if (++reN > 6) return;
      KEEP = true; try { show(cur, true); } finally { KEEP = false; }   // số đã đổi thì đếm từ số cũ sang số mới
    }
    // bìa nhiều khối: khối không có thẻ thì chính nó mang fx-up, nên phải xét cả khối lẫn con của nó
    function coverUp() { return $$(BIA.chon).some(function (x) { return x.classList.contains('fx-up') || x.querySelector('.fx-up'); }); }
    new MutationObserver(function () {
      clearTimeout(mt); mt = setTimeout(function () {
        var p = PAGES[cur], el = elOf(p); if (!el) return;
        if (p.cover) { if (sig[0] !== el || sig[1] !== el.firstElementChild || (sig[2] > 0 && !coverUp())) redo(); else { tidy(el); tidy($(C.ghim_tren)); } return; }
        // trang gốc chỉ vẽ lại một vùng con (lưới thẻ, ô số) → số khối hiện dần tụt xuống: gắn lại; không thì chỉ gỡ emoji chỗ mới vẽ
        if (kemOf(p).some(function (e) { return !e.classList.contains('fx-cur-kem'); }) || !el.classList.contains('fx-cur') || sig[0] !== el || sig[1] !== el.firstElementChild || $$('.fx-up', el).length < sig[2]) redo();
        else { tidy(el); tidy($(C.ghim_tren)); if (still()) charts(el); }   // đứng yên: biểu đồ trang gốc vừa tạo lại cũng không chạy hoạt hình
      }, 80);
    }).observe(document.body, { childList: true, subtree: true });

    window.__fx = { v: 4, cfg: C, pages: PAGES.map(function (p) { return { key: p.key, ten: p.ten, nhan: p.nhan, cover: !!p.cover }; }), cur: function () { return cur; }, show: function (k) { show(k); } };
    setTimeout(function () { show(h0 ? h0[0] : 0, false, h0 && h0[1]); }, 60);
    // tải xong trình duyệt tự cuộn tới mục có dấu # trên địa chỉ → kéo về đầu trang, trừ khi người xem đã tự cuộn / bấm
    var touched = false;
    ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function (ev) { window.addEventListener(ev, function () { touched = true; }, { passive: true, capture: true }); });
    window.addEventListener('load', function () { setTimeout(function () { if (!touched && !(h0 && h0[1])) window.scrollTo(0, 0); }, 60); });
    return true;
  }

  // trang gốc có thể vẽ nội dung muộn (sau khi tải xong): chờ ĐỦ mọi trang đã khai, tối đa 5 giây;
  // hết 5 giây mà vẫn thiếu thì chạy với các trang đã có (≥ 2) và ghi cảnh báo ra console, không thì trang giữ y gốc
  if (!start(false)) {
    var tries = 0, iv = setInterval(function () { tries++; if (start(tries >= 20) || tries >= 20) clearInterval(iv); }, 250);
    document.addEventListener('DOMContentLoaded', function () { start(false); }); window.addEventListener('load', function () { start(false); });
  }
})();
