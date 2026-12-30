# Case Study No. 156: AI-Assisted Market Research Digest

A complete, runnable implementation of **Case Study No. 156** with a scheduled research workflow, source-grounded synthesis prompt, Markdown & PDF report generation, human-in-the-loop review checklist, and viva demonstration kit.

## Deliverables Mapping
| Case Study Deliverable | File |
| --- | --- |
| Scheduled research workflow | [src/digest_pipeline.py](src/digest_pipeline.py) & [scripts/run_weekly.sh](scripts/run_weekly.sh) |
| Source-grounded synthesis prompt | [prompts/synthesis_prompt.md](prompts/synthesis_prompt.md) |
| Example digest (Markdown & PDF) | [output/weekly_digest.md](output/weekly_digest.md) & [output/weekly_digest.pdf](output/weekly_digest.pdf) |
| Full Case Study PDF Report | [output/case_study_156_report.pdf](output/case_study_156_report.pdf) |
| Review checklist (freshness & quality) | [docs/review_checklist.md](docs/review_checklist.md) |
| Viva demonstration script & Q&A | [docs/viva_demonstration.md](docs/viva_demonstration.md) & [scripts/viva_demo.py](scripts/viva_demo.py) |

## Quickstart
```bash
# 1. Run the weekly digest pipeline (generates Markdown + both PDFs)
python3 -m src.digest_pipeline --date 2026-12-10

# 2. Run the viva demonstration walkthrough
python3 scripts/viva_demo.py

# 3. Run verification tests
python3 -m unittest discover -s tests -v
```

*(Optional)* To synthesize via the Gemini API instead of the deterministic offline engine:
```bash
export GEMINI_API_KEY="your-key"
python3 -m src.digest_pipeline --date 2026-12-10 --use-llm
```
