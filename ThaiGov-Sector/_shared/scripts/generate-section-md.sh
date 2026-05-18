#!/usr/bin/env bash
# generate-section-md.sh
# Generate per-section MD files with YAML frontmatter from sections.yaml + working/<doc>.txt
# Implements 1.1.2 Step 4 spec — replaces F-007 manual workaround
#
# USAGE:
#   ./generate-section-md.sh <sections.yaml> <working-dir> <output-dir>
#
# EXAMPLE:
#   ./generate-section-md.sh \
#     Phase-1-outputs/01-extracted/sections.yaml \
#     Phase-1-outputs/00-RAW/working \
#     Phase-1-outputs/01-extracted/sections
#
# DEPENDS: yq (install: brew install yq), awk

set -euo pipefail

SECTIONS_YAML="${1:?Usage: $0 <sections.yaml> <working-dir> <output-dir>}"
WORKING_DIR="${2:?Working dir required}"
OUTPUT_DIR="${3:?Output dir required}"

command -v yq >/dev/null || { echo "ERROR: yq not installed. Run: brew install yq"; exit 1; }
[ -f "$SECTIONS_YAML" ] || { echo "ERROR: $SECTIONS_YAML not found"; exit 1; }

mkdir -p "$OUTPUT_DIR"

# Iterate documents
doc_count=$(yq '.documents | length' "$SECTIONS_YAML")
echo "Processing $doc_count documents..."

for d in $(seq 0 $((doc_count - 1))); do
  doc_id=$(yq ".documents[$d].document_id" "$SECTIONS_YAML")
  source_txt="$WORKING_DIR/${doc_id}_*.txt"
  source_file=$(ls $source_txt 2>/dev/null | head -1) || { echo "  SKIP $doc_id (no working file)"; continue; }

  sec_count=$(yq ".documents[$d].sections | length" "$SECTIONS_YAML")
  [ "$sec_count" = "null" ] && continue

  echo "  $doc_id: $sec_count sections"

  for s in $(seq 0 $((sec_count - 1))); do
    sec_id=$(yq -r ".documents[$d].sections[$s].id" "$SECTIONS_YAML")
    taxonomy=$(yq -r ".documents[$d].sections[$s].taxonomy" "$SECTIONS_YAML")
    heading=$(yq -r ".documents[$d].sections[$s].heading_thai" "$SECTIONS_YAML")
    start=$(yq -r ".documents[$d].sections[$s].start_line" "$SECTIONS_YAML")
    end=$(yq -r ".documents[$d].sections[$s].end_line" "$SECTIONS_YAML")

    # Slug from taxonomy + sec_id
    slug=$(echo "$taxonomy" | tr '[:upper:]' '[:lower:]' | tr '_' '-')
    out_file="$OUTPUT_DIR/${sec_id}-${slug}.md"

    {
      echo "---"
      echo "id: $sec_id"
      echo "taxonomy: $taxonomy"
      echo "source_doc: $doc_id"
      echo "heading_thai: \"$heading\""
      echo "start_line: $start"
      echo "end_line: $end"
      echo "status: extracted"
      echo "generator: generate-section-md.sh v1.0"
      echo "---"
      echo ""
      echo "# $sec_id — $heading"
      echo ""
      echo "## Original Text (Thai)"
      echo ""
      echo '```'
      awk -v s="$start" -v e="$end" 'NR>=s && NR<=e' "$source_file"
      echo '```'
      echo ""
      echo "## Working Notes"
      echo ""
      echo "_(populate during 1.1.3 Requirement Tokenization)_"
    } > "$out_file"
  done
done

echo "Done. Output: $OUTPUT_DIR/"
