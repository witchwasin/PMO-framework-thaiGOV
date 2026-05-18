#!/usr/bin/env bash
# detect-bid-response-layers.sh — Phase 1.1.2 Step 2.5 helper
#
# Auto-generate bid-response-layer.yaml skeleton from D### working text file.
# Per Field Test #1 I-014 (deferred from v0.5.1 · shipped v0.6.1).
#
# Usage:
#   ./detect-bid-response-layers.sh <document_id> <working_text_file> [output_yaml]
#
# Example:
#   ./detect-bid-response-layers.sh D001 \
#       Phase-1-outputs/00-RAW/working/D001_TOR-main-ebidding.txt \
#       Phase-1-outputs/01-extracted/bid-response-layer.yaml
#
# What it does:
#   1. Grep for "บริษัทฯ รับทราบ" marker pattern
#   2. Count total markers + per-section distribution (if sections.yaml available)
#   3. Extract line numbers of all marker occurrences
#   4. Emit YAML skeleton matching _shared/prompts/schemas/03-bid-response-layer-detection.schema.json
#   5. Flag if marker count exceeds bid-response-document threshold (≥10 OR >1 per 200 lines per L-011)
#
# AI-augmentation handoff:
#   Output skeleton has empty `bidder_commitments[]` + sample `layers[]` line_ranges.
#   PM/AI must fill in:
#     - bidder_commitments[].commitment_text (verbatim from response layer)
#     - layer line_ranges per section (cross-ref sections.yaml)
#     - confidence score
#
# Exit codes:
#   0  - skeleton generated · markers detected
#   1  - input file not found OR not readable
#   2  - no markers found (likely NOT bid-response-document → keep type=primary-tor)
#   3  - usage error

set -euo pipefail

# ---- Args ----
if [ "$#" -lt 2 ] || [ "$#" -gt 3 ]; then
    echo "Usage: $0 <document_id> <working_text_file> [output_yaml]" >&2
    echo "Example: $0 D001 working/D001.txt bid-response-layer.yaml" >&2
    exit 3
fi

DOC_ID="$1"
INPUT_FILE="$2"
OUTPUT_FILE="${3:-bid-response-layer-${DOC_ID}.yaml}"
FRAMEWORK_VERSION="v0.6.1"
MARKER_REGEX='บริษัทฯ\s*รับทราบ'

# ---- Input validation ----
if [ ! -f "$INPUT_FILE" ]; then
    echo "ERROR: input file not found: $INPUT_FILE" >&2
    exit 1
fi

# ---- Detection ----
echo "[detect] Document: $DOC_ID"
echo "[detect] Input: $INPUT_FILE"
echo "[detect] Marker regex: $MARKER_REGEX"

TOTAL_LINES=$(wc -l < "$INPUT_FILE" | tr -d ' ')
MARKER_COUNT=$(grep -c "บริษัทฯ.*รับทราบ" "$INPUT_FILE" 2>/dev/null || echo "0")

echo "[detect] Total lines: $TOTAL_LINES"
echo "[detect] Acknowledgement markers: $MARKER_COUNT"

if [ "$MARKER_COUNT" -eq 0 ]; then
    echo "[detect] No markers found — document is likely NOT bid-response-document."
    echo "[detect] Keep inventory.yaml type=primary-tor · skip 1.1.2 Step 2.5."
    exit 2
fi

# ---- Density heuristic (per L-011) ----
DENSITY_THRESHOLD_LINES=200
if [ "$MARKER_COUNT" -gt 10 ] || [ "$((TOTAL_LINES / MARKER_COUNT))" -lt "$DENSITY_THRESHOLD_LINES" ]; then
    BID_RESPONSE_LIKELY="yes"
else
    BID_RESPONSE_LIKELY="no"
fi

# ---- Extract marker line numbers ----
MARKER_LINES=$(grep -n "บริษัทฯ.*รับทราบ" "$INPUT_FILE" | awk -F: '{print $1}' | paste -sd ',' -)

