---
name: start
description: Bộ điều phối Agent Ads (Meta Ads & TikTok Ads) — đọc trạng thái thư mục ads-workspace, hỏi chế độ Planning hay Execution, tóm tắt chiến dịch đang có, đề xuất bước tiếp theo và chạy đúng lệnh (chon-content, strategy, content, video, creative, variation, media-plan, budget, funnel, meta-setup, tiktok-setup, report, optimize, scale), giữ các điểm duyệt D1–D6. Dùng khi người dùng gõ /ads:start, nói "chạy agent ads", "làm quảng cáo cho brand X", "lên plan ads", "tiếp tục chiến dịch quảng cáo", hoặc yêu cầu việc quảng cáo mà chưa rõ bước nào.
argument-hint: "[mô tả việc cần làm hoặc mã chiến dịch CP-YYMM-NN]"
---

# /ads:start

Đọc trước: `${CLAUDE_PLUGIN_ROOT}/references/quy-tac.md`, `${CLAUDE_PLUGIN_ROOT}/references/phoi-hop.md`.

## Bước 1 – Kiểm tra workspace
- Chưa có `ads-workspace/` hoặc `ads-workspace/ho-so.md` → chạy `/ads:setup` trước.
- Có rồi: đọc `ho-so.md`, `cau-hinh.json`, liệt kê `chien-dich/*/trang-thai.md` (mã, tên, nền tảng, bước đang ở, việc chờ duyệt).

## Bước 2 – Xác định yêu cầu
Phạm vi chỉ Meta Ads và TikTok Ads. Yêu cầu Google Ads, Shopee Ads, TikTok Shop Ads → nói rõ ngoài phạm vi.
Hỏi (một lần, ngắn) nếu chưa rõ: chế độ **Planning** (lập kế hoạch, nội dung) hay **Execution** (thiết lập, đọc số, tối ưu); chiến dịch mới hay đang có.

## Bước 3 – Chọn lệnh theo trạng thái
| Trạng thái chiến dịch | Lệnh tiếp theo |
| --- | --- |
| Đã có Content Plan / bài Organic muốn đem chạy | `/ads:chon-content` (D0) → `/ads:strategy` |
| Chưa có Strategy | `/ads:strategy` |
| Strategy đã duyệt (D1), chưa có nội dung | `/ads:content` (thông điệp, Hook, Copy) → `/ads:creative` (Brief) |
| Brief đã duyệt (D2) | `/ads:video` (kịch bản) · `/ads:variation` (biến thể) · bàn giao Design/Video |
| Creative đã duyệt (D3) | `/ads:funnel` → `/ads:media-plan` → `/ads:budget` (D4) |
| Kế hoạch đã duyệt (D4) | `/ads:meta-setup` và/hoặc `/ads:tiktok-setup` (D5) |
| Đang chạy | `/ads:report` → `/ads:optimize` → `/ads:scale` (D6) |
| Kết thúc kỳ | `/ads:report` tổng kết → vòng mới quay lại `/ads:strategy` hoặc `/ads:content` |
Người dùng có thể vào thẳng một lệnh; lệnh tự kiểm tra đầu vào.

## Bước 4 – Chạy và cập nhật
Chạy lệnh đã chọn. Sau mỗi lệnh cập nhật `chien-dich/<CP>/trang-thai.md`:
```
# <CP-YYMM-NN> – <tên>
Nền tảng: Meta / TikTok · Chế độ: Planning/Execution · Kỳ: …
| Bước | File | Trạng thái | Ngày |
| strategy | 01-strategy.md | Chờ duyệt / Đã duyệt | |
...
Việc chờ người dùng: …
```
Dừng ở mỗi điểm duyệt; không tự chạy lệnh kế tiếp khi người dùng chưa duyệt.
