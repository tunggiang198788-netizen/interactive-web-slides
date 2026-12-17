# Giao kèo giữa lõi hiệu ứng, lệnh dựng và bộ kiểm (web-to-web, V4)

Mọi script trong `scripts/` và lõi `lop/fx.js` cùng đọc MỘT file `trang-con.config.json`. Khuôn máy đọc: `cau-hinh.schema.json`.
Ví dụ đủ trường: `vi-du/trang-thu-nho/trang-con.config.json`.

## 1. Các trường cấu hình

| Trường | Bắt buộc | Nghĩa |
|---|---|---|
| `ten` | có | tên trang, chỉ để in |
| `phan.chon` | có | bộ chọn CSS của MỌI phần sẽ thành trang con (vd `#main > section`) |
| `phan.dem_day` | không | bộ chọn khối nhận thêm 120px đệm đáy để nút nổi không che cuối trang; mặc định `body`. V4: cộng thêm chiều cao thanh cố định đáy (biến `--fx-day` do lõi đo) |
| `phan.vua_man` | không | (V4) `true` (mọi phần) hoặc danh sách id (chỉ các phần cao bằng màn, vd `["cac-buoc"]`; V4.1) = phần đang mở co vào vùng nhìn thấy: `min-height` = từ mép trên phần tới trên nút nổi (đã trừ thanh ghim trên, thanh cố định đáy), `height: auto`. Dùng cho phần cao 100vh; khảo sát tự bật khi thấy phần ≥ 95% chiều cao màn và chỉ liệt kê đúng các phần đó (bật cho phần ngắn làm khoảng trống phình to) |
| `trang[]` | có, ≥ 2 | thứ tự trang con. Mỗi mục: `id` (id phần tử) HOẶC `chon` (bộ chọn 1 phần tử), `ten` (tên hiện ở nút), `nhan` (dòng nhỏ: "Phần 1 / 4", "Mở đầu"), `kem[]` (tuỳ chọn: bộ chọn các khối nằm NGOÀI phần nhưng chỉ hiện cùng trang này, vd khối kết luận đứng sau phần cuối; lõi gắn lớp `fx-cur-kem`). V4: `phan.chon` được phép khớp chính các thẻ h2 (trang tài liệu); nội dung của từng h2 nằm trong `kem` do `nhom_h2.py` sinh |
| `bia` | không | trang bìa: `chon` (khối đầu trang; được phép khớp NHIỀU khối, vd `main > .hero, main > section:not([id])`), `ten`, `nhan`, `an_kem[]` (các khối phải ẩn khi đang ở bìa), `can_giua` (bool, chỉ dùng khi bìa là 1 khối; khảo sát tự đặt `true` + `tru_cao` = cao thanh ghim + 100 khi bìa là 1 khối ngoài phần, để bìa nằm giữa màn thay vì nhảy lên đầu), `tru_cao` (px trừ khỏi chiều cao màn hình khi căn giữa) |
| `thanh_muc.lien_ket` | không | bộ chọn các liên kết mục lục của trang gốc (`a[href="#id"]`); lõi tô mục đang mở bằng lớp `fx-active` |
| `ghim_tren` | không | thanh ghim trên đầu của trang gốc (bộ kiểm đo nút nổi không đè lên nó) |
| `the` | không | bộ chọn "thẻ" (khối có viền / nền). Rỗng thì lõi tự dò |
| `dau_phan` | không | bộ chọn khối tiêu đề bên trong mỗi phần; rỗng = phần tử con đầu tiên |
| `o_so_phan` | không | ô số thứ tự trong tiêu đề phần (toả sáng nhẹ) |
| `so_lon.chon`, `so_lon.co_toi_thieu` | không | chỗ có số lớn cho chạy đếm; rỗng thì tự dò phần tử lá có số, cỡ chữ ≥ `co_toi_thieu` (mặc định 19) |
| `so_lon.dem` | không | (V3) `false` = không chạy đếm từ 0. Dùng cho trang bán hàng: giá hiện "0 đ" giữa chừng là sai |
| `cham_nhip` | không | (V3) `false` = không đặt chấm nhịp ở góc thẻ. Chỉ nên bật cho trang bảng số |
| `bang.chon`, `bang.khung`, `bang.khong_gay_nhan` | không | bảng số, khung cuộn ngang của bảng, có ép nhãn ngắn không gãy dòng không |
| `go_emoji` | không | gỡ emoji làm biểu tượng (mặc định false) |
| `bieu_do.ve_lai` | không | vẽ lại biểu đồ khi vào trang (ECharts, Chart.js, nét SVG) |
| `bieu_do.co_chu_toi_thieu`, `doi_chu{}`, `hien_du_ten_truc`, `le_trai_tu_dong` | không | chỉnh biểu đồ ECharts: cỡ chữ tối thiểu, đổi nhãn thô, hiện đủ tên trục dọc, tự lấy lề trái |
| `mau.nhan`, `mau.phu`, `mau.nen_noi`, `mau.chu`, `mau.vien` | không | màu nhấn, màu phụ, nền / chữ / viền của thanh nút nổi (nhận cả `var(--x, #fff)`) |
| `nen_quang` | không | 2 quầng màu trôi chậm ở nền (mặc định true). Khảo sát V4 đặt `false` cho trang bán hàng |
| `tuong_tac_goc[]` | không | các thao tác của trang gốc phải còn chạy sau khi gắn lớp. Mỗi mục: `ten`, `mo_trang` (id trang mở trước, tuỳ chọn), `bam` (bộ chọn để bấm), `cho_ms`, `mong.trang_dang_mo` (id), `mong.co` (bộ chọn phải tồn tại) |
| `cho_tai_ms` | không | chờ trang gốc tự vẽ xong (mặc định 3000, tối đa 20000) |

