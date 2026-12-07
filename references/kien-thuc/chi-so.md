# Chỉ số quảng cáo và dữ liệu cần có

Chỉ số video TikTok/Meta ở mục 3.

## 1. Đọc chỉ số theo nhóm
| Nhóm | Chỉ số | Cần hiểu |
| --- | --- | --- |
| Phân phối | Reach, Impressions, Frequency | Số người tiếp cận, số lần hiển thị, tần suất trung bình |
| Chi phí phân phối | Spend, CPM | Chi phí đã tiêu, chi phí cho 1.000 lượt hiển thị |
| Nhấp | Link Clicks, Link CTR, CPC (link) | Lượt nhấp liên kết, tỷ lệ nhấp liên kết, chi phí mỗi lượt nhấp liên kết |
| Video | Video Views, tỷ lệ xem theo mốc | Khả năng giữ người xem; phải xác định đúng định nghĩa lượt xem |
| Kết quả | Messaging conversations, Leads, Purchases, CPA | Kết quả theo mục tiêu, chi phí mỗi kết quả |
| Giá trị | Conversion Value, ROAS | Giá trị chuyển đổi nền tảng ghi nhận, tỷ lệ giá trị/chi phí |

## 2. Công thức
- CPM = Spend / Impressions × 1.000
- Link CTR = Link Clicks / Impressions × 100%
- CPC (link) = Spend / Link Clicks
- CPA = Spend / số kết quả chuyển đổi được chọn (CPL khi kết quả là Lead; chi phí/tin nhắn khi là Messaging)
- ROAS = Conversion Value được ghi nhận / Spend
- Frequency = Impressions / Reach

Quy tắc:
- Chỉ tính khi đủ dữ liệu và đúng định nghĩa. Báo cáo dùng CTR (all)/CPC (all) thì không gọi là Link CTR/CPC (link).
- ROAS nền tảng phụ thuộc tracking và cửa sổ quy gán, không mặc nhiên là doanh thu thực tế toàn doanh nghiệp.
- Tên cột, định nghĩa, cửa sổ quy gán giữ theo báo cáo nguồn; không gộp các loại Click hoặc kết quả khác nhau.

## 3. Chỉ số video (kiến thức nền, định nghĩa phải đối chiếu báo cáo nguồn)
| Chỉ số | Cách tính thường dùng | Đọc gì |
| --- | --- | --- |
| Hook rate / tỷ lệ giữ 2–3 giây | Lượt xem 2s (TikTok) hoặc 3s (Meta) / Impressions | Hook có giữ người xem không |
| Hold rate | Lượt xem 6s (TikTok) hoặc ThruPlay/15s (Meta) / lượt xem 2–3s | Thân video có giữ được không |
| Tỷ lệ xem hết | Xem 100% / Impressions hoặc / lượt xem | Nhịp, độ dài phù hợp không |
| Thời gian xem trung bình | theo báo cáo | So giữa các bản cùng độ dài |
Không có ngưỡng chung. So các Creative trong cùng mục tiêu, cùng kỳ, cùng tệp.

## 4. Trường dữ liệu cần chuẩn bị
| Nhóm | Trường |
| --- | --- |
| Campaign | Campaign ID/tên, mục tiêu, thời gian, trạng thái |
| Ad Set / Ad Group | ID/tên, nhóm khách, vị trí, ngân sách |
| Ad/Creative | Ad ID, Creative ID, Content ID, phiên bản |
| Phân phối | Impressions, Reach, Frequency |
| Chi phí | Spend, CPM, CPC |
| Nhấp | Link Clicks, Link CTR |
| Kết quả | Messaging conversations / Leads / Purchases tuỳ mục tiêu |
| Giá trị | Conversion Value / ROAS nếu tracking và quy gán có sẵn |
| Video | Lượt xem 2s/3s, 6s, 25/50/75/100%, ThruPlay |

## 5. Ngưỡng
Không có ngưỡng CTR, CPA hay ROAS chung cho mọi doanh nghiệp. Ngưỡng dựa trên mục tiêu, biên lợi nhuận,
giá trị đơn và dữ liệu lịch sử, do doanh nghiệp quy định và ghi vào `ads-workspace/cau-hinh.json → nguong`.

### Cách tính trần CPA/ROAS hoà vốn khi có số (kiến thức nền)
- Lợi nhuận gộp/đơn = Giá trị đơn trung bình × Biên lợi nhuận gộp (%) − phí vận chuyển/sàn nếu doanh nghiệp chịu.
- CPA hoà vốn = Lợi nhuận gộp/đơn (trước chi phí quảng cáo). CPA mục tiêu < CPA hoà vốn.
- ROAS hoà vốn = 1 / Biên lợi nhuận gộp (%) (ví dụ biên 40% → ROAS hoà vốn 2,5).
- Với Lead/Inbox: CPL tối đa = CPA hoà vốn × tỷ lệ chốt (Lead → đơn).
Chỉ dùng khi người dùng cung cấp giá trị đơn, biên lợi nhuận, tỷ lệ chốt thật; thiếu thì đưa kịch bản và ghi giả định.
