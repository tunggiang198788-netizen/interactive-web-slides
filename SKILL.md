---
name: interactive-web-slides
description: 'Biến file Markdown, PDF, DOCX, TXT hoặc một trang web thành deck slide HTML một file, có hình và biểu đồ SVG chuyển động trên mọi slide, giao diện sáng và tối, dàn ý, điều hướng bằng địa chỉ từng slide, chạy tốt trên điện thoại. Dùng khi người dùng nói "dựng web bằng code", "tạo web bằng code", "tạo web code", "làm slide HTML", "slide dạng code", "web slide", "biến tài liệu này thành trang trình chiếu", "tóm tắt báo cáo thành deck", hoặc gửi file .md, .pdf, link web kèm yêu cầu trình bày. Có nhánh con "web to web code": giữ nguyên một trang web có sẵn, chỉ chia các phần thành trang con và thêm chuyển động, khi người dùng nói "web to web code", "thêm hiệu ứng cho trang có sẵn", "chia trang này thành trang con", "giữ y trang cũ mà thêm chuyển động". Convert Markdown, PDF or a web page into a self-contained animated HTML slide deck.'
---
# Interactive Web Slides (v4.1)

Dựng deck bằng Python: script nội dung gọi hàm trong `scripts/deck_kit.py` và `scripts/gfx.py`, ghép vào `assets/deck-shell.html`, ra một file HTML duy nhất (không gọi mạng, nhúng sẵn phông và 11 theme). Lịch sử bản ở `CHANGELOG.md`.

## Theme (`build(out, title, theme='...')`)
Chọn theo tính chất bài (người xem đổi live `◈`/`P`, sáng tối `◐`/`T`). Mô tả đủ: `references/themes.md`.
`gbe-cam` (auto, mặc định) · `split-keynote` (sáng, pitch, keynote lãnh đạo) · `neural-cockpit` (tối, báo cáo CEO, command center) · `magazine-cover` (sáng, chiến lược năm, báo cáo tài chính) · `arch-whitepaper` (sáng, kiến trúc AI, quy trình hệ thống) · `cyber-terminal` (tối, AI Ops, log hiệu suất) · `sketch-board` (sáng, workshop, đào tạo) · `risk-audit` (sáng, audit, phán quyết tài chính) · `zine-brutal` (sáng, Gen Z, marketing, TikTok) · `luxury-atelier` (tối, mỹ phẩm, nha khoa, thẩm mỹ, VIP) · `story-timeline` (sáng, lộ trình 90 ngày, kể chuyện).

## Nhánh con: web to web code
Người dùng muốn GIỮ NGUYÊN trang có sẵn, chỉ thêm trang con và chuyển động ("thêm hiệu ứng cho trang này", "giữ y cũ", "web to web code") thì KHÔNG dựng deck mới: đọc `web-to-web/HUONG-DAN.md`, làm đúng 7 bước ở đó (khảo sát → cấu hình + gửi hình mẫu chờ duyệt → chỉnh chữ → soát giao diện → gắn chuyển động → kiểm → giao). Chưa rõ giữ trang cũ hay dựng slide mới thì hỏi 1 câu trước khi làm. Phần dưới chỉ cho đường deck.

## Nhánh con: deck / web xong → video (Giang chốt 19/11/2026)
Khi người dùng nói "biến web thành video", "làm video từ web này", "giọng Giang đọc web này":
1. Tìm bản final TRONG MÁY trước (link gbeaihub thường có file gốc `*_webcode-khach.html` mới nhất trong `_out/` của dự án). KHÔNG dựng deck mới.
2. Dựng bằng **KIỂU 3** (mặc định): `E:/CLAUDE CODE/AGENT CLAUDE CODE YOUTUBE/scripts/slide-video/` (đọc `HUONG-DAN.md`). Lời đọc, duyệt lời, hồ sơ bài theo skill `tri-thuc` (bước 4–5).
3. Không dùng `PLUGIN-TRI-THUC/scripts/dung-video.mjs` (kiểu 1) trừ khi người dùng nói rõ "kiểu 1".

## Quy trình