Bộ chọn không được chứa `{ } < ;`; V4 kiểm thêm ngoặc `[ ] ( )` và nháy phải đóng đủ. Cấu hình sai kiểu (vd `kem: 42`) báo lỗi tiếng Việt, mã 2, không traceback. Chữ thô cho phép đổi (để bộ kiểm chuẩn hoá khi so chữ): emoji khi `go_emoji`, và các cặp trong `bieu_do.doi_chu`.

## 2. Những gì lệnh dựng chèn vào bản sao (ngay trước `</body>`, đúng thứ tự)

```
<style id="fx-css">      lõi lop/fx.css + khối luật sinh từ bộ chọn trong cấu hình
<style id="fx-chinh-chu"> nội dung chinh-chu.css (có thể rỗng)
<script id="fx-cfg" type="application/json">  cấu hình
<script id="fx-js">      lõi lop/fx.js
```
Gỡ 4 khối này là về y trang gốc. Trang gốc không bị sửa byte nào khác.
Trang gốc có thẻ `<meta http-equiv="Content-Security-Policy">` dùng nonce: lệnh dựng gắn đúng nonce đó vào thẻ `style` / `script` chèn thêm
(không thì trình duyệt chặn im lặng, trang trông y gốc). CSP theo mã băm: lệnh dựng dừng, trừ khi chạy với `--them-hash-csp` (V3):
khi đó lệnh dựng thêm mã băm sha256 của đúng các khối chèn vào thẻ meta CSP của BẢN DỰNG. Đây là ngoại lệ duy nhất bản dựng khác gốc ngoài 4 khối chèn;
file gốc không đổi. CSP gửi từ máy chủ (header HTTP) thì không xử lý được bằng cách này.
Lệnh dựng (V3) dừng khi một `trang[].id` xuất hiện hơn 1 lần trong trang gốc, và giữ nguyên ký tự xuống dòng (CRLF) của trang gốc.
Lệnh dựng (V4) dừng mã 2 khi trang có NHIỀU thẻ meta CSP, hoặc 1 chỉ thị `default-src` / `script-src(-elem)` / `style-src(-elem)` khai hơn 1 lần
(trình duyệt áp mọi thẻ và chỉ dùng chỉ thị đầu: dựng tiếp sẽ ra bản có lớp bị chặn). Trang dẫn tới tệp tương đối: in 1 dòng NHẮC.

Mọi khối nằm ngoài các phần (khối mở đầu, khối số chính, khối kết luận) phải được khai: vào `bia.chon`, vào `kem` của 1 trang, hoặc cố ý để hiện ở mọi trang
(thanh mục, chân trang). Khối không khai sẽ đẩy phần đang mở xuống dưới màn hình đầu và làm nút nổi che tiêu đề.

## 3. Dấu hiệu trên trang để bộ kiểm dựa vào

