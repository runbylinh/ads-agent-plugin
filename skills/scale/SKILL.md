---
name: scale
description: Lập kế hoạch mở rộng chiến dịch Meta Ads / TikTok Ads đã có kết quả — kiểm tra điều kiện scale (đủ ngày test, chi phí/kết quả ổn định trong ngưỡng, tỷ lệ chốt, tồn kho và năng lực tư vấn, tracking), chọn cách scale dọc (tăng ngân sách 20–30% mỗi 2–3 ngày), ngang (nhân bản sang tệp mới, Lookalike, tệp rộng, giữ ID bài/Spark Ads), retarget nhiều lớp, mở rộng Creative; lịch tăng, ngân sách thêm cần duyệt, điểm dừng quay lại; trình Duyệt D6. Dùng khi người dùng gõ /ads:scale, nói "scale ads", "tăng ngân sách", "nhân bản camp", "mở rộng tệp", "camp đang tốt muốn đẩy mạnh".
argument-hint: "[CP-YYMM-NN]"
---

# /ads:scale (Execution)

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/scale.md`, `references/kien-thuc/nguong-tham-chieu.md`,
`references/kien-thuc/pheu-va-retargeting.md` (mục 5), báo cáo mới nhất, `06-ngan-sach-kpi.md`, `cau-hinh.json`.

## Bước 1 – Kiểm tra điều kiện (bảng Đạt/Chưa/Chưa rõ)
- Đã qua Testing & tối ưu đủ thời gian; số liệu nhiều ngày, không phải một ngày đẹp.
- Chi phí/kết quả trong ngưỡng đã duyệt; tỷ lệ chốt phía sau đạt (hỏi người dùng/CRM).
- Tồn kho, nhân sự tư vấn/giao hàng chịu được lượng tăng (hỏi).
- Tracking ổn; không có cảnh báo Frequency.
Chưa đạt → không lập kế hoạch tăng ngân sách; nêu việc cần làm trước.

## Bước 2 – Chọn cách scale cho từng nhóm/Creative đạt
Dọc · Ngang · Retarget nhiều lớp · Mở rộng Creative (`scale.md` mục 2–3), riêng Meta và TikTok.
Ghi Ad ID/Creative ID nguồn để so sánh bản nhân bản với bản gốc.

## Bước 3 – Kế hoạch
Bảng: nhóm · cách scale · bước tăng · lịch (ngày) · ngân sách thêm · tổng sau tăng · điều kiện tiếp tục · **điểm dừng**
(nếu chi phí/kết quả vượt X% trong Y ngày → quay lại mức trước; X, Y người dùng duyệt) · Creative dự phòng.
Tổng ngân sách không vượt ngân sách đã duyệt; vượt → ghi rõ phần cần duyệt thêm.
Rủi ro: CPM tăng mùa cao điểm, mỏi Creative, tệp bão hoà, học lại sau khi tăng mạnh.

## Bước 4 – Lưu và duyệt
Ghi `chien-dich/<CP>/scale/<ngay>.md`; thêm dòng mới (Creative/nhóm nhân bản) vào `ads-plan.csv` trạng thái "Chờ duyệt".
DỪNG – D6. Agent không tự đổi ngân sách hay nhân bản trên nền tảng; Marketer thực hiện
(hoặc Agent tạo bản nhân bản ở trạng thái tạm dừng khi `che_do_ghi_nen_tang = "tam-dung"` và người dùng duyệt từng việc).
