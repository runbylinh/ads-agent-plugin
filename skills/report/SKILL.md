---
name: report
description: Tổng hợp báo cáo hiệu quả Meta Ads và TikTok Ads — lấy số qua Meta Ads MCP / TikTok for Business MCP (chỉ đọc) hoặc file xuất CSV/XLSX trong ads-workspace/nhap, kiểm tra dữ liệu (kỳ, đơn vị, định nghĩa, cột thiếu, cửa sổ quy gán, Link CTR khác CTR all), tính chỉ số từ số gốc bằng script, tổng hợp theo nền tảng → Campaign → Ad Set/Ad Group → Ad → Creative ID, đối chiếu KPI và ngưỡng đã duyệt, so sánh Creative cùng điều kiện, phễu đến tin nhắn/lead/đơn (ghép CRM nếu có), tách dữ kiện/nhận định/giả thuyết, cập nhật Performance Log; có thể chạy định kỳ. Dùng khi người dùng gõ /ads:report, nói "báo cáo quảng cáo", "camp chạy thế nào", "tổng hợp số ads tuần này", "creative nào tốt nhất", "đọc file xuất ads manager", "ROAS tháng".
argument-hint: "[CP-YYMM-NN] [kỳ: hôm qua | 7 ngày | tháng | từ–đến]"
---

# /ads:report (Execution)

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/chi-so.md`, `references/kien-thuc/do-luong-bao-cao.md`,
`references/kien-thuc/chan-doan-toi-uu.md` (mục 1), `cau-hinh.json`, `chien-dich/<CP>/ads-plan.csv`, `06-ngan-sach-kpi.md`.

## Bước 1 – Phạm vi
Kỳ báo cáo, nền tảng, chiến dịch (một CP hay toàn tài khoản), cấp chi tiết (mặc định đến Ad/Creative). Hỏi cửa sổ quy gán nếu cần so sánh.

## Bước 2 – Lấy số (chỉ đọc)
- **MCP**: dùng công cụ đọc của Meta Ads MCP / TikTok for Business MCP; lấy theo cấp Ad: chi phí, hiển thị, reach, frequency, link clicks,
  clicks all, kết quả + loại kết quả, tin nhắn, lead, mua hàng, giá trị, video 2s/3s, 6s/ThruPlay. Lưu bản thô vào
  `chien-dich/<CP>/bao-cao/<ky>/du-lieu-<nen-tang>.csv`.
- **File xuất**: người dùng bỏ CSV/XLSX vào `ads-workspace/nhap/`. Gợi ý cột cần xuất (theo `chi-so.md` mục 4), xuất theo cấp Ad, có tên Ad.
- Doanh thu/đơn thật: file CRM/POS nếu người dùng đưa (bỏ thông tin cá nhân).
Không đọc được → ghi `null` + lý do; không ước đoán.

## Bước 3 – Kiểm tra và tính
```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/ads_metrics.py kiem <file>
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/ads_metrics.py tinh <file> --cap ad --cau-hinh ads-workspace/cau-hinh.json --out chien-dich/<CP>/bao-cao/<ky>
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/ads_metrics.py tinh <file> --cap campaign --cau-hinh ads-workspace/cau-hinh.json --out chien-dich/<CP>/bao-cao/<ky>
```
Đọc `kiem`: cột thiếu, chỉ có Clicks (all), nhiều loại kết quả, không có tên Ad → nêu trong phần "Kiểm tra dữ liệu".
Làm sạch theo `do-luong-bao-cao.md` mục 2 (trùng lead, đơn test, doanh thu lệch, thiếu chi phí, khung thời gian).
Đối chiếu tổng chi phí với Ads Manager/MCP; lệch thì báo.

## Bước 4 – Viết báo cáo
`chien-dich/<CP>/bao-cao/<ky>/bao-cao.md` theo cấu trúc 8 phần ở `do-luong-bao-cao.md` mục 3:
1. Kiểm tra dữ liệu · 2. Tổng quan theo nền tảng vs KPI · 3. Theo Campaign → nhóm → Ad/Creative (bảng từ script) ·
4. So sánh Creative cùng mục tiêu/kỳ/tệp (Hook rate, Link CTR, chi phí/kết quả) · 5. Phễu và điểm nghẽn ·
6. **Dữ kiện / Nhận định / Giả thuyết** + dữ liệu cần kiểm tra thêm · 7. Đề xuất sơ bộ Giữ/Sửa/Thử tiếp/Dừng/Scale (chi tiết ở `/ads:optimize`) ·
8. So với kỳ trước + bộ nhớ chiến dịch.
Mở đầu bằng 3 dòng: đúng hướng không, điểm nghẽn ở đâu, tuần tới làm khác gì.
Nhóm chưa đủ dữ liệu (dưới ngưỡng hiển thị/ngày) ghi "chưa đủ dữ liệu", không kết luận.
ROAS ghi rõ "theo nền tảng, cửa sổ quy gán …"; có doanh thu CRM thì thêm MER/CAC.

## Bước 5 – Cập nhật
Thêm dòng vào `performance-log.csv` (theo kỳ, cấp Ad, ghi nguồn số và cửa sổ quy gán). Cập nhật `trang-thai.md`.
Báo 5 dòng trong hội thoại, gợi ý `/ads:optimize` nếu có cảnh báo.

## Chạy định kỳ
Người dùng muốn tự động (hằng ngày/hằng tuần): đề xuất đặt Scheduled Task chạy `/ads:report <CP> hôm qua` (hoặc 7 ngày) ở chế độ
**chỉ tạo báo cáo nháp trong workspace — không gửi email, không sửa chiến dịch**. Người dùng tự tạo lịch.
