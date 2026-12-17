# Lịch sử phiên bản interactive-web-slides

## v4.2 (2026-12-16) — Lưu đồ không bị bóp nhỏ
- Giang chê deck `skill-phoi-hop`: lưu đồ (khung 600) nhét vào cột hẹp `duo-wide` (0,6fr) thành chữ li ti, chữ cột phải lại to.
- Thêm bố cục `duo(hình, chữ, 'duo-fig')`: hình ~64% ngang, chữ cột phải tự thu nhỏ (`deck-shell.html`).
- `build()` cảnh báo khi hình khung ≥ 520 nằm trong `duo-wide`; SKILL.md luật 3b mục 8.
- Theo Neon soát: `num-list` thu gọn thật trong `compact` / `duo-fig`; hình đứng một hàng riêng tối đa 46vh; `hbars` nhãn 2 dòng bước 14,5 (hết chồng dấu); cảnh báo hình hẹp một hàng riêng và tiles 1 cột ≥ 5 ô trong duo. Chưa làm: mức màn thấp 1123×560 (`h-tight`), cuộn ngang lưu đồ rộng trên điện thoại.

## v4.1 (2026-12-11) — Gộp bản Claude v3.13 + bản Neon v4.0 và vá lỗi hiển thị từ deck `gia-lap-gbe`
- **Gộp 2 nhánh (đồng bộ y hệt `~/.claude/skills/interactive-web-slides/` và `~/.agents/skills/interactive-web-slides/`):**
  - Lấy toàn bộ code sửa lỗi hiển thị / chuyển động của v4.0 (`deck-shell.html`, 7 file `assets/themes/*.css`, `deck_kit.py`, `gfx.py`, `validate_deck.py`, `screenshot_check.py`, `references/graphic-catalog.md`).
  - Lấy lời `SKILL.md` rút gọn ≤ 14 KB, `references/themes.md`, frontmatter gốc và 4 luật lời Giang từ v3.13 (trang mở đầu 3 ý; deck CEO non-tech; deck giới thiệu công cụ có ảnh thật; deck phát ra ngoài không chữ nháp).
  - Xung đột giữa hai bản giữ hướng sửa lỗi hiển thị của v4.0: ngưỡng chuyển động `MIN_LOOP_PCT = 0,25%` (`v > 8`) thay cho `2%` (vì v4.0 bỏ sóng đĩa đặc và bỏ nhấp nháy chữ số nên ngưỡng 2% cũ ép hình phải chớp bệt).
- **Bài học vá thẳng vào code từ ca kiểm `GiaLap_v1_122026.html` (Việc 2):**
  - `deck-shell.html`: thêm `.t2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }` và thu gọn `.duo .tiles` (trước `tiles(..., 2)` vỡ thành 1 cột tràn +602 px); đổi `.mono-path` từ `word-break: break-all` sang `overflow-wrap: anywhere; word-break: normal` (hết gãy giữa từ tiếng Việt như `tín / h`, `Neo / n`); thêm kiểu `.shot` chuẩn cho ảnh chụp màn hình thật; thu gọn `.duo .kpi-row` (`minmax(145px, 1fr)`) để 3 KPI nằm gọn 1 hàng; giảm `glowc` trên `circle.pop` còn `scale(1.04)` để các vòng có chữ không lệch cỡ nhau.
  - `deck_kit.py`: thêm hàm `shot(img_path, cap='', cls='', max_h=None)` nhúng ảnh thật base64 gọn chuẩn (giữ nguyên tỉ lệ ảnh gốc, không méo hay dư viền hai bên).
  - `gfx.py`: `hbars()` tự tính lề phải theo độ dài nhãn giá trị dài nhất (`valw=`), hỗ trợ `extra=` và lùi `pulse_dot` vào trong đầu thanh 7 đơn vị (hết tràn nhãn `"8 người · 30–45 phút"` / `"1,2–1,7 triệu token"` ra ngoài SVG); `flow_steps()` tự nới rộng `w=600` khi ≥ 5 bước hoặc nhãn dài ≥ 16 ký tự và co cỡ chữ chặt hơn (hết đè chữ tiếng Việt 2 dòng).
  - Kết quả kiểm thật trên `GiaLap_v2_122026.html` (28 slide): từ 22 lỗi máy (`screenshot_check.py`) + 2 lỗi khung (`validate_deck.py`) và 18 lỗi nặng soi mắt ở v1 → **0 lỗi máy (cả 2 script ĐẠT) và 0 lỗi nặng soi mắt ở v2**.