### 1. Đọc hết nguồn (bắt buộc chạy script trích)
- `python3 scripts/extract_source.py <file_hoặc_url> <thư_mục_deck>/nguon/` rồi đọc `bao-cao.txt`, `text.txt`, mọi `data-*.json`. Không tự đọc HTML bằng regex thay script (trang dựng bằng JS đọc tĩnh từng ra 97 / 17.488 ký tự).
- Có `data-*.json` thì script nội dung đọc số thẳng từ JSON. `bao-cao.txt` báo "quá ít chữ" thì dừng, báo người dùng.
- Ghi mọi con số kèm đơn vị, kỳ, nguồn. Không bịa số; số tự tính ghi "tự tính" ngay trên slide.
- Nguồn rối hoặc thiếu logic thì đưa dàn slide cho người dùng duyệt trước, kèm phương án mặc định.

### 2. Chia slide: một ý một slide
- Nhóm theo phần `00 · MỞ ĐẦU`, `01 · ...`. Slide 1 mở đầu (`cover=True`), slide 2 kết luận chính có số, slide cuối là việc tiếp theo.
- **Trang mở đầu nói giá trị (Giang chê 05/12/2026)**: tiêu đề là kết quả cụ thể người đọc nhận được, không câu kêu mà rỗng; dòng dưới 3 ý **Bài toán** · **Bài này giải** · **Đọc để biết**. Tên bài, tác giả, ngày chỉ ở dòng nguồn nhỏ; không đặt "22 slide" vào chỗ chính.
- Tiêu đề slide là kết luận, có số nếu có ("Phí sàn cộng ads ăn 44% doanh thu thuần"), không phải tên chủ đề.
- Tối đa 3 cột, 5 gạch đầu dòng mỗi thẻ. Chữ dài thì tách slide. Trên 40 slide thì tách 2 deck theo phần.

### 3. Hình và chuyển động (chuẩn v4.1)
Mọi slide (kể cả mở đầu, danh sách): ≥ 1 hình SVG trong `fig(...)`, ≥ 1 chuyển động lặp gắn số liệu, ≥ 3 phần tử hiện dần. `validate_deck.py` chặn khung cũ (`fill-opacity: .55`, thiếu `mv-halo`); `screenshot_check.py` đo chuyển động tinh tế (`v > 8`, ngưỡng `MIN_LOOP_PCT = 0,25%`).
- Hàm có sẵn chuyển động lặp: `vbars`, `hbars` (tự chừa lề phải theo nhãn dài nhất), `dbars_svg`, `ranges`, `donut`, `mini_donut`, `mini_vb`, `flow_steps` (tự nới rộng 520–600 và co cỡ chữ chống đè tiếng Việt). Hình tự vẽ phải thêm `pulse_dot(x, y)` (2 vòng sonar rỗng mảnh, đặt CẠNH chữ số, `wave=` khác màu chữ) hoặc `mover(path)` (chấm sao chổi `mv-halo` chạy dọc đường, không chạy xuyên qua hộp chữ).
- Chuyển động tinh tế: không nhấp nháy mờ chữ số (`text.count`/`text.mono`), không phình nét vẽ, cột/thanh thở ≤ 1,5%, vòng tròn có chữ giữ đều cỡ. Nhịp hiện 3 tầng xác định: Header → Khối chính → Mục con & Mộc.
- Danh sách không có số dùng `flow_steps(...)` hoặc sơ đồ luồng. Chọn loại hình theo `references/graphic-catalog.md`.
- Không tự viết animation hay co giãn cột riêng: dựa vào lớp `gy`, `gx`, `pop`, `fade`, `draw`, `arc` trong `fig(...)` (để ↻ chạy lại). Nét đứt chạy dùng `path(..., "... dash-flow")` của gfx.
- Vị trí, chiều cao, nhãn số tính từ đúng số nguồn. Không vẽ hình trang trí mang số sai tỷ lệ.

