# Meta Ads — cấu trúc và thiết lập

Tên mục tiêu, lựa chọn và giao diện Ads Manager thay đổi thường xuyên: luôn đối chiếu giao diện hiện hành, chọn theo điểm chuyển đổi thực tế.

## 1. Cấu trúc: Campaign → Ad Set → Ad
| Cấp | Vai trò | Thành phần |
| --- | --- | --- |
| Campaign | Mục tiêu và cách quản lý ngân sách | Objective; ngân sách cấp Campaign (Advantage campaign budget) nếu dùng; danh mục đặc biệt nếu có |
| Ad Set | Cách phân phối | Điểm chuyển đổi, sự kiện tối ưu, đối tượng, khu vực, vị trí, lịch, ngân sách cấp Ad Set, giá thầu |
| Ad | Nội dung khách thấy | Danh tính Page/Instagram, định dạng, hình/video, Primary Text, Headline, Description, CTA, URL/điểm đến, UTM |
Một Campaign nhiều Ad Set, một Ad Set nhiều Ad. Không chia nhỏ quá mức khi ngân sách/dữ liệu chưa đủ.
Mỗi Campaign một mục tiêu; mỗi Ad Set một nhóm đối tượng + một ngân sách (khi chạy ngân sách cấp Ad Set); mỗi Ad một nội dung để so sánh.

## 2. Mục tiêu (ODAX) chọn theo điểm đến
Sáu mục tiêu hiện hành: Awareness (Nhận biết), Traffic (Lưu lượng), Engagement (Tương tác — gồm tin nhắn), Leads (Khách hàng tiềm năng),
App promotion, Sales (Doanh số).
| Điểm đến | Hướng thiết lập |
| --- | --- |
| Messenger / Instagram Direct / WhatsApp | Engagement hoặc Leads/Sales với vị trí chuyển đổi là ứng dụng nhắn tin |
| Website có Pixel/CAPI và sự kiện đã kiểm tra | Sales (tối ưu Purchase) hoặc Leads (tối ưu Lead) |
| Link Shopee/TikTok Shop | Thường Traffic (lượt xem trang đích); không mặc định Meta thấy đơn trên sàn |
| Form trên Meta (Instant Form) | Leads, khi quy trình xử lý lead đã sẵn sàng |
| Gọi điện | Leads/Engagement với vị trí chuyển đổi cuộc gọi |
| Nhận biết, phủ thương hiệu | Awareness (Reach/ThruPlay tuỳ tối ưu) |

## 3. Đối tượng
- **Core/Saved audience**: khu vực, tuổi, giới tính, ngôn ngữ, sở thích/hành vi. Không mặc định tuổi/giới khi chưa có căn cứ.
- **Advantage+ audience / tệp rộng**: để hệ thống tự tìm; "target bằng nội dung" — chính nội dung gạn lọc người phù hợp.
- **Custom Audience**: video (3s/ThruPlay/25–95%), tương tác Page/IG, người nhắn tin, Instant Form, website (Pixel), danh sách khách.
- **Lookalike**: từ tệp nguồn chất lượng (khách mua, nhắn tin, thêm giỏ).
- Loại trừ tệp (khách đã mua, nhân viên) để không lãng phí và không chồng chéo giữa tầng.
- Danh mục đặc biệt (tín dụng, việc làm, nhà ở, chính trị/xã hội) bị giới hạn nhắm mục tiêu — phải khai báo.

## 4. Vị trí (Placement)
Advantage+ placements (tự động) là mặc định hợp lý khi có đủ tỷ lệ Creative. Thủ công khi Creative chỉ hợp một vị trí.
Nhóm vị trí: Feed (FB/IG), Stories, Reels, In-stream video, Search, Messages, Audience Network.
Tỷ lệ: 1:1 hoặc 4:5 cho Feed; 9:16 cho Stories/Reels (giữ chữ trong vùng an toàn). Xem trước trên từng vị trí trước khi xuất bản.

## 5. Ngân sách, lịch, giá thầu
- Ngân sách ngày hoặc trọn đời; cấp Campaign hoặc Ad Set.
- Giá thầu mặc định: chi tiêu tối đa (Highest volume). Cost per result goal / Bid cap / ROAS goal chỉ dùng khi có dữ liệu CPA/ROAS chắc chắn.
- Giai đoạn học (Learning phase): cần đủ sự kiện tối ưu; sửa lớn có thể làm học lại.

## 6. Định dạng
Ảnh đơn, video đơn, Carousel (2–10 thẻ), Collection/Instant Experience, Reels ads, quảng cáo bài đăng có sẵn (giữ tương tác xã hội).
Partnership ads: chạy nội dung cùng creator (cần creator cấp quyền).

## 7. Tracking
Meta Pixel + Conversions API; sự kiện chuẩn; kiểm tra trong Events Manager; UTM trên URL. Xem `kien-thuc/do-luong-bao-cao.md` mục 6.

## 8. Checklist chuẩn bị (trước khi tạo Campaign)
- Tài khoản quảng cáo, quyền truy cập, phương thức thanh toán (người dùng tự quản).
- Page/Instagram và tài sản liên quan; tên miền đã xác minh nếu chạy website.
- Mục tiêu, nhóm khách, khu vực; Creative đã duyệt; điểm đến và CTA; ngân sách, thời gian đã duyệt; cách theo dõi kết quả.

## 9. Các bước thiết lập
**Campaign**: tạo chiến dịch → chọn mục tiêu theo điểm đến → đặt tên theo quy ước (`ma-va-trang-thai.md`) → chọn ngân sách cấp Campaign hay Ad Set.
**Ad Set**: điểm chuyển đổi/sự kiện → đối tượng, khu vực → vị trí → ngân sách, lịch theo phê duyệt → (Website) kiểm tra Pixel/CAPI.
**Ad**: danh tính Page/IG → định dạng, tải đúng phiên bản Creative → Primary Text, Headline, CTA → URL + UTM → xem trước các vị trí.
**Rà soát trước khi xuất bản**: mục tiêu & điểm đến đúng; tệp, ngân sách, lịch đúng; Creative đúng phiên bản; link chạy, CTA đúng;
tracking đã thiết lập; không lỗi nội dung/chính sách. Marketer xuất bản.

## 10. Meta Ads MCP
Đọc: tài khoản, chiến dịch, Ad Set, Ad, chi phí, hiển thị, nhấp, kết quả. Công cụ ghi (tạo/sửa) chỉ dùng khi người dùng duyệt từng việc,
và chỉ tạo ở trạng thái PAUSED. Không đọc toàn bộ Inbox, bình luận, nội dung tự nhiên.
