---
name: chon-content
description: Chọn Content có sẵn để chạy quảng cáo Meta Ads / TikTok Ads — đọc Content Plan (file, Google Sheets của Agent Content hoặc danh sách người dùng đưa) và số Organic, lọc theo mục tiêu chiến dịch, chấm từng Content theo 4 nhóm (phù hợp mục tiêu & nhóm khách, tín hiệu Organic đúng mục tiêu chứ không chỉ lượt xem, sẵn sàng làm quảng cáo: Hook 3s, sản phẩm rõ, CTA, tỷ lệ, quyền hình/nhạc/creator, chính sách, giá/Offer còn đúng, hợp Meta hay TikTok), phân loại Giữ nguyên / Sửa CTA-chữ / Tái định dạng / Chưa nên chạy kèm căn cứ, gán Creative ID nối Content ID, đề xuất dùng bài sẵn (Spark Ads, giữ ID bài Meta) hay tạo Ad mới; trình Duyệt D0 rồi chuyển sang strategy. Dùng khi người dùng gõ /ads:chon-content, nói "chọn content chạy ads", "bài organic nào nên chạy quảng cáo", "lọc content có sẵn để chạy ads", "video nào đem đi chạy", "dùng content plan để lên ads", "boost bài nào".
argument-hint: "[CP-YYMM-NN] [mục tiêu, ví dụ: bán set quà Tết]"
---

# /ads:chon-content (Planning)

Đọc trước (từ `${CLAUDE_PLUGIN_ROOT}`): `references/quy-tac.md`, `references/kien-thuc/tu-duy-quang-cao.md` (mục 2 Organic ≠ Content Ads, mục 7),
`references/kien-thuc/content-ads.md` (mục 5 checklist, mục 11 Meta ↔ TikTok), `references/kien-thuc/chinh-sach-quang-cao.md`,
`references/kien-thuc/pheu-va-retargeting.md` (mục 1), `ads-workspace/ho-so.md`.

Nguyên tắc: bài Organic tốt là **nguồn tham khảo**, không mặc định thành quảng cáo hiệu quả. Không chọn chỉ dựa vào lượt xem.
Không tự tạo số liệu Organic, kết quả quảng cáo hay doanh thu.

## Bước 0 – Chiến dịch và mục tiêu
- Có mã `CP` → dùng. Chưa có → tạo `CP-YYMM-NN` như `/ads:strategy` Bước 0 (thư mục + `trang-thai.md`), hỏi tên và thời gian.
- Cần biết (hỏi một lần nếu thiếu): mục tiêu chiến dịch (ví dụ bán set quà), sản phẩm ưu tiên, nhóm khách, điểm đến dự kiến
  (Inbox / website / Shopee / TikTok Shop), nền tảng (Meta / TikTok / cả hai). Đã có `01-strategy.md` duyệt → lấy từ đó.

## Bước 1 – Thu Content và số Organic
Nguồn (theo thứ tự ưu tiên, ghi nguồn từng dòng):
1. File/đường dẫn người dùng chỉ (Content Plan, bảng kết quả Organic CSV/XLSX trong `ads-workspace/nhap/`).
2. Workspace Agent Content nếu có trên máy (tab Calendar/Production/Distribution/Performance) — chỉ đọc.
3. Danh sách người dùng dán: link bài, mô tả, file video/ảnh.
Mỗi Content cần: Content ID (`CT-…`; chưa có thì gán `CT-YYMM-NN`), kênh & link, định dạng/tỷ lệ/thời lượng, chủ đề, Angle, Hook, CTA, ngày đăng,
số Organic có được (reach, lượt xem, xem 3s/hết video, tương tác, lưu, chia sẻ, bình luận hỏi giá/mua, click, Inbox, đơn).
Có file video/ảnh → xem khung đầu, chữ trên hình, phụ đề, sản phẩm có rõ không. Số nào không có → để trống, ghi "chưa có".

## Bước 2 – Lọc theo mục tiêu
Loại khỏi danh sách (ghi lý do một dòng): sai sản phẩm/nhóm khách, thông tin giá/Offer đã hết hạn, nội dung chỉ hợp nội bộ/thương hiệu
khi mục tiêu là bán. Còn lại xếp theo tầng phễu mà Content phù hợp: tiếp cận · cân nhắc · hành động · retarget.

