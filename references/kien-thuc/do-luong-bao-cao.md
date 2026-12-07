# Đo lường, báo cáo và kết nối dữ liệu

## 1. Nguồn dữ liệu
| Nhu cầu | Nguồn |
| --- | --- |
| Chi phí & hiệu quả quảng cáo Meta | Meta Ads MCP (chỉ đọc) hoặc file xuất từ Ads Manager |
| Chi phí & hiệu quả quảng cáo TikTok | TikTok for Business MCP (chỉ đọc) hoặc file xuất từ TikTok Ads Manager |
| Inbox, Messenger | Business Suite hoặc CRM được cấp (MCP quảng cáo không đọc toàn bộ Inbox) |
| Doanh thu, đơn | POS, CRM, file Excel — **CRM là chuẩn doanh thu** |
| Nguồn truy cập | UTM, GA4 |

### Kết nối MCP (địa chỉ công khai, cấp quyền chỉ đọc khi đủ dùng)
| Kết nối | Địa chỉ | Ghi chú |
| --- | --- | --- |
| Meta Ads MCP | `https://mcp.facebook.com/ads` | `claude mcp add --transport http meta-ads https://mcp.facebook.com/ads` rồi `/mcp` → xác thực, chọn đúng tài khoản QC |
| TikTok for Business MCP (tải công cụ theo nhu cầu) | `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-layer` | `claude mcp add --transport http tiktok-ads <địa chỉ>` |
| TikTok for Business MCP (toàn bộ công cụ) | `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-flat` | Dùng cho custom connector trên Claude Desktop/web |
Quyền uỷ quyền TikTok MCP có hạn ~30 ngày, hết hạn phải xác thực lại. Không thêm hai máy chủ trùng tên.
Claude Desktop/web: Settings → Connectors → Add custom connector → dán địa chỉ → Connect.

Prompt kiểm tra kết nối (chỉ đọc): liệt kê tài khoản QC, tiền tệ, chiến dịch, chi phí 7 ngày, tổng hợp theo chiến dịch;
báo rõ công cụ nào có khả năng thay đổi dữ liệu. Không tạo, sửa, bật, tắt, đổi ngân sách.

## 2. Năm lỗi dữ liệu phải làm sạch trước khi đọc
1. **Trùng lead** (cùng SĐT từ nhiều kênh) → lọc trước khi tính CPL thực.
2. **Đơn test/nội bộ** → bỏ trước khi tính tỷ lệ chốt, ROAS.
3. **Doanh thu lệch** — Ads Manager báo theo cửa sổ quy gán, không khớp CRM → dùng CRM làm chuẩn, ghi rõ chênh lệch.
4. **Thiếu chi phí** (seeding, nhân sự, công cụ) → CAC/MER đẹp giả.
5. **Khung thời gian lệch** — nền tảng theo ngày chạy, CRM theo ngày chốt → quy về cùng khung.
Ngoài ra: tính tỷ lệ từ số gốc (không trung bình các tỷ lệ), không chia cho 0, Link CTR ≠ CTR (all).

## 3. Báo cáo tinh gọn
Một trang trả lời 3 câu: **Đúng hướng không? Điểm nghẽn ở đâu? Tuần tới làm khác gì?**
Mỗi chỉ số phải trả lời "nếu số này tăng/giảm, tôi sẽ làm gì?" — không trả lời được thì bỏ.

Cấu trúc báo cáo của Agent Ads:
1. Kiểm tra dữ liệu (kỳ, đơn vị, định nghĩa, trường thiếu, chỉ số không tính được).
2. Tổng quan: chi phí, kết quả, chi phí/kết quả so KPI đã duyệt — theo nền tảng.
3. Theo Campaign → Ad Set/Ad Group → Ad → Creative ID.
4. So sánh Creative trong cùng mục tiêu, kỳ đo, điều kiện.
5. Phễu: hiển thị → nhấp → tin nhắn/lead → đơn (nếu ghép được CRM); tầng rơi mạnh nhất là điểm nghẽn ưu tiên.
6. Dữ kiện / Nhận định / Giả thuyết + dữ liệu cần kiểm tra thêm.
7. Đề xuất: Giữ / Sửa / Thử tiếp / Dừng / Scale (chờ duyệt).
8. So với kỳ trước và "bộ nhớ chiến dịch" (điều làm được, chưa được, insight mới).

## 4. AARRR cho Ads
| Giai đoạn | Câu hỏi | Chỉ số |
| --- | --- | --- |
| Acquisition | Khách đến từ đâu? | CTR, CPC, CPL, traffic |
| Activation | Lần đầu có trải nghiệm tốt? | Tỷ lệ điền form, tin nhắn → lead |
| Retention | Có quay lại? | Tỷ lệ quay lại, tần suất mua |
| Revenue | Trả tiền chưa? | Tỷ lệ chốt, AOV, CAC, ROAS, MER |
| Referral | Có giới thiệu? | UGC, giới thiệu |
Chỉ số trọng tâm (OMTM) theo giai đoạn: mới chạy → CPL; có lead nhưng chốt thấp → tỷ lệ lead → đơn; đang scale → MER.

## 5. Kiểm tra định kỳ
- **Hằng ngày (~15 phút)**: chi phí/kết quả so ngưỡng; Frequency; tốc độ tiêu ngân sách (đúng hay vượt).
- **Hằng tuần**: kéo 7 ngày → báo cáo; xác định Creative/nhóm thắng (đề xuất scale) và thua (đề xuất dừng, ghi lý do);
  Brief Creative mới nếu Frequency cao.
- Có thể đặt lịch chạy `/ads:report` (Scheduled Tasks) ở chế độ **chỉ tạo bản nháp báo cáo, không tự gửi, không tự sửa chiến dịch**.

## 6. Tracking
| Mục | Meta | TikTok |
| --- | --- | --- |
| Mã đo trên web | Meta Pixel | TikTok Pixel |
| Gửi sự kiện từ máy chủ | Conversions API (CAPI) | Events API |
| Sự kiện chuẩn | ViewContent, AddToCart, InitiateCheckout, Purchase, Lead, Contact… | ViewContent, AddToCart, PlaceAnOrder/CompletePayment, SubmitForm, Contact… |
| Kiểm tra | Events Manager (Test events, chất lượng khớp sự kiện) | Events Manager của TikTok (Test events, chẩn đoán) |
| Tham số link | UTM (`utm_source=facebook&utm_medium=paid&utm_campaign=<Campaign ID>&utm_content=<Creative ID>`) | UTM tương tự `utm_source=tiktok` |
Tên sự kiện và giao diện có thể thay đổi — đối chiếu tài liệu chính thức khi thiết lập.
Không chạy mục tiêu chuyển đổi website khi sự kiện chưa kiểm tra xong. Link sàn (Shopee/TikTok Shop): không mặc định nền tảng quảng cáo thấy đơn.
