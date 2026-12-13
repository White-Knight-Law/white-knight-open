#!/usr/bin/env bash
# Fails if anything that looks private is in the repo. Run before every push.
set -u
cd "$(dirname "$0")/.."
PAT='(password|passwd|secret|api[_-]?key|token)[[:space:]]*[:=]|BEGIN [A-Z ]*PRIVATE KEY|\b[0-9]{3}-[0-9]{2}-[0-9]{4}\b|\b100\.[0-9]+\.[0-9]+\.[0-9]+\b|\b192\.168\.|\b[0-9]{2}-[0-9]{7}\b|Index No\.? ?[0-9]|\b[0-9]{6}/20[0-9]{2}\b|@gmail\.com|@proton'
hits=$(grep -rnIE "$PAT" --exclude-dir=.git --exclude=sanitize-check.sh . || true)
if [ -n "$hits" ]; then echo "BLOCKED: possible private data:"; echo "$hits"; exit 1; fi
echo "sanitize-check: clean"
