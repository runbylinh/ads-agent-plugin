# Kiến trúc phối hợp

```
Agent Research (thị trường · khách hàng · Insight)
        │  Insight, nhóm khách, rào cản, đối thủ, quảng cáo đối thủ
        ▼
Agent Ads (Strategy · Content Ads · Media Plan · Funnel · Setup · Optimization)
   ├── Creative Brief ảnh  ──► Agent Design (Image Creative)
   ├── Kịch bản video      ──► Agent Video (Video Creative)
   └── Ads Plan            ──► Marketer thiết lập trên Meta Ads / TikTok Ads
        ▼
Agent Theo dõi & Phân tích quảng cáo (Performance · Reporting · KPI · Insight tối ưu)
        │  kết quả theo Campaign / Ad Set / Ad / Creative ID
        └────────────► quay lại Agent Ads để lập vòng quảng cáo tiếp theo
```

## Tìm agent khác
Kiểm tra skill đã cài trong phiên (danh sách skill khả dụng):
| Vai trò | Nhận diện | Cách bàn giao |
| --- | --- | --- |
| Research | plugin có skill `research` / `customer-research` (ví dụ masterplan-agent, content-agent) | Đọc file kết quả nghiên cứu người dùng chỉ ra; không chạy lại nếu đã có |
| Content | `content-agent` | Ghi Content ID gốc; có thể nhận bài Organic tín hiệu tốt làm nguồn Creative |
| Design | `design-agent` | Xuất `creative-brief` theo mẫu `templates/creative-brief.md` + danh sách chữ khoá |
| Video | `video-edit` | Xuất kịch bản theo `templates/kich-ban-video.md` (cảnh, lời thoại, chữ màn hình, nhịp, B-roll) |
| Phân tích | agent theo dõi quảng cáo riêng (nếu có) | Nếu chưa có: dùng `/ads:report` của plugin này |

Chưa cài agent nào thì Agent Ads vẫn chạy đủ: xuất Brief/kịch bản để người dùng tự giao việc.

## Hợp đồng dữ liệu
- Mọi bàn giao mang theo: Campaign ID (kế hoạch), Creative ID, Content ID, Angle, Hook, định dạng, tỷ lệ, thời lượng, CTA, điểm đến.
- Báo cáo nhận về phải tách theo Ad/Creative ID và ghi kỳ đo, cửa sổ quy gán.
- Số Organic chỉ tham khảo khi chọn nội dung, không thay báo cáo Paid.