## v4.0 (2026-12-09) — Kaizen toàn diện theo đánh giá 20 Graphic Design + 10 Marketing Lead (Plugin `web-code-gbe` v2.0.0)
Khắc phục 9 lỗi cốt lõi về thẩm mỹ đồ họa, chuyển động lặp, typography và đa giao diện từ v3.12:
1. **Loại bỏ sóng đĩa đặc bệt (`.ring-wave`) & radar trên `mover`:** Chuyển `.ring-wave` thành 2 vòng sonar rỗng viền mảnh (`fill: none; stroke-width: 1.5`, bán kính tối đa ~22px); `mover()` bỏ 3 vòng radar to bệt, thay bằng 1 chấm sao chổi sắc nét kèm `mv-halo` (`opacity: 0.24`).
2. **Chấm dứt nhấp nháy rẻ tiền trên chữ số, nét vẽ & icon:** Gỡ bỏ `glowT` (không làm mờ số `text.count`/`text.mono`), gỡ `drawpulse` (nét đường xu hướng không phình 3px→6.5px), gỡ `bob` (icon trong `.tile` không nhảy lơ lửng mãi mà nâng nhẹ khi hover). Giảm độ tụt sáng của `glow`/`breatheY`/`breatheX` còn `1,5%` co và giữ `opacity >= 0.88`, giảm `pulse` xuống `1.18x`, giảm `sweep` còn phản chiếu kính nhẹ `5,6s`.
3. **Nhịp hiện 3 tầng xác định (`runSlideAnimations`):** Thay vòng lặp chia gap bất ổn bằng 3 tầng chuẩn: Header (`30–140ms`) → Khối chính (`180ms + 65ms/khối`, trần `780ms`) → Mục con & Mộc (`+45ms / +200ms`).
4. **`flow_steps` không còn đè chữ tiếng Việt:** Mở rộng viewBox mặc định lên `w=520`, tự co cỡ chữ desktop `fsd` theo độ dài nhãn tiếng Việt 2 dòng.
5. **Typography & Định dạng số Việt Nam:** `.kpi-val` chuyển sang `Be Vietnam Pro` `tabular-nums` (dấu phẩy thập phân mượt chuẩn Linear/Stripe); `cnt()`, `ct()` và JS `fmt()` tự thêm dấu chấm phân tách hàng nghìn (`1:6.000`, `7.000+`, `1.000`).
6. **Chống cắt cụt giữa từ & vỡ thanh đỉnh mobile:** `deck_kit.build` cắt `short_t` theo ranh giới từ (`rsplit`); `deck-shell.html` + `neural-cockpit.css` thêm `text-overflow: ellipsis`, `.tc-badge { white-space: nowrap; }` (không rớt `01 / 23` thành 2 dòng trên 390px) và căn lề cover mobile `flex-start` + `padding-bottom: 96px` tránh nút đáy che badge.
7. **Sửa lỗi thanh cuộn `story-rail` & `outline-item`:** `.story-rail` tự cuộn ngang mượt và `updateUI()` tự `scrollIntoView` cả mục lục lẫn node hành trình khi đổi slide.
8. **Sửa lỗi màu ngữ nghĩa & bố cục trong `assets/themes/*.css`:** `risk-audit` (`--success` từ đen/vàng → xanh ngọc `#047857`/`#10b981`), `magazine-cover` (`#0f766e`/`#2dd4bf`), `cyber-terminal` (`#059669`/`#10b981`), `split-keynote` hỗ trợ `duo` 2 cột trên màn rộng ≥ 1180px.
9. **Hiệu chuẩn máy kiểm v4.0:** `validate_deck.py` chặn khung cũ `fill-opacity: .55` và kiểm tra `mv-halo`; `screenshot_check.py` hiệu chuẩn độ nhạy `v > 8`, ngưỡng `MIN_LOOP_PCT = 0.25%` và bắt lỗi badge thanh đỉnh bị xuống 2 dòng trên mobile.

