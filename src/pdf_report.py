"""ReportLab PDF generators for the Weekly Digest and Case Study No. 156 Report."""

from __future__ import annotations

from html import escape
from pathlib import Path
from typing import Any

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


def _build_styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "Title": ParagraphStyle(
            "DigestTitle",
            parent=base["Heading1"],
            fontSize=18,
            leading=22,
            textColor=colors.HexColor("#0F172A"),
            spaceAfter=6,
        ),
        "Subtitle": ParagraphStyle(
            "DigestSubtitle",
            parent=base["Normal"],
            fontSize=10,
            leading=14,
            textColor=colors.HexColor("#475569"),
            spaceAfter=10,
        ),
        "H2": ParagraphStyle(
            "SectionH2",
            parent=base["Heading2"],
            fontSize=13,
            leading=17,
            textColor=colors.HexColor("#1E3A8A"),
            spaceBefore=10,
            spaceAfter=5,
        ),
        "H3": ParagraphStyle(
            "SectionH3",
            parent=base["Heading3"],
            fontSize=10.5,
            leading=14,
            textColor=colors.HexColor("#334155"),
            spaceBefore=6,
            spaceAfter=3,
        ),
        "Body": ParagraphStyle(
            "BodyTextCustom",
            parent=base["Normal"],
            fontSize=9.5,
            leading=13.5,
            textColor=colors.HexColor("#1E293B"),
            spaceAfter=4,
        ),
        "Meta": ParagraphStyle(
            "MetaText",
            parent=base["Normal"],
            fontSize=8.5,
            leading=12,
            textColor=colors.HexColor("#475569"),
            leftIndent=10,
            spaceAfter=4,
        ),
        "Evidence": ParagraphStyle(
            "EvidenceText",
            parent=base["Normal"],
            fontSize=9.5,
            leading=13.5,
            textColor=colors.HexColor("#0F172A"),
            spaceAfter=2,
        ),
        "Analysis": ParagraphStyle(
            "AnalysisText",
            parent=base["Normal"],
            fontSize=9.5,
            leading=13.5,
            textColor=colors.HexColor("#312E81"),
            backColor=colors.HexColor("#EEF2FF"),
            borderPadding=6,
            spaceAfter=5,
        ),
        "Conflict": ParagraphStyle(
            "ConflictText",
            parent=base["Normal"],
            fontSize=9,
            leading=13,
            textColor=colors.HexColor("#7F1D1D"),
            backColor=colors.HexColor("#FEF2F2"),
            borderPadding=6,
            spaceAfter=5,
        ),
    }