### 3b. Luật chọn hình (chấm mù 17/11)
1. **Một hình một đơn vị**: cột / thanh cùng trục phải cùng đơn vị; khác đơn vị thì tách hình hoặc dùng `kpis`, `tiles`.
2. **Số phần tử bằng số mục thật**: "8 tham số" vẽ 8 ô, "11 bước" vẽ 11 chấm.
3. **Không một khuôn**: một kiểu hình tối đa ~1/3 deck, không quá 3 slide liền cùng kiểu. `flow_steps` chỉ cho danh sách CÓ THỨ TỰ; ngang hàng dùng ô, cây, nhánh.
4. **Dùng hết khung**: slide ít chữ cho hình cao hơn (`h=`) hoặc xếp `duo`; không để nửa dưới trống ở màn rộng.
5. **Chữ nằm trong thẻ**: câu giải thích đặt trong `card(...)` hoặc `note(...)`, không để chữ trần sau hình.
6. **Giữ đủ nguồn**: mọi con số và ~90% ý lên slide; phần bỏ kê trong báo cáo giao. PDF có ảnh chụp bảng số thì mở ảnh đọc thêm số, ghi nguồn ảnh.
7. **Nhãn không chồng**: chấm, sóng, đường nối không đè chữ; nhãn dài trong SVG tách dòng bằng `|` (`vbars`, `hbars`, `flow_steps`).
8. **Lưu đồ là nhân vật chính (Giang chê 16/12)**: sơ đồ luồng, cây, kiến trúc dùng `duo(hình, chữ, 'duo-fig')` (hình ~64% ngang, chữ bên phải tự thu nhỏ) hoặc hình một hàng riêng; cột chữ cạnh lưu đồ ≤ 4 gạch. `duo-wide` chỉ cho hình NHỎ cạnh thẻ chữ dài.

### 4. Viết script nội dung
- Chép `examples/genz_deck_content.py` làm mẫu (33 slide, đủ loại hình). Script đặt cạnh file ra, mở đầu `from deck_kit import *`.
- Mỗi slide: `slide(sec, short, cat, h, sub, body)` (`sec`, `short`: tên phần, tên slide ở dàn ý; `cat` nhãn nhỏ; `h` tiêu đề); `body` ghép từ `duo`, `grid`, `card`, `fig`, `shot` (ảnh chụp thật nhúng base64 có khung và chú thích chuẩn), `kpis`, `note`, `numlist`, `tiles` (hỗ trợ 2, 3, 4 cột), `groups`.
- Số chạy đếm: `cnt(...)` trong HTML, `ct(...)` trong SVG (tự định dạng dấu chấm hàng nghìn Việt Nam `6.000`, `86,79`). Dấu mộc: `card(..., stamp=('success'|'danger'|'warn', 'chữ'))`.
- Kết thúc `build(duong_dan_ra, tieu_de, theme=...)`. Dòng "Cảnh báo:" lúc dựng (hình lặp nhiều slide, slide > 650 ký tự chưa `compact`) phải đọc và sửa trước khi giao.
- `&`, `<`, `>` trong chữ viết `&amp;`, `&lt;`, `&gt;`. Đường dẫn, lệnh, tên file: `path_text(r'E:\...')`, `cmd_text('lenh')` (ngắt dòng sạch theo ranh giới từ tiếng Việt); không tự viết `<code style=...>`, không vẽ đường dẫn dài trong SVG.
- Trang mở đầu tự ghim `deck_kit.COPYRIGHT`; đổi bằng `copyright='...'`, deck nội bộ tắt bằng `copyright=False`.
- Slide nhiều chữ hoặc có ảnh chụp thật kèm thẻ: bọc thân bằng `compact(...)` và đặt `max_h=` cho `shot(...)`, không nhét ảnh + biểu đồ cao chồng nhau trong một cột `duo`.

### 5. Kiểm (chỉ khi Giang bảo kiểm; không chạy thì báo "chưa kiểm")
1. `python scripts/validate_deck.py <file.html>` và `python scripts/screenshot_check.py <file.html> <thư_mục_ảnh>` (~2 phút). Cả 2 phải in ĐẠT; chi tiết lỗi, biến môi trường đọc đầu mỗi script.
2. Mở ảnh xem bằng mắt: slide tràn dọc, slide % chuyển động thấp nhất, slide có ảnh chụp thật / `flow_steps` / tự vẽ, và 3 slide bất kỳ. Chụp thêm 1966x1000 (màn rộng của Giang), 1123x560 và điện thoại 390px sau khi hiện dần xong (≥ 3 giây): không để nửa dưới trống, không đè chữ, không cắt dấu mộc.
3. Đối chiếu ngẫu nhiên 10 con số trên slide với nguồn.
Chưa qua cả 3 bước thì chưa báo "đã kiểm đạt"; sửa xong chạy lại cả 2 script.

