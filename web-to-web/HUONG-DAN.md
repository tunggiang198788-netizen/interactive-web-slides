# Nhánh con "web to web code" (V4)

V4 (17/11/2026) gộp các bản vá Antigravity Argon, Codex Astra, Grok CLI đã thử chạy được ở vòng thẩm định V3. Xem `CHANGELOG.md` của skill cha (mục v3.7).

**Hợp với:** báo cáo, bảng điều khiển số liệu, trang đã chia sẵn thành các khối phần; tài liệu dài chỉ có h2 nối tiếp (V4: chia theo h2 bằng `nhom_h2.py`,
cần người dùng đồng ý cách chia). **Trang bán hàng:** dùng được khi tắt đếm số, chấm nhịp, quầng nền (`so_lon.dem`, `cham_nhip`, `nen_quang` = false;
khảo sát V4 tự đặt khi giá tiền chiếm từ nửa số lớn trở lên).

Giữ NGUYÊN một trang web có sẵn (báo cáo HTML, bảng điều khiển), chỉ thêm 3 việc lên chính trang đó:
chia các phần thành trang con bấm → để qua, chỉnh cỡ chữ và sắp xếp, gắn chuyển động.
(Về kỹ thuật, lệnh dựng chèn 4 khối trước `</body>`: CSS lõi, CSS chỉnh chữ, cấu hình, JS lõi. Xem Luật cứng 1.)
Không dựng lại nội dung, không đổi chữ số. Khác đường deck của skill (đường deck lấy nội dung rồi dựng slide mới).

Câu gọi: "web to web code", "thêm hiệu ứng cho trang có sẵn", "chia trang này thành trang con", "giữ y trang cũ mà thêm chuyển động".
Người dùng muốn bố cục mới, slide mới → không dùng nhánh này, dùng đường deck trong `SKILL.md`.

## Có gì trong thư mục

| File | Việc |
|---|---|
| `lop/fx.css`, `lop/fx.js` | lõi dùng chung, KHÔNG sửa cho riêng trang nào |
| `scripts/khao_sat.py` | đọc trang gốc, in bảng khảo sát, ghi cấu hình nháp |
| `scripts/nhom_h2.py` | (V4) trang tài liệu chỉ có h2: sinh `kem` cho từng h2 từ cấu hình gốc h2 (khảo sát tự ghi cấu hình gốc đó) |
| `scripts/dung_trang_con.py` | chép trang gốc + chèn lõi + cấu hình + `chinh-chu.css` |
| `scripts/kiem_trang_con.py` | máy kiểm chính (chữ số, số biểu đồ, tràn, chuyển động, thao tác gốc, nút nổi đè thẻ cuối) |
| `scripts/thu_hop_cat.py`, `soi_bang.py`, `so_bo_cuc.py`, `do_chu.py`, `ban_mo_phan.py`, `cat_anh.py` | kiểm phụ |
| `GIAO-KEO.md`, `cau-hinh.schema.json` | nghĩa từng trường cấu hình, dấu hiệu trên trang |
| `vi-du/trang-thu-nho/` | trang thử chạy lại được (không Tailwind, biểu đồ SVG, có nút lọc làm trang tự vẽ lại) |
| `vi-du/bao-cao-ceo/` | cấu hình + chỉnh chữ của một trang Tailwind + ECharts 9 MB (không kèm trang gốc) |
| `vi-du/ca-pha/` | (V4) các ca phá nhỏ để thử hồi quy; bảng "ca → phải ra gì" ở `README.md` trong đó |

Mỗi trang cần đúng 2 file riêng, để cạnh file kết quả: `trang-con.config.json` và `chinh-chu.css`.

## Quy trình 7 bước

Đặt `W=<thư mục skill>/web-to-web`, `RA=<dự án>/_out/YYYY-MM-DD_<việc>`. Mọi lệnh có `scripts/` sau `$W`
(đã gặp: gõ `$W/khao_sat.py` thiếu `scripts` báo không thấy file). PowerShell: không để `\` cuối đường dẫn đứng sát dấu `"` (Python hiểu là ký tự thoát).

