"""Unit tests for Case Study No. 156 Market Research Digest pipeline."""

from __future__ import annotations

from pathlib import Path
import unittest

from src.digest_pipeline import run_pipeline

PROJECT_DIR = Path(__file__).resolve().parent.parent


class TestDigestPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.digest = run_pipeline(
            base_dir=PROJECT_DIR,
            run_date_str="2026-12-10",
            use_llm=False,
            build_pdf=True,
        )

    def test_unapproved_sources_are_blocked(self) -> None:
        self.assertEqual(self.digest["approved_source_count"], 3)
        self.assertEqual(self.digest["rejected_source_count"], 1)
        rejected_ids = [r["id"] for r in self.digest["rejected_sources"]]
        self.assertIn("src_unverified_blog", rejected_ids)

    def test_claims_have_citations_and_uncertainties(self) -> None:
        self.assertGreater(self.digest["total_claims"], 0)
        for topic_block in self.digest["topics"]:
            for ev in topic_block["evidence"]:
                self.assertTrue(ev["source_name"])
                self.assertTrue(ev["source_url"].startswith("https://"))
                self.assertTrue(ev["date"])
                self.assertTrue(ev["uncertainty"])

    def test_conflict_detected_and_analysis_separated(self) -> None:
        adoption = next(t for t in self.digest["topics"] if t["topic"] == "Enterprise AI Adoption")
        self.assertTrue(len(adoption["conflicts"]) >= 1)
        self.assertTrue(all(a.startswith("[ANALYSIS]") for a in adoption["analysis"]))

    def test_pending_review_and_pdfs_generated(self) -> None:
        self.assertEqual(self.digest["status"], "PENDING_REVIEW")
        digest_pdf = PROJECT_DIR / "output" / "weekly_digest.pdf"
        report_pdf = PROJECT_DIR / "output" / "case_study_156_report.pdf"
        self.assertTrue(digest_pdf.exists() and digest_pdf.stat().st_size > 1000)
        self.assertTrue(report_pdf.exists() and report_pdf.stat().st_size > 1000)


if __name__ == "__main__":
    unittest.main()
