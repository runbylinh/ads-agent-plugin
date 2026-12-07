# TikTok Ads — cấu trúc và thiết lập

Tên mục tiêu, tính năng (Smart+, Spark Ads, Automatic targeting…) và giao diện TikTok Ads Manager thay đổi theo thời gian và thị trường:
luôn đối chiếu giao diện hiện hành. Ngoài phạm vi: TikTok Shop Ads / GMV Max.

## 1. Cấu trúc: Campaign → Ad Group → Ad
| Cấp | Vai trò | Thành phần |
| --- | --- | --- |
| Campaign | Mục tiêu (Advertising objective), ngân sách cấp Campaign nếu dùng | Objective; Campaign Budget Optimization tuỳ chọn |
| Ad Group | Cách phân phối | Vị trí, đích đến (website, Instant Page, tin nhắn, form), targeting, ngân sách & lịch, **Bidding & Optimization** (mục tiêu tối ưu, chiến lược giá thầu, sự kiện) |
| Ad | Nội dung | Danh tính (tài khoản TikTok cho Spark Ads hoặc tên hiển thị), video/ảnh, Ad text, CTA, link + UTM, theo dõi bên thứ ba |

## 2. Mục tiêu theo điểm đến
Nhóm mục tiêu thường gặp: Reach, Video views, Community interaction (follow/xem trang), Traffic, Lead generation, App promotion,
Website conversions / Sales.
| Điểm đến | Hướng thiết lập |
| --- | --- |
| Website có TikTok Pixel/Events API đã kiểm tra | Website conversions/Sales, tối ưu sự kiện chuyển đổi |
| Form | Lead generation (Instant Form của TikTok hoặc form web) |
| Tin nhắn | Lead generation/Traffic tới tin nhắn — tuỳ tính năng nhắn tin hiện có ở thị trường |
| Link sàn | Traffic; không mặc định TikTok Ads thấy đơn trên sàn |
| Tăng tương tác tài khoản, view | Video views / Community interaction (dùng khi xây tệp cho retarget) |

## 3. Targeting
- **Automatic targeting** / tệp rộng: để hệ thống tìm người phù hợp — hợp với TikTok, nơi Creative quyết định ai xem.
- Thủ công: nhân khẩu (khu vực, tuổi, giới, ngôn ngữ), sở thích & hành vi (tương tác video, creator, hashtag), thiết bị.
- **Custom Audience**: người xem video (2s, 6s, 25–100%), tương tác tài khoản/quảng cáo, website (Pixel), form, customer file.
- **Lookalike**: tuỳ tính năng theo tài khoản/thị trường.
- Không mặc định tuổi/giới khi chưa có căn cứ.

## 4. Vị trí
TikTok (chính); Pangle / ứng dụng trong hệ sinh thái tuỳ thị trường — cân nhắc tắt nếu chất lượng thấp và mục tiêu là đơn.

## 5. Ngân sách, giá thầu, tối ưu
- Ngân sách ngày hoặc trọn đời; có mức tối thiểu theo cấp, đối chiếu giao diện.
- Chiến lược giá thầu: Maximum delivery (mặc định), Cost cap, Bid cap, Highest value/ROAS (khi có dữ liệu giá trị).
- Giai đoạn học: cần đủ chuyển đổi; tránh sửa lớn liên tục.

## 6. Định dạng
- Video dọc 9:16 là chính (khuyến nghị 9–60s, phổ biến 15–30s), âm thanh bật, có phụ đề.
- **Spark Ads**: đẩy bài đăng gốc từ tài khoản thương hiệu hoặc creator (cần mã uỷ quyền bài đăng) — giữ tương tác, trông tự nhiên.
- Ảnh/Carousel tuỳ vị trí và thị trường.
- Nhạc: chỉ dùng thư viện nhạc được phép cho quảng cáo (Commercial Music Library).
- Vùng an toàn: tránh đặt chữ/logo ở phần có nút, tên tài khoản, caption (phải và dưới màn hình).

## 7. Creative theo phong cách TikTok
- Nhịp nhanh, không khoảng lặng, Hook trong 1–3 giây đầu (hình + chữ + lời); nói từ khoá chính trong 3 giây đầu.
- Tự nhiên như nội dung người dùng; người thật nói trực diện; UGC/Mock UGC; tiết chế logo.
- Kịch bản tham chiếu: Hook ~3s + thân 25–30s + CTA ~5s; hoặc HOOK – STORY – VALUE – CTA cho video một lần chạm.
- Mỏi Creative nhanh → chuẩn bị nhiều Hook/biến thể.
- TikTok Creative Center / Top Ads để tham khảo xu hướng (không sao chép).

## 8. Tracking
TikTok Pixel + Events API; sự kiện chuẩn; kiểm tra trong Events Manager; UTM `utm_source=tiktok`. Xem `kien-thuc/do-luong-bao-cao.md` mục 6.

## 9. Checklist chuẩn bị
- Tài khoản TikTok for Business, tài khoản QC, quyền, thanh toán (người dùng tự quản).
- Tài khoản TikTok thương hiệu (cho Spark Ads), mã uỷ quyền bài creator nếu dùng.
- Pixel/Events API nếu chạy website; Instant Form nếu thu lead.
- Creative dọc đã duyệt, nhạc được phép; điểm đến, CTA; ngân sách, lịch đã duyệt.

## 10. Các bước thiết lập
**Campaign**: chọn mục tiêu theo điểm đến → tên theo quy ước → ngân sách cấp Campaign hay Ad Group.
**Ad Group**: vị trí → đích đến → targeting → ngân sách, lịch → Bidding & Optimization (mục tiêu tối ưu, sự kiện, chiến lược giá thầu).
**Ad**: danh tính (Spark hoặc không) → tải video/ảnh đúng phiên bản → Ad text → CTA → link + UTM → xem trước.
**Rà soát**: như Meta + nhạc được phép, vùng an toàn, mã uỷ quyền Spark còn hạn. Marketer xuất bản.

## 11. TikTok for Business MCP
Địa chỉ: `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-layer` (hoặc `-flat`). Quyền hết hạn sau ~30 ngày.
Đọc tài khoản, chiến dịch, báo cáo. Ghi chỉ khi người dùng duyệt từng việc, chỉ tạo ở trạng thái tạm dừng.
TikTok Social MCP là kết nối khác (dữ liệu mạng xã hội), không thay MCP quảng cáo.

## 12. So sánh nhanh với Meta
| Chức năng | Meta Ads | TikTok Ads |
| --- | --- | --- |
| Cấu trúc | Campaign – Ad Set – Ad | Campaign – Ad Group – Ad |
| Đối tượng | Core, Custom, Lookalike, Advantage+ audience | Automatic/thủ công, Custom Audience, Lookalike tuỳ tính năng |
| Creative | Image, Video, Carousel, Collection, Reels | Video dọc, Spark Ads, ảnh/carousel tuỳ vị trí |
| Retargeting | Video, tương tác Page/IG, tin nhắn, Website, Customer List | Video (2s/6s/%), tương tác, Website, Customer File |
| Tracking | Meta Pixel, CAPI | TikTok Pixel, Events API |
| Đo lường | Ads Manager, Events Manager | Ads Manager, Events Manager |