V4 thêm: `window.__fx.v = 4`; `fx-still` chỉ dừng chuyển động của lớp thêm (lớp `fx-*`, `#fx-*`), chuyển động riêng của trang gốc giữ nguyên;
khối đã có animation riêng không nhận `.fx-up`; phần là chính thẻ h2 thì h2 mang `.fx-head` + `.fx-rail` (thẻ `span`) và `.fx-up`;
`html.fx-vua` + biến `--fx-vua` khi bật `phan.vua_man`; biến `--fx-day` trên `<html>` = chiều cao chừa cho thanh cố định đáy;
gắn lại sau thao tác lọc thì số đếm từ số cũ sang số mới. Máy kiểm dùng phạm vi chung của 1 trang = chính trang + `kem`, tính cả chính root.

V3 thêm: `window.__fx.v = 3`; phần cha chứa phần đang mở (phần lồng nhau) mang lớp `fx-cur-anc` và không bị ẩn;
`#fx-ctl` tự đổi `bottom` / `left` (style nội tuyến) để né thanh cố định ở đáy và thanh bên cố định; liên kết `#x` trỏ vào giữa phần
giữ địa chỉ `#x` (không đổi thành id trang) và cuộn chừa thanh `ghim_tren`; lõi chờ ĐỦ mọi trang đã khai tối đa 5 giây trước khi chạy.

- `html.fx-on`: lớp đã chạy. `html.fx-first`: đang ở trang bìa. `html.fx-still`: đứng yên (lớp thêm không chuyển động, không chạy đếm, không vẽ lại biểu đồ; V4: chuyển động riêng của trang gốc vẫn chạy).
  Bật đứng yên từ ngoài: thêm lớp `fx-still` vào `<html>` TRƯỚC khi lõi chạy (Playwright: `add_init_script`).
- Phần đang mở: đúng 1 phần tử khớp `phan.chon` có lớp `fx-cur` (ở bìa thì không có phần tử nào).
- `window.__fx = { v: 4, pages: [{key, ten, nhan, cover}], cur(): số thứ tự trang, show(k): mở trang k, cfg }`. `key` = `id` của trang (bìa: `fx-bia`).
- Nút nổi `#fx-ctl` có `button[data-fx="prev|replay|next"]`, nhãn `#fx-ctl .fx-lab b` (dòng nhỏ) và `#fx-ctl .fx-lab span` (tên trang). Vạch tiến độ `#fx-prog i`.
- Phím → / PageDown: trang sau. ← / PageUp: trang trước. Địa chỉ đổi thành `#<id>` (bìa: không có `#`).
- Lớp hiệu ứng: `.fx-up` (hiện dần), `.fx-bar` (thanh mọc), `.fx-num` (số đang chạy đếm; đếm xong chữ trở về y nguyên văn gốc), `.fx-live` (chấm nhịp), `.fx-rail` (đường ray dưới tiêu đề), `.fx-head`, `.fx-no`, `.fx-ico`, `.fx-draw` (nét SVG đang vẽ).
- Biểu đồ: ECharts đọc bằng `echarts.getInstanceByDom(dom).getOption()` trên mọi `[_echarts_instance_]`; Chart.js bằng `Chart.getChart(canvas)`; SVG vẽ tay đọc chữ `<text>` và thuộc tính hình (`rect` x/y/width/height, `circle` cx/cy/r, `polyline` points, `path` d).

## 4. Luật chung cho mọi script trong `scripts/`

- Python 3, Playwright đồng bộ. Trình duyệt: biến môi trường `CHROME_PATH` nếu có, không thì Chrome ở thư mục cài chuẩn, không thì Chromium của Playwright; không thấy thì báo lỗi tiếng Việt kèm cách sửa và thoát mã 2.
- Đầu ra UTF-8 kể cả trên Windows (`sys.stdout.reconfigure(encoding='utf-8')`). Nhận đường dẫn tương đối lẫn tuyệt đối (tự `resolve()`).
- Script kiểm: dòng cuối in `KẾT QUẢ: ĐẠT` hoặc `KẾT QUẢ: KHÔNG ĐẠT (n)` kèm danh sách lỗi; thoát mã 0 khi đạt, 1 khi không đạt, 2 khi sai cách gọi / thiếu môi trường.
- Không gọi mạng, không gọi Claude. Mọi thao tác chờ đều có giới hạn thời gian.