**6 lỗi chấm mù 17/11 (2 vòng, 3 AI làm cùng trang) phải tránh từ bước 2:**
- **Trang đứng yên**: khai `the` đủ MỌI loại khối có hộp (kpi, panel, stat, note, bảng…), không chỉ 1 lớp. Bản khai 1 lớp `.shot` gần như đứng yên,
  bản khai đủ có chấm sáng chạy qua thẻ ở hầu hết trang con. Khảo sát v3.10 đã gộp sẵn tối đa 5 lớp; trang con nào không có thẻ / số lớn / biểu đồ
  nào thì sẽ đứng yên, xem lại cấu hình. Bản "không thêm chuyển động" bị chấm như chưa làm.
- **Ray dưới tiêu đề cắt chữ** (cả 4 bản dính): `dau_phan` nên là khối bọc cả tiêu đề + dòng phụ; lõi v3.10 tự chừa đáy khi đầu phần là thẻ h1–h3.
- **Thanh nút nổi đè nút / câu lệnh của trang gốc** ở đáy bìa và cuối thẻ: bìa v3.10 tự chừa đáy 84 px; vẫn đè thì tăng `bia.tru_cao`.
- **Phần ngắn phình khoảng trống**: `phan.vua_man` chỉ ghi id phần cao xấp xỉ 1 màn; chỉnh chữ xong phần co lại thì gỡ id đó khỏi danh sách.
- **Chấm nhịp ở góc thẻ chữ** trông như chấm báo tin nhắn mới: trang đọc / tài liệu để `cham_nhip: false`, chỉ bật cho trang báo cáo số.
- **Không nhúng thư viện CDN vào trang** (một bản tự nhúng Tailwind + ECharts ra 13,7 MB): giữ tệp ngoài y như trang gốc.

1. **Khảo sát.** `python $W/scripts/khao_sat.py <gốc.html> --ra $RA/khao-sat`. Đọc `khao-sat.md`, mở trang gốc xem bằng mắt.
   Máy báo "trang không có phần rõ ràng" (mã 1) → DỪNG, hỏi người dùng muốn chia thế nào. Không tự chia lại nội dung.
   Máy báo "trang kiểu tài liệu" (mã 1): nếu chia theo h2 làm được, khảo sát đã ghi `trang-con.config.h2.nhap.json` và in sẵn lệnh `nhom_h2.py`.
   Hỏi người dùng có muốn mỗi h2 một trang con không; đồng ý thì chạy lệnh đó (ra `trang-con.config.nhap.json` có `kem`), rồi làm tiếp bước 2.
   Đọc kỹ các dòng cảnh báo: khối ngoài phần, phần cao bằng màn hình (V4 tự bật `phan.vua_man`), thanh cố định ở đáy / thanh bên
   (lõi tự né, V4 quét thêm ở 390px), thanh ghim nằm sau bìa (V4 tự ẩn kèm ở bìa), CSP, trang bán hàng.
2. **Cấu hình + mẫu.** Chép `trang-con.config.nhap.json` thành `trang-con.config.json`, sửa cho đúng (tên trang, nhãn "Phần k / n", bìa, thẻ,
   `tuong_tac_goc` cho mọi nút lọc / đổi giao diện / tìm kiếm của trang gốc). Dựng bản nháp:
   `python $W/scripts/dung_trang_con.py <gốc> $RA/<Ten>_nhap.html --cau-hinh <trang-con.config.json> --chinh-chu <chinh-chu.css> --ghi-de` (thiếu `--chinh-chu` thì `chinh-chu.css` KHÔNG được chèn).
   Chụp trang bìa + 1 trang phần, gửi hình, **DỪNG chờ người dùng duyệt mẫu** rồi mới làm tiếp.
