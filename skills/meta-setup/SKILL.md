---
name: meta-setup
description: Hướng dẫn thiết lập và kiểm tra chiến dịch Meta Ads (Facebook, Instagram, Messenger) từ Ads Plan đã duyệt — checklist chuẩn bị (tài khoản, Page/IG, Pixel/CAPI, sự kiện, tên miền), từng bước Campaign (mục tiêu theo điểm đến, ngân sách cấp Campaign/Ad Set) → Ad Set (sự kiện tối ưu, tệp, vị trí, ngân sách, lịch) → Ad (danh tính, Creative đúng phiên bản, Primary Text, Headline, CTA, URL + UTM), đặt tên theo quy ước, rà soát trước khi xuất bản; quản lý trạng thái và kiểm tra chiến dịch đang chạy qua Meta Ads MCP (chỉ đọc); chỉ tạo bản PAUSED khi người dùng duyệt từng lần. Dùng khi người dùng gõ /ads:meta-setup, nói "thiết lập Meta Ads", "set camp Facebook", "tạo chiến dịch Facebook", "kiểm tra camp Meta", "lên camp tin nhắn".
argument-hint: "[CP-YYMM-NN]"
---

# /ads:meta-setup (Execution)

Đọc trước: `references/quy-tac.md` (mục 3 Quyền hạn), `references/nen-tang/meta-ads.md`, `references/ma-va-trang-thai.md`,
`references/kien-thuc/do-luong-bao-cao.md` (mục 6), `chien-dich/<CP>/05-media-plan.md`, `ads-plan.csv`, `06-ngan-sach-kpi.md`, `cau-hinh.json`.

## Bước 0 – Điều kiện
Chỉ thiết lập dòng Meta trong `ads-plan.csv` có trạng thái **Đã duyệt** (D4). Chưa duyệt → dừng, gợi ý `/ads:media-plan`.
Creative phải đã duyệt (D3) và có file thành phẩm đúng phiên bản.

## Bước 1 – Checklist chuẩn bị (người dùng xác nhận từng mục)
Tài khoản QC & quyền · Page/Instagram · phương thức thanh toán (người dùng tự quản, Agent không chạm) · tên miền xác minh (website) ·
Pixel/CAPI + sự kiện tối ưu đã kiểm tra trong Events Manager (website) · Instant Form & người xử lý lead (Leads) · người trực tin nhắn (Messages) ·
Creative đúng tỷ lệ cho vị trí · ngân sách, lịch đã duyệt · UTM.

## Bước 2 – Phiếu thiết lập (từ Ads Plan)
Xuất `chien-dich/<CP>/07-setup-meta.md`, mỗi Campaign một phần, đủ để Marketer làm theo trong Ads Manager:
- **Campaign**: tên, mục tiêu (theo điểm đến), danh mục đặc biệt (nếu có), ngân sách cấp Campaign hay Ad Set, A/B test (nếu có).
- **Ad Set** (mỗi dòng): tên, vị trí chuyển đổi/sự kiện tối ưu, tệp (khu vực, tuổi/giới chỉ khi có căn cứ, sở thích/Advantage+ audience/Custom/Lookalike, loại trừ),
  vị trí (Advantage+ hay thủ công), ngân sách & lịch đã duyệt, giá thầu (mặc định chi tiêu tối đa trừ khi có duyệt khác).
- **Ad** (mỗi dòng): tên `<AdID> | <CreativeID> | <Angle> | <Format>`, danh tính, định dạng, file Creative, Primary Text, Headline, Description,
  CTA, URL + UTM (`utm_campaign=<Campaign>&utm_content=<CreativeID>`), xem trước vị trí.
Ghi chú các lựa chọn giao diện có thể khác — đối chiếu Ads Manager hiện hành.

## Bước 3 – (Tuỳ chọn) Tạo trên nền tảng
Chỉ khi `cau-hinh.json → che_do_ghi_nen_tang = "tam-dung"`, có Meta Ads MCP với công cụ ghi, **và người dùng duyệt rõ trong hội thoại cho đúng chiến dịch này**:
tạo Campaign/Ad Set/Ad ở trạng thái **PAUSED**, đọc lại để đối chiếu với phiếu, báo ID. Không bật, không thêm thanh toán.
Mọi trường hợp khác: chỉ hướng dẫn.

## Bước 4 – Rà soát trước khi xuất bản (D5)
Mục tiêu & điểm đến đúng · tệp, ngân sách, lịch đúng phê duyệt · Creative đúng phiên bản · link chạy, CTA đúng · tracking đã thiết lập ·
không lỗi nội dung/chính sách (`chinh-sach-quang-cao.md`) · tên đúng quy ước để báo cáo ghép được Creative ID.
DỪNG – D5: Marketer tự xuất bản/bật. Khi người dùng báo đã bật: trạng thái → "Đang chạy", ghi ngày bắt đầu vào `ads-plan.csv`.

## Bước 5 – Kiểm tra chiến dịch đang chạy (chỉ đọc)
Có Meta Ads MCP: đọc trạng thái phân phối, lỗi/từ chối duyệt, chi tiêu so ngân sách, đối chiếu cấu hình thật với phiếu (mục tiêu, ngân sách, tệp, Creative).
Liệt kê chênh lệch, đề xuất sửa — không tự sửa. Không có MCP: hướng dẫn người dùng kiểm tra trong Ads Manager hoặc xuất file.
