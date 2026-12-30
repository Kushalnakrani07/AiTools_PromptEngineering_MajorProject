# Viva Demonstration Guide — Case Study No. 156
**Title:** AI-Assisted Market Research Digest

---

## 1. 3-Minute Viva Pitch (Script)
> "Good morning/afternoon. Our project implements **Case Study No. 156: AI-Assisted Market Research Digest**.
>
> **The Problem:** Strategy teams need a weekly market research summary, but standard AI summarization often mixes unverified sources, drops citations, and blurs factual evidence with AI speculation.
>
> **Our Solution:** We built an automated weekly pipeline (`src/digest_pipeline.py`) that:
> 1. Enforces a **permitted-source allowlist** (`config/sources.json`) so unapproved blogs or rumors are automatically blocked.
> 2. Runs a **freshness check** (14-day window) and extracts structured fields: **claim, date, source URL, change from prior period, and uncertainty**.
> 3. Uses a **source-grounded synthesis prompt** (`prompts/synthesis_prompt.md`) that groups insights by topic, surfaces **conflicting evidence** across sources, and strictly separates **`[EVIDENCE]`** from **`[ANALYSIS]`**.
> 4. Outputs a **Markdown digest** and two **PDF reports** (`output/weekly_digest.pdf` and `output/case_study_156_report.pdf`) in **`PENDING_REVIEW`** status so human reviewers verify quality using `docs/review_checklist.md` before distribution."

---

## 2. Live Demonstration Steps (Run During Viva)

### Step 1: Run the Interactive Viva Walkthrough
```bash
python3 scripts/viva_demo.py
```
This walks the examiner step-by-step through:
1. Permitted vs. blocked sources
2. Structured extraction (claims, dates, uncertainties)
3. Topic grouping & conflict detection (68% pilot vs. 34% production ROI)
4. `[EVIDENCE]` vs. `[ANALYSIS]` separation
5. Reviewer gate (`PENDING_REVIEW`) & PDF generation

### Step 2: Show the Generated PDF Reports
Open the generated PDFs:
- `output/weekly_digest.pdf` — The executive weekly market research digest
- `output/case_study_156_report.pdf` — The complete Case Study No. 156 project report

### Step 3: Run Automated Verification Tests
```bash
python3 -m unittest discover -s tests -v
```

---

## 3. Anticipated Viva Questions & Answers

**Q1: How do you prevent the AI from hallucinating facts or using untrusted websites?**  
*A:* Two layers: (1) an explicit **allowlist gate** in `config/sources.json` (`approved: true`) that blocks unapproved inputs before synthesis, and (2) the **source-grounded prompt** (`prompts/synthesis_prompt.md`), which requires every factual bullet to include a source name, date, and URL from the provided JSON records.

**Q2: How does your system separate evidence from interpretation?**  
*A:* Every factual claim is tagged `[EVIDENCE]` with its source link, date, and uncertainty caveat. Strategic recommendations and takeaways are placed in a separate subsection and tagged `[ANALYSIS]`, visually highlighted in indigo in the PDF report.

**Q3: What happens when two approved sources disagree?**  
*A:* Instead of averaging or hiding the disagreement, the pipeline detects `conflicts_with` annotations and renders a dedicated **Conflicting Evidence Across Sources** callout—for example, contrasting 68% Fortune 1000 pilot adoption (Meridian Research) against 34% full production ROI (Strata Cloud Economics).

**Q4: Why is the output marked `PENDING_REVIEW` instead of emailing the team directly?**  
*A:* One of the case study's core outcomes is *"Send the digest to reviewers before distribution."* A human-in-the-loop gate ensures freshness, citation accuracy, and tone are verified via `docs/review_checklist.md` before executive distribution.

**Q5: How is the weekly schedule implemented?**  
*A:* `scripts/run_weekly.sh` wraps the pipeline and is configured for a Monday 08:00 AM cron job (`0 8 * * 1`).

**Q6: Can this run with a live LLM as well as offline?**  
*A:* Yes. By default it runs deterministically offline for reproducible demos and testing. Passing `--use-llm` with `GEMINI_API_KEY` set sends the structured approved records and `prompts/synthesis_prompt.md` to the Gemini API.