# ---- Emit YAML skeleton ----
cat > "$OUTPUT_FILE" <<EOF
# bid-response-layer.yaml — Auto-generated skeleton
# Sub-task: 1.1.2 Step 2.5 Bid-Response Layer Detection (v0.6.1)
# Source: $INPUT_FILE
# Generated: $(date -u +%Y-%m-%dT%H:%M:%SZ)
# Schema: _shared/prompts/schemas/03-bid-response-layer-detection.schema.json
# Status: PRIVATE — test artifact, do not push (gitignored per engagement)
#
# ⚠️ TODO — fill in by PM/AI:
#   - layers[].line_ranges (precise per section · cross-ref sections.yaml)
#   - bidder_commitments[].commitment_text (verbatim from response layer)
#   - bidder_commitments[].implies_phase (phase-3 / phase-4 / phase-5)
#   - confidence (0-100)

document_id: $DOC_ID
framework_version: "$FRAMEWORK_VERSION"
marker_regex_used: "$MARKER_REGEX"
acknowledgement_marker_count: $MARKER_COUNT
total_lines: $TOTAL_LINES
marker_density: $(echo "scale=2; $TOTAL_LINES / $MARKER_COUNT" | bc) lines_per_marker
bid_response_classification: $BID_RESPONSE_LIKELY

# All marker line numbers (auto-extracted)
marker_lines: [$MARKER_LINES]

# === 3-layer model (per v0.2.2 Step 2.5) ===
# TODO: Fill section_refs + line_ranges by cross-referencing sections.yaml
layers:
  - layer_type: tor-clause
    section_refs: []  # TODO: list section codes (S01-S20 + S99-*)
    line_ranges: []   # TODO: ranges BEFORE acknowledgement markers
    characteristics:
      - "original-tor-text"
      - "binding-spec"
      - "describes-requirements-imperative-tense"

  - layer_type: bidder-acknowledgement
    section_refs: []  # TODO
    line_ranges: []   # TODO: lines AT each marker (single-line typical)
    characteristics:
      - "confirms-receipt"
      - "no-commitment-change-from-baseline"
      - "starts-with-'บริษัทฯ รับทราบ'"

  - layer_type: bidder-response
    section_refs: []  # TODO
    line_ranges: []   # TODO: ranges AFTER acknowledgement (extension paragraphs)
    characteristics:
      - "vendor-commitment"
      - "may-exceed-baseline"
      - "introduces-vendor-specific-tooling"

# === Bidder commitments — verbatim vendor promises (Phase 4-5 audit anchors) ===
# TODO: Extract 5-10 representative commitments via grep:
#   grep -n "บริษัทฯ จะ\|โดยบริษัทฯ จะ" $INPUT_FILE
bidder_commitments: []
  # Template:
  # - commitment_text: "<verbatim Thai>"
  #   source_section: <S##>
  #   source_line: <N>
  #   implies_phase: phase-3-execution  # | phase-4-uat | phase-5-hypercare
  #   note: "<vendor-specific tech OR exceedance vs TOR baseline>"

confidence: null  # TODO: 0-100 after manual cross-reference

# === Cross-doc validation ===
notes: |
  Auto-generated by detect-bid-response-layers.sh (v0.6.1) on $(date -u +%Y-%m-%d).
  Manual cross-reference with sections.yaml needed to fill section_refs +
  line_ranges. Run this BEFORE Phase 1.1.3 Requirement Tokenization to ensure
  REQ records correctly attribute layer (tor-clause / bidder-acknowledgement /
  bidder-response).
EOF

echo "[detect] Skeleton emitted: $OUTPUT_FILE"
echo "[detect] Classification: bid_response_likely = $BID_RESPONSE_LIKELY"
echo ""
echo "Next steps:"
echo "  1. Cross-reference sections.yaml to fill layers[].section_refs"
echo "  2. Extract verbatim bidder_commitments via:"
echo "     grep -n 'บริษัทฯ จะ\\|โดยบริษัทฯ จะ' $INPUT_FILE | head -20"
echo "  3. Set confidence score (0-100)"
echo "  4. Run validation against schema 03"

exit 0
