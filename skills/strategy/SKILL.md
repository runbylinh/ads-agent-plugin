---
name: strategy
description: Ads Strategy & Research cho Meta Ads và TikTok Ads — phân tích bài toán quảng cáo (kết quả cần đạt, sản phẩm ưu tiên, nhóm khách, rào cản, hành động mong muốn, chỉ số), kiểm tra 4 điều kiện trước khi chạy Ads, chọn mục tiêu theo điểm đến, vai trò từng nền tảng, thông điệp chính và 2–3 hướng Angle để thử, tham khảo quảng cáo đối thủ trên Meta Ad Library và TikTok Creative Center; tạo chiến dịch mới CP-YYMM-NN và trình Duyệt D1. Dùng khi người dùng gõ /ads:strategy, nói "phân tích bài toán quảng cáo", "định hướng chạy ads", "nên chạy Meta hay TikTok", "chiến lược quảng cáo mùa Tết", "bắt đầu chiến dịch ads mới".
argument-hint: "[bài toán/dịp, ví dụ: đẩy set quà Tết]"
---

# /ads:strategy

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/tu-duy-quang-cao.md`, `references/kien-thuc/pheu-va-retargeting.md` (mục 1–2),
`references/nen-tang/meta-ads.md` + `tiktok-ads.md` (mục mục tiêu), `ads-workspace/ho-so.md`, `chien-dich/<CP>/00-chon-content.md` (nếu đã chọn Content có sẵn). (Đường dẫn tính từ `${CLAUDE_PLUGIN_ROOT}`.)

## Bước 0 – Tạo chiến dịch
Đã có `CP` từ `/ads:chon-content` → dùng tiếp, không tạo mới. Chưa có: mã `CP-YYMM-NN` (NN tăng theo số thư mục đã có), thư mục `ads-workspace/chien-dich/<CP>/` + `trang-thai.md`.
Hỏi tên chiến dịch, thời gian chạy, nền tảng dự kiến (Meta / TikTok / cả hai / chưa biết).

## Bước 1 – Bài toán kinh doanh (bảng 6 câu)
Kết quả cần đạt · Sản phẩm ưu tiên · Nhóm khách · Rào cản · Hành động mong muốn · Chỉ số kết quả.
Thiếu → hỏi; không suy đoán nhóm khách, tuổi, giới tính. Không gộp nhiều mục tiêu khác nhau vào một quảng cáo.

## Bước 2 – Kiểm tra 4 điều kiện trước khi chạy Ads
USP rõ · biết bán cho ai · có nội dung đúng Insight · có nơi để khách đi tiếp (inbox có người trả lời nhanh, landing, tư vấn).
Kèm: tracking (Pixel/CAPI, TikTok Pixel/Events API) có hay chưa nếu điểm đến là website.
Điều kiện nào chưa đạt → ghi "Cần xử lý trước" và việc cụ thể.

## Bước 3 – Research cho quảng cáo
1. Dùng Research có sẵn (file người dùng chỉ, kết quả Agent Research/Content). Ghi nguồn từng Insight.
2. Nếu người dùng cho phép, xem quảng cáo đang chạy cùng ngành: Meta Ad Library (facebook.com/ads/library), TikTok Creative Center (Top Ads).
   Ghi: định dạng, Hook, Angle, Offer, CTA, điểm đến, thời gian chạy (ad chạy lâu = tín hiệu tham khảo). Không sao chép, không nêu tên đối thủ trong nội dung quảng cáo.
3. Thiếu Research nhóm khách → đề xuất chạy agent Research (nếu đã cài) hoặc ghi giả định cần kiểm chứng bằng Testing.

## Bước 4 – Định hướng
- **Mục tiêu theo điểm đến** cho từng nền tảng (bảng mục 2 trong `meta-ads.md`, `tiktok-ads.md`).
- **Vai trò nền tảng**: Meta và TikTok mỗi bên làm gì (tiếp cận, tin nhắn, retarget…), lý do dựa trên nơi khách hiện diện, Creative sẵn có, tracking.
  Không mặc định chia tỷ lệ; nếu cả hai thì nói nền tảng nào chính, nền tảng nào thử.
- **Tầng phễu áp dụng**: hai tầng (mặc định ngân sách vừa/nhỏ) hay ba tầng; điều kiện tệp retarget.
- **Thông điệp chính** (Key Message) và **2–3 Angle** (giả thuyết, nêu căn cứ Research).
- **Chỉ số đánh giá** chính/phụ theo mục tiêu; KPI con số chỉ khi có căn cứ (để `/ads:budget` chốt).
- **Rủi ro & dữ liệu thiếu**.

## Bước 5 – Lưu và duyệt
Ghi `chien-dich/<CP>/01-strategy.md`, ba lớp tách riêng: **Dữ liệu đầu vào / Giả định / Đề xuất**.
DỪNG – D1: "Bạn duyệt Strategy này để sang bước Content Ads chứ? Cần sửa gì?"
Sau duyệt: cập nhật `trang-thai.md`, gợi ý `/ads:content`.
