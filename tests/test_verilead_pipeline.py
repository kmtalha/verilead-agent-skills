"""End-to-end automated unit test suite for the VeriLead Multi-Agent Lead Generation Suite."""

import csv
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
SCANNER_PATH = ROOT / "skills" / "website-gap-auditor" / "scripts" / "scan_prospect_sites.py"
AUDITOR_PATH = ROOT / "skills" / "lead-fact-checker" / "scripts" / "audit_leads_json.py"
EXPORTER_PATH = ROOT / "skills" / "lead-sheet-exporter" / "scripts" / "export_lead_sheet.py"
VALIDATOR_PATH = ROOT / "scripts" / "validate_skills.py"


class TestVeriLeadPipeline(unittest.TestCase):
    def test_validate_skills_script(self) -> None:
        proc = subprocess.run([sys.executable, str(VALIDATOR_PATH)], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("OK: Validated 13 skills", proc.stdout)

    def test_website_scanner_html_analysis(self) -> None:
        spec = importlib.util.spec_from_file_location("scanner", str(SCANNER_PATH))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)

        legacy_html = (
            '<html><head><title>Home</title>'
            '<link href="/wp-content/themes/legacy/style.css"></head>'
            '<body><p>&copy; 2019 Legacy Clinic</p></body></html>'
        )
        res_old = mod.analyze_html(legacy_html, "http://legacyclinic.bd", 200, 4100)
        self.assertFalse(res_old["https_enforced"])
        self.assertFalse(res_old["has_mobile_viewport"])
        self.assertIn("WordPress", res_old["cms_detected"])
        self.assertEqual(res_old["latest_copyright_year"], 2019)
        self.assertGreaterEqual(len(res_old["detected_gaps"]), 6)

        modern_html = (
            '<html><head><title>Dhaka Skincare</title>'
            '<meta name="description" content="Organic skincare store">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<script src="https://cdn.shopify.com/theme.js"></script>'
            '<script src="https://connect.facebook.net/fbevents.js"></script></head>'
            '<body><h1>Glow Naturally</h1>'
            '<a href="https://wa.me/8801700000000">WhatsApp</a>'
            '<p>&copy; 2026</p></body></html>'
        )
        res_mod = mod.analyze_html(modern_html, "https://dhakaskin.com", 200, 320)
        self.assertTrue(res_mod["https_enforced"])
        self.assertIn("Shopify", res_mod["cms_detected"])
        self.assertIn("WhatsApp", res_mod["chat_or_booking_widgets"])
        self.assertIn("Meta Pixel", res_mod["tracking_and_ad_pixels"])
        self.assertEqual(res_mod["detected_gaps"], [])

    def test_qa_zero_fabrication_and_cross_run_deduplication(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            hist_path = tmp_dir / "seen_leads.json"

            run1_payload = {
                "target_market": "Dhaka, Bangladesh (BDT)",
                "specialists_used": ["local-smb-leads", "ecommerce-d2c-leads"],
                "services": [
                    {"name": "AI Chatbot", "typical_budget": "Est. 20k-40k BDT", "top_pain_points": "Manual replies"}
                ],
                "leads": [
                    {
                        "business_name": "Banani Dental Studio",
                        "industry_channel": "Local SMB - Clinic",
                        "location": "Road 11, Banani, Dhaka",
                        "contact_person": "",
                        "public_contact": "https://bananidental.bd",
                        "matched_service": "AI Chatbot",
                        "observed_need": "No WhatsApp or online appointment booking bot on live site.",
                        "est_budget": "Est. 25,000-40,000 BDT (multi-chair clinic)",
                        "priority": "High",
                        "pitch_hook": "Automate patient booking on WhatsApp 24/7.",
                        "source_url": "https://bananidental.bd",
                    },
                    {
                        "business_name": "Gulshan Organic Teas",
                        "industry_channel": "E-commerce D2C",
                        "location": "Gulshan 2, Dhaka",
                        "contact_person": "Not publicly listed",
                        "public_contact": "https://facebook.com/gulshanorganicteas",
                        "matched_service": "AI Chatbot",
                        "observed_need": "Manual inbox-for-price replies on active Facebook posts.",
                        "est_budget": "Est. 15,000-25,000 BDT (active F-commerce store)",
                        "priority": "Medium",
                        "pitch_hook": "Turn Facebook comments into automated orders.",
                        "source_url": "https://facebook.com/gulshanorganicteas",
                    },
                    {
                        "business_name": "John Doe Corp",
                        "location": "Dhaka",
                        "matched_service": "AI Chatbot",
                        "observed_need": "Fake placeholder entry that must be rejected.",
                        "est_budget": "Est. 10,000 BDT",
                        "priority": "High",
                        "source_url": "https://example.com",
                    },
                ],
            }
            f1 = tmp_dir / "run1.json"
            q1 = tmp_dir / "qa1.json"
            c1 = tmp_dir / "clean1.json"
            f1.write_text(json.dumps(run1_payload), encoding="utf-8")

            p1 = subprocess.run(
                [
                    sys.executable,
                    str(AUDITOR_PATH),
                    "--input", str(f1),
                    "--report", str(q1),
                    "--clean-output", str(c1),
                    "--history", str(hist_path),
                    "--update-history",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(p1.returncode, 0, p1.stderr)
            qa1 = json.loads(q1.read_text(encoding="utf-8"))
            self.assertEqual(qa1["passed_count"], 2)
            self.assertEqual(qa1["rejected_count"], 1)
            clean1 = json.loads(c1.read_text(encoding="utf-8"))
            self.assertEqual(clean1["leads"][0]["contact_person"], "Not publicly listed")

            # Run 2: repeat Banani Dental (must fail) + distinct Facebook brand (must pass)
            run2_payload = {
                "target_market": "Dhaka",
                "services": run1_payload["services"],
                "leads": [
                    run1_payload["leads"][0],
                    {
                        "business_name": "Uttara Craft Bakery",
                        "industry_channel": "E-commerce D2C",
                        "location": "Sector 7, Uttara, Dhaka",
                        "contact_person": "Not publicly listed",
                        "public_contact": "https://facebook.com/uttaracraftbakery",
                        "matched_service": "AI Chatbot",
                        "observed_need": "Takes custom cake orders manually via Facebook Messenger.",
                        "est_budget": "Est. 15,000-25,000 BDT (busy local bakery)",
                        "priority": "High",
                        "pitch_hook": "Automate cake inquiry quotes on Messenger.",
                        "source_url": "https://facebook.com/uttaracraftbakery",
                    },
                ],
            }
            f2 = tmp_dir / "run2.json"
            q2 = tmp_dir / "qa2.json"
            f2.write_text(json.dumps(run2_payload), encoding="utf-8")

            p2 = subprocess.run(
                [sys.executable, str(AUDITOR_PATH), "--input", str(f2), "--report", str(q2), "--history", str(hist_path)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(p2.returncode, 0, p2.stderr)
            qa2 = json.loads(q2.read_text(encoding="utf-8"))
            self.assertEqual(qa2["passed_count"], 1)
            self.assertEqual(qa2["rejected_count"], 1)
            self.assertIn("cross-run duplicate", qa2["rejected_leads"][0]["reasons"][0].lower())

            # Export 4-tab Excel + CSV + Markdown from clean1
            xlsx_path = tmp_dir / "verified_leads.xlsx"
            md_path = tmp_dir / "report.md"
            csv_dir = tmp_dir / "csv"
            p3 = subprocess.run(
                [
                    sys.executable,
                    str(EXPORTER_PATH),
                    "--input", str(c1),
                    "--output", str(xlsx_path),
                    "--markdown-report", str(md_path),
                    "--csv-dir", str(csv_dir),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(p3.returncode, 0, p3.stderr)
            wb = openpyxl.load_workbook(xlsx_path)
            self.assertEqual(
                wb.sheetnames,
                ["Verified Leads", "Service & Budget Summary", "Outreach Kit", "Methodology & QA Audit"],
            )
            self.assertTrue(wb["Verified Leads"]["K2"].value.startswith("=HYPERLINK("))
            self.assertTrue(wb["Service & Budget Summary"]["B2"].value.startswith("=COUNTIF("))
            self.assertTrue(wb["Service & Budget Summary"]["C2"].value.startswith("=COUNTIFS("))
            self.assertTrue(md_path.exists())
            with (csv_dir / "verified_leads.csv").open(encoding="utf-8-sig") as f:
                self.assertEqual(len(list(csv.reader(f))), 3)
            with (csv_dir / "outreach_kit.csv").open(encoding="utf-8-sig") as f:
                self.assertEqual(len(list(csv.reader(f))), 3)


if __name__ == "__main__":
    unittest.main()
