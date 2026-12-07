import json, os, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import ads_metrics as am  # noqa: E402

DATA = os.path.join(ROOT, "tests", "du-lieu")
SCRIPT = os.path.join(ROOT, "scripts", "ads_metrics.py")


class TestNum(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(am.num("1.500.000"), 1500000)
        self.assertEqual(am.num("1,234.5"), 1234.5)
        self.assertEqual(am.num("1.234,5"), 1234.5)
        self.assertEqual(am.num("12,5%"), 12.5)
        self.assertEqual(am.num("0.85"), 0.85)
        self.assertEqual(am.num("2.5"), 2.5)
        self.assertEqual(am.num("1.000"), 1000)
        self.assertIsNone(am.num(""))
        self.assertIsNone(am.num("-"))

    def test_div_zero(self):
        self.assertIsNone(am.div(5, 0))
        self.assertIsNone(am.div(None, 5))


class TestTinh(unittest.TestCase):
    def run_tinh(self, cap):
        out = tempfile.mkdtemp()
        subprocess.run([sys.executable, SCRIPT, "tinh", os.path.join(DATA, "meta-mau.csv"), "--cap", cap,
                        "--cau-hinh", os.path.join(DATA, "cau-hinh-test.json"), "--out", out], check=True,
                       capture_output=True)
        with open(os.path.join(out, "chi-so-%s.json" % cap), encoding="utf-8") as f:
            return json.load(f)

    def test_ad_level(self):
        r = self.run_tinh("ad")
        self.assertEqual(r["nen_tang_doan"], "meta")
        ad1 = next(x for x in r["nhom"] if x["creative_id"] == "CR-2612-01-V1" and x["adset"].endswith("AS01"))
        self.assertAlmostEqual(ad1["cpm"], 15000)
        self.assertAlmostEqual(ad1["link_ctr_pct"], 1.2)
        self.assertAlmostEqual(ad1["chi_phi_ket_qua"], 25000)
        self.assertAlmostEqual(ad1["frequency"], 2.5)
        self.assertEqual(ad1["canh_bao"], [])
        ad2 = next(x for x in r["nhom"] if x["creative_id"] == "CR-2612-02-V1")
        self.assertTrue(any("Link CTR" in c for c in ad2["canh_bao"]))
        self.assertTrue(any("Chi phí/kết quả" in c for c in ad2["canh_bao"]))
        small = next(x for x in r["nhom"] if x["adset"].endswith("AS02"))
        self.assertTrue(small["canh_bao"][0].startswith("Chưa đủ dữ liệu"))
        self.assertIsNone(r["tong"]["roas"])

    def test_totals_from_sums(self):
        r = self.run_tinh("campaign")
        t = r["tong"]
        self.assertAlmostEqual(t["chi_phi"], 3000000)
        self.assertAlmostEqual(t["link_ctr_pct"], round(1605 / 180500 * 100, 4))
        self.assertEqual(len(r["nhom"]), 1)

    def test_kiem(self):
        p = subprocess.run([sys.executable, SCRIPT, "kiem", os.path.join(DATA, "meta-mau.csv")],
                           check=True, capture_output=True, text=True)
        rep = json.loads(p.stdout)
        self.assertEqual(rep["thieu_cot_quan_trong"], [])
        self.assertEqual(rep["cot_nhan_dien"]["link_clicks"], "Link clicks")


if __name__ == "__main__":
    unittest.main()
