---
name: budget
description: Phân bổ ngân sách quảng cáo và KPI cho Meta Ads và TikTok Ads — tính ngược từ doanh thu/mục tiêu (AOV, biên lợi nhuận, tỷ lệ chốt → CPA/CPL hoà vốn và mục tiêu, ROAS hoà vốn), ngân sách tối thiểu để học cho từng nhóm, phân bổ theo nền tảng, giai đoạn, tầng phễu bằng lập luận và kịch bản (không chia tỷ lệ cố định), lịch tiêu theo ngày/tuần, ngưỡng cảnh báo ghi vào cau-hinh.json; trình Duyệt D4. Dùng khi người dùng gõ /ads:budget, nói "phân bổ ngân sách ads", "tính KPI quảng cáo", "CPL tối đa bao nhiêu", "ROAS hoà vốn", "chia tiền Meta TikTok", "ngân sách bao nhiêu là đủ".
argument-hint: "[CP-YYMM-NN] [tổng ngân sách]"
---

# /ads:budget

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/chi-so.md` (mục 5), `references/kien-thuc/media-plan.md` (mục 3),
`references/kien-thuc/nguong-tham-chieu.md`, `chien-dich/<CP>/05-media-plan.md` (nếu có), `ho-so.md`, `cau-hinh.json`.

## Bước 1 – Thu số đầu vào (hỏi phần thiếu, không tự điền)
Tổng ngân sách duyệt, thời gian; mục tiêu kết quả (đơn/lead/tin nhắn/doanh thu); AOV; biên lợi nhuận gộp; tỷ lệ chốt (tin nhắn/lead → đơn);
dữ liệu lịch sử CPM, Link CTR, CPC, chi phí/kết quả theo nền tảng; VAT/phí (số trên nền tảng thường chưa gồm VAT).

## Bước 2 – Tính KPI
- Có đủ số: CPA hoà vốn = lợi nhuận gộp/đơn; ROAS hoà vốn = 1/biên; CPL/chi phí tin nhắn tối đa = CPA hoà vốn × tỷ lệ chốt.
  CPA mục tiêu < hoà vốn (người dùng chọn biên an toàn).
- Tính ngược: kết quả mục tiêu × CPA dự kiến = ngân sách cần; so với ngân sách duyệt → đủ/thiếu bao nhiêu.
- Thiếu số: đưa 3 kịch bản (thận trọng / cơ sở / tham vọng) với CPA giả định ghi rõ nguồn (lịch sử, tham chiếu); không trình như sự thật.
Bảng: Chỉ số · Công thức · Số đầu vào · Kết quả · Nguồn/giả định.

## Bước 3 – Phân bổ
Theo `media-plan.md` mục 3, lập luận cho từng chiều:
- **Nền tảng**: nền tảng chính/thử, lý do.
- **Giai đoạn**: Testing (đủ để mỗi nhóm có đủ dữ liệu theo ngưỡng đánh giá) → Tối ưu → Scale (dự phòng, chỉ dùng khi đạt điều kiện).
- **Tầng phễu**: khách mới vs retarget theo quy mô tệp ước tính.
- **Ngân sách tối thiểu/nhóm/ngày** = (kết quả mong muốn/tuần ÷ 7) × CPA dự kiến; tổng không đủ cho số nhóm → giảm số nhóm.
- **Lịch tiêu** theo tuần (mùa vụ: CPM tăng gần dịp lễ, thử sớm hơn).
Không dùng tỷ lệ cố định. Nếu người dùng hỏi tỷ lệ "chuẩn", nêu các tỷ lệ tham chiếu ở `nguong-tham-chieu.md` mục 5 kèm cảnh báo.

## Bước 4 – Ngưỡng cảnh báo
Đề xuất giá trị cho `cau-hinh.json → nguong` từ KPI vừa tính (CPA/CPL/chi phí tin nhắn tối đa, ROAS tối thiểu, Link CTR, Frequency,
số ngày & hiển thị tối thiểu để đánh giá). Chỉ ghi vào file sau khi người dùng duyệt.

## Bước 5 – Lưu và duyệt
Ghi `chien-dich/<CP>/06-ngan-sach-kpi.md`; cập nhật cột ngân sách/KPI trong `ads-plan.csv` sau duyệt.
DỪNG – D4: "Bạn duyệt ngân sách, KPI và ngưỡng cảnh báo chứ?"
