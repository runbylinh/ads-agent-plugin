---
name: variation
description: Tạo biến thể quảng cáo có kiểm soát để thử nghiệm trên Meta/TikTok — mỗi lượt chỉ đổi một yếu tố (Hook, Angle, Format, CTA, Offer, người nói, thumbnail/khung đầu), ghi bản đối chứng và bản thử, giả thuyết, chỉ số đánh giá, điều kiện so sánh; tạo nhật ký thử nghiệm TEST-YYMM-NN; tránh biến thể chỉ đổi từ ngữ. Dùng khi người dùng gõ /ads:variation, nói "tạo biến thể quảng cáo", "làm thêm phiên bản để test", "A/B test creative", "đổi hook để test", "creative mỏi rồi làm bản mới".
argument-hint: "[CR-ID gốc] [yếu tố: hook | angle | format | cta | offer]"
---

# /ads:variation

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/content-ads.md` (mục 3, 6), `references/kien-thuc/tu-duy-quang-cao.md` (mục 8 A/B),
`references/kien-thuc/chan-doan-toi-uu.md` (mục 4), mẫu `templates/nhat-ky-thu-nghiem.csv`.

## Bước 1 – Xác định mục đích thử
Hỏi/xác định: thử để trả lời câu hỏi gì (Hook nào giữ người xem tốt hơn? Angle nào ra tin nhắn rẻ hơn? Offer nào chốt tốt hơn?),
hoặc lý do từ báo cáo (`/ads:optimize`: CTR thấp, Frequency cao…).

## Bước 2 – Chọn một yếu tố và tạo biến thể
| Yếu tố | Giữ nguyên | Gợi ý số bản |
| --- | --- | --- |
| Hook (3s đầu) | Thân video, CTA, tệp | 3–5 Hook |
| Angle | Định dạng, CTA, tệp, Offer | 2–3 Angle |
| Format | Thông điệp, CTA | video người thật / cận cảnh / ảnh / carousel |
| CTA | Creative, tệp | 2 |
| Offer | Creative, copy, tệp | 2 (chỉ Offer đã xác nhận) |
Mỗi biến thể: Creative ID mới (cùng Content ID gốc), mô tả điểm khác duy nhất, nội dung đầy đủ.
Từ chối biến thể chỉ thay từ ngữ cùng Angle — giải thích ngắn và đề xuất khác biệt thật.

## Bước 3 – Kế hoạch thử
Ghi dòng mới vào `chien-dich/<CP>/nhat-ky-thu-nghiem.csv`: TEST ID, vấn đề, giả thuyết, yếu tố thay đổi, bản đối chứng, bản thử,
chỉ số chính, điều kiện so sánh (cùng tệp, cùng ngân sách, cùng thời gian, cách đặt: chung một Ad Set/Ad Group hay A/B test của nền tảng),
thời gian tối thiểu (theo `cau-hinh.json → nguong`; chưa có thì nêu tham chiếu và hỏi).
Gợi ý cách đặt trên nền tảng: Meta có A/B test trong Ads Manager hoặc đặt các Ad cùng Ad Set; TikTok có Split test hoặc nhiều Ad cùng Ad Group.

## Bước 4 – Lưu và duyệt
Ghi biến thể vào `02-content.md` (mục Biến thể) hoặc `kich-ban/`. DỪNG – D3: hỏi duyệt biến thể và kế hoạch thử.
