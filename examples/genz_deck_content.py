# -*- coding: utf-8 -*-
"""Ví dụ đầy đủ 33 slide: báo cáo tiêu dùng Gen Z & Gen Alpha 2026–2031.
Chạy: python3 examples/genz_deck_content.py <file_ra.html>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from deck_kit import *

# ============ 00
S = '00 · MỞ ĐẦU'
UP, DN, MAIN = 'M180,160 C250,150 320,95 425,42', 'M180,160 C250,172 320,222 425,262', 'M15,172 C80,172 130,168 180,160'
kfig = (''.join(rect(40 + i * 62, 230 - hh, 30, hh, 'gy sf-ghost', .1 + i * .08) for i, hh in enumerate([40, 62, 54, 86, 70, 118, 96])) +
  path(MAIN, 'draw ss-muted sw5', .2) + path(UP, 'draw ss-ok sw5', .9) + path(DN, 'draw ss-danger sw5', .9) +
  mover(MAIN, 2.2, 0, 5, 'sf-muted') + mover(UP, 3, 1.2, 5, 'sf-ok') + mover(UP, 3, 2.6, 4, 'sf-ok') + mover(DN, 3.4, 1.4, 5, 'sf-danger') +
  '<circle cx="180" cy="160" r="7" class="pop sf-accent pulse" style="--d:.8s"/>' +
  tx(425, 26, 'Lương ổn định, hàng chính hãng', 12.5, 'end', 't-ok', 1.6, 700) + tx(425, 286, 'Hộ kinh doanh, trẻ văn phòng', 12.5, 'end', 't-dan', 1.6, 700) +
  tx(15, 196, 'Một nền kinh tế', 12, 'start', 't-mut', .4) + tx(180, 140, '2026', 12, 'middle', 't-acc', .9, 800))
slide(S, 'Trang mở đầu', 'BÁO CÁO FINAL · 04/11/2026',
 'Tiêu dùng Gen Z &amp; Gen Alpha Việt Nam <span class="accent">2026–2031</span>', '',
 duo('<p class="slide-subtitle step-item">Bản ra quyết định cho doanh nghiệp bán lẻ 4 ngành: mỹ phẩm, thực phẩm chức năng, mẹ &amp; bé, gia dụng. Tổng hợp 5 nguồn, kiểm lại bằng số công bố tới hết tháng 10/2026.</p><div class="badge-row">' +
  ''.join('<span class="badge step-item">%s</span>' % b for b in ['NSLIDE slide', '10 phần', '5 nguồn đối chiếu']) +
  '</div><p class="hint step-item">Vuốt ngang hoặc bấm ← → · ☰ dàn ý · ◐ sáng, tối · ↻ chạy lại hiệu ứng</p><p class="copy step-item">© 2026 Agent Video Gbe AI Hub</p>',
  fig(kfig, 300, 'Kinh tế hai tốc độ: cùng một nền kinh tế, hai nhánh đi ngược nhau'), 'duo-cover'), cover=True)

slope = (line(70, 30, 70, 232) + line(300, 30, 300, 232) +
  '<polygon points="70,220 300,59.8 300,175" class="fade sf-accent-soft" style="--d:1.2s"/>' +
  path('M70,220 L300,59.8', 'draw ss-accent sw4', .2) + path('M70,220 L300,175', 'draw ss-muted sw4', .5) +
  '<circle cx="70" cy="220" r="6" class="pop sf-text" style="--d:.1s"/><circle cx="300" cy="59.8" r="7" class="pop sf-accent pulse" style="--d:1.1s"/><circle cx="300" cy="175" r="7" class="pop sf-muted" style="--d:1.3s"/>' +
  tx(312, 52, 'Doanh số', 12.5, 'start', 't-mut', 1.1) + ct(312, 72, 44.5, 1, '%', '+', 18, 'start', 't-acc', 300) +
  tx(312, 170, 'Sản lượng', 12.5, 'start', 't-mut', 1.3) + ct(312, 190, 12.5, 1, '%', '+', 18, 'start', '', 500) +
  tx(232, 122, 'giá + cơ cấu', 11.5, 'middle', 't-acc', 1.5, 700) + tx(232, 138, '≈ 28,5%', 13, 'middle', 't-acc', 1.5, 800) +
  tx(70, 252, '9 tháng 2025', 12, 'middle', 't-dim') + tx(300, 252, '9 tháng 2026', 12, 'middle', 't-dim') + tx(62, 224, '100', 12, 'end', 't-dim'))
slide(S, 'Kết luận: kinh tế hai tốc độ', 'KẾT LUẬN',
 'Việt Nam 2026–2031 là kinh tế hai tốc độ', '',
 duo(fig(slope, 262, 'Doanh số và sản lượng 4 sàn TMĐT, 9 tháng 2026 so với cùng kỳ (Metric)'),
  '<p class="slide-subtitle step-item">Tổng thể vẫn tăng, nhưng tầng giữa ở đô thị và hộ kinh doanh đang bị ép. GMV sàn tăng chủ yếu vì giá lên và vì offline dời lên online.</p>' +
  kpis(kpi(cnt(28.5, 1, '%', '≈'), 'Phần tăng do giá và cơ cấu hàng, không phải do thêm người mua', 'kpi-accent')) +
  note('Một ngành tăng 40% doanh số có thể đang đứng yên về số người mua.')))

slide(S, '5 quyết định', 'TÓM TẮT ĐIỀU HÀNH',
 '5 quyết định cho doanh nghiệp chính quy', '',
 flow_steps(['Đo sản lượng', 'Dồn vốn|300–900k', 'Sàn đơn|149k', 'Tuân thủ|làm hào', 'Hớt khách|shop rời sàn', 'Mổ data|18 tháng'], 'Thứ tự làm: từ đo đúng tới hành động') +
 tiles([('chart', 'Đo bằng sản lượng và khách mua lại', 'GMV thị trường là lạm phát cộng dời chỗ, không phải cầu mới.'),
  ('pill', 'Dồn vốn vào TPCN liệu trình, mỹ phẩm chủ lực', '300–900k, còn 23–36% biên đóng góp. Gia dụng chỉ giữ SKU giá vốn ≤40%.'),
  ('tag', 'Không bán đơn lẻ dưới khoảng 149k trên sàn', 'Hàng dưới 100k chỉ làm hàng kèm combo hoặc bán qua Zalo.'),
  ('shield', 'Biến tuân thủ thành hào chắn', 'Hóa đơn đầu vào 100%, hồ sơ nguồn gốc lên ảnh, xin vào Mall.'),
  ('store', 'Hớt khách của 56.209 gian hàng rời sàn', 'Đồng thời giảm phụ thuộc sàn bằng Zalo và CRM.'),
  ('search', 'Việc đầu tiên: mổ 18 tháng đơn hàng', 'Trong 2 tuần, thay giả định bằng số thật của mình.')]))

# ============ 01
S = '01 · THỰC ĐỊA 2026'
slide(S, 'Giả thuyết 1–3', 'PHÁN QUYẾT 7 GIẢ THUYẾT',
 'Ba con số hay được nhắc, kiểm lại từng cái', '',
 grid(3,
  card('1. Kinh tế đen, xám chiếm 80%', '', mini_donut(63.1, 'ss-accent', ['lao động', 'phi chính thức', '(không phải 80% GDP)']) + li(['Kinh tế ngầm ước 15–39% GDP', ('no', 'Không nguồn nào ra 80% GDP')]), '', ('warn', 'Đúng hướng, sai độ lớn')),
  card('2. Siết thuế kéo xám ra trắng', '', mini_vb([('Thuế HKD,|TMĐT', 26.6, 'sf-ok', 1, '%', '+'), ('Hộ đăng ký|thuế', 24.4, 'sf-ok', 1, '%', '+')], 30) + li([('no', 'Chưa có bằng chứng GDP bị thổi lên')]), '', ('success', 'Đúng, đo được')),
  card('3. Phá sản tăng 100–200%', '', mini_vb([('Hoàn tất|giải thể', 118.8, 'sf-danger', 1, '%', '+'), ('Tổng|rút lui', -1.7, 'sf-muted', 1, '%')], 125, 12) + li(['Chủ yếu do dọn mã số thuế']), '', ('danger', 'Chỉ đúng 1 chỉ số'))))

slide(S, 'Giả thuyết 4–6', 'PHÁN QUYẾT 7 GIẢ THUYẾT',
 'Thu nhập, chữ K và thất nghiệp trẻ', '',
 grid(3,
  card('4. Tầng thấp bị ép rất mạnh', '', mini_donut(81.5, 'ss-danger', ['hộ kinh doanh', 'báo doanh thu giảm']) + li(['Thu nhập bình quân quý III: 9,2 triệu, +9,9%', ('no', 'FMCG mua về nhà lần đầu tăng trưởng âm')]), '', ('warn', 'Số nói hai chiều')),
  card('5. GDP do tập đoàn, công trình kéo', '', mini_vb([('Đầu tư', 17.9, 'sf-accent', 1, '%', '+'), ('Tiêu dùng', 8.5, 'sf-muted', 1, '%', '+')], 20) + li(['Công nghiệp, xây dựng góp 49,6% tăng trưởng', 'FDI chiếm 80,7% xuất khẩu']), '', ('success', 'Phần lớn đúng')),
  card('6. 50% thất nghiệp TP.HCM dưới 35', '', mini_donut(49.06, 'ss-accent', ['người xin trợ cấp', 'dưới 35 tuổi (2025)'], 2) + li(['Tuyển dụng vượt người tìm việc 31,2%', ('go', 'Bị ép là dân văn phòng trẻ; công nhân được tăng lương')]), '', ('success', 'Đúng số'))))

slide(S, 'Giả thuyết 7: bản chất GMV', 'GÓC NHÌN NGƯỜI KINH DOANH',
 'GMV tăng không ảo, nhưng không phải tín hiệu tốt', '',
 duo(vbars([('Doanh số|4 sàn', 44.5, 'sf-accent', 1, '%', '+'), ('Sản lượng|4 sàn', 12.5, 'sf-muted', 1, '%', '+'), ('Doanh số|điện gia dụng', 51.4, 'sf-accent', 1, '%', '+'), ('Sản lượng|điện gia dụng', 2.6, 'sf-muted', 1, '%', '+')], 56, cap='4 sàn: 9 tháng 2026. Điện gia dụng: quý III/2026 (Metric)', h=270, bot=52),
  kpis(kpi(cnt(138.1, 1, 'k', ''), 'Giá trị bình quân mỗi sản phẩm quý III, tăng 32% so với cùng kỳ', 'kpi-accent')) +
  '<div class="stamp-wrap"><span class="stamp stamp-success">Đúng, có số đỡ</span></div>' +
  note('Nợ xấu FE Credit 18,65% chưa kiểm lại được; Moody\'s đã nâng hạng công ty này tháng 5/2026. Chỉ báo này bị hạ độ tin cậy.')))

# ============ 02
S = '02 · CƠ CHẾ SỨC MUA'
P1 = 'M95,78 C160,30 250,30 320,78'; P2 = 'M95,92 C160,140 250,140 320,92'
figA = (ico('store', 30, 50, 64, 'ss-muted', .1) + ico('phone', 318, 46, 70, 'ss-accent', .4) +
  path(P1, 'ss-accent dash-flow sw2', 0) + path(P2, 'ss-accent dash-flow sw2', 0) +
  mover(P1, 2.4, 0) + mover(P1, 2.4, 1.2) + mover(P2, 2.8, .5) + mover(P2, 2.8, 1.9) +
  tx(62, 136, 'Chợ, tạp hóa', 12.5, 'middle', 't-mut', .2) + tx(353, 136, 'Sàn TMĐT', 12.5, 'middle', 't-acc', .5, 700) +
  ct(100, 186, 7.8, 1, '%', '+', 20, 'middle', '', 600) + tx(100, 204, 'bán lẻ toàn xã hội (thực)', 11.5, 'middle', 't-mut', .6) +
  ct(330, 186, 12.5, 1, '%', '+', 20, 'middle', 't-acc', 900) + tx(330, 204, 'sản lượng 4 sàn', 11.5, 'middle', 't-mut', .9))
sc = 1.75; segs = [('Giá vốn', 27.0, 'sf-muted'), ('Phí sàn', 24.7, 'sf-danger'), ('Ads, affiliate', 19.4, 'sf-accent'), ('Còn lại', 28.9, 'sf-ok')]
figB = ''; y = 205
for i, (l, v, c) in enumerate(segs):
    hh = v * sc; y -= hh; d = .2 + i * .35
    figB += rect(70, y, 90, hh - 2, 'gy ' + c, d, 3) + path('M164,%.1f L196,%.1f' % (y + hh / 2, y + hh / 2), 'draw ss-line', d + .2) + tx(202, y + hh / 2 + 4, l, 13, 'start', '', d + .2, 600) + ct(400, y + hh / 2 + 5, v, 1, '%', '', 14, 'end', 't-mut', int(d * 1000))
figB += line(40, 206, 420, 206) + tx(115, 226, 'Giá bán đơn 349k', 12, 'middle', 't-dim')
slide(S, 'GMV = sản lượng × giá', 'VÌ SAO SỐ ĐẸP MÀ TÚI TIỀN MỎNG',
 'GMV tăng vì hai lực, cả hai đều không phải cầu mới', '',
 grid(2,
  card('Lực 1: dời chỗ từ offline lên sàn', '', fig(figA, 214, 'Khách và người bán chuyển kênh. Người dân không mua nhiều hơn, họ mua ở chỗ khác.')),
  card('Lực 2: chuyển phí vào giá bán', '', fig(figB, 236, 'Phí sàn cộng ads lớn hơn giá vốn. Nhà bán chỉ còn cách tăng giá.'))) +
 note('Hàng trên 200k đã chiếm 57,8% doanh số sàn. Chưa có số tách phần tăng giá thuần với phần đổi cơ cấu hàng.'))

C1, C2 = 'M96,62 L172,62', 'M246,62 L322,62'
hh = (ico('store', 36, 34, 56, 'ss-muted', .1) + ico('home', 182, 34, 56, 'ss-accent', .5) + ico('user', 332, 34, 56, 'ss-danger', .9) +
  path(C1, 'ss-accent dash-flow sw2', 0) + path(C2, 'ss-danger dash-flow sw2', 0) + mover(C1, 1.6, 0) + mover(C2, 1.6, .8, 4, 'sf-danger') +
  tx(64, 112, 'Cửa hàng', 12.5, 'middle', '', .2, 700) + tx(64, 128, '100 triệu/tháng', 11.5, 'middle', 't-mut', .2) +
  tx(210, 112, 'Mang về nhà', 12.5, 'middle', '', .6, 700) + tx(360, 112, 'Con cái', 12.5, 'middle', '', 1, 700) + tx(360, 128, 'khách Gen Z của mình', 11.5, 'middle', 't-mut', 1) +
  line(120, 270, 320, 270) + rect(150, 170, 54, 100, 'gy sf-muted', .9) + rect(236, 190, 54, 80, 'gy sf-danger', 1.2) +
  rect(236, 170, 54, 18, 'fade sf-hatch', 1.6, 3) +
  ct(177, 162, 5, 0, ' tr', '', 15, 'middle', '', 900) + ct(263, 162, 4, 0, ' tr', '', 15, 'middle', 't-dan', 1200) +
  tx(300, 177, '+1 triệu chi phí', 11.5, 'start', 't-dan', 1.6) + tx(300, 192, 'tuân thủ', 11.5, 'start', 't-dan', 1.6) + tx(177, 288, 'Trước', 12, 'middle', 't-mut') + tx(263, 288, 'Sau', 12, 'middle', 't-mut'))
slide(S, 'Chính thức hóa ép thu nhập gia đình', 'CƠ CHẾ 2',
 'Thêm 1 triệu chi phí, gia đình mất 20% thu nhập', '',
 duo(fig(hh, 296, 'Ví dụ minh họa: cửa hàng doanh thu 100 triệu/tháng, còn lại 5 triệu'),
  '<p class="slide-subtitle step-item">Hộ kinh doanh vừa là nơi bán hàng, vừa là nguồn nuôi cả nhà.</p>' +
  kpis(kpi(cnt(-20, 0), 'Tiền mang về nhà khi thêm 1 triệu thuế, kế toán, hóa đơn', 'kpi-danger')) +
  note('Người trẻ bị giảm sức mua dù lương riêng của họ chưa giảm, vì sinh kế cả nhà yếu đi.')))

u = 380 / 15.0
def stack(y, parts, d0):
    s, x = '', 30
    for i, (v, c) in enumerate(parts):
        s += rect(x, y, v * u - 2, 30, 'gx ' + c, d0 + i * .25, 4)
        if v >= 1: s += tx(x + v * u / 2, y + 20, str(v).replace('.', ','), 13, 'middle', 't-on', d0 + i * .25 + .3, 800)
        x += v * u
    return s
bud = (tx(30, 30, 'Trước: thu nhập 15 triệu', 13, 'start', '', .1, 700) + stack(40, [(11, 'sf-muted'), (2, 'sf-ok'), (2, 'sf-accent')], .2) +
  tx(30, 112, 'Sau: thu nhập 14 triệu', 13, 'start', '', 1, 700) + stack(122, [(11.5, 'sf-muted'), (2, 'sf-ok'), (0.5, 'sf-danger')], 1.1) +
  pulse_dot(30 + 13.75 * u, 137, 6, 'sf-danger', 2.2) + path('M385,74 C400,95 392,104 373,118', 'draw ss-danger sw2', 1.9) + tx(408, 104, '−75%', 13, 'end', 't-dan', 2, 800) +
  rect(30, 176, 12, 12, 'fade sf-muted', .3, 3) + tx(48, 187, 'Bắt buộc, trả nợ', 12, 'start', 't-mut', .3) +
  rect(160, 176, 12, 12, 'fade sf-ok', .3, 3) + tx(178, 187, 'Dự phòng', 12, 'start', 't-mut', .3) +
  rect(250, 176, 12, 12, 'fade sf-accent', .3, 3) + tx(268, 187, 'Tiêu tùy ý', 12, 'start', 't-mut', .3))
slide(S, 'Ngân sách tùy chọn co nhanh', 'CƠ CHẾ 3',
 'Thu nhập giảm 6,7%, tiền tiêu tùy ý giảm 75%', '',
 duo(fig(bud, 198, 'Ví dụ minh họa (giả định), triệu đồng mỗi tháng'),
  kpis(kpi(cnt(-6.7), 'Thu nhập'), kpi(cnt(-75, 0), 'Tiền tiêu tùy ý', 'kpi-danger')) +
  note('Mỹ phẩm, gia dụng, TPCN người lớn đều nằm trong khoản tiêu tùy ý. Thị trường sẽ khó rất sớm, trước khi số thu nhập bình quân giảm.')))

# ============ 03
S = '03 · BẢN ĐỒ KHÁCH HÀNG'
slide(S, 'Hai nhóm đáng giành nhất', 'PHÂN KHÁCH THEO NGUỒN TIỀN',
 'Đừng nhắm Gen Z chung chung. Hỏi tiền đến từ đâu', '',
 grid(2,
  card('Gia đình có lương ổn định', 'tầng trên · FDI, tập đoàn, nhà nước', mini_vb([('Hàng trên 1 triệu|năm trước', 14.5, 'sf-muted'), ('Hàng trên 1 triệu|quý III/2026', 19.0, 'sf-ok')], 22) +
   li(['Cần: chính hãng, có giấy tờ, combo', 'Hợp: TPCN liệu trình, mẹ &amp; bé cao cấp, mỹ phẩm chủ lực', 'Kênh: Mall, Zalo, CRM']), 'Rủi ro: đòi hóa đơn, đổi trả chuẩn.', ('success', 'Giành'), 'highlight-card', 'brief'),
  card('Công nhân khu công nghiệp', 'tầng giữa, đang lên', mini_donut(31.2, 'ss-ok', ['nhu cầu tuyển vượt', 'người tìm việc'], 1, '+') +
   li(['Cần: bền, giá theo lần dùng, combo gia đình', 'Hợp: gia dụng bền dung tích lớn, mẹ &amp; bé thiết yếu', 'Kênh: TikTok Shop, Zalo nhóm, COD']), 'Rủi ro: bom hàng COD.', ('success', 'Giành'), 'highlight-card', 'factory')))

slide(S, 'Ba nhóm đang bị ép', 'PHÂN KHÁCH THEO NGUỒN TIỀN',
 'Ba nhóm đông nhưng biên lãi mỏng', '',
 grid(3,
  card('Trẻ văn phòng bị ép', 'có bằng, dưới 35 tuổi', mini_donut(12.5, 'ss-danger', ['thất nghiệp', 'thanh niên đô thị']) + li(['Cần: gói nhỏ, gộp bước, ít mua sai', 'Hợp: mỹ phẩm 99–249k, refill']), 'Rủi ro: biên mỏng, săn sale.', icon='user'),
  card('Gia đình hộ kinh doanh', 'thu nhập thất thường', mini_donut(81.5, 'ss-danger', ['hộ kinh doanh', 'báo doanh thu giảm']) + li(['Cần: thiết yếu, chắc chắn không giả', 'Hợp: mẹ &amp; bé tiêu hao, mỹ phẩm cơ bản']), 'Kênh: Shopee, Zalo, offline.', icon='store'),
  card('Tỉnh lẻ ở cùng gia đình', 'nhạy giá', mini_donut(14.5, 'ss-ok', ['thu nhập nông thôn', 'năm 2025'], 1, '+') + li(['Cần: hiệu quả thấy ngay, quà hữu hình, bền', 'Hợp: gia dụng dung tích lớn, TPCN gia đình']), 'Kênh: TikTok Shop, livestream.', icon='home')) +
 note('<b>Gen Alpha:</b> lứa lớn nhất sinh 2013, tới 2031 mới 18 tuổi. Người trả tiền 5 năm tới vẫn là bố mẹ và ông bà.'))

# ============ 04
S = '04 · BÀI HỌC CHÂU Á'
slide(S, 'Nhật, Hàn, Trung Quốc', 'GIỮ GÌ, BỎ GÌ',
 'Việt Nam không phải Nhật 1997', '',
 duo(vbars([('1998', 2, 'sf-muted', 0, ' tr'), ('1999', 8.5, 'sf-accent', 1, ' tr'), ('2000', 26, 'sf-accent', 0, ' tr')], 29, cap='Áo fleece Uniqlo giá 1.900 yên: số chiếc bán mỗi năm', h=250),
  '<div class="stack">' +
  card('Nhật Bản', '', li(['Giá rẻ mà không mất sĩ diện, ít mẫu bán số lượng lớn', ('no', 'Bỏ khung "vỡ bong bóng 1997": bong bóng vỡ từ 1990–91')])) +
  card('Hàn Quốc', '', li(['Mỹ phẩm indie 10–25 USD thắng hàng ngoại đắt', ('no', 'Bỏ giả định giới trẻ Việt sống một mình trong studio 20m²')])) +
  card('Trung Quốc', '', li(['Giá trên mỗi lần dùng, túi refill, gộp bước', ('no', 'Bỏ nhập hàng vặt không thương hiệu từ 1688')])) + '</div>'))

two = (donut(110, 100, 62, 3.54, 'ss-muted', .2, 18) + ct(110, 108, 3.54, 2, '%', '', 22) + tx(110, 192, 'số gian hàng là Shop Mall', 12.5, 'middle', 't-mut', .3) +
  donut(330, 100, 62, 36.8, 'ss-accent', .7, 18) + ct(330, 108, 36.8, 1, '%', '', 22, 'middle', 't-acc', 700) + tx(330, 192, 'doanh số Shop Mall mang về', 12.5, 'middle', 't-mut', .8) +
  path('M182,100 L258,100', 'ss-accent dash-flow sw2', 0) + mover('M182,100 L258,100', 1.4, 0))
slide(S, 'Điểm Việt Nam khác khu vực', 'GIỮ GÌ, BỎ GÌ',
 'Người mua Việt đang chạy về hàng chính hãng', '',
 duo(fig(two, 206, 'Shopee + TikTok Shop, quý III/2026 (Metric)'),
  '<div class="stack">' +
  card('Thái Lan, Indonesia', '', li(['Mỹ phẩm có hoạt chất rõ giá 75–200k thắng hàng tầm trung', ('no', 'Bỏ cược vào blind box, tâm linh, art toy')])) +
  card('Philippines, Malaysia', '', li(['Trả góp chỉ cho hàng từ 1 triệu; chia nhỏ quy cách', ('no', 'Bỏ việc đẩy mua trước trả sau cho mọi dải giá')])) + '</div>' +
  note('Sau vụ sữa giả và kẹo Kera 2025, hướng dupe và OEM rẻ chỉ đúng khi có giấy tờ, thương hiệu rõ.')))

# ============ 05
S = '05 · CHIẾN LƯỢC 4 NGÀNH'
slide(S, 'Mỹ phẩm', 'BỎ · GIỮ · THỬ',
 'Mỹ phẩm: chủ lực 179–349k nuôi lợi nhuận', '',
 duo(ranges([('Chủ lực: chống nắng, rửa mặt, phục hồi', 179, 349, 'sf-ok'), ('Combo ngày + đêm', 399, None, 'sf-ok'), ('Son, má mini ít màu', 89, 250, 'sf-accent'), ('Túi refill 500ml–1L', 149, 249, 'sf-accent'), ('Combo học đường (teen)', 189, 269, 'sf-accent')], 450, [0, 100, 200, 300, 400], 'Dải giá giả thuyết để test, nghìn đồng'),
  groups(['Chống nắng, sữa rửa mặt dịu, kem phục hồi gộp bước'], ['Mini ít màu, refill, skincare teen bán cho mẹ'], ['High-end mini không rõ nguồn', 'SKU nhiều biến thể màu và mùi'])))
slide(S, 'Thực phẩm chức năng', 'BỎ · GIỮ · THỬ',
 'TPCN: liệu trình 650–990k có biên cao nhất', '',
 duo(vbars([('Liệu trình 890k|cơ sở', 35.9, 'sf-ok'), ('Liệu trình 890k|bị ép', 30.0, 'sf-accent'), ('Chủ lực 349k|cơ sở', 23.1, 'sf-muted'), ('Chủ lực 349k|bị ép', 15.8, 'sf-muted')], 40, cap='Biên đóng góp, % doanh thu thuần (mô hình, giả định)', h=262, bot=52),
  groups(['Liệu trình 1–3 tháng 650–990k', 'Vi chất có tác dụng đã chứng minh, claim có đăng ký'], ['Gói nhỏ 15 ngày cho người lớn đang thắt chi tiêu'], ['Claim "tăng chiều cao", "chống đi viện"', 'Bán bằng cách dọa phụ huynh'])))
slide(S, 'Mẹ &amp; bé', 'BỎ · GIỮ · THỬ',
 'Mẹ &amp; bé: ngành giữ khách, không phải ngành lấy lãi', '',
 duo(ranges([('Combo tiêu hao: rửa bình, giặt xả, tắm gội', 159, 249, 'sf-ok'), ('Máy đa năng thực dụng, lỗi dưới 2%', 390, 1290, 'sf-ok'), ('Máy cao cấp trên 3 triệu: chỉ tệp CRM', 1300, 3000, 'sf-accent')], 1500, [0, 500, 1000, 1500], 'Dải giá giả thuyết để test'),
  groups(['Combo tiêu hao 159–249k', 'Máy đa năng 390k–1,29 triệu'], ['Máy cao cấp, chỉ bán cho khách tầng trên'], ['Tã, khăn ướt bán lỗ để kéo traffic', 'Kế hoạch bán chéo TPCN sau khi lỗ đơn đầu'])))
slide(S, 'Gia dụng', 'BỎ · GIỮ · THỬ',
 'Gia dụng: phải cắt mạnh', '',
 duo(vbars([('Doanh số|ngành', 51.4, 'sf-muted', 1, '%', '+'), ('Sản lượng|ngành', 2.6, 'sf-muted', 1, '%', '+'), ('Biên đơn 499k|cơ sở', 4.1, 'sf-accent'), ('Biên đơn 499k|bị ép', -3.5, 'sf-danger')], 56, 8, cap='Điện gia dụng quý III/2026 và biên đóng góp đơn 499k có giá vốn 48%', h=270, bot=58),
  groups(['Thiết bị giúp tiết kiệm tiền: hộp cơm điện, nồi nấu chậm', 'Núm vặn cơ, bảo hành 12 tháng, giá vốn ≤40%'], ['Dung tích lớn cho tỉnh lẻ; phụ tùng thay thế'], ['Món mồi 19–99k, máy cảm ứng rẻ dễ lỗi', 'Hàng đặt cạnh cross-border là lộ'])))
MP = 'M60,60 C140,20 300,20 380,60'
skf = (ico('user', 30, 44, 40, 'ss-accent', .1) + ico('bottle', 202, 20, 36, 'ss-ok', .4) + ico('user', 372, 48, 32, 'ss-muted', .7) +
  path(MP, 'ss-accent dash-flow sw2') + mover(MP, 3, .8, 5) + pulse_dot(220, 38, 22, 'sf-ok', 1.2) +
  tx(50, 106, 'Mẹ chọn, mẹ trả tiền', 12, 'middle', 't-acc', .3, 700) + tx(220, 106, 'Thành phần dịu, có chứng nhận', 12, 'middle', 't-ok', .5, 700) + tx(388, 106, 'Con dùng', 12, 'middle', 't-mut', .8, 700))
slide(S, 'Skincare trẻ em', 'LÀM, NHƯNG LÀM THEO CÁCH NÀO',
 'Skincare trẻ em: bán cho mẹ, không nhắm vào trẻ', '',
 tiles([('drop', 'Sữa rửa mặt pH dịu', 'ngừa mụn dậy thì'), ('sun', 'Chống nắng vật lý', 'không cay mắt'), ('spot', 'Gel chấm mụn', 'trong suốt'), ('spray', 'Khử mùi', 'cho học sinh')], 4) +
 duo(fig(skf, 116, 'Nội dung nói với mẹ, không nhắm vào trẻ'), '<div class="stack">' + card('Cách bán', 'combo học đường 189–269k', li(['Nội dung về thành phần, chứng nhận, cách dùng đúng', ('no', 'Không dùng hook dọa kiểu "con rỗ mặt vĩnh viễn"')]), stamp=('success', 'Bán cho mẹ')) + card('Không làm', 'rủi ro pháp lý và thương hiệu', li([('no', 'Đóng gói kiểu sưu tầm, gắn charm, hộp mù để kích trẻ đòi mua')]), 'Bài học: phản ứng "Sephora kids" ở Mỹ.', ('danger', 'Không')) + '</div>'))

# ============ 06
S = '06 · GIÁ VÀ SKU'
st = ''
for i, (x, hh, c, a, b, m) in enumerate([(30, 76, 'sf-muted', 'Bậc 1 · Mở khách', '149–220k', 'biên 0–7%'), (160, 136, 'sf-accent', 'Bậc 2 · Chủ lực', '250–650k', 'biên 15–23%'), (290, 196, 'sf-ok', 'Bậc 3 · Lợi nhuận', '690k–2 triệu', 'biên 13–36%')]):
    d = .2 + i * .4; y = 244 - hh
    st += rect(x, y, 126, hh, 'gy ' + c, d, 6) + tx(x + 63, y - 26, a, 12.5, 'middle', '', d + .3, 700) + tx(x + 63, y - 10, b, 12, 'middle', 't-mut', d + .3) + tx(x + 63, y + 26, m, 13, 'middle', 't-on', d + .5, 800)
st += line(20, 245, 426, 245) + mover('M30,245 L420,245', 3.2, 1.6, 5)
slide(S, 'Thang SKU 3 bậc', 'THANG SKU',
 'Bậc 1 mở khách, bậc 2 nuôi công ty, bậc 3 lấy lãi', '',
 duo(fig(st, 258, 'Biên đóng góp mục tiêu theo mô hình P&amp;L'),
  '<div class="stack">' + card('Bậc 1', 'combo hoặc refill', li(['Lấy khách mới, gom data', 'Ai mua: trẻ bị ép, khách mới'])) +
  card('Bậc 2', 'dòng tiền chính', li(['Ai mua: cả hai tầng', 'Gia dụng phải đạt biên từ 15%']), cls='highlight-card') +
  card('Bậc 3', 'lãi tuyệt đối', li(['Ai mua: tầng trên, khách cũ'])) + '</div>'))

X = {0: 20, 100: 110, 149: 165, 300: 250, 1000: 350, 1200: 420}
zone = (rect(X[0], 60, X[100] - X[0], 34, 'gx sf-danger-soft', .2, 6) + rect(X[100], 60, X[1000] - X[100], 34, 'gx sf-ghost', .5, 0) + rect(X[1000], 60, X[1200] - X[1000], 34, 'gx sf-ok-soft', .8, 6) +
  line(X[149], 44, X[149], 110, 'mark', 1) + '<circle cx="%d" cy="77" r="7" class="pop sf-accent pulse" style="--d:1s"/>' % X[149] +
  line(X[300], 54, X[300], 100, 'grid') +
  tx(X[0] + 4, 50, 'Dưới 100k: chỉ hàng kèm', 11.5, 'start', 't-dan', .3, 700) + tx(X[149], 128, 'Sàn đơn lẻ: từ 149k', 12, 'middle', 't-acc', 1.1, 800) +
  tx(X[300] + 4, 50, 'Dưới 300k: không trả sau', 11.5, 'start', 't-mut', .6) + tx(X[1200], 128, 'Từ 1 triệu: bật trả sau', 11.5, 'end', 't-ok', .9, 700) +
  ''.join(tx(X[k], 150, l, 11, 'middle', 't-dim') for k, l in [(0, '0'), (100, '100k'), (300, '300k'), (1000, '1 triệu')]))
slide(S, '4 luật giá', 'LUẬT GIÁ SÀN',
 'Không SKU nào lên sàn nếu chưa qua 4 luật', '',
 duo(fig(zone, 158, 'Trục giá đơn hàng (không theo tỷ lệ)') + note('<b>Combo mua chung:</b> 1 túi 140k, combo 3 túi 299k. Đơn trung bình tăng gấp 2, phí cố định mỗi đơn được chia ra.', 'co-accent'),
  numlist([('Đơn lẻ trên sàn tối thiểu khoảng 149k', 'Đơn 79k chỉ còn 1,2% biên đóng góp.'), ('Hàng dưới 100k chỉ làm hàng kèm', 'Trong combo, quà tặng, hoặc bán qua Zalo, offline.'),
   ('Ghi giá trên mỗi lần dùng lên ảnh', 'X đồng/ngày, tính từ dung tích thật.'), ('Trả sau chỉ cho đơn từ 1 triệu', 'Dưới 300k không bật.')])))

# ============ 07
S = '07 · P&amp;L VÀ STRESS TEST'
steps = [('Thuần', 100, 0, 'sf-muted'), ('Giá vốn', -27.0, 100, 'sf-muted'), ('Phí sàn', -24.7, 73, 'sf-danger'), ('Ads', -19.4, 48.3, 'sf-danger'), ('Gói', -2.8, 28.9, 'sf-muted'), ('Hoàn', -3.0, 26.1, 'sf-muted'), ('Biên', 23.1, 0, 'sf-ok')]
k = 1.9; wf = line(20, 236, 426, 236); prev_y = None
for i, (l, v, start, c) in enumerate(steps):
    x = 28 + i * 57; d = .2 + i * .3
    topv = start + v if v > 0 else start; hgt = abs(v) * k; y = 236 - topv * k
    wf += rect(x, y, 40, max(hgt, 3), ('gy ' if v > 0 else 'gy neg ') + c, d, 3)
    wf += ct(x + 20, y - 7, v, 1, '', '', 13, 'middle', 't-dan' if c == 'sf-danger' else '', int(d * 1000)) + tx(x + 20, 254, l, 12, 'middle', 't-mut', d)
    if i < len(steps) - 1:
        ny = 236 - (start + v) * k if i else 236 - 100 * k
        wf += path('M%d,%.1f L%d,%.1f' % (x + 40, ny, x + 57, ny), 'draw ss-line', d + .25)
wf += pulse_dot(28 + 6 * 57 + 20, 236 - 23.1 * k, 6, 'sf-ok', 2.4)
slide(S, 'P&amp;L một đơn 349k', 'ĐƠN CHỦ LỰC MỸ PHẨM, TPCN',
 'Phí sàn cộng ads ăn 44% doanh thu thuần', '',
 duo(fig(wf, 262, 'Đơn 349k, doanh thu thuần 323.148đ = 100. Giá vốn 27%. Số giả định, thay bằng số kế toán'),
  kpis(kpi(cnt(44.1), 'Phí sàn + ads, nhiều hơn giá vốn', 'kpi-danger'), kpi(cnt(23.1), 'Biên đóng góp, còn 15,8% khi bị ép', 'kpi-accent')) +
  note('Mỗi 1 điểm ads tiết kiệm nhờ khách quay lại qua Zalo đáng giá bằng giảm 1 điểm giá vốn.')))

slide(S, 'Stress test 5 loại SKU', 'BIÊN ĐÓNG GÓP, % DOANH THU THUẦN',
 'Khi bị ép, chỉ TPCN và mỹ phẩm chủ lực còn biên hai chữ số', 'Bị ép: giá vốn +5%, ads +20%, tỷ lệ hoàn +2 điểm, giữ nguyên giá bán. 2 trên 5 loại SKU chuyển sang lỗ.',
 '<div class="db-legend step-item"><span><i class="f-muted"></i>Cơ sở</span><span><i class="f-accent"></i>Bị ép</span><span><i class="f-danger"></i>Lỗ</span></div>' +
 dbars_svg([('TPCN liệu trình 890k', 35.9, 30.0), ('Mỹ phẩm, TPCN chủ lực 349k', 23.1, 15.8), ('Thiết bị mẹ &amp; bé 1,29 triệu', 13.3, 6.7), ('Combo refill, tiêu hao 179k', 7.0, -2.0), ('Gia dụng 499k, giá vốn 48%', 4.1, -3.5)], cap='Biên đóng góp: cơ sở và khi bị ép, % doanh thu thuần'))

q = 380 / 23.1
inv = (tx(30, 26, 'Biên đóng góp đơn 349k: 23,1% doanh thu thuần', 12.5, 'start', '', .1, 700) +
  rect(30, 40, 15.5 * q - 2, 40, 'gx sf-ok', .2, 5) + rect(30 + 15.5 * q, 40, 5.4 * q - 2, 40, 'gx sf-danger', .9, 5) + rect(30 + 20.9 * q, 40, 2.2 * q, 40, 'gx sf-danger-2', 1.3, 5) +
  tx(30 + 7.75 * q, 66, 'còn 15,5%', 13, 'middle', 't-on', .6, 800) + tx(30 + 18.2 * q, 66, '5,4%', 13, 'middle', 't-on', 1.2, 800) + tx(30 + 22 * q, 66, '2,2', 12, 'middle', 't-on', 1.6, 800) +
  path('M%.0f,86 L%.0f,104' % (30 + 18.2 * q, 30 + 18.2 * q), 'draw ss-danger', 1.3) + tx(30 + 18.2 * q, 122, 'Thuế TNDN trên giá vốn không được trừ', 11.5, 'end', 't-dan', 1.4) +
  path('M%.0f,86 L%.0f,134' % (30 + 22 * q, 30 + 22 * q), 'draw ss-danger', 1.6) + tx(412, 148, 'Mất khấu trừ VAT đầu vào', 11.5, 'end', 't-dan', 1.7))
slide(S, 'Giá của hàng không hóa đơn', 'ĐƠN 349K, GIÁ VỐN KHÔNG CÓ HÓA ĐƠN',
 'Hàng rẻ nhưng không hóa đơn làm mất 1/3 biên đóng góp', '',
 duo(fig(inv + pulse_dot(30 + 18.2 * q, 60, 5, 'sf-danger', 1.6), 156, 'Phần biên bị ăn mất khi giá vốn không có hóa đơn'),
  kpis(kpi(cnt(7.6), 'Tổng mất trên doanh thu thuần: VAT 6.980đ + TNDN 17.450đ', 'kpi-danger')) + note('Con số để chốt với bộ phận mua hàng khi bàn "hàng rẻ nhưng không hóa đơn".')) +
 note('Giả định mô hình: khấu trừ VAT 8%; phí sàn 20–22% cộng 3.000đ mỗi đơn; ads 10–25% tùy bậc; đóng gói 8.000–25.000đ; hoàn 3–5%. Chưa tính lương, mặt bằng, thuế TNDN.'))

# ============ 08
S = '08 · TUÂN THỦ'
mx_ = (line(50, 20, 50, 250) + line(50, 250, 426, 250) + line(238, 20, 238, 250, 'grid') + line(50, 135, 426, 135, 'grid') +
  tx(238, 272, 'Khả năng bị phát hiện →', 12, 'middle', 't-mut') + '<text x="24" y="135" font-size="12" text-anchor="middle" class="t-mut" transform="rotate(-90 24 135)">Hậu quả →</text>' +
  '<circle cx="130" cy="200" r="24" class="pop sf-muted" style="--d:.4s"/>' + tx(130, 168, 'Shop nhỏ ẩn danh', 12.5, 'middle', '', .5, 700) + tx(130, 240, 'mở shop mới', 11, 'middle', 't-mut', .6) +
  '<circle cx="335" cy="78" r="46" class="pop sf-danger-soft pulse" style="--d:1s"/><circle cx="335" cy="78" r="30" class="pop sf-danger" style="--d:1.1s"/>' +
  tx(335, 142, 'Doanh nghiệp chính quy', 12.5, 'middle', 't-dan', 1.2, 800) + tx(335, 158, 'khóa Mall, gỡ sản phẩm', 11, 'middle', 't-mut', 1.3) +
  path('M150,186 C210,150 250,120 300,96', 'ss-line dash-flow', 0))
slide(S, 'Vùng xám quảng cáo', 'TÍNH BẰNG TIỀN, KHÔNG BẰNG CẢM GIÁC',
 'Lách luật quảng cáo: cược nhỏ ăn ít, thua mất cả kênh', '',
 duo(fig(mx_, 280, 'Xác suất bị xử không chia đều. Con số "80–90% quảng cáo lách" chưa có nguồn đo'),
  card('Vì sao mình là mục tiêu dễ nhất', 'có mã số thuế, có Mall, đối thủ theo dõi', li([('no', 'Đối thủ báo cáo, sàn quét tự động, khách khiếu nại'), ('no', 'Tiền lệ kẹo Kera: 3 người nổi tiếng, mỗi người 2 năm tù'), ('no', 'Luật Quảng cáo 2025: KOL chịu trách nhiệm, TPCN đăng ký nội dung trước')]), stamp=('danger', 'Mục tiêu dễ nhất')) +
  note('<b>Quyết định:</b> claim mạnh nhưng có bằng chứng. TPCN và hàng trẻ em không claim chữa bệnh, không dọa phụ huynh.', 'co-accent')))

tl = (line(20, 60, 420, 60, 'axis-b') + path('M20,60 L420,60', 'draw ss-accent sw3', .2) +
  '<circle cx="90" cy="60" r="9" class="pop sf-accent pulse" style="--d:.5s"/><circle cx="310" cy="60" r="12" class="pop sf-danger pulse" style="--d:1.1s"/>' +
  tx(90, 34, '1/1/2026', 13, 'middle', 't-acc', .6, 800) + tx(90, 90, 'Luật Quảng cáo', 11.5, 'middle', 't-mut', .7) + tx(90, 105, 'Dữ liệu cá nhân', 11.5, 'middle', 't-mut', .7) +
  tx(310, 30, '1/7/2026', 13, 'middle', 't-dan', 1.2, 800) + tx(310, 90, 'Quản lý thuế 108/2025', 11.5, 'middle', 't-mut', 1.3) + tx(310, 105, 'Ngân hàng gửi dữ liệu · Định danh', 11.5, 'middle', 't-mut', 1.3) + mover('M20,60 L420,60', 4, 1, 4))
slide(S, 'Thuế và vận hành cho doanh nghiệp', 'KHÔNG PHẢI QUY ĐỊNH CỦA HỘ KINH DOANH',
 '5 việc tuân thủ áp dụng cho doanh nghiệp', '',
 duo(fig(tl, 116, 'Hai mốc hiệu lực. Cần kiểm lại với kế toán trưởng') + note('Ngưỡng 1 tỷ, đòi lại 1,5% thuế sàn, tài khoản hộ kinh doanh: không áp dụng cho mình.'),
  '<div class="rows">' + ''.join('<div class="row row1 step-item"><div class="row-k">%s</div><div class="row-v">%s</div></div>' % x for x in [
   ('Thuế dùng AI rà gian lận', 'Đối soát doanh thu sàn, Zalo, web với hóa đơn đầu ra hằng tháng'),
   ('Khai bổ sung còn 5 năm', 'Rà sổ 3–5 năm, chủ động khai trước khi bị thanh tra'),
   ('Ngân hàng gửi dữ liệu cho thuế', 'Không còn tài khoản cá nhân nhận tiền bán hàng'),
   ('Định danh người bán, livestream', 'Mỗi SKU một thư mục: hóa đơn, số công bố, ủy quyền'),
   ('Dữ liệu cá nhân', 'Thu số điện thoại qua QR, Zalo phải có ô đồng ý riêng')]) + '</div>'))

# ============ 09
S = '09 · ĐÒN BẨY VẬN HÀNH'
dg = ''
for i in range(53):
    cx = 36 + (i % 11) * 34; cy = 34 + (i // 11) * 34; d = .1 + i * .025
    if i < 47: dg += '<circle cx="%d" cy="%d" r="11" class="pop sf-accent" style="--d:%.2fs"/>' % (cx, cy, d)
    else: dg += '<circle cx="%d" cy="%d" r="10" class="pop ss-danger dashed blink" style="--d:%.2fs"/>' % (cx, cy, 1.6 + (i - 47) * .12)
dg += tx(36, 214, '526.509 gian có đơn (quý II)', 12, 'start', 't-mut', .3) + tx(404, 214, '470.300 (quý III)', 12, 'end', 't-acc', 1.8, 700)
slide(S, 'Hớt khách shop rời sàn', 'ĐÒN BẨY 1',
 '56.209 gian hàng ngừng ra đơn trong quý III', '',
 duo(fig(dg, 224, 'Mỗi chấm ≈ 10.000 gian hàng. Chấm đỏ: gian vừa ngừng ra đơn') + kpis(kpi(cnt(49, 0, '%', '+'), 'Doanh số mỗi gian còn trụ lại', 'kpi-accent')),
  numlist([('Lập danh sách 30 shop cùng ngách', 'Mỗi tuần kiểm shop nào ngừng tăng lượt bán.'), ('Chiếm từ khóa họ từng đứng top', 'Kèm giấy tờ chính hãng.'), ('Xin quyền phân phối', 'Hỏi nhà phân phối vừa mất đại lý.'), ('Tuyển KOC và nhân sự của họ', ''), ('Không mua tồn kho không hóa đơn', 'Mất khoảng 7,6% doanh thu thuần.')])))

LP = 'M150,168 C150,120 290,120 290,168 C290,216 150,216 150,168'
zl = (tx(20, 24, 'Qua sàn', 12.5, 'start', 't-dan', .1, 800) + ico('user', 24, 34, 40, 'ss-muted', .2) + ico('phone', 200, 32, 44, 'ss-danger', .5) + ico('box', 376, 34, 40, 'ss-muted', .8) +
  path('M70,54 L196,54', 'ss-danger dash-flow sw2') + path('M248,54 L372,54', 'ss-danger dash-flow sw2') + mover('M70,54 L372,54', 2.4, 0, 4, 'sf-danger') +
  tx(220, 96, 'mỗi lần mua lại mất ≈ 44%', 12, 'middle', 't-dan', 1, 700) + line(20, 112, 420, 112, 'grid') +
  tx(20, 136, 'Qua Zalo', 12.5, 'start', 't-ok', 1.2, 800) + path(LP, 'draw ss-ok sw3', 1.3) + mover(LP, 3, 1.5, 5, 'sf-ok') + mover(LP, 3, 3, 5, 'sf-ok') +
  ico('qr', 98, 150, 36, 'ss-ok', 1.5) + ico('chat', 306, 150, 36, 'ss-ok', 1.8) + tx(220, 173, 'mua lại', 12.5, 'middle', 't-ok', 2, 800))
nodes = [(220 + 104 * __import__('math').cos(a * 0.785), 118 + 88 * __import__('math').sin(a * 0.785)) for a in range(8)]
nw = ''
for i, (x, y) in enumerate(nodes):
    p = 'M%.0f,%.0f L220,118' % (x, y)
    nw += path(p, 'draw ss-line', .3 + i * .1) + mover(p, 2.2, i * .35, 3.5) + '<circle cx="%.0f" cy="%.0f" r="13" class="pop sf-ghost-2" style="--d:%.2fs"/>' % (x, y, .2 + i * .1) + ico('user', x - 8, y - 8, 16, 'ss-accent', .3 + i * .1)
nw += '<circle cx="220" cy="118" r="30" class="pop sf-accent pulse" style="--d:.1s"/>' + tx(220, 114, 'Kho', 11.5, 'middle', 't-on', .3, 800) + tx(220, 128, 'nội dung', 11.5, 'middle', 't-on', .3, 800)
slide(S, 'Zalo và micro-affiliate', 'ĐÒN BẨY 2 VÀ 3',
 'Bán lần hai không mất 44%, quảng cáo thành biến phí', '',
 grid(2,
  card('Kéo khách về Zalo', '', fig(zl, 222, 'Tem QR bảo hành (6 lên 12 tháng), thẻ QR kiểm hàng thật, nhắc mua lại theo chu kỳ'), 'Kiểm chính sách từng sàn trước khi in tem. Có ô đồng ý dữ liệu riêng.'),
  card('Mạng micro-affiliate', 'hoa hồng 15–20% mỗi đơn', fig(nw, 236, 'Mình cấp video thô, kịch bản, bảng kiểm định. Cộng tác viên dựng lại và gắn link'), 'Bắt buộc: ghi rõ là quảng cáo, chỉ dùng claim trong kho đã duyệt.')))

# ============ 10
S = '10 · KỊCH BẢN VÀ LỘ TRÌNH'
A_, B_, C_ = 'M30,105 C140,100 260,60 410,30', 'M30,105 C140,105 260,105 410,105', 'M30,105 C140,110 260,150 410,182'
fan = (path(A_, 'draw ss-ok sw3', .3) + path(B_, 'draw ss-accent sw5', .1) + path(C_, 'draw ss-danger sw3', .5) + mover(B_, 2.6, .8, 6) + mover(A_, 3.6, 1.2, 4, 'sf-ok') + mover(C_, 3.6, 1.5, 4, 'sf-danger') +
  '<circle cx="30" cy="105" r="8" class="pop sf-text" style="--d:0s"/>' + tx(30, 132, 'Hôm nay', 12, 'start', 't-mut', .2) +
  tx(410, 18, 'A · Chính thức hóa êm', 12.5, 'end', 't-ok', 1, 700) + tx(410, 94, 'B · Hai tốc độ kéo dài (gốc)', 12.5, 'end', 't-acc', .8, 800) + tx(410, 200, 'C · Sốc ngoài, siết mạnh', 12.5, 'end', 't-dan', 1.2, 700))
slide(S, 'Kịch bản A, B, C', 'KỊCH BẢN 2026–2031',
 'Lấy kịch bản B làm gốc', '',
 duo(fig(fan, 208, 'Không gán xác suất. 3 trên 6 chỉ báo đổi chiều thì chuyển kịch bản'),
  '<div class="stack">' + card('A · Cầu hồi lại', '', li(['Mở rộng bậc 2–3, thêm SKU đã chứng minh, mở rộng Mall'], 'go')) +
  card('B · Tầng giữa tiếp tục bị ép', '', li(['Giữ thang giá hai tầng, tồn kho 4–6 tuần, gom khách shop rời sàn']), cls='highlight-card') +
  card('C · Mất việc khu công nghiệp, lãi suất cao', '', li(['Cắt bậc 3 gia dụng, dồn bậc 1–2 thiết yếu, giữ tiền mặt'], 'no')) + '</div>'))

bd = (rect(30, 30, 120, 22, 'gx sf-ok-soft', .1, 6) + rect(152, 30, 136, 22, 'gx sf-ghost', .3, 0) + rect(290, 30, 120, 22, 'gx sf-danger-soft', .5, 6) +
  tx(90, 46, 'A', 13, 'middle', 't-ok', .3, 800) + tx(350, 46, 'C', 13, 'middle', 't-dan', .6, 800) + pulse_dot(232, 41, 9, 'sf-accent', 1) + tx(232, 74, '5 trên 6 chỉ báo đang ở vùng B hoặc nghiêng C', 12, 'middle', 't-acc', 1.2, 700) +
  mover('M40,41 L400,41', 4, 1.4, 3, 'sf-muted'))
slide(S, '6 chỉ báo hằng tháng', 'BẢNG CHỈ BÁO',
 '6 chỉ báo để biết đang ở kịch bản nào', 'Vị trí chấm là cách đọc nhanh theo số mới nhất trong báo cáo, không phải số đo chính thức.',
 fig(bd, 84, 'Đọc nhanh: thị trường đang ở kịch bản B') + '<div class="zrows"><div class="z-legend step-item"><span><i class="za"></i>Nghiêng A</span><span><i class="zb"></i>Kịch bản B</span><span><i class="zc"></i>Nghiêng C</span></div>' +
 zrow('Doanh số so với sản lượng 4 sàn', 'Metric, quý', 'Sản lượng tăng gần bằng', 'Sản lượng âm', 50, '+44,5% so với +12,5%') +
 zrow('Số gian hàng có đơn', 'Metric, quý', 'Tăng lại', 'Giảm thêm >10%', 72, '−10,7% so với quý II') +
 zrow('Thất nghiệp thanh niên đô thị', 'Cục Thống kê, quý', 'Dưới 10%', 'Trên 14%', 58, '12,49%') +
 zrow('FMCG mua về nhà', 'Worldpanel, quý', 'Giá trị tăng dương', 'Sản lượng giảm thêm', 66, 'Giá trị tăng trưởng âm') +
 zrow('Lãi suất huy động', 'NHNN, tháng', 'Dưới 7%', 'Trên 9%', 72, '8,3% đến trên 9%') +
 zrow('Mua lại và đơn trung bình theo tỉnh', 'Data nội bộ, tháng', 'Tăng 2 tháng liền', 'Giảm 2 tháng liền', None, 'Chưa đo: Giai đoạn 0', 'z-hl') + '</div>')

dx = 380 / 90.0
gt = line(30, 132, 410, 132)
for i, (a, b, l, c) in enumerate([(1, 14, 'Mổ data nội bộ', 'sf-accent'), (15, 30, 'Cắt danh mục', 'sf-danger'), (31, 60, 'Test 3 câu hỏi', 'sf-muted'), (61, 90, 'Mở, sửa hoặc dừng', 'sf-ok')]):
    y = 14 + i * 29; d = .2 + i * .4; x = 30 + (a - 1) * dx
    gt += rect(x, y, (b - a + 1) * dx, 20, 'gx ' + c, d, 6)
    gt += tx(x + (b - a + 1) * dx + 6, y + 15, l, 12, 'start', '', d + .4, 700) if i < 2 else tx(x + 8, y + 15, l, 12, 'start', 't-on', d + .4, 800)
gt += ''.join(tx(30 + t * dx, 150, 'Ngày %d' % t, 11, 'middle', 't-dim') for t in (1, 30, 60, 90)) + mover('M30,132 L410,132', 5, 1.5, 5)
slide(S, 'Lộ trình 90 ngày', 'LỘ TRÌNH',
 '2 tuần đầu chỉ đo, không làm gì mới', '',
 duo(fig(gt, 158, 'Tới ngày 90 mới quyết mở rộng, sửa hay dừng') + note('<b>Owner:</b> Lead Ecom (danh mục, giá) · Kế toán (hóa đơn, P&amp;L thật) · CMO (nội dung, affiliate) · CEO (chốt giỏ C, mức độ claim).'),
  '<div class="timeline">' + ''.join('<div class="tl-item step-item"><div class="tl-when">%s</div><div class="tl-what"><b>%s</b><span>%s</span></div></div>' % x for x in [
   ('Ngày 1–14', 'P&amp;L thật theo SKU × kênh', 'Chân dung khách theo tỉnh, dải giá; tỷ lệ mua lại.'),
   ('Ngày 15–30', '3 giỏ A, B, C', 'A: biên ≥12%, dồn 80% vốn. B: đóng lại combo trên 220k. C: xả trong 30 ngày.'),
   ('Ngày 31–60', 'Test', 'Gói nhỏ hay gói kinh tế; giảm giá hay nội dung chứng minh; khách có quay lại không.'),
   ('Ngày 61–90', '5 điều kiện mở rộng', 'Hồ sơ đủ, lý do mua rõ, biên dương khi bị ép, đủ sản lượng, tồn kho ≤6 tuần.')]) + '</div>'))

pl = ''
for i, n in enumerate(['Shopee', 'TikTok', 'Lazada', 'Web', 'Zalo']):
    y = 14 + i * 40; d = .1 + i * .12; p = 'M100,%d C140,%d 150,110 186,110' % (y + 14, y + 14)
    pl += rect(12, y, 88, 28, 'pop sf-ghost-2', d, 8) + tx(56, y + 19, n, 12, 'middle', '', d + .1, 600) + path(p, 'ss-accent dash-flow') + mover(p, 1.8, i * .3, 3.5)
pl += rect(186, 70, 84, 80, 'pop sf-accent', .9, 12) + '<g transform="translate(212 82) scale(1.33)"><g class="spin ss-on">%s</g></g>' % ICONS['gear'] + tx(228, 138, 'Claude Code', 11.5, 'middle', 't-on', 1.1, 800)
for j, (y, n1, n2) in enumerate([(40, 'File xlsx', 'P&amp;L, khách, mua lại'), (132, 'Tóm tắt 1 trang', '10 phát hiện có số')]):
    p = 'M270,110 C300,110 300,%d 326,%d' % (y + 22, y + 22)
    pl += path(p, 'ss-ok dash-flow') + mover(p, 1.6, 1.4 + j * .5, 3.5, 'sf-ok') + ico('doc', 328, y + 4, 34, 'ss-ok', 1.4 + j * .3) + tx(368, y + 18, n1, 12.5, 'start', '', 1.6 + j * .3, 700) + tx(368, y + 34, n2, 10.5, 'start', 't-mut', 1.6 + j * .3)
slide(S, 'Giai đoạn 0: giao Claude Code', 'ĐỀ BÀI THI CÔNG',
 'Giai đoạn 0: mổ 18 tháng đơn hàng', '',
 duo(fig(pl, 220, 'Export đơn hàng 05/2025–10/2026 và bảng giá vốn có hóa đơn → chỉ 2 file đầu ra'),
  card('Tiêu chí đạt', 'đo được', li(['Doanh thu từng tháng khớp số Kế toán ±1%', '100% đơn gán được kênh, tỉnh, dải giá', 'Chỉ ra SKU biên âm; tách tăng giá với tăng sản lượng']), 'Luật: không gọi Claude API, không đẩy data khách ra ngoài máy, che số điện thoại.', cls='highlight-card') +
  note('1 điểm dừng chờ duyệt sau khi audit data đầu vào.')))

mg = ''
for i, n in enumerate(['Báo cáo gốc', 'Final Master', 'Bản 2', 'Bản ChatGPT', 'Người kinh doanh']):
    y = 22 + i * 46; d = .1 + i * .15; p = 'M150,%d C230,%d 250,120 320,120' % (y, y)
    mg += '<circle cx="140" cy="%d" r="8" class="pop sf-muted" style="--d:%.2fs"/>' % (y, d) + tx(126, y + 4, n, 12.5, 'end', '', d, 600) + path(p, 'draw ss-accent sw2', d + .3) + mover(p, 2.2, .8 + i * .3, 3.5)
mg += '<circle cx="358" cy="120" r="46" class="pop sf-accent-soft pulse" style="--d:1.2s"/><circle cx="358" cy="120" r="34" class="pop sf-accent" style="--d:1.3s"/>' + tx(358, 117, 'Bản', 12.5, 'middle', 't-on', 1.5, 800) + tx(358, 132, 'final', 12.5, 'middle', 't-on', 1.5, 800)
slide(S, 'Đối chiếu 5 nguồn', 'PHỤ LỤC',
 'Mỗi nguồn giỏi đúng một mảng', '',
 duo(fig(mg, 232, 'Bản final giữ phần mạnh, bỏ phần sai của từng bản'),
  '<div class="rows">' + ''.join('<div class="row row1 step-item"><div class="row-k">%s</div><div class="row-v"><span class="up">Giữ</span>%s<br><span class="down">Loại</span>%s</div></div>' % x for x in [
   ('Báo cáo gốc', 'Trend định tính, combo', 'Khung Nhật 1997, P&amp;L thiếu phí sàn'),
   ('Final Master', 'Combo mua chung, affiliate, QR', 'Dùng "80%" như sự thật, hook trái luật'),
   ('Bản 2', 'Nền số có nhãn tin cậy, kịch bản', 'Viết cho hộ kinh doanh'),
   ('Bản ChatGPT', 'Cơ chế ngân sách, stress test', 'Quá rào đón, ít quyết định'),
   ('Người kinh doanh', 'GMV tăng do giá và dời chỗ', '"80–90% lách luật" chưa có nguồn đo')]) + '</div>'))

tg = ('<circle cx="220" cy="105" r="84" class="pop ss-line sw2 pulse" style="--d:.1s"/><circle cx="220" cy="105" r="58" class="pop ss-accent sw2" style="--d:.3s"/><circle cx="220" cy="105" r="32" class="pop sf-accent-soft" style="--d:.5s"/><circle cx="220" cy="105" r="12" class="pop sf-accent pulse" style="--d:.7s"/>' +
  path('M40,30 C110,40 160,70 214,101', 'draw ss-ok sw3', 1) + mover('M40,30 C110,40 160,70 214,101', 2.4, 1.6, 5, 'sf-ok') + tx(40, 20, 'Data đơn hàng của mình', 12.5, 'start', 't-ok', 1.2, 700))
slide(S, 'Chưa kiểm chứng và việc tiếp theo', 'KẾT',
 'Bắt đầu từ data của chính mình', '',
 duo(fig(tg, 200, 'Data nội bộ phản ánh phần chìm sớm hơn mọi báo cáo công khai'),
  '<div class="stack">' + card('5 điều chưa kiểm được', '', li(['Tăng giá thuần so với đổi cơ cấu hàng', 'Nợ xấu FE Credit quý II/2026', 'Phí sàn chính xác từng ngành của mình', 'Tỷ trọng 5 nhóm khách trong tệp khách', 'Chính sách từng sàn về QR'], 'go')) +
  card('Việc tiếp theo', '', li(['Chốt đề bài Giai đoạn 0, giao Claude Code', 'Kế toán chuẩn bị bảng giá vốn có hóa đơn', 'Lead Ecom lập danh sách 30 shop đối thủ']), stamp=('success', 'Làm ngay'), cls='highlight-card') + '</div>'))


build(sys.argv[1] if len(sys.argv) > 1 else 'GenZ_GenAlpha_Deck_v1_112026.html', 'Tiêu dùng Gen Z &amp; Gen Alpha 2026–2031')
