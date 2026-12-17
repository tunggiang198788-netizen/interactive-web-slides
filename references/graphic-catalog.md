# Danh mục hình (tra khi chọn hình cho slide)

Mọi hình nằm trong `fig(inner, h, cap)`: khung vẽ rộng 440, cao `h`, `cap` là chú thích nguồn dưới hình. Tham số `d` là độ trễ tính bằng giây.

| Nội dung có dạng | Dùng | Ví dụ trong `examples/genz_deck_content.py` |
|---|---|---|
| So sánh 2–5 hạng mục, có thể âm | `vbars(items, mx, neg)` | "Giả thuyết 7", "Gia dụng" |
| Hai mốc thời gian, hai chỉ số | biểu đồ dốc tự vẽ bằng `path` + `ct` | "Kết luận: kinh tế hai tốc độ" |
| Một tỷ lệ % | `donut` hoặc `mini_donut` trong thẻ | "Giả thuyết 1–3", "Điểm Việt Nam khác" |
| Tổng tách thành các phần trừ dần | thác nước (vòng lặp `rect` + `path`) | "P&L một đơn 349k" |
| Dải giá, khoảng | `ranges(items, axmax, ticks)` | "Mỹ phẩm", "Mẹ & bé" |
| Trước và sau, các phần cộng thành tổng | thanh xếp chồng `gx` | "Ngân sách tùy chọn co nhanh" |
| Dòng chảy A sang B | `path(..., 'dash-flow')` + `mover` + `ico` | "GMV = sản lượng × giá" |
| Vòng lặp, quay lại | đường khép kín + `mover` | "Zalo và micro-affiliate" |
| Mạng lưới, nhiều người quanh một tâm | nút tròn quanh tâm + `mover` | "Zalo và micro-affiliate" |
| Hai trục đánh giá | ma trận 2x2 + bong bóng `pulse` | "Vùng xám quảng cáo" |
| Số lượng lớn, một phần rời đi | lưới chấm | "Hớt khách shop rời sàn" |
| Bậc thang, cấp độ | cột `gy` cao dần | "Thang SKU 3 bậc" |
| Ngưỡng trên một trục | vùng màu + vạch mốc | "4 luật giá" |
| Kịch bản rẽ nhánh | các `path` tỏa từ một điểm | "Kịch bản A, B, C", trang mở đầu |
| Kế hoạch theo ngày | thanh tiến độ `gx` | "Lộ trình 90 ngày" |
| Nhiều nguồn gộp về một | đường cong hội tụ | "Đối chiếu 5 nguồn" |
| Đầu vào, xử lý, đầu ra | hộp + `dash-flow` + bánh răng `spin` | "Giai đoạn 0" |
| Chỉ báo có ngưỡng tốt và xấu | `zrow` (thang 3 vùng, chấm trượt) | "6 chỉ báo hằng tháng" |
| So sánh cơ sở và khi xấu đi | `dbars_svg(rows)` (thanh hai chiều quanh 0) | "Stress test 5 loại SKU" |
| Xếp hạng nhiều mục, nhãn dài | `hbars(rows, mx)` | deck Be Media: "16 bài học", "5 phiên" |
| Các bước có thứ tự, không có số | `flow_steps(labels)` | "5 quyết định" |
| Danh sách không có số | `tiles` có icon | "5 quyết định", "Skincare trẻ em" |
| Đường dẫn, lệnh cần gõ, tên file (trong chữ HTML, không trong SVG) | `path_text(s)`, `cmd_text(s)`; thêm `block=True` để đứng riêng 1 dòng | deck hướng dẫn 16/11: slide "Chỗ cất" |

## Chuyển động lặp bắt buộc (mỗi slide ít nhất 1)
- `pulse_dot(x, y, r, lớp_màu, trễ, wave=None)`: chấm nhịp đập + 2 vòng sonar viền mảnh (v4.0, không còn đĩa đặc che chữ). `wave` = màu riêng cho sóng, nên khác màu nhãn số đứng gần. Đặt chấm cạnh số, không đặt giữa chữ số
- `mover(path, dur, begin, r, cls)`: chấm sao chổi chạy dọc đường kèm quầng sáng nhẹ `mv-halo` (v4.0)
- vòng quỹ đạo tự có trong `donut(...)`; lớp `dash-flow`, `blink`, `spin`
- `sweep` (tự có trong `fig`) chỉ là nền phản chiếu kính lướt chậm (5,6 giây), không tính

## Lớp hiện dần (chỉ chạy bên trong `fig`)
- `gy` mọc dọc, `gy neg` mọc xuống; `gx` mọc ngang
- `draw` vẽ nét (dùng với `path(...)`), `arc` vẽ vòng cung
- `pop` bật ra, `fade` hiện dần
- chạy liên tục: `dash-flow`, `pulse`, `blink` (chu kỳ 2,4 giây), `spin`, và `mover(path, dur, begin)`
- v4.0: cột `gy`, thanh `gx` thở tối đa 1,5% (`scale(0.985)`), giữ nguyên tỷ lệ số; không làm mờ chữ số (`glowT`) hay phình nét vẽ (`drawpulse`)
- v3.3+: chữ đặt thẳng trong `svg` (hàm `tx`, `ct`) được khung tự đưa lên TRÊN chấm, sóng, chấm chạy. Chữ trong nhóm `<g>` thì không, nên đừng đặt nhãn số trong `<g>`

## Lớp màu
- tô: `sf-accent`, `sf-muted`, `sf-danger`, `sf-ok`, `sf-ghost`, các bản nhạt `sf-*-soft`
- nét: `ss-accent`, `ss-muted`, `ss-danger`, `ss-ok`, `ss-line`; độ dày `sw2`–`sw5`
- chữ: `t-mut`, `t-dim`, `t-acc`, `t-dan`, `t-ok`, `t-on` (chữ trắng trên nền màu)

Quy ước: cam là điểm nhấn, xanh là tốt hoặc giữ, đỏ là xấu hoặc bỏ, xám là nền so sánh. Một hình dùng tối đa 3 màu.

## Icon có sẵn (`ico` trong SVG, `hico` trong HTML)
chart, target, tag, shield, chat, store, phone, home, user, users, factory, brief, drop, sun, spot, spray, pill, bottle, pot, doc, gear, coin, box, alert, up, qr, search, scale

## Đường dẫn, lệnh (v3.3)
`path_text(r'E:\CLAUDE CODE\_out\bao-cao.md')` trả về `<code class="mono-path">`: chữ đơn cách, nền nhạt, giữ nguyên `\`, `_`, `"`, tự đổi `&` `<` `>`, ngắt dòng ở bất kỳ ký tự nào nên điện thoại không phải vuốt ngang. Truyền chữ thô (đừng tự đổi `&` thành `&amp;`). `cmd_text('tao-video-ban-hang')` giống vậy nhưng tô màu nhấn. Trong SVG không có ngắt dòng: đường dẫn dài để ở phần chữ HTML (thẻ, danh sách), không vẽ trong hình.
