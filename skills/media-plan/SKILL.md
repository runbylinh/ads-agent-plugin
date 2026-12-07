---
name: media-plan
description: Lập Media Plan / Performance Ads Plan cho Meta Ads và TikTok Ads — mục tiêu và chỉ số, 3 giai đoạn Testing → Đo lường & tối ưu → Scale Up, thời gian từng giai đoạn kèm giả định, cấu trúc Campaign/Ad Set (Meta) và Campaign/Ad Group (TikTok) riêng từng nền tảng, Creative nào dùng ở nhóm nào, KPI và điều kiện chuyển giai đoạn, rủi ro; xuất Ads Plan (mỗi dòng một Ad, mã Campaign → Ad Set/Ad Group → Ad → Creative → Content) và Performance Log; trình Duyệt D4. Dùng khi người dùng gõ /ads:media-plan, nói "lập media plan", "plan quảng cáo", "performance ads plan", "cấu trúc chiến dịch", "ads plan", "lên kế hoạch chạy ads tháng này".
argument-hint: "[CP-YYMM-NN]"
---

# /ads:media-plan

Đọc trước: `references/quy-tac.md`, `references/kien-thuc/media-plan.md`, `references/kien-thuc/pheu-va-retargeting.md`,
`references/nen-tang/meta-ads.md`, `references/nen-tang/tiktok-ads.md`, `references/ma-va-trang-thai.md`,
`chien-dich/<CP>/01-strategy.md`, `02-content.md`, `03-creative-brief.md`, `04-funnel.md` (nếu có), `00-chon-content.md` + `chon-content.csv` (Content đã chọn, nếu có), `ho-so.md`.

## Bước 0 – Đầu vào
Mục tiêu chiến dịch, sản phẩm/giá/biên lợi nhuận/Offer đã xác minh, nhóm khách, điểm đến, **tổng ngân sách và thời gian được duyệt**,
Creative đã chuẩn bị, dữ liệu lịch sử (nếu có). Thiếu biên lợi nhuận/AOV/dữ liệu chuyển đổi → ghi giới hạn, không tự đặt CPA/ROAS.
Chưa có phễu → chạy phần phễu tối giản (hai tầng) hoặc gợi ý `/ads:funnel` trước.

## Bước 1 – Lập Performance Ads Plan (7 phần)
1. Mục tiêu và chỉ số kết quả (theo nền tảng).
2. Giai đoạn Testing – Đo lường & tối ưu – Scale Up: mục đích, việc làm, thời gian.
3. Ngân sách & thời gian từng giai đoạn kèm giả định — lập luận theo `media-plan.md` mục 3, đưa 2–3 kịch bản nếu thiếu căn cứ.
   Không chia tỷ lệ cố định. (Số chi tiết và KPI chốt ở `/ads:budget`.)
4. Cấu trúc đề xuất, **riêng từng nền tảng**:
   - Meta: Campaign (mục tiêu, ngân sách cấp Campaign/Ad Set) → Ad Set (tệp, vị trí, sự kiện tối ưu) → Ad (Creative ID).
   - TikTok: Campaign → Ad Group (vị trí, đích đến, targeting, Bidding & Optimization) → Ad (Creative ID, Spark hay không).
   Không chia nhỏ quá mức: số nhóm phải đủ ngân sách để học. Đặt tên theo `ma-va-trang-thai.md`.
5. Creative dùng ở nhóm nào, tầng nào, vì sao.
6. KPI và điều kiện đánh giá/chuyển giai đoạn (ví dụ: sau ≥ N ngày và ≥ M hiển thị; chuyển Scale khi chi phí/kết quả ≤ ngưỡng đã duyệt X ngày liên tục).
7. Rủi ro, dữ liệu thiếu, phương án dự phòng (Creative dự phòng, tệp thay thế, tracking chưa sẵn sàng).
Trình bày ba lớp: **Dữ liệu đầu vào / Giả định / Đề xuất**.

## Bước 2 – Ads Plan & Performance Log
- `chien-dich/<CP>/ads-plan.csv` theo mẫu `templates/ads-plan.csv`: mỗi dòng một Ad, đủ mã liên kết, trạng thái "Nháp".
  Ngân sách/KPI chưa duyệt để trống hoặc ghi "chờ duyệt".
- Chép `templates/performance-log.csv` thành `chien-dich/<CP>/performance-log.csv` (rỗng) để cập nhật kết quả.

## Bước 3 – Checklist trước khi trình
Tổng ngân sách khớp ngân sách duyệt · mục tiêu đúng điểm chuyển đổi · tách khách mới và tệp retarget · Creative đúng vai trò tầng ·
KPI có căn cứ hoặc ghi giả định · đủ mã liên kết.

## Bước 4 – Lưu và duyệt
Ghi `chien-dich/<CP>/05-media-plan.md`, cập nhật `trang-thai.md`.
DỪNG – D4: "Bạn duyệt Media Plan và cấu trúc chiến dịch chứ?" Sau duyệt: trạng thái Ad → "Đã duyệt"; gợi ý `/ads:budget` (nếu chưa chốt số) hoặc `/ads:meta-setup`, `/ads:tiktok-setup`.
