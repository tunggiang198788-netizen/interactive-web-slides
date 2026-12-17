# 11 kiến trúc theme (v3.12+) — mô tả đầy đủ
Dời từ `SKILL.md` ngày 07/12/2026 (v3.13), giữ nguyên ở v4.1 (màu ngữ nghĩa và bố cục đã chỉnh ở v4.0). Đọc khi cần tả theme cho người dùng chọn hoặc soát theme có dựng đúng không.
Code: `assets/themes/*.css`, bảng xem nhanh `assets/BANG_CHON_11_THEME.png`. Chắt lọc từ 3 repo GitHub `lewislulu/html-ppt-skill`,
`zarazhangrui/frontend-slides`, `bluedusk/html-slides`. Khác nhau cả bố cục khung, vị trí tiêu đề, thanh điều hướng, chuyển slide, nền Canvas động, chất liệu.
Người xem đổi live bằng nút `◈` / phím `P`, đảo Sáng/Tối bằng `◐` / phím `T`.

- `gbe-cam` *(mặc định gốc, auto)*: Stage giữa 1160px, lưới 40px, thanh pill dưới đáy.
- `split-keynote` *(sáng)*: **Chia đôi 40% / 60% full-height** — mảng navy đặc bên trái, dữ liệu sáng bên phải, chuyển cảnh trượt dọc curtain (v4.0: hỗ trợ `duo` 2 cột trên màn ≥ 1180px). Hợp Pitch Deck, Keynote lãnh đạo.
- `neural-cockpit` *(tối)*: **Buồng lái Dashboard + Canvas mạng Neural động** — Top Bar cố định + Sidebar mục lục trái luôn mở trên PC, thẻ kính mờ Bento. Hợp Báo cáo CEO, Command Center.
- `magazine-cover` *(sáng)*: **Tạp chí The Economist** — Double-rule masthead trên đỉnh, cột trái 150px số chương serif khổng lồ + đường kẻ dọc, tiêu đề serif. Hợp Chiến lược năm, Báo cáo tài chính.
- `arch-whitepaper` *(sáng)*: **Bản vẽ kỹ thuật CAD** — Khung viền 4 cạnh có tọa độ `A·B·C·D / 1·2·3` + **Title Block góc dưới phải**, chuyển cảnh quét kỹ thuật. Hợp Kiến trúc AI, Quy trình hệ thống.
- `cyber-terminal` *(tối)*: **Cửa sổ Terminal OS + nền Matrix Data Stream** — Title bar `● ● ●`, dấu nhắc `> `, scanline mảnh & Status Bar full-width dưới đáy. Hợp Báo cáo AI Ops, Log hiệu suất.
- `sketch-board` *(sáng)*: **Bảng vẽ tay Whiteboard / Excalidraw** — Nền chấm bi sổ tay, viền thẻ vẽ tay bất đối xứng, thẻ KPI giấy note nghiêng, gạch chân bút dạ. Hợp Workshop, Brainstorm, Đào tạo.
- `risk-audit` *(sáng)*: **Kiểm toán Rủi ro kiểu Swiss Poster** — Thanh tiến độ **chạy dọc mép trái**, dải cảnh báo chéo trên đỉnh, **số slide 135px khổng lồ** góc trên phải, callout đảo đen-trắng. Hợp Audit, Phán quyết tài chính.
- `zine-brutal` *(sáng)*: **Tờ bài Zine Neo-Brutalism nổi khối** — Nền vàng chấm bi đậm, cả slide nằm trong **1 tấm thẻ viền đen 3px bóng cứng 10px**, **2 nút vuông lật bài 2 bên**, chuyển cảnh nghiêng lật flashcard. Hợp Gen Z, Marketing, TikTok.
- `luxury-atelier` *(tối)*: **Tạp chí High-Ticket sang trọng** — Khung viền kép vàng champagne 4 cạnh + bụi vàng bay chậm + **tiêu đề căn giữa đối xứng tuyệt đối**. Hợp Mỹ phẩm, Nha khoa, Thẩm mỹ, VIP.
- `story-timeline` *(sáng)*: **Hành trình Kể chuyện có Stepper trên đỉnh** — Thanh mốc `01—02—03—04—05` bấm nhảy ngay trên đỉnh (tự cuộn mượt theo slide hiện tại) + **nền chuyển sắc dịu theo từng slide** + nút mũi tên 2 mép. Hợp Lộ trình 90 ngày, Storytelling.