## Bước 3 – Chấm từng Content (bảng)
| Nhóm | Câu hỏi | Kết quả |
| --- | --- | --- |
| A. Phù hợp | Đúng sản phẩm ưu tiên, nhóm khách, nhu cầu/dịp, tầng phễu? | Cao / Vừa / Thấp |
| B. Tín hiệu | Tín hiệu **đúng mục tiêu**: bán → bình luận hỏi giá, click, Inbox, đơn; tiếp cận → giữ chân (xem 3s, xem hết), chia sẻ, lưu. So trong cùng kênh, định dạng, khoảng thời gian; tính theo tỷ lệ trên reach, không so số tuyệt đối | Mạnh / Có / Yếu / Chưa có số |
| C. Sẵn sàng | Hook 3s đầu rõ · sản phẩm xuất hiện sớm · có CTA hợp điểm đến · tỷ lệ đúng vị trí (9:16 Reels/TikTok, 4:5 hoặc 1:1 Feed) · phụ đề/vùng an toàn · chất lượng hình · **quyền dùng** hình, nhạc (nhạc thương mại cho TikTok), creator/KOC · chính sách (cam kết, trước–sau, thuộc tính cá nhân) · giá/Offer còn đúng | Đạt / Thiếu (ghi mục) |
| D. Nền tảng | Hợp Meta, TikTok hay cả hai; dùng **bài sẵn** (Meta: dùng bài có sẵn giữ ID bài và tương tác; TikTok: Spark Ads, cần mã uỷ quyền còn hạn) hay tạo Ad mới | Ghi rõ |

Không có số Organic → vẫn chấm A, C, D và ghi B "Chưa có số"; không suy ra hiệu quả.

## Bước 4 – Phân loại và đề xuất
| Kết luận | Khi nào | Việc tiếp theo |
| --- | --- | --- |
| **Giữ nguyên** | A cao, C đạt, B mạnh/có hoặc chưa có số nhưng đúng Insight | Đưa vào Media Plan |
| **Sửa CTA / chữ** | Thân tốt, thiếu CTA hợp điểm đến, chữ quảng cáo, Primary Text/Ad text | `/ads:content` (loại copy/adapt) |
| **Tái định dạng** | Ý tốt nhưng Hook chậm, sai tỷ lệ, thiếu phụ đề, dài, cần bản Meta ↔ TikTok | `/ads:video` hoặc `/ads:creative` → Agent Video/Design |
| **Chưa nên chạy** | Sai mục tiêu, thiếu quyền, rủi ro chính sách, tín hiệu yếu mà không có lý do thử | Ghi lý do; có thể dùng làm retarget sau |

Mỗi dòng ghi: căn cứ (số + kỳ, hoặc "chưa có số"), phần cần sửa cụ thể, nền tảng, tầng phễu, gợi ý Angle để thử.
Đề xuất **một bộ thử** cân đối: mỗi tầng phễu cần dùng có ít nhất 2 Content khác Angle; không chọn nhiều bản cùng Angle chỉ khác chữ.
Gán Creative ID `CR-YYMM-NN-v1` cho Content được chọn (bản Meta và bản TikTok khác nhau → hai Creative ID cùng Content ID).

## Bước 5 – Lưu và duyệt
Ghi `chien-dich/<CP>/00-chon-content.md`:
1. Mục tiêu & tiêu chí đã dùng · 2. Nguồn dữ liệu và giới hạn (số nào thiếu) · 3. Bảng chấm đầy đủ ·
4. Danh sách chốt: Content ID · Creative ID · kết luận · nền tảng · tầng phễu · việc cần làm · người làm ·
5. Content bị loại + lý do · 6. Dữ liệu cần bổ sung.
Ghi kèm `chien-dich/<CP>/chon-content.csv` (cột: content_id, creative_id, kenh, link, dinh_dang, tang_pheu, nen_tang, dung_bai_san,
ket_luan, can_cu, viec_can_lam, trang_thai = "Chờ duyệt").
Cập nhật `trang-thai.md`. DỪNG – **D0**: người dùng duyệt danh sách (có thể bỏ/thêm). Sau duyệt: trạng thái "Đã duyệt";
gợi ý `/ads:strategy` (chưa có) rồi `/ads:media-plan`; Content "Sửa"/"Tái định dạng" chuyển `/ads:content`, `/ads:video`, `/ads:creative`.
