---
name: tiktok-setup
description: Hướng dẫn thiết lập và kiểm tra chiến dịch TikTok Ads từ Ads Plan đã duyệt — checklist chuẩn bị (TikTok for Business, tài khoản QC, TikTok Pixel/Events API, tài khoản thương hiệu, mã uỷ quyền Spark Ads, nhạc được phép), từng bước Campaign (mục tiêu theo điểm đến) → Ad Group (vị trí, đích đến, targeting, ngân sách, lịch, Bidding & Optimization) → Ad (danh tính/Spark Ads, video 9:16, Ad text, CTA, link + UTM), vùng an toàn, rà soát trước khi xuất bản; kiểm tra chiến dịch đang chạy qua TikTok for Business MCP (chỉ đọc); chỉ tạo bản tạm dừng khi người dùng duyệt từng lần. Dùng khi người dùng gõ /ads:tiktok-setup, nói "thiết lập TikTok Ads", "set camp TikTok", "chạy Spark Ads", "tạo chiến dịch TikTok", "kiểm tra camp TikTok".
argument-hint: "[CP-YYMM-NN]"
---

# /ads:tiktok-setup (Execution)

Đọc trước: `references/quy-tac.md` (mục 3), `references/nen-tang/tiktok-ads.md`, `references/ma-va-trang-thai.md`,
`references/kien-thuc/do-luong-bao-cao.md` (mục 1, 6), `chien-dich/<CP>/05-media-plan.md`, `ads-plan.csv`, `06-ngan-sach-kpi.md`, `cau-hinh.json`.
Ngoài phạm vi: TikTok Shop Ads, GMV Max.

## Bước 0 – Điều kiện
Chỉ dòng TikTok trong `ads-plan.csv` trạng thái **Đã duyệt**; Creative dọc 9:16 đã duyệt, nhạc được phép dùng cho quảng cáo.

## Bước 1 – Checklist chuẩn bị
Tài khoản TikTok for Business & tài khoản QC, quyền · thanh toán (người dùng tự quản) · TikTok Pixel/Events API + sự kiện đã kiểm tra (website) ·
Instant Form (lead) · tài khoản TikTok thương hiệu & mã uỷ quyền bài creator còn hạn (Spark Ads) · ngân sách, lịch đã duyệt · UTM.

## Bước 2 – Phiếu thiết lập
Xuất `chien-dich/<CP>/07-setup-tiktok.md`:
- **Campaign**: tên (…-TT-NN), mục tiêu theo điểm đến, ngân sách cấp Campaign hay Ad Group, Split test (nếu có).
- **Ad Group** (mỗi dòng): tên `…-AG<NN>`, vị trí (TikTok; cân nhắc Pangle), đích đến, targeting (Automatic hay thủ công; Custom/Lookalike; loại trừ),
  ngân sách & lịch, Bidding & Optimization (mục tiêu tối ưu, sự kiện, chiến lược giá thầu — mặc định Maximum delivery trừ khi có duyệt khác).
- **Ad** (mỗi dòng): tên chứa Creative ID, danh tính (Spark Ads: mã bài/uỷ quyền; hoặc tên hiển thị), video, Ad text, CTA, link + UTM (`utm_source=tiktok`),
  kiểm tra vùng an toàn (chữ/logo không nằm dưới nút, caption).
Ghi chú giao diện có thể khác — đối chiếu TikTok Ads Manager hiện hành.

## Bước 3 – (Tuỳ chọn) Tạo trên nền tảng
Chỉ khi `che_do_ghi_nen_tang = "tam-dung"`, có TikTok for Business MCP với công cụ ghi, **và người dùng duyệt rõ cho đúng chiến dịch này**:
tạo ở trạng thái tạm dừng (disable), đọc lại đối chiếu phiếu, báo ID. Không bật. Quyền MCP hết hạn (~30 ngày) → nhờ người dùng xác thực lại.

## Bước 4 – Rà soát trước khi xuất bản (D5)
Như Meta + nhạc được phép · vùng an toàn · Spark Ads còn hạn uỷ quyền · Hook 3s đầu đúng kịch bản đã duyệt.
DỪNG – D5: Marketer tự xuất bản/bật; người dùng báo đã bật → "Đang chạy", ghi ngày bắt đầu.

## Bước 5 – Kiểm tra đang chạy (chỉ đọc)
Có MCP: trạng thái, quảng cáo bị từ chối, chi tiêu so ngân sách, cấu hình thật so phiếu. Đề xuất sửa, không tự sửa.
