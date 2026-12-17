# Gói skill + agent: Interactive Web Slides v3.1

## Có gì trong gói
- `skills/interactive-web-slides/`: skill dựng deck (khung HTML, thư viện hình chuyển động, script kiểm, ví dụ 33 slide)
- `agents/web-slide-builder.md`: agent cho Claude Code, nhận file .md, .pdf hoặc link web rồi chạy skill
- `publish.config.example.json`: mẫu cấu hình đăng web, mặc định là chế độ nháp

## Cài vào Claude Code
1. Chép `skills/interactive-web-slides` vào `.claude/skills/` của dự án (hoặc `~/.claude/skills/` để dùng mọi dự án).
2. Chép `agents/web-slide-builder.md` vào `.claude/agents/`.
3. Thử: `python3 .claude/skills/interactive-web-slides/examples/genz_deck_content.py thu.html` rồi `python3 .claude/skills/interactive-web-slides/scripts/validate_deck.py thu.html` phải in `ĐẠT`.
4. Bắt buộc cho bước trích nguồn HTML và bước chụp soát: `pip install playwright && playwright install chromium`.

## Đổi từ v3 sang v3.1 (15/11/2026)
- Bỏ việc tự tắt hiệu ứng theo cài đặt Windows/macOS ("giảm chuyển động"). Lý do: máy Windows tắt Animation effects sẽ thấy deck đứng im.
- Thêm nút ✦ (phím M) để người xem tự bật/tắt hiệu ứng. Mặc định bật, lựa chọn lưu lại trên máy.
- Chuyển động lặp to hơn: cột và thanh "thở" lệch nhịp, chấm nhịp đập to hơn, sóng lan rộng hơn, chấm chạy to hơn, dải quét sáng rõ hơn.
- `validate_deck.py` chặn khung còn tự tắt theo cài đặt máy.
- `screenshot_check.py` giả lập chế độ giảm chuyển động trên máy tính và báo lỗi nếu slide có dưới 1.500 điểm ảnh thay đổi trong 0,8 giây (đổi ngưỡng bằng biến MIN_LOOP_PX).

## Đổi từ v2 sang v3
- Luật cứng: mọi slide phải có hình SVG và chuyển động lặp gắn số liệu; script kiểm chặn nếu thiếu.
- `extract_source.py`: mở HTML bằng trình duyệt, tách dữ liệu JSON nhúng.
- `screenshot_check.py`: tự dò nhãn chồng nhau, nhãn ra ngoài khung.
- Hàm mới: `hbars`, `dbars_svg`, `flow_steps`, `pulse_dot`, `compact`.

## Nối với web
Chép `publish.config.example.json` thành `publish.config.json` trong dự án, điền repo, đường dẫn và lệnh deploy. Để `"mode": "draft"` cho tới khi tin agent; đổi sang `"auto"` thì agent đăng công khai không cần duyệt.
