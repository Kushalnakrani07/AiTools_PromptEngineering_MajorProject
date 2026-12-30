# Reviewer QA Checklist: Freshness & Source Quality

Complete this checklist before changing the digest status from `PENDING_REVIEW` to `APPROVED` and distributing to the strategy team.

---

## 1. Source Quality & Allowlist Verification
- [ ] **Permitted sources only:** Every cited source is listed with `"approved": true` in `config/sources.json`.
- [ ] **Blocked noise:** Confirm unapproved sources (e.g., `src_unverified_blog`) were excluded and logged under *Blocked Unapproved Inputs*.
- [ ] **Link integrity:** Spot-check that every `[EVIDENCE]` bullet includes a valid source name and clickable URL.

## 2. Freshness & Temporal Accuracy
- [ ] **Freshness window:** Verify claims fall within the configured `freshness_window_days` (default: 14 days).
- [ ] **Stale flags:** If any claim is older than 14 days, confirm it is explicitly marked `STALE` or removed.
- [ ] **Publication dates:** Confirm each claim's date matches its original report date, not the digest run date.

## 3. Epistemic Rigor (`[EVIDENCE]` vs. `[ANALYSIS]`)
- [ ] **No disguised opinions:** Confirm no predictions, recommendations, or extrapolations are tagged `[EVIDENCE]`.
- [ ] **Uncertainty preserved:** Verify sample sizes, scope limits, and methodology caveats are retained under *Uncertainty / Caveat*.
- [ ] **Conflict transparency:** Confirm disagreements between sources (e.g., 68% pilot adoption vs. 34% production ROI) are highlighted under *Conflicting Evidence*, not smoothed over.

## 4. Distribution Sign-Off
- [ ] **Reviewer Name:** ________________________
- [ ] **Review Date:** ________________________
- [ ] **Decision:** `[ ] Approve & Distribute` / `[ ] Return for Revision`
