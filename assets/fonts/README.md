# Phông nhúng trong deck (v3.2)

Deck không tải phông từ mạng. `scripts/deck_kit.py` đọc các file `.woff2` trong thư mục này, đổi sang base64 và nhúng thẳng vào deck lúc dựng. Chỉ có bộ ký tự Latin và tiếng Việt (bỏ Latin mở rộng khác, Cyrillic, Hy Lạp) nên deck nặng thêm khoảng 270 KB.

| Phông | Dùng cho | Độ đậm | File | Giấy phép |
|---|---|---|---|---|
| Be Vietnam Pro | chữ thường, tiêu đề | 400, 500, 600, 700, 800 | `BeVietnamPro-<độ đậm>-latin.woff2`, `BeVietnamPro-<độ đậm>-vietnamese.woff2` | SIL Open Font License 1.1 (OFL) |
| JetBrains Mono | số, nhãn kiểu máy | 500 đến 800 (1 file chung) | `JetBrainsMono-500-latin.woff2`, `JetBrainsMono-500-vietnamese.woff2` | SIL Open Font License 1.1 (OFL) |

- Be Vietnam Pro: bản quyền The Be Vietnam Pro Project Authors, https://github.com/bettergui/BeVietnamPro
- JetBrains Mono: bản quyền The JetBrains Mono Project Authors, https://github.com/JetBrains/JetBrainsMono
- Giấy phép OFL 1.1 cho phép dùng thương mại và nhúng vào tài liệu, kể cả deck gửi khách. Không được bán riêng file phông. Nếu chia sẻ lại file phông thì phải kèm nội dung giấy phép: https://openfontlicense.org
- Nguồn tải: Google Fonts (cùng bản mà deck cũ vẫn gọi qua mạng), lấy ngày 2026-11-15.
- `fonts.json` là bảng khai báo (tên phông, độ đậm, bộ ký tự, dải mã `unicode-range`, tên file). Muốn đổi phông thì thay file `.woff2` và sửa bảng này, đừng sửa `deck_kit.py`.
