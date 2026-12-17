# Ca phá hồi quy (V4)

Trang nhỏ, tự đủ, dùng để thử lại sau mỗi lần sửa lõi / lệnh dựng / máy kiểm. Gốc từ bản thẩm định V3 của Codex (`mau-v2`, `mau`).
Mỗi ca: `<ca>.html` + `<ca>.config.json` cùng tên (ca chỉ có config thì dùng với `crlf.html`).
Dựng: `python ../../scripts/dung_trang_con.py <ca>.html <ra>_nhap.html --cau-hinh <ca>.config.json --ghi-de` (chạy trong thư mục này).
Ra file thử ở thư mục khác (vd `_out`), không để bản dựng, log, ảnh lẫn vào đây.

| ca | phải ra gì |
|---|---|
| `crlf` | Dựng mã 0; trang có 15 dòng CRLF; gỡ 4 khối chèn ra lại đúng từng byte trang gốc |
| `id-trung` | Dựng mã 2, dừng trước khi ghi (id trang con xuất hiện 2 lần) |
| `long-nhau` | Dựng mã 0, không trắng trang; mở trang `b` vẫn thấy tiêu đề "Một" của phần cha `a` (giới hạn đã ghi: phần lồng nhau) |
| `nonce` | Dựng mã 0; lớp mượn đúng nonce của trang, thẻ meta không đổi; lớp chạy |
| `hash-loi` | Dựng mã 0; bấm link `#%ZZ` không ra lỗi JS |
| `tai-muon` | Dựng mã 0; phần `c` vẽ muộn vẫn có đủ 3 trang a / b / c sau 3 giây |
| `day-ghim` | Dựng mã 0; ở 390×780 nút nổi không đè thanh cố định đáy 90px (lõi tự nâng) |
| `csp-dao-thu-tu` | Không có `--them-hash-csp`: dựng mã 2 với lời tiếng Việt; có cờ: mã 0, chỉ thêm mã băm vào bản dựng |
| `csp-hai-meta` | (V4) Dựng mã 2: trang có 2 thẻ meta CSP, không dựng ra bản có lớp bị chặn |
| `csp-lap-directive` | (V4) Dựng mã 2: `script-src` khai 2 lần (trình duyệt chỉ dùng lần đầu) |
| `kem-sai-kieu.config.json` | (V4) Mọi lệnh đọc cấu hình: mã 2, lời tiếng Việt, KHÔNG traceback (`kem: 42`) |
| `selector-sai.config.json` | (V4) Mã 2: bộ chọn `[` sai cú pháp |
| `qua-gio.config.json` | (V4) Mã 2: `cho_tai_ms: 999999` vượt giới hạn 20000 |
| `doi-khoa.config.json` | Mã 2: hai trang cùng id |
| `v2-schema-lech.config.json` | Mã 2: sai kiểu (`chon: 42`, `cho_tai_ms` âm, `nen_quang: "yes"`), báo đủ từng chỗ |
| `tai-lieu-h2.html` + `tai-lieu-h2.config.json` | Trang tài liệu 6 h2, không có section. `khao_sat.py`: mã 1, ghi `trang-con.config.h2.nhap.json` và in lệnh `nhom_h2.py`. `nhom_h2.py` ra cấu hình có kem (giống `tai-lieu-h2.kem.config.json`), mã 0. Dựng với `--chinh-chu tai-lieu-h2.chinh-chu.css`: 7 trang (bìa `#mo-dau` + 6 h2), mỗi trang hiện 1 h2 có ray, bìa không thẻ vẫn hiện dần; máy kiểm đếm đủ 1 bảng và 2 SVG nằm trong kem |
| `h2-id-trung.html` | `nhom_h2.py` với `tai-lieu-h2.config.json`: mã 2, lời "id h2 duy nhất" |
| `chu-tran.html` | `nhom_h2.py` với `tai-lieu-h2.config.json`: mã 2, lời "Có chữ trần giữa h2" (không tự giấu nội dung) |
