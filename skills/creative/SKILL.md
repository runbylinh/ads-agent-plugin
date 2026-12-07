---
name: creative
description: Xây dựng Creative Brief cho quảng cáo Meta/TikTok trước khi sản xuất — mục tiêu, tầng phễu, nhóm khách, nhu cầu/rào cản có căn cứ, Angle, Hook, thông điệp, bằng chứng, Offer, định dạng/tỷ lệ/thời lượng theo vị trí, CTA và điểm đến, chỉ số đánh giá, yếu tố thử nghiệm, chữ khoá; kèm mẫu bàn giao sản xuất cho Agent Design (ảnh) và Agent Video; trình Duyệt D2. Dùng khi người dùng gõ /ads:creative, nói "lập creative brief", "brief cho designer", "brief quay video quảng cáo", "brief ảnh quảng cáo", "bàn giao sản xuất creative".
argument-hint: "[CP-YYMM-NN] [CR-ID hoặc mô tả]"
---

# /ads:creative

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/content-ads.md` (mục 1–5, 9–10), `references/phoi-hop.md`,
mẫu `templates/creative-brief.md`.

## Bước 1 – Đầu vào
Strategy (D1) và/hoặc Content (D3) đã duyệt. Có thể lập Brief trước khi viết nội dung chi tiết (theo luồng: Brief → Content).
Mỗi Brief một mục tiêu, một nhóm khách, một tầng phễu.

## Bước 2 – Lập Brief theo mẫu
Điền đủ các trường; trường thiếu căn cứ ghi `[CẦN XÁC NHẬN]`. Định dạng theo nền tảng/vị trí:
- Meta: Feed 1:1 hoặc 4:5; Reels/Stories 9:16; carousel 1:1.
- TikTok: 9:16 video là chính.
Ghi rõ **yếu tố thử nghiệm** so với bản đối chứng (chỉ một yếu tố) và **chữ khoá** (không được sửa khi sản xuất).

## Bước 3 – Bàn giao
- Ảnh/carousel → Agent Design (plugin design-agent nếu có) hoặc designer: concept, bố cục, chữ khoá, tỷ lệ, tài nguyên, Creative ID.
- Video → `/ads:video` để có kịch bản, rồi Agent Video (plugin video-edit nếu có).
- Bảng bàn giao sản xuất: Campaign ID · Content ID · Creative ID · Angle/Hook · Kịch bản/bố cục · Chất liệu · Chữ và CTA · Định dạng · Yếu tố thử nghiệm.

## Bước 4 – Lưu và duyệt
Ghi `chien-dich/<CP>/03-creative-brief.md` (nhiều Brief → mỗi Creative một mục). Cập nhật `trang-thai.md`.
DỪNG – D2: "Bạn duyệt Creative Brief này trước khi sản xuất chứ?"
Sau khi có thành phẩm: kiểm tra thành phẩm khớp Brief (chữ khoá, sản phẩm đúng, tỷ lệ, vùng an toàn, CTA) trước khi đưa vào Ads Plan.
