---
name: funnel
description: Xây dựng phễu quảng cáo và cấu trúc chiến dịch riêng cho Meta và TikTok — phễu hai tầng (tiếp cận → retarget) hoặc ba tầng (tương tác → đã inbox chưa mua → khách cũ), nhóm khách từng tầng, điều kiện tạo tệp retarget theo dữ liệu nền tảng thực có (xem video, tương tác, tin nhắn, website Pixel, lead form, danh sách khách, Lookalike), thời gian lưu tệp, nội dung và Creative từng tầng, điểm đến, chỉ số, loại trừ tệp chồng chéo; vẽ luồng và trình Duyệt D4. Dùng khi người dùng gõ /ads:funnel, nói "xây phễu quảng cáo", "retarget", "remarketing", "tệp custom audience", "lookalike", "phễu TOFU MOFU BOFU", "chạy lại cho người đã inbox".
argument-hint: "[CP-YYMM-NN] [2-tang | 3-tang]"
---

# /ads:funnel

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/pheu-va-retargeting.md` (toàn bộ), `references/kien-thuc/tu-duy-quang-cao.md` (mục 7),
`references/nen-tang/meta-ads.md` (mục 3), `references/nen-tang/tiktok-ads.md` (mục 3), `01-strategy.md`, `ho-so.md`.

## Bước 1 – Kiểm tra điều kiện dữ liệu
Từng nền tảng: có Pixel/CAPI hay TikTok Pixel/Events API? có video/tương tác/tin nhắn đủ để tạo tệp? có danh sách khách và quyền dùng?
Điểm đến là sàn → không mặc định thấy người mua. Ghi rõ tệp nào **tạo được ngay**, tệp nào **cần chạy tầng 1 trước để tích luỹ**.

## Bước 2 – Chọn mô hình
- Hai tầng (mặc định ngân sách vừa/nhỏ): T1 tiếp cận & tạo quan tâm → T2 tiếp cận lại.
- Ba tầng (đủ ngân sách, có khách cũ): T1 retarget người tương tác → T2 người đã inbox/để số chưa mua → T3 khách cũ (re-engage, upsell).
- Có thể thêm tầng khách mới (TOFU) trước các tầng retarget.

## Bước 3 – Thiết kế từng tầng (bảng, riêng cột Meta / TikTok)
Tầng · Nhóm khách & điều kiện tệp · Thời gian lưu tệp (căn cứ chu kỳ mua; ghi giả định) · Mục tiêu · Insight đánh vào ·
Nội dung/Creative (Creative ID nếu đã có) · Điểm đến · Chỉ số theo dõi · Loại trừ (tệp tầng dưới, khách đã mua).
Nhiệt độ lead: lạnh chỉ nhận nội dung giáo dục, ấm nhận bằng chứng + xử lý rào cản, nóng nhận Offer có hạn (đã xác nhận) + feedback thật.
Frequency cap/nhắc: tệp nhỏ dễ lặp — theo dõi Frequency.

## Bước 4 – Luồng
Vẽ (markdown/mermaid) T1 → điều kiện đủ để retarget → T2 → hành động (→ T3). Nêu phương án khi tệp chưa đủ quy mô
(gộp tầng, nới thời gian lưu tệp, dùng tệp tương tác rộng hơn). Nêu điểm nối ngoài Ads (CRM, tin nhắn tự động) chỉ ở mức ghi nhận.

## Bước 5 – Lưu và duyệt
Ghi `chien-dich/<CP>/04-funnel.md`. DỪNG – D4: hỏi duyệt phễu. Sau duyệt gợi ý `/ads:media-plan` (hoặc cập nhật Media Plan đã có).
