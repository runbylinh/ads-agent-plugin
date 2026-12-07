# Mã, tên và trạng thái

## Mã liên kết
| Cấp | Mẫu mã | Ví dụ | Ghi chú |
| --- | --- | --- | --- |
| Chiến dịch (kế hoạch) | `CP-YYMM-NN` | CP-2612-01 | Mã thư mục trong `ads-workspace/chien-dich/` |
| Campaign (tên trên nền tảng) | `<BRAND>-<DỊP>-<META\|TT>-NN` | BRAND-TET-META-01 | THƯƠNG HIỆU-DỊP/CHIẾN DỊCH-NỀN TẢNG-SỐ |
| Ad Set (Meta) | `<Campaign>-AS<NN>` | BRAND-TET-META-01-AS01 | |
| Ad Group (TikTok) | `<Campaign>-AG<NN>` | BRAND-TET-TT-01-AG01 | |
| Ad | `<AdSet/AdGroup>-AD<NN>` | …-AS01-AD02 | |
| Creative | `CR-YYMM-NN-v<n>` | CR-2612-03-v2 | v tăng khi sửa; biến thể mới = mã mới |
| Content gốc | `CT-…` | theo Agent Content | Không có Agent Content thì `CT-YYMM-NN` |
| Thử nghiệm | `TEST-YYMM-NN` | TEST-2612-01 | Nhật ký thử nghiệm |

Tên Ad nên chứa Creative ID để đọc báo cáo ghép lại được:
`<AdID> | <CreativeID> | <Angle ngắn> | <Format>` — ví dụ `…-AD02 | CR-2612-03-v2 | mo-hop | video9x16`.

## Tên Ad Set / Ad Group gợi ý
`<AS/AG mã> | <Tầng phễu: T1/T2/T3> | <Tệp: broad/interest/LAL/RT-video/RT-web/KH> | <Vị trí: auto/reels/feed>`

## Trạng thái
`Nháp → Chờ duyệt → Đã duyệt → Đã thiết lập (Tạm dừng) → Đang chạy → Tạm dừng → Kết thúc`
- Agent chỉ được chuyển tới "Chờ duyệt". "Đã duyệt" do người dùng nói trong hội thoại.
- "Đã thiết lập (Tạm dừng)" chỉ khi đã tạo trên nền tảng ở trạng thái PAUSED (Execution, có duyệt).
- "Đang chạy" do Marketer tự bật và báo lại.

## Kết luận Creative sau đo
`Giữ` · `Sửa` · `Thử tiếp` (biến thể) · `Dừng` · `Scale` — luôn là đề xuất, kèm căn cứ và kỳ đo.