### 6. Đặt tên và giao
- Tên file: `[TenFile]_v1_[MMYYYY].html`. Sửa lại thì tăng `v2`, `v3`, không ghi đè.
- Báo: đường dẫn file, số slide, chỗ là giả định, phần nguồn không đưa lên slide.

### 7. Đăng lên web (chỉ khi có cấu hình)
- Chỉ đăng khi thư mục dự án có `publish.config.json`; không có thì dừng ở bước 6, nói rõ chưa đăng.
- Mặc định nháp (`"mode": "draft"`): đưa lên link xem trước để chủ dự án duyệt. Công khai chỉ khi cấu hình `"mode": "auto"` hoặc chủ dự án ra lệnh cho đúng deck đó.
- Không in hay ghi key, mật khẩu. Đăng xong mở link xác nhận trang chạy rồi mới báo.

## Luật nội dung
- Tiếng Việt, câu ngắn, số cụ thể. Không emoji làm biểu tượng, dùng icon trong `gfx.ICONS`.
- **Deck cho chủ doanh nghiệp, CEO non-tech (Giang chê 30/11, 05/12/2026)**: viết như thông điệp chuyên nghiệp, không lủng củng; giữ thuật ngữ cốt lõi (agent, token, prompt…) kèm giải nghĩa, từ kỹ thuật vặt viết lời thường; số so sánh phải có mốc (đời trước, năm trước), không để % trơ trọi.
- **Deck giới thiệu công cụ / skill (Giang nhắc 25/11/2026)**: mở bằng giá trị (làm được gì, tiết kiệm bao nhiêu), mỗi tính năng có ví dụ dùng thật và ảnh chụp màn hình thật (`shot(...)`) bên cạnh hình SVG.
- Deck phát ra ngoài: trang mở đầu có `© 2026 Agent Video Gbe AI Hub`; không lộ doanh thu thật hay tên doanh nghiệp ("doanh nghiệp bán lẻ 50 tỷ/năm"); không còn chữ "bản thử", "demo", "nháp" (Giang 19/11: "tao muốn như 1 trang giới thiệu sản phẩm hoàn chỉnh").
- Mỹ phẩm, thực phẩm chức năng: không viết công dụng phòng hay chữa bệnh, không câu dọa người mua.
- Script và deck không gọi Claude API, không tải gì từ mạng (phông Be Vietnam Pro, JetBrains Mono, SIL OFL 1.1, được `build` nhúng sẵn).

## Lỗi hay gặp (cách sửa)
- **Trượt ngưỡng chuyển động (< 0,25%)**: xem bảng % của `screenshot_check.py`, thêm `pulse_dot` / `mover`; hình chỉ có cột thì thêm `mover` dọc trục đáy. Không tăng tốc chớp.
- **Chấm, sóng che số**: đặt chấm ở góc / mép cạnh số; nhãn số là `tx` / `ct` đặt thẳng trong hình (không bọc `<g>`) để khung đưa lên trên.
- **Tràn dọc trên máy tính**: tách slide hoặc `compact(...)`; không xếp ảnh chụp `shot(...)` chồng lên biểu đồ trong cùng 1 cột `duo`; 1 hình nhỏ cạnh 4 thẻ chữ dài thì `duo(a, b, 'duo-wide')`; lưu đồ to thì `'duo-fig'`.
- **Nhãn SVG tràn khung**: `hbars` tự chừa lề theo nhãn giá trị dài nhất (có thể truyền `valw=`); hình tự vẽ thì xuống 2 dòng hoặc neo `text-anchor="end"`.
- **Lệch trái trên điện thoại**: không đặt chiều rộng px cố định, dùng `duo`, `grid`, `tiles`.
- **Màu chết ở sáng / tối**: chỉ dùng lớp màu có sẵn (`sf-accent`, `ss-ok`, `t-dan`...); tránh dùng `sf-*-soft` không viền cho ô nhỏ trên nền sáng.
- **PowerShell hỏng đường dẫn**: không để `\` cuối đường dẫn sát `"` (`"...\nguon\"` thành ký tự thoát).
