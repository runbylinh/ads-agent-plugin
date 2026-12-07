# Ngưỡng tham chiếu và quy tắc ra quyết định

**Quan trọng:** không có ngưỡng chung cho mọi doanh nghiệp. Các số dưới đây là **tham chiếu khởi điểm** gom từ nhiều bài học/case,
có chỗ mâu thuẫn nhau. Agent chỉ dùng khi người dùng chưa có số của mình, phải nói rõ "tham chiếu, chưa phải ngưỡng của bạn",
và đề nghị người dùng xác nhận trước khi ghi vào `cau-hinh.json → nguong`. Khi có dữ liệu lịch sử, ngưỡng tính từ dữ liệu đó.

## 1. Thời gian và lượng dữ liệu trước khi đánh giá
| Quy tắc | Giá trị tham chiếu |
| --- | --- |
| Thời gian tối thiểu trước khi đánh giá | ≥ 3 ngày (3–5 ngày), mỗi Ad Set/Ad Group ≥ 1.000 lượt hiển thị |
| Không tối ưu sớm | Không sửa trong 2 ngày đầu; sau mỗi lần sửa chờ 1–2 ngày rồi mới đánh giá |
| Điều kiện scale | Đã test và tối ưu ≥ 5–7 ngày; CTR tốt, CPL/CPA ổn định, tỷ lệ chốt đạt (một bài nêu CTR > 2%, chốt > 20%) |

## 2. Tín hiệu cần xử lý
| Tín hiệu | Tham chiếu | Ghi chú |
| --- | --- | --- |
| Tắt Ad | CTR < 0,8% **và** 0 lead sau 3 ngày | Một bài học; kiểm tra mục tiêu trước khi tắt (Ad nhận biết không đo bằng lead) |
| Thay Creative vì CTR | CTR < 1% trên Facebook | Link CTR hay CTR (all) phải ghi rõ |
| Frequency cao | > 2,5 / > 3–4 / > 4 tuỳ bài | Tệp retarget nhỏ chịu Frequency cao hơn tệp lạnh; xem kèm xu hướng kết quả |
| Frequency cap retarget | 3–4 lần/người/ngày | |
| CPL/chi phí tin nhắn tăng | Tăng liên tục 2–3 tuần → thử tệp/Offer mới | |
| Tỷ lệ lead → đơn thấp | < 20% → xem chất lượng lead, quy trình sale | |
| Tỷ lệ khách phản hồi tin nhắn thấp | < 30% → nội dung chưa khơi đúng nhu cầu hoặc hút nhầm tệp | Case chiến dịch tin nhắn |
| ROAS kênh thấp | Nhìn MER trước khi cắt kênh | Kênh có thể đang dẫn, không chốt |

## 3. Quy tắc theo tỷ lệ so với mục tiêu (gợi ý quy đổi, cần người dùng xác nhận)
| Chi phí/kết quả so với mục tiêu | Frequency | Đề xuất |
| --- | --- | --- |
| ≤ 80% | thấp | Thắng — đề xuất scale +20–30% |
| 80–100% | thấp | Chấp nhận — theo dõi |
| 100–120% | trung bình | Tối ưu — thay Creative/Hook |
| > 120% | cao | Đề xuất tạm dừng hoặc thay |

## 4. Ngân sách giai đoạn Testing (tham chiếu một bài học, Meta)
1 Campaign → 2–3 Ad Set (mỗi Ad Set một nhóm đối tượng) → 2–3 Ad/Ad Set; tổng 4–9 Ad.
Mức tham chiếu 100.000–300.000đ/ngày/Ad Set, tối thiểu 3–5 ngày. Đây là mức của một thời điểm, cần tính lại theo CPA thực tế
(`media-plan.md` mục 3).

## 5. Phân bổ ngân sách — các nguồn khác nhau
| Cách chia | Nguồn |
| --- | --- |
| Test/Tối ưu/Scale = 20/50/30 | bài học cũ |
| Test/Scale/Retarget/Lookalike = 30/50/15/5 | bộ skill Performance mẫu |
| TOFU/MOFU/BOFU = 50/30/20 | bài học cũ |
| 80% Meta / 20% test TikTok | case spa mùa Tết |
| Test 20–30% ngân sách trong 3–5 ngày đầu | case thời trang |
| **Không chia cố định; tính theo ngân sách, thời gian, mục tiêu, dữ liệu nền, ghi giả định** | **bản mới nhất — ưu tiên** |
Agent áp dụng dòng cuối. Các tỷ lệ khác chỉ được nêu như ví dụ khi người dùng hỏi.

## 6. Chiến dịch tin nhắn [case mẫu: thời trang bán lẻ]
| Chỉ số | Tốt | Chấp nhận | Cảnh báo |
| --- | --- | --- | --- |
| Chi phí/tin nhắn | 5.000–15.000đ | 15.000–25.000đ | > 30.000đ → tối ưu tệp/Creative/Offer |
| Tin nhắn → lead/booking | > 25% | 15–25% | < 10% → inbox rác, tư vấn yếu, nội dung chưa đúng nhu cầu |
Phản hồi khách dưới 5 phút giúp tăng rõ cơ hội chốt.

## 7. Tài chính
- LTV ≥ 3 × CAC. CAC = toàn bộ chi phí Marketing + Sale ÷ **số đơn chốt** (không phải số lead).
- MER = tổng doanh thu ÷ tổng chi phí Marketing — nhìn MER trước khi cắt kênh vì ROAS thấp.
- Chưa đủ dữ liệu: đặt mục tiêu ngược (ví dụ CAC 500k → LTV tối thiểu 1,5 triệu).
