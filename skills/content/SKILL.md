---
name: content
description: Xây dựng Content Ads cho Meta và TikTok — từ Strategy đã duyệt đề xuất tối đa 3 Angle có căn cứ, viết Hook (hình + chữ + lời), thông điệp theo khung Hook → Nhu cầu → Lợi ích → Bằng chứng → Offer → CTA, Ads Copywriting (Meta: Primary Text, Headline, Description, CTA; TikTok: Ad text, CTA), Image Ads (concept, bố cục, chữ trên hình), Carousel Ads (nội dung từng thẻ, mạch kể), UGC Ads (kịch bản creator), và chuyển một Creative gốc thành bản Meta và bản TikTok (Platform Adaptation); soát chính sách rồi trình Duyệt D3. Dùng khi người dùng gõ /ads:content, nói "viết content ads", "viết caption quảng cáo", "viết hook quảng cáo", "viết primary text", "làm carousel ads", "kịch bản UGC", "chuyển creative này sang TikTok", "biến bài organic này thành quảng cáo".
argument-hint: "[CP-YYMM-NN] [loại: copy | hook | image | carousel | ugc | adapt]"
---

# /ads:content

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/content-ads.md` (toàn bộ), `references/kien-thuc/ugc.md` (khi làm UGC/TikTok),
`references/kien-thuc/chinh-sach-quang-cao.md`, `chien-dich/<CP>/01-strategy.md`, `ho-so.md`.

## Bước 0 – Đầu vào
Cần: Strategy đã duyệt (hoặc người dùng đưa mục tiêu + nhóm khách + điểm đến), thông tin sản phẩm/giá/Offer/chính sách đã xác minh,
Brand Guide/giọng văn, tài nguyên được phép dùng. Thiếu → hỏi; không tự suy đoán lợi ích, ưu đãi.
Nếu nguồn là bài Organic (Content ID từ Agent Content): kiểm tra tín hiệu đến từ đúng nhóm khách và mục tiêu chưa; ghi Content ID.
Hỏi loại việc nếu chưa rõ (có thể nhiều): Copy · Hook · Image · Carousel · UGC · Adapt (Meta ↔ TikTok).

## Bước 1 – Angle (khi chưa có Angle đã chọn)
Đề xuất **tối đa 3 Angle khác nhau**, mỗi Angle: căn cứ Research, nhóm khách, tầng phễu hợp, rủi ro. Người dùng chọn.

## Bước 2 – Viết theo loại
Với mỗi Angle đã chọn, tạo Creative ID `CR-YYMM-NN-v1` và viết:
- **Hook**: 3–5 Hook (mỗi Hook: hình mở đầu, chữ trên màn hình, câu nói) theo các kiểu ở `content-ads.md` mục 6.
- **Thông điệp**: bảng 6 thành phần (đánh dấu thành phần không dùng).
- **Copy Meta**: 2–3 Primary Text (khác cấu trúc/Angle, dòng 1 đủ nghĩa), 2–3 Headline, Description, nút CTA đề xuất.
- **Copy TikTok**: 2–3 Ad text ngắn giọng người dùng, nút CTA, lời CTA cuối video.
- **Image Ads**: concept, bố cục (vị trí sản phẩm, chữ, logo, CTA), chữ trên hình chính xác, tỷ lệ theo vị trí.
- **Carousel**: thẻ 1 Hook → thẻ giữa (lợi ích/sản phẩm/bằng chứng) → thẻ cuối CTA; mỗi thẻ: hình, tiêu đề, mô tả, link.
- **UGC**: kịch bản creator theo `ugc.md` mục 3 (vai, Hook bắt buộc, ý phải có/không được nói, cảnh quay, quyền sử dụng); hoặc
  cấu trúc HOOK – STORY – VALUE – CTA cho video một lần chạm.
- **Adapt**: từ một Creative gốc tạo hai bản theo bảng `content-ads.md` mục 11 — không chỉ đổi kích thước. Ghi rõ đã đổi gì ở Hook,
  nhịp, phong cách, âm thanh, văn bản, CTA. Mỗi bản một Creative ID, cùng Content ID gốc.
Video cần kịch bản theo cảnh → dùng `/ads:video`. Cần nhiều biến thể thử nghiệm → `/ads:variation`.

## Bước 3 – Tự kiểm
- Checklist kiểm duyệt trước khi chạy (`content-ads.md` mục 5) + checklist chính sách.
- Không có giá, Offer, review, cam kết, số liệu nào không có căn cứ (đánh dấu `[CẦN XÁC NHẬN]`).
- Không có hai bản chỉ đổi từ ngữ cùng Angle.

## Bước 4 – Lưu và duyệt
Ghi `chien-dich/<CP>/02-content.md` (theo Creative ID; mỗi Creative: Angle, Hook, nội dung, nền tảng, định dạng, CTA, điểm đến, Content ID,
mục cần xác nhận). Cập nhật `trang-thai.md`.
DỪNG – D3: trình bảng tóm tắt Creative, hỏi duyệt/sửa từng Creative.
Sau duyệt: gợi ý `/ads:creative` (Brief sản xuất), `/ads:video`, `/ads:variation`.
