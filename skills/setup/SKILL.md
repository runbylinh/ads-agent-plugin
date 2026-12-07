---
name: setup
description: Cài Agent Ads cho một thương hiệu — tạo thư mục ads-workspace (hồ sơ quảng cáo, cấu hình ngưỡng KPI, thư mục chiến dịch, nhap/ để bỏ file xuất), nhập thông tin doanh nghiệp/sản phẩm/Offer/điểm đến/tracking, kiểm tra kết nối Meta Ads MCP và TikTok for Business MCP (chỉ đọc), hướng dẫn kết nối nếu chưa có. Dùng khi người dùng gõ /ads:setup, nói "cài agent ads", "thêm brand chạy quảng cáo", "kết nối Meta Ads", "kết nối TikTok Ads", "kiểm tra kết nối quảng cáo", hoặc khi lệnh khác báo chưa có ads-workspace.
argument-hint: "[tên thương hiệu]"
---

# /ads:setup

Đọc trước: `${CLAUDE_PLUGIN_ROOT}/references/quy-tac.md`, `${CLAUDE_PLUGIN_ROOT}/references/kien-thuc/do-luong-bao-cao.md` (mục 1, 6).

## Bước 1 – Tạo workspace (thư mục người dùng đang mở)
```
ads-workspace/
  ho-so.md          ← chép từ ${CLAUDE_PLUGIN_ROOT}/templates/ho-so.md
  cau-hinh.json     ← chép từ ${CLAUDE_PLUGIN_ROOT}/templates/cau-hinh.json
  chien-dich/
  nhap/             ← người dùng bỏ file xuất CSV/XLSX từ Ads Manager, Research, Brand Guide
```
Đã có thì không ghi đè; chỉ bổ sung phần thiếu.

## Bước 2 – Điền hồ sơ
Hỏi theo nhóm (ngắn, một nhóm một lượt): sản phẩm & giá & Offer đã xác nhận; AOV, biên lợi nhuận, tỷ lệ chốt; khách hàng (hoặc file Research);
điểm đến; Pixel/CAPI, TikTok Pixel/Events API; tài sản quảng cáo; Brand & tài nguyên; dữ liệu lịch sử.
Không tự điền số. Người dùng chưa có → để trống, ghi "chưa có".
Nếu thư mục làm việc đã có kết quả của agent khác (Research, Content, Masterplan) → đọc để không hỏi lại, ghi nguồn.

## Bước 3 – Ngưỡng KPI
Hỏi người dùng có ngưỡng chưa (CPA/CPL/chi phí tin nhắn tối đa, ROAS tối thiểu, Link CTR tối thiểu, Frequency tối đa, số ngày/hiển thị tối thiểu để đánh giá).
- Có AOV + biên lợi nhuận (+ tỷ lệ chốt): tính trần hoà vốn theo `kien-thuc/chi-so.md` mục 5, trình người dùng chọn.
- Chưa có gì: để `null`; có thể nêu số tham chiếu trong `kien-thuc/nguong-tham-chieu.md`, nói rõ "tham chiếu", chỉ ghi khi người dùng đồng ý.

## Bước 4 – Kết nối dữ liệu (chỉ đọc)
- Kiểm tra công cụ Meta Ads MCP / TikTok for Business MCP có trong phiên không. Có: chạy kiểm tra chỉ đọc (tài khoản QC, tiền tệ,
  danh sách chiến dịch, chi phí 7 ngày), báo công cụ nào có quyền ghi. Ghi `cau-hinh.json → ket_noi`.
- Chưa có: hướng dẫn theo `do-luong-bao-cao.md` mục 1 (lệnh `claude mcp add …` hoặc custom connector trên Claude Desktop).
  Người dùng tự đăng nhập, tự cấp quyền; Agent không nhập mật khẩu/token.
- Không có MCP vẫn dùng được: file xuất CSV/XLSX bỏ vào `nhap/`.
- Hỏi `che_do_ghi_nen_tang`: `khong` (mặc định, chỉ hướng dẫn) hay `tam-dung` (được tạo chiến dịch ở trạng thái PAUSED sau khi duyệt từng lần).

## Bước 5 – Báo cáo
Tóm tắt 5 dòng: thông tin đã có, còn thiếu, kết nối, ngưỡng, lệnh nên chạy tiếp (thường `/ads:strategy`).