3. **Chỉnh chữ và sắp xếp** trong `chinh-chu.css` (mọi luật bắt đầu bằng `html.fx-on`). Thang chữ tối đa 5 bậc, chữ thân ≥ 13px.
   `do_chu.py <gốc> <nháp> --cau-hinh <config>` xem trước / sau (thiếu `--cau-hinh` thì chỉ đo được trang bìa). Tăng chữ xong phải chạy `soi_bang.py`: bảng không được tràn hơn trang gốc.
4. **Soát giao diện (chỉ khi người dùng bảo kiểm).** `lint.mjs` / `inspect.mjs` KHÔNG nằm trong thư mục này: chúng ở skill `design-taste-frontend`
   (`~/.claude/skills/design-taste-frontend/scripts/`). Không có skill đó thì bỏ bước này và ghi "chưa soát giao diện" trong báo cáo.
   `cat_anh.py` rồi `lint.mjs` trên CẢ trang gốc và bản dựng: số FAIL của bản dựng không được nhiều hơn trang gốc
   (lõi tự nó 0 FAIL; FAIL tăng thêm là do `chinh-chu.css`). `ban_mo_phan.py` rồi `inspect.mjs --app` cho màn mở đầu VÀ 2–3 trang phần
   (phần dài nhất, phần có bảng rộng nhất, phần cuối). Mở ảnh xem. FAIL do lớp mới gây ra phải về 0.
   FAIL có sẵn trong mã trang gốc (màu, icon, nền): liệt kê cho người dùng, không tự sửa trang gốc.
   Ngoại lệ đã biết: trang phần báo `no-title` (thẻ h1 của trang gốc nằm ở bìa, tiêu đề phần là h2 của trang gốc). Không sửa thẻ của trang gốc; ghi vào báo cáo.
5. **Gắn chuyển động.** Lõi tự làm theo cấu hình. Chỉ chỉnh cấu hình (`the`, `so_lon`, `bieu_do`, `go_emoji`, `nen_quang`, `cham_nhip`, `phan.vua_man`),
   không viết hoạt hình riêng. Thiếu loại hiệu ứng → ghi lại để thêm vào lõi cho mọi trang, không vá riêng một trang.
6. **Kiểm (chỉ khi người dùng bảo kiểm, chạy 1 lượt; không tự lặp nhiều vòng).** Bản dựng phải đặt CÙNG thư mục với trang gốc nếu trang trỏ tới tệp
   bên cạnh (ảnh, video, thư viện); lệnh dựng V4 in dòng "NHẮC" khi thấy tệp tương đối. Trang có thư viện cục bộ (`chart.umd.js`) thì hộp cát tự phục vụ tệp đó.
   Cả 3 lệnh phải thoát mã 0 và in `KẾT QUẢ: ĐẠT`:
   ```
   python $W/scripts/kiem_trang_con.py <gốc> <nháp> $RA/_kiem-anh --cau-hinh <config>
   python $W/scripts/thu_hop_cat.py <nháp> $RA/_kiem-anh/hop-cat --cau-hinh <config> [--cho-mang] [--cho-phep-thieu <chuỗi URL>]
   python $W/scripts/soi_bang.py <gốc> <nháp> --cau-hinh <config>
   ```
   Trang gốc tải thư viện qua mạng (Tailwind, ECharts, Chart.js từ CDN) thì `thu_hop_cat.py` PHẢI có `--cho-mang`; thiếu cờ này máy báo
   KHÔNG ĐẠT giả (CDN 404, `tailwind is not defined`, 32 lỗi trên trang CEO). Video / ảnh cạnh trang được phép thiếu thì thêm `--cho-phep-thieu`.
   Rồi mở ảnh xem bằng mắt: trang bìa, trang có bảng rộng nhất, trang có biểu đồ, 2 trang điện thoại. Máy không chấm được gu.
7. **Giao.** Dựng bản giao tên `<Ten>_trang-con_v1_<MMYYYY>.html` (lệnh dựng từ chối ghi đè; sửa thì `_v2`). Báo: đường dẫn, số trang con,
   FAIL có sẵn của trang gốc, chỗ chưa kiểm. Đưa lên web là việc riêng, chỉ làm khi người dùng bảo.

