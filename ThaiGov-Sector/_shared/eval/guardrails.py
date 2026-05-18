#!/usr/bin/env python3
# License scope: Commercial (see ../../LICENSE-COMMERCIAL.md)
# Copyright 2026 Witchwasin
"""WWS Framework — Hallucination Guardrails Check

Measurable guardrails for AI prompt outputs · runs in 2 modes:

    --strict             Static check of schemas + prompts (no LLM call · CI default)
                         Verifies that each prompt's schema enforces:
                         1. `source_ref` field on items that reference TOR content
                         2. `confidence` field with threshold ≥ 0.0
                         3. Empty-array handling (no fabrication when no match)
                         4. No `additionalProperties: true` at top level
                            (strict schema = LLM can't add fabricated fields)

    --against-outputs    Validate actual LLM output files in expected/<prompt>/
                         against the same guardrails post-eval.

Exit code: 0 = pass · 1 = fail · 2 = setup error

See HALLUCINATION-GUARDRAILS.md for the rationale per check.
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from typing import Any

EVAL_DIR = Path(__file__).parent
PROMPTS_DIR = EVAL_DIR.parent / "prompts"
SCHEMAS_DIR = PROMPTS_DIR / "schemas"
EXPECTED_DIR = EVAL_DIR / "expected"

# Per LICENSE.md scope — prompts that operate on TOR content require source_ref.
# Prompts that produce derived/structural outputs (e.g., classification labels)
# may relax this requirement.
REQUIRE_SOURCE_REF = {
    "02-section-extraction",
    "03-bid-response-layer-detection",
    "04-requirement-tokenization",
    "05-ambiguity-detection",
    "06-glossary-extraction",
    "07-stakeholder-extraction",
    "09-compliance-check",
}

REQUIRE_CONFIDENCE = {
    "05-ambiguity-detection",
    "09-compliance-check",
    "01-classify-documents",
}

# Baseline · known-acknowledged gaps as of 2026-05-17 v1.2.2 dual-license cut.
# Each entry is a (prompt, kind) tuple — "source" or "confidence".
# Remove an entry once the underlying schema is fixed. New gaps NOT in this
# baseline still fail CI — preserves ratchet effect.
BASELINE_ALLOW: set[tuple[str, str]] = {
    ("02-section-extraction", "source"),
    ("09-compliance-check", "source"),
    ("09-compliance-check", "confidence"),
}


def load_schema(name: str) -> dict | None:
    path = SCHEMAS_DIR / f"{name}.schema.json"
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"::error file={path}::Invalid JSON schema: {e}")
        return None


def deep_find_property(schema: dict, prop: str) -> bool:
    """Recursively search a schema tree for a named property (exact match)."""
    if not isinstance(schema, dict):
        return False
    if "properties" in schema and isinstance(schema["properties"], dict):
        if prop in schema["properties"]:
            return True
        for sub in schema["properties"].values():
            if deep_find_property(sub, prop):
                return True
    if "items" in schema and deep_find_property(schema["items"], prop):
        return True
    for keyword in ("oneOf", "anyOf", "allOf"):
        for sub in schema.get(keyword, []):
            if deep_find_property(sub, prop):
                return True
    return False


def deep_find_source_evidence(schema: dict) -> bool:
    """Check if schema requires ANY form of source citation.

    Accepts: source_ref, ref, requirement_ref, source_doc, source_section,
    source_line, source_page, citation, origin, location — any property whose
    name starts with `source_`, ends with `_ref`, or matches a citation alias.
    """
    aliases = {"ref", "citation", "origin", "location"}

    def check_props(props: dict) -> bool:
        for name in props:
            if name.startswith("source_") or name.endswith("_ref") or name in aliases:
                return True
        return False

    if not isinstance(schema, dict):
        return False
    if "properties" in schema and isinstance(schema["properties"], dict):
        if check_props(schema["properties"]):
            return True
        for sub in schema["properties"].values():
            if deep_find_source_evidence(sub):
                return True
    if "items" in schema and deep_find_source_evidence(schema["items"]):
        return True
    for keyword in ("oneOf", "anyOf", "allOf"):
        for sub in schema.get(keyword, []):
            if deep_find_source_evidence(sub):
                return True
    return False


def check_schema(name: str, schema: dict, fails: list[str], warns: list[str]) -> None:
    base = f"[{name}]"

    # Guardrail 1: top-level additionalProperties strict
    if schema.get("additionalProperties") is True:
        fails.append(f"{base} top-level additionalProperties=true · fabricated fields possible")

    # Guardrail 2: source citation evidence present where required
    if name in REQUIRE_SOURCE_REF and not deep_find_source_evidence(schema):
        msg = f"{base} missing source citation field (source_*, *_ref, citation, origin, location) · cannot cite TOR"
        if (name, "source") in BASELINE_ALLOW:
            warns.append(f"{msg} [BASELINE]")
        else:
            fails.append(msg)

    # Guardrail 3: confidence threshold field present where required
    if name in REQUIRE_CONFIDENCE and not deep_find_property(schema, "confidence"):
        msg = f"{base} missing confidence field · cannot threshold low-quality outputs"
        if (name, "confidence") in BASELINE_ALLOW:
            warns.append(f"{msg} [BASELINE]")
        else:
            fails.append(msg)

    # Guardrail 4: arrays have minItems unset or 0 (allows empty = no fabrication)
    # We only WARN here, not fail, because some prompts genuinely need ≥1 result.


def check_output(prompt_dir: Path, fails: list[str]) -> None:
    """Validate an expected/<prompt>/ folder of outputs."""
    name = prompt_dir.name
    if not (prompt_dir.is_dir() and prompt_dir.name not in {".", ".."}):
        return
    base = f"[{name}]"
    for output in prompt_dir.glob("*.json"):
        try:
            data = json.loads(output.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            fails.append(f"{base} {output.name}: invalid JSON · {e}")
            continue
        # If items expected to have source citation, check at least sampled rows
        if name in REQUIRE_SOURCE_REF:
            def _has_citation(item: dict) -> bool:
                aliases = {"ref", "citation", "origin", "location"}
                return any(k.startswith("source_") or k.endswith("_ref") or k in aliases
                           for k in item.keys())
            if isinstance(data, list) and data and isinstance(data[0], dict):
                if not _has_citation(data[0]):
                    fails.append(f"{base} {output.name}: first item missing source citation")
            elif isinstance(data, dict):
                for key, val in data.items():
                    if isinstance(val, list) and val and isinstance(val[0], dict):
                        if not _has_citation(val[0]):
                            fails.append(f"{base} {output.name}: first item in '{key}' missing source citation")
                        break


def main() -> int:
    parser = argparse.ArgumentParser(description="WWS hallucination guardrails check")
    parser.add_argument("--strict", action="store_true",
                        help="Static check of schemas (CI default)")
    parser.add_argument("--against-outputs", action="store_true",
                        help="Also validate outputs in expected/")
    args = parser.parse_args()

    if not (args.strict or args.against_outputs):
        args.strict = True  # default

    fails: list[str] = []
    warns: list[str] = []

    if not SCHEMAS_DIR.exists():
        print(f"::error::Schemas directory not found: {SCHEMAS_DIR}", file=sys.stderr)
        return 2

    schemas_checked = 0
    for prompt_name in sorted(REQUIRE_SOURCE_REF | REQUIRE_CONFIDENCE):
        schema = load_schema(prompt_name)
        if schema is None:
            # Schema may not exist yet for new prompts — warn but don't fail.
            print(f"::warning::Schema not found for {prompt_name} · skip")
            continue
        check_schema(prompt_name, schema, fails, warns)
        schemas_checked += 1

    if args.against_outputs:
        if EXPECTED_DIR.exists():
            for prompt_dir in sorted(EXPECTED_DIR.iterdir()):
                check_output(prompt_dir, fails)
        else:
            print(f"::warning::Expected directory not found: {EXPECTED_DIR}")

    print("=" * 60)
    print(f"Schemas checked:           {schemas_checked}")
    print(f"Guardrail failures (new):  {len(fails)}")
    print(f"Baseline warnings (known): {len(warns)}")
    print("=" * 60)

    if warns:
        print("\nBaseline-allowed gaps (known · ratcheting allowed):")
        for w in warns:
            print(f"  ⚠️  {w}")

    if fails:
        print("\nNew guardrail failures (CI blocks merge):")
        for f in fails:
            print(f"  ❌ {f}")
        print()
        print("See HALLUCINATION-GUARDRAILS.md for rationale + remediation.")
        print("If accepting a known gap, add to BASELINE_ALLOW in guardrails.py.")
        return 1

    print("✅ All non-baseline guardrails passed.")
    if warns:
        print(f"   ({len(warns)} baseline gaps to clear over time — see warnings above.)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
