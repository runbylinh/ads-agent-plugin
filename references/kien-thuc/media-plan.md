# Media Plan, ngân sách và Ads Plan

## 1. Đầu vào
- Marketing Plan và mục tiêu chiến dịch.
- Sản phẩm, giá bán, biên lợi nhuận, Offer đã xác minh.
- Nhóm khách và Research.
- Điểm đến: Messenger/Instagram Direct, Website, Lead form, link sàn, TikTok Instant Page…
- Tổng ngân sách và thời gian chạy được duyệt.
- Creative Ads đã chuẩn bị.
- Dữ liệu lịch sử nếu có: CPM, CTR, CPC, CPL/CPA, đơn, doanh thu.
Thiếu biên lợi nhuận, giá trị đơn hoặc dữ liệu chuyển đổi → ghi rõ giới hạn; **không tự đặt CPA/ROAS mục tiêu**.

## 2. Performance Ads Plan gồm 7 phần
1. Mục tiêu và chỉ số kết quả.
2. Phân chia Testing – Đo lường & tối ưu – Scale Up.
3. Ngân sách và thời gian từng giai đoạn, kèm giả định.
4. Cấu trúc Campaign/Ad Set (Ad Group)/Ad đề xuất — riêng cho từng nền tảng.
5. Creative nào dùng ở nhóm nào, mục tiêu nào.
6. KPI và điều kiện đánh giá/chuyển giai đoạn.
7. Rủi ro, dữ liệu còn thiếu, phương án dự phòng.

Không mặc định chia 20/50/30 hay một mức/ngày cho mọi doanh nghiệp. Không đủ căn cứ → đưa kịch bản, ghi giả định.

## 3. Phân bổ ngân sách – cách lập luận (kiến thức nền)
Không dùng tỷ lệ cố định; lập luận theo các câu hỏi:
1. **Ngân sách tối thiểu để học**: mỗi nhóm quảng cáo cần đủ kết quả trong kỳ để nền tảng tối ưu và để so sánh có ý nghĩa.
   Ước lượng: ngân sách/ngày/nhóm ≈ (số kết quả mong muốn/tuần ÷ 7) × CPA dự kiến (từ dữ liệu lịch sử hoặc kịch bản).
   Nếu tổng ngân sách không đủ cho nhiều nhóm → giảm số nhóm, không chia mỏng.
2. **Số biến cần thử** (Angle/Hook/tệp) → quyết định số nhóm/Ad giai đoạn Testing.
3. **Nền tảng nào khách đang ở**, Creative sẵn có cho nền tảng nào (TikTok cần video dọc tự nhiên).
4. **Tầng phễu**: tệp retarget thường nhỏ, ngân sách theo quy mô tệp; khách mới cần phần lớn ngân sách khi mục tiêu là đơn mới.
5. **Mùa vụ**: CPM thường tăng gần dịp lễ/sale lớn; dự phòng ngân sách và thời gian thử sớm hơn.
Trình bày 2–3 kịch bản (thận trọng / cơ sở / tham vọng) với giả định CPA/CPM rõ ràng.

## 4. Ads Plan (mỗi dòng một Ad)
| Trường | Nội dung |
| --- | --- |
| Nền tảng | Meta / TikTok |
| Campaign ID | Mã chiến dịch |
| Mục tiêu | Nhận biết, truy cập, tin nhắn, lead, mua hàng |
| Giai đoạn | Testing / Tối ưu / Scale |
| Ad Set / Ad Group ID | Nhóm khách, vị trí, ngân sách |
| Ad ID / Creative ID | Mã quảng cáo, mã phiên bản |
| Content ID | Mã nội dung gốc |
| Ngân sách đã duyệt, thời gian | Theo phê duyệt |
| CTA, điểm đến | |
| KPI | Chỉ số và mục tiêu đã duyệt |
| Trạng thái | Nháp / Chờ duyệt / Đã duyệt / Đã thiết lập (Tạm dừng) / Đang chạy / Tạm dừng / Kết thúc |
| Kết quả | Chi phí, phân phối, nhấp, chuyển đổi (cập nhật vào Performance Log) |
Mẫu: `templates/ads-plan.csv`, `templates/performance-log.csv`. Không tự điền ngân sách/KPI chưa duyệt.

## 5. Checklist trước khi triển khai
- Tổng ngân sách các giai đoạn khớp ngân sách được duyệt?
- Mục tiêu Campaign đúng điểm chuyển đổi?
- Phân biệt khách mới và tệp retarget?
- Creative đúng vai trò ở từng tầng?
- KPI có căn cứ dữ liệu hoặc giả định ghi rõ?
- Có mã liên kết Campaign – Ad – Creative – Content?

## 6. Prompt gốc (tham chiếu)
```txt
Hãy lập Performance Ads Plan gồm:
1. Mục tiêu và chỉ số kết quả.
2. Phân chia Testing – Đo lường & tối ưu – Scale Up.
3. Ngân sách và thời gian từng giai đoạn, kèm giả định.
4. Cấu trúc Campaign/Ad Set/Ad đề xuất.
5. Creative nào dùng ở từng nhóm và mục tiêu.
6. KPI và điều kiện đánh giá/chuyển giai đoạn.
7. Rủi ro, dữ liệu còn thiếu và phương án dự phòng.

Không tự đặt ngân sách, KPI, CPL, CPA hoặc ROAS khi thiếu căn cứ.
Không mặc định chia ngân sách theo tỷ lệ cố định.
Tách dữ liệu đầu vào, giả định và đề xuất.
```
