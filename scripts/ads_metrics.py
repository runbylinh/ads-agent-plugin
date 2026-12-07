#!/usr/bin/env python3
"""Tính chỉ số quảng cáo Meta/TikTok từ file xuất CSV (hoặc XLSX nếu có openpyxl).

Chỉ dùng thư viện chuẩn. Không gọi mạng, không sửa file nguồn.

Lệnh:
  python3 ads_metrics.py kiem <file>                      # xem cột nhận diện được, cột thiếu, kỳ, số dòng
  python3 ads_metrics.py tinh <file> [--cap ad|adset|campaign|nen_tang]
                           [--cau-hinh cau-hinh.json] [--out thu-muc]
                                                         # gộp theo cấp, tính chỉ số từ số gốc, so ngưỡng đã cấu hình

Nguyên tắc: tính tỷ lệ từ tổng số gốc (không trung bình các tỷ lệ), không chia cho 0,
Link CTR chỉ tính từ Link Clicks (không dùng Clicks all), ROAS chỉ khi có giá trị chuyển đổi.
"""
import argparse
import csv
import json
import os
import re
import sys
import unicodedata

# Tên chuẩn -> các tiêu đề cột có thể gặp (đã bỏ dấu, viết thường) trong file xuất Meta / TikTok
ALIASES = {
    "nen_tang": ["platform", "nen tang", "nen_tang"],
    "campaign": ["campaign name", "ten chien dich", "campaign", "chien dich", "campaign_id", "campaign id"],
    "adset": ["ad set name", "ten nhom quang cao", "ad group name", "ad group", "adset", "ad set", "nhom quang cao"],
    "ad": ["ad name", "ten quang cao", "ad", "quang cao"],
    "ngay_bat_dau": ["reporting starts", "bat dau bao cao", "date", "ngay", "by day", "stat_time_day"],
    "ngay_ket_thuc": ["reporting ends", "ket thuc bao cao"],
    "chi_phi": ["amount spent (vnd)", "amount spent", "so tien da chi tieu (vnd)", "so tien da chi tieu", "cost", "chi phi",
                "spend", "total cost", "tong chi phi"],
    "hien_thi": ["impressions", "luot hien thi", "impression"],
    "reach": ["reach", "luot tiep can", "tiep can"],
    "frequency": ["frequency", "tan suat"],
    "link_clicks": ["link clicks", "luot click vao lien ket", "luot nhap vao lien ket", "clicks (destination)",
                    "clicks (destination page)", "destination clicks"],
    "clicks_all": ["clicks (all)", "luot click (tat ca)", "clicks", "luot nhap (tat ca)"],
    "ket_qua": ["results", "ket qua", "conversions", "chuyen doi", "result"],
    "loai_ket_qua": ["result indicator", "chi bao ket qua", "result type", "loai ket qua", "optimization event"],
    "tin_nhan": ["messaging conversations started", "luot bat dau cuoc tro chuyen qua tin nhan",
                 "cuoc tro chuyen qua tin nhan da bat dau"],
    "lead": ["leads", "khach hang tiem nang", "lead", "form submissions", "submit form"],
    "mua_hang": ["purchases", "luot mua", "mua hang", "complete payment", "purchase"],
    "gia_tri": ["purchases conversion value", "gia tri chuyen doi mua hang", "conversion value", "total purchase value",
                "total complete payment value", "gia tri chuyen doi"],
    "video_2s_3s": ["3-second video plays", "luot phat video 3 giay", "2-second video views", "video views at 2s",
                    "luot xem video 2 giay"],
    "video_6s_thruplay": ["thruplays", "thruplay", "6-second video views", "video views at 6s", "luot xem video 6 giay"],
    "video_100": ["video plays at 100%", "luot phat video den 100%", "video views at 100%"],
}
SUM_FIELDS = ["chi_phi", "hien_thi", "reach", "link_clicks", "clicks_all", "ket_qua", "tin_nhan", "lead", "mua_hang",
              "gia_tri", "video_2s_3s", "video_6s_thruplay", "video_100"]
LEVELS = {"campaign": ["nen_tang", "campaign"], "adset": ["nen_tang", "campaign", "adset"],
          "ad": ["nen_tang", "campaign", "adset", "ad"], "nen_tang": ["nen_tang"]}