## v3.13 (2026-12-07) — vòng học skill đầu tiên (nhánh Claude): cắt + chuyển, thêm 4 luật từ lời Giang
Sổ bài học, bài thử, bảng giữ / gộp / chuyển / dời / bỏ: `E:\CLAUDE CODE\_claude-ca-nhan\hoc-skill\interactive-web-slides\` (`SO.md`, `BAI-THU.md`, `LICH-SU.md`, bản cũ trong `ban-cu\`).
- SKILL.md 20,7 KB / 130 dòng → 12,0 KB / 91 dòng. Không sửa code.
- Cắt: mọi nhãn "(v3.x)" và câu "bản cũ phải dựng lại"; mô tả 11 theme dời sang `references/themes.md`, SKILL giữ 1 dòng mỗi theme.
- Chuyển sang máy (xoá chữ dài, máy đã bắt): chi tiết ngưỡng đo, `pathLength` trên `dash-flow` (G5), `prefers-reduced-motion`, slide đứng yên / thiếu hình / < 3 hiện dần, dò trình duyệt, `COPYRIGHT`.
- Thêm (lời Giang): trang mở đầu 3 ý Bài toán / Bài này giải / Đọc để biết (05/12); deck CEO non-tech (30/11, 05/12); deck giới thiệu công cụ có ảnh chụp thật (25/11); deck phát ra ngoài không còn chữ "bản thử / demo / nháp" (19/11).

## v3.12 (2026-11-19) — 11 kiến trúc theme (Antigravity làm, Claude kiểm)
- `assets/themes/*.css`: 10 theme mới (split-keynote, neural-cockpit, magazine-cover, arch-whitepaper, cyber-terminal, sketch-board, risk-audit, zine-brutal, luxury-atelier, story-timeline) + theme gốc `gbe-cam`. `assets/BANG_CHON_11_THEME.png` là bảng xem nhanh.
- `deck_kit.build(..., theme='...', mode=None)`: chọn theme khi dựng; `THEMES` khai chế độ sáng / tối mặc định; thêm `reset_slides()`, `themes_css()`. Mỗi slide có thêm khung `slide-frame / slide-head / slide-body` và số thứ tự.
- `deck-shell.html`: nút `◈` (phím `P`) mở menu đổi live 11 theme; thêm thanh trên, khung CAD, thanh dưới, nút mép, thanh mốc, canvas nền động (neural, matrix, bụi vàng).
- Đã kiểm 19/11: dựng 11 deck mẫu 33 slide, mở ở 1280x720, không lỗi JS, không gọi mạng, menu đổi đủ 11 theme. Chưa kiểm điện thoại, chưa chạy `screenshot_check.py`.
- Còn nghi: arch-whitepaper slide 3 vòng số 6 sát mép phải; "10 hiệu ứng cho theme gốc" chưa thấy trong code.

## v3.10 (2026-11-18) — kaizen sau 2 ngày làm với Claude, Antigravity, Codex, Grok
Nguồn: 2 vòng chấm mù 17/11 (`_out/so-sanh/`, `_out/so-sanh-v2/`), báo cáo chạy thử plugin (`_out/2026-11-17_plugin-web-code/KET-QUA-THU/`),
báo cáo AI ngoài (`model-phu/log/wc4-*`, `agy-v2-*`, `swc-*`, `v4-grok/BAO-CAO.md`). 11 lỗi AI ngoài báo còn nguyên trong code v3.9, nay sửa:
- `kiem_trang_con.py`: hàng tiêu đề bảng dính (`th` sticky) không còn bị coi là thanh cố định đáy (KHÔNG ĐẠT giả ở phần Chi phí);
  chờ 1,4 s sau khi cuộn xuống đáy (khối hiện dần trễ tới 1,07 s, chờ 0,9 s làm lỗi chập chờn "thẻ còn mờ").
- `thu_hop_cat.py`: thư mục liên kết cạnh trang (junction `thanhtuu-evidence`) không còn bị 404; `..` thoát ra ngoài vẫn bị chặn.
- `dung_trang_con.py`: bỏ href/src chứa `${` hoặc `{{` khỏi dòng NHẮC tệp; bìa căn giữa chừa đáy 84 px cho thanh nút (từng đè nút "Tự chạy so sánh").
- `khao_sat.py`: `the` gộp tối đa 5 lớp thẻ có ≥ 3 khối (bản 1 lớp gần như đứng yên); phần cao bằng màn chỉ tính 95–130% màn hình.
- `lop/fx.css`: đầu phần là thẻ h1–h6 thì chừa đáy cho ray, ray hết cắt dấu nặng / chân chữ (cả 4 bản chấm mù dính).
- `vi-du/bao-cao-ceo/trang-con.config.json`: thanh `.sticky-shell` ẩn ở bìa.
- `gfx.py`: `hbars` tách dòng nhãn bằng `|`; `flow_steps` neo nhãn dài bước đầu / cuối vào mép (trước tràn khung trên điện thoại);
  `fig` gắn `data-k` = tên hàm vẽ. `deck_kit.build` in "Cảnh báo:" khi một kiểu hình lặp > 1/3 deck hoặc ≥ 4 slide liền, slide > 650 ký tự chưa `compact`.
- `extract_source.py`: thiếu Chromium của Playwright thì tự dò Chrome / Edge cài sẵn (như `screenshot_check`).
- `deck-shell.html`: điện thoại chừa thêm 28 px đáy khung cuộn, dòng cuối không nằm dưới thanh nút.
Tài liệu: SKILL.md thêm mục 3b "Luật chọn hình" (một hình một đơn vị, số phần tử = số mục, không một khuôn, dùng hết khung, chữ trong thẻ, giữ ≥ 90% nguồn);
sửa đánh số trùng ở bước kiểm. HUONG-DAN thêm 6 lỗi chấm mù phải tránh, `--cho-mang` cho trang dùng CDN, `do_chu.py --cau-hinh`, lưu ý `$W/scripts/`, PowerShell.
Chưa làm: `khao_sat.py` dò `o_so_phan` còn phụ thuộc mọi phần chung lớp `dau_phan` (Antigravity báo, ít ảnh hưởng). Chưa kiểm: chỉ biên dịch cú pháp.

## v3.9 (2026-11-17)
Sửa theo chấm điểm mù 6 trang của Giang (màn rộng ~1966 px, zoom 100%):
- Deck (MD → web code): `deck-shell.html` tự phóng theo màn rộng (`--zs` = min(rộng/1280, cao/720), tối đa 2,2) bằng CSS `zoom` trên `.slide`; thay luật chiều cao cố định bằng lớp `html.h-compact` tính theo kích thước đã phóng. Màn ≤ 1280 giữ nguyên.
- Web to web: `phan.vua_man` nhận danh sách id (chỉ phần cao bằng màn), không còn bật cho mọi phần làm khoảng trống phình; khảo sát tự ra danh sách. Bìa 1 khối ngoài phần tự `can_giua: true` + `tru_cao`; bìa nhiều khối vẫn không căn giữa.
- Luật thử: chụp ở 1966x1000 và 1123x560, không chỉ 1280x720 và 390x780. Chưa chạy máy kiểm của skill cho bản này.

## v3.8 (2026-11-17)

**Khung deck: hết thanh cuộn "|" bật lên bên phải lúc chuyển slide.** Gốc lỗi: khi slide mới hiện dần, các khối `step-item` / thẻ / ô đứng thấp hơn chỗ thật 12–18px,
khung `.slide-scroll` (cho cuộn khi tràn) tưởng nội dung dài hơn khung 8–11px nên trình duyệt vẽ thanh cuộn. Deck nào xếp nội dung sát khung là dính,
bất kể AI nào dựng (Codex, Antigravity, Grok gặp; deck Claude ít gặp vì chừa khoảng dư). Sửa trong `assets/deck-shell.html`: slide đang hiện dần mang lớp `settling`
(`.slide.settling .slide-scroll { overflow-y: hidden; }`), gỡ lớp sau khối cuối hiện xong + 650ms (tối đa 4,65 giây). Nội dung tràn thật vẫn cuộn được sau đó.
SKILL.md, frontmatter: mô tả đặt trong nháy đơn (trước có `(#s1, #s2)` và `": "` làm YAML cắt / hỏng mô tả, AI khác không nhận ra skill).

## v3.7 (2026-11-17)

**Nhánh con "web to web code" lên V4**: gộp các bản vá 3 AI ngoài đã thử chạy được trong bản sao thẩm định V3, cộng vài sửa nhỏ. Đường deck không đổi.
Chưa chạy kiểm thật sau khi gộp (luật của Giang: chỉ kiểm khi được bảo).
- Antigravity Argon: van gắn lại không chặn thao tác thật (bấm lọc nhiều lần); bắt phép gán số của trang giữa lúc đếm; nút nổi né nút đáy hẹp / cách đáy,
  bỏ qua phần tử ẩn, né thanh dính đáy; Chart.js `resize()` trước khi vẽ lại; khảo sát nhận nút "Đổi sáng / tối" và luật `.light-mode` / `[data-theme]`,
  ngưỡng trang bán hàng `gia >= max(2, so // 2)`; thanh ghim sau bìa tự vào `bia.an_kem`; máy kiểm bắt biểu đồ có dữ liệu mà mất hình.
- Codex Astra: chia trang tài liệu theo h2 (`scripts/nhom_h2.py`, lõi nhận h2 làm đầu phần, bìa không thẻ hiện dần; khảo sát ghi sẵn cấu hình h2 và in lệnh);
  cấu hình sai kiểu / bộ chọn hỏng / số vô lý báo lỗi tiếng Việt mã 2; phạm vi chung root + kem cho bảng, SVG, biểu đồ; lệnh dựng dừng khi nhiều thẻ meta CSP
  hoặc chỉ thị lặp; bộ ca phá hồi quy `web-to-web/vi-du/ca-pha/`.
- Grok CLI: không đè animation riêng của trang (`ganLen`); khảo sát không ép bìa hai cột, không lấy khung bọc làm tiêu đề phần, ưu tiên link trong `nav`,
  quét nút cố định chỉ hiện ở điện thoại, tắt quầng nền cho trang bán hàng; `phan.vua_man` cho phần 100vh; máy kiểm bắt nút nổi đè thẻ cuối;
  `<details>` đóng đếm cùng quy tắc; lệnh dựng nhắc tệp tương đối; cuộn tới mục giữa phần đo theo vị trí thật.
- Thêm: đếm số sau thao tác lọc chạy từ số cũ sang số mới; `fx-still` chỉ dừng chuyển động của lớp thêm (máy kiểm lượt đứng yên khớp theo);
  đáy trang chừa thêm chiều cao thanh cố định đáy; `window.__fx.v = 4`.

## v3.6 (2026-11-17)

**Nhánh con "web to web code" lên V3**, theo thẩm định độc lập của 3 AI ngoài (Antigravity Argon, Codex Astra, Grok CLI), mỗi bên tự làm 1 trang mẫu
khác loại (bảng điều khiển tối Chart.js; tài liệu dài không chia phần + CSP mã băm; trang bán hàng có nút mua cố định) và thử phá. Đường deck không đổi.
- Lõi `lop/fx.js`: gắn lại hiệu ứng khi trang chỉ vẽ lại vùng con; không ghi đè số trang tự đổi giữa lúc đếm; Chart.js đúng cỡ ở chế độ đứng yên;
  đếm đúng số kiểu `1,250,000`; không ẩn phần lồng nhau (`fx-cur-anc`); chờ đủ mọi trang 5 giây; nút nổi tự né thanh đáy / thanh bên cố định;
  liên kết vào giữa phần giữ địa chỉ và chừa thanh ghim; `#%ZZ` không làm lỗi trang; công tắc `so_lon.dem`, `cham_nhip`; thanh nút giữ trái-sang-phải ở trang rtl;
  mũi tên "Trang sau" chu kỳ 2,4 s (trước 1,8 s, trái luật ≥ 2,3 s).
- Lệnh dựng: dừng khi id trùng; giữ CRLF; `--them-hash-csp` cho trang CSP mã băm. Khảo sát: không lấy thanh dính làm bìa, quét khối ngoài anh em,
  báo "không có phần rõ ràng" cho tài liệu chỉ có h2, cảnh báo phần 100vh / thanh cố định / trang bán hàng. Máy kiểm: va chạm nút nổi mọi trang,
  so chữ lại sau mỗi thao tác, tràn ngang so với gốc, in phạm vi đã so; hộp cát phục vụ tệp cục bộ.
- Luật mới của Giang: kiểm thử chỉ chạy khi được bảo (HUONG-DAN bước 4, 6).

## v3.5 (2026-11-17)

**Thêm nhánh con "web to web code" (`web-to-web/`, bản V2).** Đường deck không đổi dòng nào.
Giang: "tao muốn cái trang này cấu trúc giữ y cũ mà thêm hiệu ứng code". Trước chỉ có 1 đường (dựng deck mới từ nội dung), nên khi được đưa
một trang báo cáo có sẵn skill dựng lại thành slide, sai ý.
- `web-to-web/lop/fx.css`, `fx.js`: lõi chia trang + hiệu ứng dùng chung, không chứa tên lớp của trang nào (V1 là 1 script viết cứng cho trang báo cáo CEO).
  Hiệu ứng: trang bìa, vạch tiến độ, nút ← →, phím mũi tên, vuốt ngang trên điện thoại, khối hiện dần, thanh mọc, số chạy đếm, chấm nhịp,
  đường ray tiêu đề, vẽ lại biểu đồ ECharts / Chart.js, cột và nét của biểu đồ SVG vẽ tay, tự gắn lại khi trang gốc tự vẽ lại.
- Mỗi trang chỉ cần 2 file riêng: `trang-con.config.json` (khuôn `cau-hinh.schema.json`) và `chinh-chu.css`.
- `scripts/khao_sat.py` đọc trang gốc ra cấu hình nháp; `dung_trang_con.py` từ chối ghi đè trang gốc và bản đã giao.
- Máy kiểm thoát mã khác 0 khi hỏng: `kiem_trang_con.py` (chữ số từng phần, SỐ BIỂU ĐỒ lúc mở và sau mỗi thao tác lọc / đổi giao diện,
  4 tổ hợp màn hình × giảm chuyển động, 1 lượt đứng yên), `thu_hop_cat.py`, `soi_bang.py`, `so_bo_cuc.py`.
- Trang thử chạy lại được: `web-to-web/vi-du/trang-thu-nho/`. Ví dụ cấu hình trang lớn: `vi-du/bao-cao-ceo/`.
- Kế hoạch đã qua Codex GPT-6.1-Sol phản biện (mã `w2w-skill-con`): nhận 4 điểm chặn, 4 điểm nên sửa.

## v3.4 (2026-11-16)

**Gạch nét đứt chạy (`dash-flow`) không còn chớp như tia chớp.** Giang chê: "mấy cái gạch ngang chạy như tia chớp".
Gốc: `gfx.path()` gắn `pathLength="1"` cho mọi đường (để hiệu ứng vẽ nét `draw` chạy đúng). Với gạch `dash-flow`, nét đứt `6 8` khi đó tính theo độ dài 1, thành khúc dài gấp 6 lần cả gạch, trôi 24 lần độ dài mỗi 1,1 giây: mắt thấy cả gạch bật / tắt khoảng 1,5 lần mỗi giây.
Sửa: `gfx.path()` không gắn `pathLength` khi class có `dash-flow`; nét đứt tính bằng px thật, trôi êm khoảng 22 px/giây.
Máy chặn: `validate_deck.py` báo KHÔNG ĐẠT nếu còn gạch `dash-flow` mang `pathLength` (deck dựng bằng bản cũ phải dựng lại). Deck v1 hướng dẫn cũ: 8 slide bị bắt; dựng lại bằng bản này đạt cả 2 script, slide chuyển động thấp nhất 3,85%.

## v3.3 (2026-11-16)

Sửa 9 lỗi các thợ gặp khi dựng 3 deck ngày 16/11 (hướng dẫn skill, tính năng Agent HR, tính năng Agent Video). Giao diện tổng thể và mọi hàm cũ giữ nguyên; tham số mới đều có mặc định.

**1. Máy thiếu Chromium của Playwright vẫn chụp được.**
`screenshot_check.py` tự dò trình duyệt theo thứ tự: `CHROME_PATH` (nếu có và có file), Chromium của Playwright, Chrome hoặc Edge ở thư mục cài chuẩn (Program Files, Program Files (x86), AppData\Local; thêm macOS, Linux). In dòng "Trình duyệt dùng để chụp: ...". Không thấy cái nào thì báo lỗi tiếng Việt kèm 3 cách sửa, thoát mã 2.

**2. `flow_steps`: sóng của chấm nhịp không còn che số bước cuối.**
Chấm nhịp và sóng giờ vẽ TRƯỚC các bước, nằm dưới vòng bước cuối và số của nó.

**3. Chấm nhịp, sóng lan, chấm chạy không còn đè lên chữ số.**
- Khung đưa mọi chữ đặt thẳng trong `svg` (hàm `tx`, `ct`) lên trên cùng lúc mở trang, giữ nguyên thứ tự giữa các chữ. Áp cho cả hình tự vẽ và hình chèn thêm sau `fig(...)` (vd ô số "2" ở lưới ô, deck tổng quan Agent Video slide 12).
- `pulse_dot(..., wave=None)`: tham số mới cho sóng một màu riêng. `vbars`, `hbars` cho sóng mang màu của cột / thanh, không trùng màu nhãn số (trước sóng cùng màu chữ làm số "40" ở cột cao nhất chìm mất trên điện thoại).
- Sóng của chấm màu chữ (`sf-text`, hay dùng cho chấm ở ô, ở cột) giờ mang màu nhấn: ở giao diện tối sóng trắng từng làm chìm số trắng trong ô.

**4. Cột, thanh "thở" không còn làm sai tỷ lệ số.**
Trước co còn 78% (cột) và 82% (thanh). Giờ co tối đa 3% (`scaleY(.97)`, `scaleX(.97)`); phần nhấp nhô chính là sáng tối (`glow`) như cũ.

**5. Lớp `blink` đúng luật chu kỳ.**
1,8 giây thành 2,4 giây (luật: từ 2,3 giây trở lên). Quầng sáng của chấm trượt `zrow` (`z-mark`) cũng 2 giây thành 2,4 giây.

**6. Kiểu chữ riêng cho đường dẫn, lệnh, tên file.**
`path_text(s, cmd=False, block=False)` và `cmd_text(s)` trong `deck_kit.py`, lớp `.mono-path` trong khung: chữ đơn cách, nền nhạt, giữ nguyên `\`, `_`, `"`, tự đổi `& < >`, ngắt dòng ở bất kỳ ký tự nào (không tràn ngang trên điện thoại). Ghi vào `SKILL.md` và `references/graphic-catalog.md`.

**7. Đo chuyển động ổn định hơn, ngưỡng giữ 2%.**
Slide đo dưới `MIN_LOOP_PCT x REMEASURE_MARGIN` (mặc định 2% x 1,25 = 2,5%) được đo lại sau khi 4 tổ hợp chạy xong, lần lượt từng tổ hợp, 1 trình duyệt mỗi lúc (máy đỡ bận hơn lúc 4 tổ hợp chạy song song). Slide trượt ngưỡng đo lại tối đa 2 lần, slide đạt sát ngưỡng đo lại 1 lần, lấy lần cao nhất. Ô đo lại có dấu `*`, dòng "Đo lại" kê từng lần đo. `REMEASURE_MARGIN=0` để tắt. Vẫn nên chạy từng deck một.

**8. Dòng bản quyền ở trang mở đầu không phải chèn tay.**
`slide(..., cover=True)` tự ghim `deck_kit.COPYRIGHT` (mặc định `© 2026 Agent Video Gbe AI Hub`, đổi được bằng biến môi trường `DECK_COPYRIGHT`). Tham số mới `copyright=None|'chữ'|False`. Thân slide đã có dòng `class="copy"` (script cũ tự chèn) thì không ghi lần hai.

**9. Chữ dải các bước to hơn trên điện thoại.**
Khổ hẹp (dưới 900 px) chữ nhãn `flow_steps` 11 thành tối đa 14 đơn vị (khoảng 8,5 px thành 11 px trên máy 390 px), số trong vòng 12 thành 13,5. Cỡ tự giảm theo số bước và độ dài nhãn để các bước không chạm nhau, không dưới cỡ cũ (dải 9 bước nhãn dài giữ 11 như trước: muốn chữ to hơn thì bớt bước hoặc rút nhãn). Hai dòng nhãn cách 16 thay vì 14 để chữ to không chạm nhau.

**Cần biết khi nâng từ v3.2**
- Deck v3.2 phải dựng lại (chạy lại script nội dung) mới có các sửa trên; script nội dung cũ chạy được nguyên, không phải sửa.
- Deck chỉ có cột và thanh mất phần co giãn lớn nên % chuyển động thấp hơn trước; hụt ngưỡng thì thêm `mover` dọc trục đáy.
- Trang mở đầu của deck nội bộ giờ có thêm dòng bản quyền; không muốn thì `copyright=False`.

## v3.2 (2026-11-15)

Sửa 5 lỗi lộ ra khi làm deck báo cáo BeMedia. Mỗi mục ghi rõ cái gì đổi.

**1. Script in tiếng Việt không còn chết trên Windows.**
Trước đây `validate_deck.py` báo lỗi mã hoá (cp1252) khi in chữ có dấu. Giờ mọi script đặt đầu ra UTF-8 ngay đầu file. Chạy được bằng `python`, `python3`, `python -I`.

**2. Slide tràn dọc là LỖI, không còn là cảnh báo.**
`screenshot_check.py` đo ở máy tính 1280x720 và điện thoại 390x780. Trên máy tính, slide cao hơn khung là lỗi, kết quả KHÔNG ĐẠT. Trên điện thoại, slide dày chữ vẫn phải vuốt xuống (cuộn trong slide, không mất nội dung) nên script chỉ ghi chú số slide phải vuốt; muốn coi là lỗi thì đặt `PHONE_STRICT=1`.
Khung thêm quy tắc cho màn thấp (laptop 720p): lề trên dưới và cỡ tiêu đề nhỏ bớt để slide vừa khung. Thêm lớp `duo-wide` (hình hẹp bên trái, cột thẻ rộng bên phải) cho slide có nhiều thẻ chữ dài.

**3. Đo chuyển động ở cả 2 chế độ "giảm chuyển động" của hệ điều hành.**
Máy tắt hiệu ứng Windows báo `prefers-reduced-motion: reduce`. Playwright mặc định tự ghi đè thành `no-preference`, nên trước đây không bao giờ đo được trường hợp này. Giờ script khai rõ `reduce` và `no-preference`, chạy cả 4 tổ hợp (máy tính, điện thoại x 2 chế độ) và in bảng từng slide 2 cột. Deck tự tắt hiệu ứng theo cài đặt hệ điều hành (như bản v2 BeMedia) sẽ KHÔNG ĐẠT ở chế độ `reduce`. Khung v3.2 chỉ tắt khi người xem bấm nút ✦.

**4. Ngưỡng chuyển động tính theo % diện tích hình.**
Trong vùng hình (khung của mọi `.slide.active .fig`), số điểm ảnh đổi trong 0,8 giây phải đạt ít nhất 2% diện tích vùng đó (biến `MIN_LOOP_PCT`, mặc định 2). Mỗi slide đo 2 cửa sổ 0,8 giây liên tiếp, lấy trung bình. Dải quét nền (`sweep`) bị ẩn khi đo nên không được tính.
Để slide đạt ngưỡng, chuyển động lặp được làm to hơn, vẫn nhẹ nhàng và không chớp cả khung (hiệu ứng sáng tối có chu kỳ từ 2,3 giây trở lên, tức dưới 0,5 lần/giây, phần tử nào chớp riêng phần tử đó; nét đứt chỉ chạy dọc viền):
- Chấm nhịp có 3 sóng đĩa mờ lan ra lệch nhau 1 giây; chấm chạy (`mover`) có sóng đi theo. Sóng nở theo cỡ chấm, tối đa khoảng 52 px.
- Chấm, ô, cột, cung và nét vẽ nhấp nhô sáng tối, lệch pha theo thứ tự để không cùng lúc đứng ở đỉnh. Cột thở mạnh hơn (co đến 78%). Chấm dữ liệu phồng lên 1,6 lần.
- Ô nền ánh màu nhấn lần lượt; nét đứt (số ước tính) chạy dọc viền; cung vòng tròn có quầng sáng; số trong hình mờ rồi sáng lại.
- Deck dựng bằng bản cũ (HTML đã có sẵn) được khung tự bổ sung các thứ trên lúc mở trang (đánh dấu `data-live`), không cần dựng lại.
- `gfx.py`: `pulse_dot`, `mover`, `donut`, `fig` sinh sẵn các phần tử mới.

**5. Phông nhúng trong deck, mở được khi không có mạng.**
Deck không còn gọi `fonts.googleapis.com`. Phông Be Vietnam Pro và JetBrains Mono (giấy phép SIL OFL 1.1, dùng thương mại được) nằm trong `assets/fonts/`; `deck_kit.build` nhúng base64 woff2, chỉ bộ ký tự Latin và tiếng Việt. Thêm khoảng 270 KB mỗi deck.
`validate_deck.py` báo lỗi nếu deck còn tải gì từ mạng; `screenshot_check.py` báo lỗi nếu khi mở deck có bất kỳ yêu cầu mạng ra ngoài.

**Cần biết khi nâng từ v3.1**
- `validate_deck.py` kiểm khung mới (thiếu `@keyframes glow`, `data-live`, `.ring-wave.rw2`, hoặc còn Google Fonts thì KHÔNG ĐẠT). Deck dựng bằng khung v3.1 phải dựng lại (hoặc thay phần khung bằng `deck-shell.html` mới và chạy `deck_kit.build`).
- `screenshot_check.py` chạy khoảng 2 phút cho deck 20 slide (4 tổ hợp chạy song song, mỗi tổ hợp 1 trình duyệt riêng).
- Ảnh chụp đặt tên `<thiết bị>-<reduce|thuong>-<số slide>.png`.

## v3.1
Bản gốc, xem `README-goc-v3.1.md`.
