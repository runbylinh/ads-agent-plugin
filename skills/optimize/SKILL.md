---
name: optimize
description: Phân tích và tối ưu quảng cáo Meta Ads / TikTok Ads từ báo cáo — chẩn đoán theo tầng (phân phối CPM/Frequency → thu hút Hook rate/Link CTR → nhấp CPC → chuyển đổi tin nhắn/lead/đơn → sau chuyển đổi tư vấn/chốt), không kết luận từ một chỉ số, đặt giả thuyết, chọn một yếu tố để thay, phân loại Creative Giữ/Sửa/Thử tiếp/Dừng, brief Creative mới khi mỏi, kế hoạch thử nghiệm tiếp theo và nhật ký TEST; mọi thay đổi ngân sách/tắt quảng cáo là đề xuất chờ Duyệt D6. Dùng khi người dùng gõ /ads:optimize, nói "tối ưu quảng cáo", "CPL cao quá", "CTR thấp", "ads không ra số", "frequency cao", "nên tắt ad nào", "vì sao có click mà không có inbox".
argument-hint: "[CP-YYMM-NN] [vấn đề nếu có]"
---

# /ads:optimize (Execution)

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/chan-doan-toi-uu.md`, `references/kien-thuc/chi-so.md`,
`references/kien-thuc/nguong-tham-chieu.md`, `references/kien-thuc/pheu-va-retargeting.md` (mục 8), báo cáo mới nhất trong `chien-dich/<CP>/bao-cao/`,
`nhat-ky-thu-nghiem.csv`, `cau-hinh.json`.

## Bước 0 – Đầu vào
Cần báo cáo đã kiểm tra dữ liệu (chạy `/ads:report` trước nếu chưa có hoặc đã cũ). Kiểm tra đủ điều kiện đánh giá:
số ngày, hiển thị tối thiểu (ngưỡng đã duyệt; chưa có thì nêu tham chiếu ≥ 3 ngày, ≥ 1.000 hiển thị/nhóm và hỏi). Chưa đủ → không đề xuất tắt/scale.
Kiểm tra nhóm đang trong giai đoạn học hoặc vừa sửa < 2 ngày → khuyên chờ.

## Bước 1 – Chẩn đoán theo tầng
Với từng nhóm/Creative có cảnh báo, đi lần lượt:
1. Phân phối: CPM, Frequency, chi tiêu so ngân sách (thiếu chi tiêu → tệp hẹp/giá thầu/từ chối duyệt).
2. Thu hút: Hook rate (video), Link CTR.
3. Nhấp: CPC (link) — xem cùng CPM và Link CTR.
4. Chuyển đổi: chi phí/kết quả, tỷ lệ nhấp → tin nhắn/lead/đơn (điểm đến, Offer, tốc độ tải, form).
5. Sau chuyển đổi: tỷ lệ phản hồi, tin nhắn → lead/đơn, tỷ lệ chốt (cần số từ người dùng/CRM).
Dùng bảng "Dấu hiệu → cần kiểm tra" ở `chan-doan-toi-uu.md`. Mỗi vấn đề ghi: **dữ kiện** (số, kỳ) → **giả thuyết** (có thể nhiều) → **dữ liệu cần kiểm tra thêm**.
Không kết luận nguyên nhân từ một chỉ số; so cùng điều kiện; ROAS thấp → xem MER trước khi đề xuất cắt.

## Bước 2 – Phân loại và đề xuất
Bảng Creative/nhóm: Kết luận (Giữ / Sửa / Thử tiếp / Dừng / Scale→ `/ads:scale`) · căn cứ · hành động đề xuất · ai làm.
Quy tắc quy đổi theo tỷ lệ so mục tiêu ở `nguong-tham-chieu.md` mục 3 chỉ dùng khi người dùng đã duyệt ngưỡng.
Đề xuất tắt/giảm kèm chi phí đã tiêu và lý do. Không đề xuất tăng ngân sách khi chi phí/kết quả đang xấu.

## Bước 3 – Vòng thử nghiệm tiếp theo
Chọn **một yếu tố** cho mỗi vấn đề ưu tiên (Hook / Angle / Creative / CTA / tệp / điểm đến). Ghi TEST mới vào `nhat-ky-thu-nghiem.csv`.
Phát hiện → việc Creative theo bảng `chan-doan-toi-uu.md` mục 2; cần bản mới → gọi `/ads:variation` hoặc `/ads:content`
(Frequency cao: giữ Offer & tệp, đổi góc tiếp cận, hình, Hook; 3 hướng; đủ tỷ lệ Feed + 9:16).
Vấn đề sau tin nhắn (tư vấn chậm, kịch bản yếu) → ghi rõ là việc ngoài quảng cáo, đề xuất cho người phụ trách.
Cập nhật kết quả các TEST đã đủ thời gian.

## Bước 4 – Lưu và duyệt
Ghi `chien-dich/<CP>/toi-uu/<ngay>.md` (vấn đề · căn cứ · giả thuyết · đề xuất · thử nghiệm tiếp theo).
DỪNG – D6: liệt kê từng hành động cần duyệt (đổi ngân sách, tắt Ad, thêm Creative). Agent không tự thực hiện;
Marketer làm trong Ads Manager (hoặc, nếu `che_do_ghi_nen_tang = "tam-dung"` và người dùng duyệt từng việc, Agent chỉ được **tạm dừng** Ad đã nêu — không xoá, không đổi ngân sách).