## Luật cứng

1. Không sửa trang gốc. Lệnh dựng chỉ chèn 4 khối trước `</body>` (và, khi chạy `--them-hash-csp`, thêm mã băm vào thẻ meta CSP của BẢN DỰNG); gỡ là về y cũ.
2. Chữ số và số biểu đồ y nguyên: máy so chữ từng phần, so dữ liệu biểu đồ (ECharts, Chart.js, SVG) lúc mở, sau mỗi thao tác lọc / đổi giao diện.
   Chỉ được khác đúng 2 thứ đã khai trong cấu hình: emoji bị gỡ (`go_emoji`), nhãn thô đổi tên (`bieu_do.doi_chu`).
3. Không tràn ngang; bảng không tràn hơn trang gốc; nút nổi không đè thanh ghim, không che tiêu đề ở màn đầu, cuộn hết đáy không đè thẻ cuối
   (có khối đầu trang thì khai `bia`).
4. Chuyển động: mỗi trang con có hiện dần + ít nhất 1 chuyển động lặp. Không chớp cả khung hình, chu kỳ lặp từ 2,3 giây.
   Cột / thanh chỉ đổi sáng tối khi lặp, không co giãn (hình luôn đúng tỷ lệ số). Chấm nhịp không che chữ số.
   Lõi không tự tắt theo cài đặt "giảm chuyển động" của máy; chỉ lớp `fx-still` mới dừng, và V4 chỉ dừng chuyển động của LỚP THÊM.
   Khối đã có animation riêng của trang gốc thì lõi không gắn hiện dần lên nó (giữ chuyển động của trang).
5. Thao tác của trang gốc (lọc, đổi giao diện, tìm kiếm, liên kết mục lục) phải còn chạy; trang tự vẽ lại thì lớp hiệu ứng tự gắn lại.
6. Một file HTML, mở không cần máy chủ. Lõi không tải gì từ mạng, không gọi Claude. Tệp ngoài của trang gốc giữ nguyên như trang gốc.

## Bẫy đã gặp

- Tăng cỡ chữ làm bảng rộng tràn, cột cuối bị cắt → bảng giữ cỡ chữ gốc, giảm đệm ngang ô, chạy lại `soi_bang.py`.
- Nút nổi đè tiêu đề phần ở màn đầu → tách khối đầu trang thành trang bìa (`bia`).
- Gỡ emoji để lại ô rỗng phát sáng → khai `o_so_phan`, lõi tự ẩn ô rỗng.
- Chú thích biểu đồ còn khoá dữ liệu thô (`chua_xep`) → khai `bieu_do.doi_chu`.
- `inspect.mjs` chỉ đo màn mở đầu → dùng `ban_mo_phan.py` để đo cả trang phần.
- `lint.mjs` bỏ file ≥ 4 MB → `cat_anh.py` trước.
- Trang có khối nằm ngoài các phần (khối mở đầu, khối số chính, khối kết) → phần đang mở bị đẩy xuống, nút nổi che tiêu đề.
  Khai khối đứng trước vào `bia.chon` (nhận nhiều khối), khối đứng sau vào `kem` của trang cuối.
- Trang có thẻ meta Content-Security-Policy (trang ak-render): lớp bị chặn im lặng, trang trông y gốc. Lệnh dựng tự mượn nonce của trang;
  CSP theo mã băm thì chạy `--them-hash-csp`. Thấy bản dựng không có nút nổi thì xem dòng báo CSP của lệnh dựng trước tiên.
- Trang vẽ nội dung muộn (sau khi tải) → lõi tự thử lại 5 giây; quá thì trang giữ y gốc, máy kiểm sẽ báo thiếu trang.
- Trang gốc trỏ tới tệp nằm cạnh nó bằng đường dẫn tương đối (video, ảnh trong thư mục con) → bản dựng phải đặt CÙNG thư mục với trang gốc,
  không thì tệp không tải được và máy kiểm báo "tệp tải hỏng". V4: lệnh dựng in 1 dòng "NHẮC" kèm vài tệp mẫu.
