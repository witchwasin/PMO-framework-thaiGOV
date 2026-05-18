#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Witchwasin
#
# validate-findings.sh · Course v1.3.0+
#
# Advisory schema check for F-/L-/I- findings files.
# Does NOT block submission · just helps learner self-check before emailing witchwasin@gmail.com
#
# Usage:
#   bash validate-findings.sh path/to/my-findings.md
#   bash validate-findings.sh _engagement/_findings/_findings.md
#
# Expected schema per finding:
#   - Tag: F-NNN · L-NNN · or I-NNN (NNN = 3 digit number)
#   - Has Lesson reference (e.g., "Lesson 0.5", "L4")
#   - Has ACTION reference (e.g., "ACTION 2") · F- and L- only
#   - Has "Why:" or "เพราะ:" line · F- only
#   - Has "How to apply:" or actionable bit · L- and I- only
#   - Has timestamp (date or relative)

set -euo pipefail

FILE="${1:-}"

if [[ -z "$FILE" ]]; then
  echo "❌ Usage: bash validate-findings.sh path/to/findings.md"
  exit 1
fi

if [[ ! -f "$FILE" ]]; then
  echo "❌ File not found: $FILE"
  exit 1
fi

echo "🔍 Validating findings in: $FILE"
echo ""

# Count findings by tag
F_COUNT=$(grep -cE '^[[:space:]]*\*?\*?F-[0-9]{3}' "$FILE" 2>/dev/null || echo 0)
L_COUNT=$(grep -cE '^[[:space:]]*\*?\*?L-[0-9]{3}' "$FILE" 2>/dev/null || echo 0)
I_COUNT=$(grep -cE '^[[:space:]]*\*?\*?I-[0-9]{3}' "$FILE" 2>/dev/null || echo 0)
TOTAL=$((F_COUNT + L_COUNT + I_COUNT))

echo "📊 Finding counts:"
echo "   F- (Friction):    $F_COUNT"
echo "   L- (Learning):    $L_COUNT"
echo "   I- (Improvement): $I_COUNT"
echo "   Total:            $TOTAL"
echo ""

if [[ $TOTAL -eq 0 ]]; then
  echo "⚠️  No findings detected (looked for F-NNN / L-NNN / I-NNN patterns)"
  echo "    Make sure tags use 3-digit numbers (e.g., F-001 · not F-1)"
  exit 0
fi

# Schema checks
WARN=0

# Check 1: Lesson reference for F- and L-
NO_LESSON=$(grep -E '^[[:space:]]*\*?\*?[FL]-[0-9]{3}' "$FILE" | grep -cvE '(Lesson|L[0-9])' || true)
if [[ $NO_LESSON -gt 0 ]]; then
  echo "🟡 Warning: $NO_LESSON F-/L- finding(s) without Lesson reference"
  echo "   → add 'Lesson X · ACTION Y' so reader can debug context"
  WARN=$((WARN + 1))
fi

# Check 2: ACTION reference for F-
NO_ACTION=$(grep -E '^[[:space:]]*\*?\*?F-[0-9]{3}' "$FILE" | grep -cvE 'ACTION' || true)
if [[ $NO_ACTION -gt 0 ]]; then
  echo "🟡 Warning: $NO_ACTION F- finding(s) without ACTION reference"
  echo "   → add 'ACTION N' so we know which step you stuck on"
  WARN=$((WARN + 1))
fi

# Check 3: Empty body (just tag, no content)
echo ""
echo "📝 Checking body completeness (sample):"
awk '/^[[:space:]]*\*?\*?[FLI]-[0-9]{3}/ {
  tag=$0; getline next_line;
  if (next_line ~ /^$/) { print "🟡 " tag " — empty body or no follow-up" }
}' "$FILE" | head -5

# Check 4: I- improvements should have proposal
NO_PROPOSAL=$(grep -E '^[[:space:]]*\*?\*?I-[0-9]{3}' "$FILE" | grep -cvE '(เสนอ|propose|suggest|patch|add|improve|fix)' || true)
if [[ $NO_PROPOSAL -gt 0 ]]; then
  echo "🟡 Warning: $NO_PROPOSAL I- finding(s) without clear proposal verb"
  echo "   → improvement findings ควรมี 'เสนอ ...' หรือ 'patch ...' หรือ similar"
  WARN=$((WARN + 1))
fi

# Final verdict
echo ""
if [[ $WARN -eq 0 ]]; then
  echo "✅ $TOTAL finding(s) pass advisory schema checks"
  echo "   Ready to email witchwasin@gmail.com (subject: 'WWS Course Findings · vYOURVER')"
else
  echo "🟡 $TOTAL finding(s) found · $WARN warning(s) above"
  echo "   Not blocking · but consider fixing before submission"
  echo "   See Lesson 5 ACTION 1 for finding schema details"
fi

echo ""
echo "📚 Schema reference:"
echo "   F-NNN · Friction · what stuck you (Lesson · ACTION · why · time)"
echo "   L-NNN · Learning · what you discovered (lesson · pattern · how to apply)"
echo "   I-NNN · Improvement · framework patch proposal (lesson · proposal · expected impact)"

exit 0
