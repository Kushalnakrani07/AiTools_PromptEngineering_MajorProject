#!/usr/bin/env bash
set -euo pipefail

# Scheduled weekly runner for Case Study No. 156
# Recommended crontab entry (Mondays at 08:00 AM):
# 0 8 * * 1 /Users/kushalnakrani/.gemini/antigravity/scratch/market-research-digest/scripts/run_weekly.sh >> /tmp/market_digest.log 2>&1

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
RUN_DATE="$(date +%Y-%m-%d)"

cd "$PROJECT_DIR"
python3 -m src.digest_pipeline --date "$RUN_DATE"
echo "Digest generated in output/weekly_digest.md and output/weekly_digest.pdf (STATUS: PENDING_REVIEW)"