- Bìa gồm nhiều khối mà có khối không chứa thẻ nào: khối đó tự mang lớp `fx-up`. Đã từng làm lớp tự gắn lại vô hạn, số chạy đếm kẹt ở 0
  (đã sửa, có van an toàn: tự gắn lại quá 6 lần trong 3 giây thì thôi). Thấy số đứng ở 0 thì chạy `kiem_trang_con.py`, máy bắt được.
- Gỡ emoji (`go_emoji`) chỉ gỡ emoji và khoảng trắng dính liền nó; không cắt khoảng trắng cuối đoạn chữ ("· 61" không được thành "·61").
- Video / ảnh nặng nhúng thêm: việc riêng, không thuộc nhánh này.
- Trang gốc chỉ vẽ lại một vùng con khi lọc (lưới thẻ, ô số): V2 mất hiệu ứng mà máy vẫn ĐẠT. V3: lõi gắn lại khi số khối hiện dần tụt,
  máy kiểm so lại chữ sau mỗi thao tác và bắt số khối hiện dần tụt quá nửa.
- Phần lồng nhau, id trùng, phần vẽ muộn hơn 1 giây: V2 làm mất nội dung. V3: không ẩn phần cha / phần con, lệnh dựng dừng khi id trùng,
  lõi chờ đủ mọi trang tối đa 5 giây.
- Trang `dir=rtl`: thanh nút vẫn trái-sang-phải. Số kiểu Anh `1,250,000` đếm sai ở V2; V3 đếm đúng.

## Bẫy V4 (đã sửa trong V4)

- Bấm lọc qua lại 7 lần trong 1,4 giây: van an toàn V3 chặn luôn thao tác thật, phần mất sạch hiệu ứng. V4: mỗi lần người xem bấm / gõ / đổi ô chọn
  thì đặt lại van; van chỉ còn chặn vòng tự gắn lại không có người bấm.
- Trang gán lại đúng chuỗi lõi vừa vẽ (vd "0 đ") trong lúc chờ đếm: V3 không nhận ra, đếm đè về số cũ. V4: lõi bắt mọi phép gán của trang lên ô số đang đếm.
- Lọc 7 ngày → 30 ngày: V3 đếm lại từ 0. V4: gắn lại sau thao tác lọc thì đếm từ số cũ (cùng vị trí ô) sang số mới; số không đổi thì giữ nguyên; lần đầu vẫn từ 0.
- Nút "Mua ngay" cách đáy 14px, hẹp 260px; ngăn kéo cố định đang ẩn; thanh dính đáy (`sticky`): V3 đè nút / lệch tâm. V4: né nút gần đáy
  (cách đáy tới 140px, rộng > 30% hoặc nằm vùng giữa màn), bỏ qua phần tử ẩn, né thanh dính đáy; đáy trang tự chừa thêm chiều cao thanh đáy.
- Biểu đồ Chart.js tạo lúc phần còn ẩn mất hình: V4 gọi `resize()` trước khi vẽ lại; máy kiểm báo biểu đồ có dữ liệu mà cỡ 0.
- `.fx-up` xoá animation riêng của trang (h2 đang xoay thành trượt lên); `fx-still` tắt cả chuyển động của trang. V4: bỏ qua khối có animation riêng,
  `fx-still` chỉ dừng lớp thêm; máy kiểm lượt đứng yên chỉ bắt chuyển động của lớp thêm.
- Phần cao 100vh: thanh ghim và nút nổi che đáy phần. V4: `phan.vua_man` (khảo sát tự bật, V4.1: chỉ các id phần cao bằng màn, không bật cho phần ngắn) co phần đang mở vào vùng nhìn thấy
  (`min-height` = từ mép trên phần tới trên nút nổi). Con trong phần dùng `height: 100%` thì xem lại bằng mắt.
