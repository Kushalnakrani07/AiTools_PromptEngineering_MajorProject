#!/usr/bin/env python3
"""Interactive / step-by-step Viva Demonstration for Case Study No. 156."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

from src.digest_pipeline import run_pipeline


def _banner(title: str) -> None:
    print("\n" + "=" * 72)
    print(f"  {title}")
    print("=" * 72)


def main() -> None:
    parser = argparse.ArgumentParser(description="Viva Demonstration for Case Study No. 156")
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Pause between stages for live viva narration",
    )
    args = parser.parse_args()

    def pause() -> None:
        if args.interactive:
            input("\n[Press Enter to continue to the next stage...]")

    _banner("CASE STUDY NO. 156: AI-ASSISTED MARKET RESEARCH DIGEST")
    print("Running end-to-end demonstration pipeline...\n")
    digest = run_pipeline(base_dir=PROJECT_DIR, run_date_str="2026-12-10", build_pdf=True)

    _banner("STAGE 1: PERMITTED SOURCE ALLOWLIST GATE")
    print(f"Approved sources ingested : {digest['approved_source_count']}")
    print(f"Unapproved sources blocked: {digest['rejected_source_count']}")
    for rej in digest["rejected_sources"]:
        print(f"  [BLOCKED] {rej['name']} ({rej['id']}) -> {rej['reason']}")
    pause()

    _banner("STAGE 2: STRUCTURED EXTRACTION & FRESHNESS CHECK")
    print(
        f"Extracted {digest['total_claims']} claims | "
        f"Fresh (<= {digest['freshness_window_days']}d): {digest['fresh_claims']} | "
        f"Stale: {digest['stale_claims']}"
    )
    first_ev = digest["topics"][0]["evidence"][0]
    print("\nSample Extracted Claim:")
    print(f"  Topic      : {first_ev['topic']}")
    print(f"  Claim      : {first_ev['claim']}")
    print(f"  Date       : {first_ev['date']} (age: {first_ev['age_days']}d)")
    print(f"  Source     : {first_ev['source_name']} ({first_ev['source_url']})")
    print(f"  Uncertainty: {first_ev['uncertainty']}")
    pause()

    _banner("STAGE 3: CONFLICT DETECTION & EVIDENCE vs. ANALYSIS SEPARATION")
    for topic_block in digest["topics"]:
        print(f"\nTopic: {topic_block['topic']}")
        print(f"  [EVIDENCE] items : {len(topic_block['evidence'])}")
        print(f"  [CONFLICT] alerts: {len(topic_block['conflicts'])}")
        for cf in topic_block["conflicts"]:
            print(f"    -> Conflict ({cf['source_name']}): {cf['conflict_note']}")
        for note in topic_block["analysis"]:
            print(f"  {note}")
    pause()

    _banner("STAGE 4: REVIEWER GATE & PDF REPORT DELIVERABLES")
    print(f"Workflow Status : {digest['status']} (not auto-distributed)")
    print(f"Reviewers       : {', '.join(digest['reviewers'])}")
    print("Generated Files :")
    print(f"  - {PROJECT_DIR / 'output' / 'weekly_digest.md'}")
    print(f"  - {PROJECT_DIR / 'output' / 'weekly_digest.pdf'}")
    print(f"  - {PROJECT_DIR / 'output' / 'case_study_156_report.pdf'}")
    print(f"  - {PROJECT_DIR / 'docs' / 'review_checklist.md'}")
    print("\nViva demonstration complete.")


if __name__ == "__main__":
    main()