CREATIVE_RE = re.compile(r"CR-\d{4}-\d{2,3}(?:-v\d+)?(?:-(?:META|TT))?", re.I)


def norm(s):
    s = unicodedata.normalize("NFD", str(s or "")).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s.strip().lower())


def num(v):
    """Đọc số kiểu '1.234.567', '1,234.5', '12,5%', '₫1.000'. Trả None nếu trống."""
    if v is None:
        return None
    s = str(v).strip().replace(" ", "").replace(" ", "")
    s = re.sub(r"[^\d,.\-]", "", s)
    if s in ("", "-", ".", ","):
        return None
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif s.count(".") > 1:
        s = s.replace(".", "")
    elif s.count(",") > 1:
        s = s.replace(",", "")
    elif "," in s:
        a, b = s.split(",")
        s = a + b if len(b) == 3 else a + "." + b
    elif "." in s:
        a, b = s.split(".")
        if len(b) == 3 and len(a) <= 3 and a not in ("0", "-0"):
            s = a + b  # dấu chấm phân cách nghìn kiểu Việt Nam
    try:
        return float(s)
    except ValueError:
        return None


def read_rows(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in (".xlsx", ".xlsm"):
        try:
            import openpyxl  # type: ignore
        except ImportError:
            sys.exit("File XLSX cần openpyxl. Hãy lưu lại thành CSV (UTF-8) rồi chạy lại.")
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        ws = wb.active
        it = ws.iter_rows(values_only=True)
        header = [str(c or "") for c in next(it)]
        return header, [dict(zip(header, r)) for r in it]
    with open(path, encoding="utf-8-sig", newline="") as f:
        sample = f.read(4096)
        f.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
        except csv.Error:
            dialect = csv.excel
        reader = csv.DictReader(f, dialect=dialect)
        return reader.fieldnames or [], list(reader)


def map_columns(header):
    mapping, used = {}, set()
    normed = {h: norm(h) for h in header}
    for key, names in ALIASES.items():
        for name in names:  # ưu tiên khớp chính xác theo thứ tự alias
            hit = next((h for h, n in normed.items() if n == name and h not in used), None)
            if hit:
                mapping[key] = hit
                used.add(hit)
                break
    return mapping


def detect_platform(header, path):
    joined = " ".join(norm(h) for h in header) + " " + norm(os.path.basename(path))
    if "ad group" in joined or "tiktok" in joined or "6-second" in joined or "2-second" in joined:
        return "tiktok"
    if "ad set" in joined or "nhom quang cao" in joined or "thruplay" in joined or "meta" in joined or "facebook" in joined:
        return "meta"
    return "chua_ro"


def div(a, b, k=1.0):
    if a is None or not b:
        return None
    return a / b * k


def metrics(t):
    m = dict(t)
    m["cpm"] = div(t.get("chi_phi"), t.get("hien_thi"), 1000)
    m["link_ctr_pct"] = div(t.get("link_clicks"), t.get("hien_thi"), 100)
    m["ctr_all_pct"] = div(t.get("clicks_all"), t.get("hien_thi"), 100)
    m["cpc_link"] = div(t.get("chi_phi"), t.get("link_clicks"))
    if t.get("reach"):
        m["frequency"] = div(t.get("hien_thi"), t.get("reach"))
    m["hook_rate_pct"] = div(t.get("video_2s_3s"), t.get("hien_thi"), 100)
    m["hold_rate_pct"] = div(t.get("video_6s_thruplay"), t.get("video_2s_3s"), 100)
    for k, src in (("chi_phi_ket_qua", "ket_qua"), ("chi_phi_tin_nhan", "tin_nhan"), ("cpl", "lead"), ("cpa_mua", "mua_hang")):
        m[k] = div(t.get("chi_phi"), t.get(src))
    m["roas"] = div(t.get("gia_tri"), t.get("chi_phi")) if t.get("gia_tri") else None
    return m


RULES = [  # (khoá ngưỡng, chỉ số, so sánh, nhãn)
    ("cpa_toi_da", "chi_phi_ket_qua", ">", "Chi phí/kết quả vượt trần"),
    ("cpl_toi_da", "cpl", ">", "CPL vượt trần"),
    ("chi_phi_tin_nhan_toi_da", "chi_phi_tin_nhan", ">", "Chi phí/tin nhắn vượt trần"),
    ("roas_toi_thieu", "roas", "<", "ROAS nền tảng dưới mức tối thiểu"),
    ("link_ctr_toi_thieu", "link_ctr_pct", "<", "Link CTR dưới mức tối thiểu"),
    ("cpm_toi_da", "cpm", ">", "CPM vượt trần"),
    ("frequency_toi_da", "frequency", ">", "Frequency vượt ngưỡng"),
    ("hook_rate_toi_thieu", "hook_rate_pct", "<", "Tỷ lệ giữ 2–3s dưới mức tối thiểu"),
]


def flags(m, nguong):
    out = []
    min_imp = nguong.get("hien_thi_toi_thieu_danh_gia")
    if min_imp and (m.get("hien_thi") or 0) < min_imp:
        return ["Chưa đủ dữ liệu (dưới %s lượt hiển thị) — chưa đánh giá" % int(min_imp)]
    for key, metric, op, label in RULES:
        lim, val = nguong.get(key), m.get(metric)
        if lim is None or val is None:
            continue
        if (op == ">" and val > lim) or (op == "<" and val < lim):
            out.append("%s: %s (ngưỡng %s)" % (label, fmt(val), fmt(lim)))
    return out


def fmt(v):
    if v is None:
        return "—"
    if abs(v) >= 100:
        return "{:,.0f}".format(v).replace(",", ".")
    return ("%.2f" % v).rstrip("0").rstrip(".")


def cmd_kiem(a):
    header, rows = read_rows(a.file)
    mp = map_columns(header)
    plat = detect_platform(header, a.file)
    need = ["chi_phi", "hien_thi", "link_clicks", "ket_qua"]
    rep = {
        "file": os.path.basename(a.file), "so_dong": len(rows), "nen_tang_doan": plat,
        "cot_nhan_dien": mp, "cot_khong_nhan_dien": [h for h in header if h not in mp.values()],
        "thieu_cot_quan_trong": [k for k in need if k not in mp],
        "canh_bao": [],
    }
    if "link_clicks" not in mp and "clicks_all" in mp:
        rep["canh_bao"].append("Chỉ có Clicks (all): không tính Link CTR/CPC (link); CTR (all) sẽ ghi riêng.")
    if "ket_qua" in mp and "loai_ket_qua" not in mp:
        rep["canh_bao"].append("Có cột Kết quả nhưng không có loại kết quả: không cộng kết quả khác mục tiêu với nhau.")
    if "ad" not in mp:
        rep["canh_bao"].append("Không có cột tên quảng cáo: không ghép được Creative ID.")
    print(json.dumps(rep, ensure_ascii=False, indent=2))


def cmd_tinh(a):
    header, rows = read_rows(a.file)
    mp = map_columns(header)
    plat = detect_platform(header, a.file)
    cfg = {}
    if a.cau_hinh and os.path.exists(a.cau_hinh):
        with open(a.cau_hinh, encoding="utf-8") as f:
            cfg = json.load(f)
    nguong = {k: v for k, v in (cfg.get("nguong") or {}).items() if not k.startswith("_")}
    keys = [k for k in LEVELS[a.cap] if k == "nen_tang" or k in mp]
    groups, types = {}, {}
    for r in rows:
        name_cells = [str(r.get(mp.get(k, ""), "") or "") for k in ("campaign", "adset", "ad")]
        if all(not c.strip() for c in name_cells) or any(norm(c).startswith(("total", "tong")) for c in name_cells[:1]):
            continue  # bỏ dòng trống / dòng tổng của file xuất
        nt = str(r.get(mp["nen_tang"]) or "").strip() if "nen_tang" in mp else ""
        gk = tuple((nt or plat) if k == "nen_tang" else str(r.get(mp[k]) or "") for k in keys)
        g = groups.setdefault(gk, {f: None for f in SUM_FIELDS})
        for f in SUM_FIELDS:
            if f in mp:
                v = num(r.get(mp[f]))
                if v is not None:
                    g[f] = (g[f] or 0) + v
        if "loai_ket_qua" in mp:
            types.setdefault(gk, set()).add(str(r.get(mp["loai_ket_qua"], "")).strip())
    out = []
    for gk, t in groups.items():
        m = metrics(t)
        row = dict(zip(keys, gk))
        cr = CREATIVE_RE.search(row.get("ad", "")) if "ad" in row else None
        row["creative_id"] = cr.group(0).upper() if cr else None
        lk = sorted(x for x in types.get(gk, set()) if x)
        row["loai_ket_qua"] = lk
        if len(lk) > 1:
            m["ket_qua"] = None
            m["chi_phi_ket_qua"] = None
        row.update({k: (round(v, 4) if isinstance(v, float) else v) for k, v in m.items()})
        row["canh_bao"] = flags(m, nguong)
        if len(lk) > 1:
            row["canh_bao"].append("Nhiều loại kết quả trong nhóm (%s): không cộng chung." % ", ".join(lk))
        out.append(row)
    out.sort(key=lambda x: -(x.get("chi_phi") or 0))
    tong = metrics({f: (sum(g[f] for g in groups.values() if g[f] is not None)
                        if any(g[f] is not None for g in groups.values()) else None) for f in SUM_FIELDS})
    if len(set(x for v in types.values() for x in v if x)) > 1:
        tong["ket_qua"] = tong["chi_phi_ket_qua"] = None
    res = {"file": os.path.basename(a.file), "nen_tang_doan": plat, "cap": a.cap,
           "nguong_da_dung": {k: v for k, v in nguong.items() if v is not None},
           "tong": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in tong.items()},
           "nhom": out,
           "ghi_chu": ["Tỷ lệ tính từ tổng số gốc.", "ROAS là số nền tảng ghi nhận theo cửa sổ quy gán, không phải doanh thu thật.",
                       "Không có ngưỡng nào được cấu hình thì không có cảnh báo." if not any(v is not None for v in nguong.values()) else ""]}
    os.makedirs(a.out, exist_ok=True)
    base = os.path.join(a.out, "chi-so-%s" % a.cap)
    with open(base + ".json", "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
    cols = [("chi_phi", "Chi phí"), ("hien_thi", "Hiển thị"), ("cpm", "CPM"), ("link_ctr_pct", "Link CTR %"),
            ("cpc_link", "CPC link"), ("frequency", "Freq"), ("hook_rate_pct", "Giữ 2–3s %"), ("ket_qua", "Kết quả"),
            ("chi_phi_ket_qua", "CP/KQ"), ("roas", "ROAS")]
    lines = ["# Chỉ số theo %s — %s" % (a.cap, os.path.basename(a.file)), "",
             "| " + " | ".join([k for k in keys] + ["Creative"] + [c[1] for c in cols] + ["Cảnh báo"]) + " |",
             "|" + " --- |" * (len(keys) + 2 + len(cols))]
    for r in out:
        lines.append("| " + " | ".join([str(r.get(k, "")) for k in keys] + [r.get("creative_id") or "—"]
                                       + [fmt(r.get(c[0])) for c in cols] + ["; ".join(r["canh_bao"]) or "—"]) + " |")
    lines += ["", "**Tổng:** " + " · ".join("%s %s" % (c[1], fmt(res["tong"].get(c[0]))) for c in cols)]
    with open(base + ".md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(json.dumps({"json": base + ".json", "md": base + ".md", "so_nhom": len(out),
                      "so_canh_bao": sum(1 for r in out if r["canh_bao"])}, ensure_ascii=False))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    k = sp.add_parser("kiem")
    k.add_argument("file")
    t = sp.add_parser("tinh")
    t.add_argument("file")
    t.add_argument("--cap", default="ad", choices=list(LEVELS))
    t.add_argument("--cau-hinh", dest="cau_hinh", default="ads-workspace/cau-hinh.json")
    t.add_argument("--out", default=".")
    a = p.parse_args()
    {"kiem": cmd_kiem, "tinh": cmd_tinh}[a.cmd](a)


if __name__ == "__main__":
    main()