- Khảo sát: 1 thẻ KPI có "đ" bị coi là trang bán hàng; nút "Đổi sáng / tối" không được nhận; bìa hai cột bị ép một cột (`can_giua`); `dau_phan` lấy
  nhầm khung bọc cả phần; mục lục lấy cả nút kêu gọi ở hero; nút "Mua ngay" chỉ hiện ở điện thoại bị bỏ sót; thanh ghim sau bìa tụt xuống đáy bìa. V4 sửa cả 7.
- Lệnh dựng: trang có 2 thẻ meta CSP, hoặc `script-src` khai 2 lần → V3 dựng mã 0 mà lớp bị chặn. V4 dừng mã 2 với lời tiếng Việt.
- Cấu hình sai kiểu (`kem: 42`) làm máy văng traceback; bộ chọn `[` và `cho_tai_ms: 999999` lọt kiểm. V4 báo lỗi tiếng Việt, mã 2.
- Máy kiểm: kem là chính khung bảng / chính SVG bị bỏ sót (0 bảng mà vẫn ĐẠT); SVG nhận lớp `fx-cur-kem` bị loại. V4 dùng một phạm vi chung
  (chính trang + kem, tính cả chính root) cho bảng, SVG, biểu đồ; `do_chu` đếm chữ `<details>` đóng theo cùng một quy tắc ở gốc và bản dựng.

## Chia trang tài liệu theo h2 (V4, gốc từ bản thử của Codex)

`python $W/scripts/nhom_h2.py <gốc.html> --cau-hinh <config gốc h2> --ra <config mới>` sinh `kem` cho từng h2 tới trước h2 kế tiếp.
Config gốc h2 (`phan.chon` = các h2, `trang[]` = id h2 theo thứ tự) do khảo sát tự ghi khi gặp trang kiểu tài liệu; khối trước h2 đầu làm bìa.
Chỉ nhận các h2 có id duy nhất, cùng cha, khai đủ và đúng thứ tự; chữ trần giữa các h2 bị từ chối. Không sửa file gốc, không bọc DOM.
Lõi nhận chính h2 làm đầu phần (có ray, hiện dần); bìa không có thẻ cũng hiện dần. Cấu hình sinh ra tắt đếm số và chấm nhịp.

## Chưa làm được (V4)

- Chia theo h2 chỉ khi các h2 cùng cha; h2 nằm rải ở nhiều khối, h3 làm phần, chữ trần giữa h2: chưa hỗ trợ, hỏi người dùng.
  Ranh giới nhóm h2 không tự cập nhật khi trang gốc thêm h2 mới lúc chạy.
- Trang con = 1 phần tử + các khối kèm (`kem`). Gộp 2 phần lớn vào 1 trang con: chưa hỗ trợ. Phần lồng nhau: mở phần con vẫn thấy tiêu đề / nội dung của phần cha.
- CSP gửi từ máy chủ (header HTTP): không xử lý được. CSP theo mã băm trong thẻ meta: chỉ khi chạy `--them-hash-csp` (bản dựng có thẻ meta khác gốc).
  Nhiều thẻ meta CSP / chỉ thị lặp: lệnh dựng dừng, chưa tự gộp.
- Biểu đồ vẽ bằng thư viện khác ECharts / Chart.js / SVG (Highcharts, D3 trên canvas), giá / số vẽ trên canvas hoặc trong ảnh:
  không vẽ lại, máy không so được số đó.
- Đếm số lần đầu vẫn bắt đầu từ 0 (trang bán hàng phải tắt `so_lon.dem`).
- `phan.vua_man` chỉ co bằng `min-height`; phần có con dùng `height: 100%` hoặc nội dung dài hơn màn thì phần tự dài ra như cũ.
- So chữ của máy kiểm chính dùng `innerText` của trình duyệt (cùng quy tắc ở gốc và bản dựng); `<details>` đóng chỉ được quy tắc riêng ở `do_chu`.
- Chuyển động lặp (quầng nền, chấm nhịp, đường ray) hợp báo cáo số hơn tài liệu đọc / trang bán hàng: tắt bằng `nen_quang`, `cham_nhip`.
