# Agent Ads – Meta Ads & TikTok Ads

Plugin Claude Code giúp lập kế hoạch, làm nội dung quảng cáo, thiết lập, báo cáo, tối ưu và scale quảng cáo **Meta Ads** (Facebook, Instagram, Messenger) và **TikTok Ads**.
Không làm Google Ads, Shopee Ads, TikTok Shop Ads / GMV Max.

## Cài đặt

```bash
claude plugin marketplace add runbylinh/ads-agent-plugin
```

```bash
claude plugin install ads@ads-agent-dev
```

Sau đó mở Claude Code trong thư mục dự án và gõ `/ads:setup`.

## Hai chế độ trong một agent

| Chế độ | Việc | Lệnh |
|---|---|---|
| Planning | Chọn Content có sẵn, chiến lược, nội dung, Creative, phễu, Media Plan, ngân sách | chon-content, strategy, content, video, creative, variation, funnel, media-plan, budget |
| Execution | Thiết lập, báo cáo, tối ưu, scale | meta-setup, tiktok-setup, report, optimize, scale |

## Lệnh

| Lệnh | Nhóm chức năng | Kết quả |
|---|---|---|
| `/ads:start` | Điều phối | Đọc trạng thái, gợi ý bước tiếp theo |
| `/ads:setup` | Cài đặt | Workspace, hồ sơ doanh nghiệp, kết nối MCP |
| `/ads:chon-content` | 02 Content Ads | Chọn Content có sẵn để chạy – Duyệt D0 |
| `/ads:strategy` | 01 Strategy & Research | `01-strategy.md` – Duyệt D1 |
| `/ads:content` | 02 Content Ads | Angle, Hook, Primary Text/Headline/Ad text – Duyệt D3 |
| `/ads:video` | 02 Content Ads | Kịch bản video quảng cáo, UGC |
| `/ads:creative` | 02 Content Ads | Creative Brief cho Agent Design/Video – Duyệt D2 |
| `/ads:variation` | 02 Content Ads | Biến thể để thử nghiệm (đổi 1 yếu tố) |
| `/ads:funnel` | 04 Funnel & Structure | Phễu, retargeting, cấu trúc Campaign – Duyệt D4 |
| `/ads:media-plan` | 03 Media Planning | Media Plan + Ads Plan – Duyệt D4 |
| `/ads:budget` | 03 Budget & KPI | Ngân sách, KPI, ngưỡng |
| `/ads:meta-setup` | 05 Setup | Phiếu thiết lập Meta, rà soát – Duyệt D5 |
| `/ads:tiktok-setup` | 05 Setup | Phiếu thiết lập TikTok, Spark Ads – Duyệt D5 |
| `/ads:report` | 06 Performance | Báo cáo theo nền tảng → Ad → Creative |
| `/ads:optimize` | 07 Optimization | Chẩn đoán, đề xuất – Duyệt D6 |
| `/ads:scale` | 07 Scaling | Kế hoạch scale – Duyệt D6 |

## Quyền hạn

- Mặc định chỉ **đọc** số qua MCP hoặc file xuất.
- Không bật quảng cáo, không đổi ngân sách, không xoá, không chạm thanh toán.
- Tạo trên nền tảng chỉ khi `che_do_ghi_nen_tang = "tam-dung"` trong `ads-workspace/cau-hinh.json`, ở trạng thái tạm dừng, và người dùng duyệt từng lần.

## Kết nối số liệu (tuỳ chọn)

- Meta Ads MCP: `https://mcp.facebook.com/ads`
- TikTok for Business MCP: xem `references/nen-tang/tiktok-ads.md`
- Không có MCP: xuất CSV/XLSX từ Ads Manager theo cấp Ad, bỏ vào `ads-workspace/nhap/`.

## Phối hợp agent khác

Agent Research → **Agent Ads** → Agent Design / Agent Video → Agent Theo dõi & Phân tích → quay lại Agent Ads.
Nếu máy có plugin content/design/video, Agent Ads giao Brief; không có thì xuất Brief để người làm.

## Cấu trúc

```
skills/        16 lệnh
agents/        ads-analyst (đọc số), creative-qa (soát Creative)
references/    quy tắc, kiến thức Ads, đặc tả Meta/TikTok
templates/     hồ sơ, cấu hình, brief, kịch bản, Ads Plan, Performance Log
scripts/       ads_metrics.py – kiểm tra file xuất và tính chỉ số
tests/         python3 -m unittest discover -s tests
```