def _add_page_footer(canvas: Any, doc: Any) -> None:
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748B"))
    canvas.drawString(
        20 * mm,
        12 * mm,
        "Case Study No. 156 | AI-Assisted Market Research Digest | Evidence & Analysis Separated",
    )
    canvas.drawRightString(A4[0] - 20 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


def generate_weekly_digest_pdf(digest: dict[str, Any], output_path: Path) -> Path:
    """Render the weekly market research digest as a structured PDF report."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    styles = _build_styles()
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=18 * mm,
        bottomMargin=20 * mm,
    )

    story: list[Any] = [
        Paragraph(escape(digest["title"]), styles["Title"]),
        Paragraph(
            f"Week Ending: <b>{escape(digest['run_date'])}</b> &nbsp;|&nbsp; "
            f"Status: <b>{escape(digest['status'])}</b> &nbsp;|&nbsp; "
            f"Fresh Claims: <b>{digest['fresh_claims']}/{digest['total_claims']}</b>",
            styles["Subtitle"],
        ),
    ]

    summary_table = Table(
        [
            ["Metric", "Value"],
            ["Permitted Sources Used", f"{digest['approved_source_count']} approved"],
            ["Unapproved Sources Blocked", f"{digest['rejected_source_count']} blocked"],
            ["Freshness Window", f"{digest['freshness_window_days']} days"],
            ["Assigned Reviewers", ", ".join(digest.get("reviewers", []))],
        ],
        colWidths=[55 * mm, 115 * mm],
    )
    summary_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                ("PADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    story.extend([summary_table, Spacer(1, 8)])
    story.append(
        Paragraph(
            "<b>Epistemic Policy:</b> <font color='#0F766E'><b>[EVIDENCE]</b></font> tags denote "
            "facts traced directly to permitted sources. "
            "<font color='#4338CA'><b>[ANALYSIS]</b></font> tags denote strategic interpretation and "
            "recommendations—never sourced facts.",
            styles["Body"],
        )
    )
    story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#CBD5E1")))

    for topic_block in digest["topics"]:
        story.append(Paragraph(f"Topic: {escape(topic_block['topic'])}", styles["H2"]))
        story.append(Paragraph("Sourced Facts ([EVIDENCE])", styles["H3"]))

        for ev in topic_block["evidence"]:
            fresh_label = "FRESH" if ev["is_fresh"] else f"STALE ({ev['age_days']}d)"
            story.append(
                Paragraph(
                    f"<font color='#0F766E'><b>[EVIDENCE]</b></font> {escape(ev['claim'])} "
                    f"(<a href='{escape(ev['source_url'])}' color='#2563EB'>"
                    f"{escape(ev['source_name'])}</a>, {escape(ev['date'])}, {fresh_label})",
                    styles["Evidence"],
                )
            )
            story.append(
                Paragraph(
                    f"<b>Change:</b> {escape(ev['change_from_prior'])}<br/>"
                    f"<b>Uncertainty / Caveat:</b> {escape(ev['uncertainty'])}",
                    styles["Meta"],
                )
            )

        if topic_block["conflicts"]:
            story.append(Paragraph("Conflicting Evidence Across Sources", styles["H3"]))
            for cf in topic_block["conflicts"]:
                story.append(
                    Paragraph(
                        f"<b>CONFLICT ({escape(cf['source_name'])}, {escape(cf['date'])}):</b> "
                        f"{escape(cf['conflict_note'])}",
                        styles["Conflict"],
                    )
                )

        story.append(Paragraph("Strategic Interpretation ([ANALYSIS])", styles["H3"]))
        for note in topic_block["analysis"]:
            clean_note = note.replace("[ANALYSIS]", "<font color='#4338CA'><b>[ANALYSIS]</b></font>")
            story.append(Paragraph(clean_note, styles["Analysis"]))

        story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#E2E8F0")))

    if digest["rejected_sources"]:
        story.append(Paragraph("Blocked Unapproved Inputs", styles["H2"]))
        for rej in digest["rejected_sources"]:
            story.append(
                Paragraph(
                    f"• <b>{escape(rej['name'])}</b> ({escape(rej['id'])}): {escape(rej['reason'])}",
                    styles["Body"],
                )
            )

    story.append(Paragraph("Human-in-the-Loop Reviewer Sign-Off Gate", styles["H2"]))
    story.append(
        Paragraph(
            "Status: <b>PENDING_REVIEW</b> — Complete <i>docs/review_checklist.md</i> before "
            "distributing to the strategy team.<br/>"
            "[ ] Approved for Distribution &nbsp;&nbsp;&nbsp; Reviewer: ____________________ "
            "&nbsp;&nbsp;&nbsp; Date: ____________",
            styles["Body"],
        )
    )

    doc.build(story, onFirstPage=_add_page_footer, onLaterPages=_add_page_footer)
    return output_path


def generate_case_study_report_pdf(digest: dict[str, Any], output_path: Path) -> Path:
    """Render a detailed Case Study No. 156 Project Report PDF for viva/submission."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    styles = _build_styles()
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=18 * mm,
        bottomMargin=20 * mm,
    )

    def _styled_table(data: list[list[str]], col_widths: list[float], header_hex: str) -> Table:
        tbl = Table(data, colWidths=col_widths)
        tbl.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(header_hex)),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                    ("PADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        return tbl

    story: list[Any] = [
        Paragraph("Case Study No. 156: AI-Assisted Market Research Digest", styles["Title"]),
        Paragraph(
            "Comprehensive Project Report — Architecture, Prompt Engineering, Grounded Synthesis, "
            "Quality Assurance &amp; Live Execution Results",
            styles["Subtitle"],
        ),
        HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A")),
        Spacer(1, 8),
        Paragraph("1. Problem Statement, Objectives &amp; Target Outcomes", styles["H2"]),
        Paragraph(
            "A strategy team requires a weekly market research digest compiled from selected, "
            "permitted research sources. Traditional ad-hoc AI summarization introduces three major "
            "risks: ingesting unverified web sources, omitting citations, and blending factual "
            "findings with speculative AI opinions. This project solves those risks by enforcing "
            "an end-to-end grounded pipeline with human-in-the-loop review.",
            styles["Body"],
        ),
        Paragraph(
            "<b>Core Objectives:</b><br/>"
            "• Schedule a recurring weekly workflow and collect content strictly from permitted sources.<br/>"
            "• Extract structured metadata: claims, publication dates, source names/URLs, and uncertainties.<br/>"
            "• Require explicit citations or source links for every factual insight.<br/>"
            "• Keep strategic recommendations clearly labelled as <b>[ANALYSIS]</b>, never sourced facts.<br/><br/>"
            "<b>Target Outcomes:</b><br/>"
            "• Produce a concise digest grouped by topic rather than source-by-source.<br/>"
            "• Highlight period-over-period changes and conflicting evidence across sources.<br/>"
            "• Avoid presenting unsupported predictions as facts.<br/>"
            "• Route the digest to human reviewers (<i>PENDING_REVIEW</i>) before distribution.",
            styles["Body"],
        ),
        Paragraph("2. Scheduled Workflow Architecture", styles["H2"]),
        Paragraph(
            "The pipeline runs automatically every Monday at 08:00 AM via <i>scripts/run_weekly.sh</i> "
            "(cron: <code>0 8 * * 1</code>) and executes six deterministic, auditable stages:",
            styles["Body"],
        ),
        _styled_table(
            [
                ["Stage", "Component", "Responsibility & Guardrail"],
                ["1. Trigger", "scripts/run_weekly.sh", "Weekly cron execution with date stamping"],
                ["2. Allowlist Gate", "config/sources.json", "Allows only approved=true; blocks unverified inputs"],
                ["3. Extraction", "src/digest_pipeline.py", "Pulls claim, date, URL, delta & uncertainty; checks 14d freshness"],
                ["4. Synthesis", "prompts/synthesis_prompt.md", "Groups by topic, flags conflicts, separates [EVIDENCE]/[ANALYSIS]"],
                ["5. Reporting", "src/pdf_report.py", "Renders Markdown, JSON audit data, and formatted PDF reports"],
                ["6. QA Gate", "docs/review_checklist.md", "Holds output in PENDING_REVIEW until human sign-off"],
            ],
            [28 * mm, 48 * mm, 94 * mm],
            "#1E3A8A",
        ),
        Spacer(1, 8),
        Paragraph("3. Source-Grounded Synthesis Prompt Design", styles["H2"]),
        Paragraph(
            "The synthesis prompt (<i>prompts/synthesis_prompt.md</i>) enforces five strict rules:<br/>"
            "1. <b>Permitted Inputs Only:</b> Model may only cite records passed in the approved JSON payload.<br/>"
            "2. <b>Structured Extraction:</b> Every insight retains its date, source URL, delta, and uncertainty.<br/>"
            "3. <b>Epistemic Tagging:</b> Sourced facts use <b>[EVIDENCE]</b>; takeaways use <b>[ANALYSIS]</b>.<br/>"
            "4. <b>Conflict Transparency:</b> Disagreements across sources are surfaced, never smoothed over.<br/>"
            "5. <b>Pre-Distribution Hold:</b> Output header is locked to <i>STATUS: PENDING_REVIEW</i>.",
            styles["Body"],
        ),
        Paragraph("4. Live Pipeline Execution &amp; Allowlist Audit", styles["H2"]),
        _styled_table(
            [
                ["Pipeline Metric", "Observed Output"],
                ["Run Date", digest["run_date"]],
                ["Workflow Status", f"{digest['status']} (Human review required before send)"],
                ["Approved Sources Ingested", str(digest["approved_source_count"])],
                ["Unapproved Sources Blocked", str(digest["rejected_source_count"])],
                ["Total Claims Extracted", str(digest["total_claims"])],
                ["Fresh Claims (<= 14 days)", f"{digest['fresh_claims']} / {digest['total_claims']}"],
                ["Topics Covered", str(len(digest["topics"]))],
                ["Assigned Reviewers", ", ".join(digest.get("reviewers", []))],
            ],
            [62 * mm, 108 * mm],
            "#0F766E",
        ),
        Spacer(1, 6),
    ]

    if digest.get("rejected_sources"):
        for rej in digest["rejected_sources"]:
            story.append(
                Paragraph(
                    f"<b>Blocked Input Audit:</b> <i>{escape(rej['name'])}</i> "
                    f"(<code>{escape(rej['id'])}</code>) — {escape(rej['reason'])}.",
                    styles["Conflict"],
                )
            )

    story.append(Paragraph("5. Synthesized Findings Summary (Evidence vs. Analysis)", styles["H2"]))
    for topic_block in digest["topics"]:
        story.append(Paragraph(f"Topic: {escape(topic_block['topic'])}", styles["H3"]))
        for ev in topic_block["evidence"]:
            story.append(
                Paragraph(
                    f"<font color='#0F766E'><b>[EVIDENCE]</b></font> {escape(ev['claim'])} "
                    f"<i>({escape(ev['source_name'])}, {escape(ev['date'])})</i>",
                    styles["Evidence"],
                )
            )
            story.append(
                Paragraph(
                    f"<b>Uncertainty:</b> {escape(ev['uncertainty'])}",
                    styles["Meta"],
                )
            )
        for cf in topic_block.get("conflicts", []):
            story.append(
                Paragraph(
                    f"<b>CONFLICT ALERT ({escape(cf['source_name'])}):</b> {escape(cf['conflict_note'])}",
                    styles["Conflict"],
                )
            )
        for note in topic_block["analysis"]:
            clean_note = note.replace("[ANALYSIS]", "<font color='#4338CA'><b>[ANALYSIS]</b></font>")
            story.append(Paragraph(clean_note, styles["Analysis"]))

    story.append(Paragraph("6. Human-in-the-Loop Review Checklist (Pre-Distribution)", styles["H2"]))
    story.append(
        _styled_table(
            [
                ["QA Dimension", "Verification Requirement"],
                ["Source Allowlist", "Confirm 100% of cited sources have approved=true in config/sources.json."],
                ["Freshness Window", "Verify all claims fall within 14 days (or carry an explicit STALE flag)."],
                ["Citation Completeness", "Every [EVIDENCE] bullet includes source name, publication date, and URL."],
                ["Uncertainty Retention", "Sample sizes, scope limits, and caveats are preserved alongside claims."],
                ["Epistemic Separation", "Zero predictions or recommendations appear under [EVIDENCE] tags."],
                ["Conflict Transparency", "Cross-source contradictions are highlighted in dedicated Conflict Alerts."],
            ],
            [45 * mm, 125 * mm],
            "#334155",
        )
    )
    story.append(Spacer(1, 8))

    story.append(Paragraph("7. Project Deliverables &amp; Verification", styles["H2"]))
    story.append(
        _styled_table(
            [
                ["Deliverable", "File Path", "Purpose"],
                ["Scheduled Workflow", "src/digest_pipeline.py", "Allowlist, extraction, conflict & PDF run"],
                ["Synthesis Prompt", "prompts/synthesis_prompt.md", "Enforces citations & [EVIDENCE]/[ANALYSIS]"],
                ["Example Digest (PDF)", "output/weekly_digest.pdf", "Executive digest with source links"],
                ["Detailed Report (PDF)", "output/case_study_156_report.pdf", "Complete Case Study No. 156 documentation"],
                ["Review Checklist", "docs/review_checklist.md", "Freshness & source quality QA gate"],
                ["Viva Demonstration", "docs/viva_demonstration.md", "Presentation script, live demo & Q&A"],
                ["Automated Tests", "tests/test_pipeline.py", "4 unit tests verifying all guardrails"],
            ],
            [42 * mm, 58 * mm, 70 * mm],
            "#1E3A8A",
        )
    )

    doc.build(story, onFirstPage=_add_page_footer, onLaterPages=_add_page_footer)
    return output_path
