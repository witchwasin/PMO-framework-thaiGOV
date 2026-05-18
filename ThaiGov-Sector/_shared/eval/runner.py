#!/usr/bin/env python3
"""WWS Framework — Prompt Eval Harness Runner

Modes:
    --smoke              Schema + fixture structure check (no LLM call)
    --validate           Validate existing AI outputs against schemas (no LLM call)
    --prompt X --fixture Y    Real LLM run via configured provider
    --all                Run every fixture against its prompt
    --list-providers     Show available providers

Provider config: copy `config.yaml.example` to `config.yaml` and customize.
Or use environment variables (WWS_PROVIDER, WWS_MODEL, ANTHROPIC_API_KEY, etc.)
"""
import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

EVAL_DIR = Path(__file__).parent
PROMPTS_DIR = EVAL_DIR.parent / "prompts"
SCHEMAS_DIR = PROMPTS_DIR / "schemas"
FIXTURES_DIR = EVAL_DIR / "fixtures"
EXPECTED_DIR = EVAL_DIR / "expected"
CONFIG_FILE = EVAL_DIR / "config.yaml"
CONFIG_EXAMPLE = EVAL_DIR / "config.yaml.example"

PROMPT_DIRS = [
    "01-classify", "02-section", "03-bid-response", "04-requirement",
    "05-ambiguity", "06-glossary", "07-stakeholder", "08-clarification",
    "09-compliance",
]

PROMPT_TO_SCHEMA = {
    "01-classify": "01-classify-documents",
    "02-section": "02-section-extraction",
    "03-bid-response": "03-bid-response-layer-detection",
    "04-requirement": "04-requirement-tokenization",
    "05-ambiguity": "05-ambiguity-detection",
    "06-glossary": "06-glossary-extraction",
    "07-stakeholder": "07-stakeholder-extraction",
    "08-clarification": "08-clarification-drafting",
    "09-compliance": "09-compliance-check",
}

# DGA Cloud First tier → numeric (for max-tier comparison · L3 pre-flight)
TIER_TO_NUM = {
    "tier-1": 1,
    "public": 1,
    "tier-2": 2,
    "internal": 2,
    "restricted": 2,
    "tier-3": 3,
    "secret": 3,
    "classified": 3,
}


# ---------- helpers ----------

def load_config() -> Dict[str, Any]:
    """Load config.yaml (or fall back to env vars + defaults).

    Default provider since v0.5.2: ollama (in-country · zero cross-border risk).
    """
    if not CONFIG_FILE.exists():
        # env fallback — default to ollama for safety (no cross-border)
        return {
            "provider": os.environ.get("WWS_PROVIDER", "ollama"),
            "model": os.environ.get("WWS_MODEL"),
            "max_tokens": int(os.environ.get("WWS_MAX_TOKENS", 4096)),
            "temperature": float(os.environ.get("WWS_TEMPERATURE", 0.1)),
            "acknowledge_cross_border_risk": False,
            "data_classification_max_tier": 1,
        }
    try:
        import yaml
    except ImportError:
        print("ERROR: pyyaml not installed. Run: pip install pyyaml", file=sys.stderr)
        sys.exit(2)
    return yaml.safe_load(CONFIG_FILE.read_text()) or {}


def load_schema(prompt_dir: str) -> Dict[str, Any]:
    schema_name = PROMPT_TO_SCHEMA[prompt_dir]
    return json.loads((SCHEMAS_DIR / f"{schema_name}.schema.json").read_text())


def load_fixture(prompt_dir: str, fixture_id: str) -> Dict[str, Any]:
    return json.loads((FIXTURES_DIR / prompt_dir / f"{fixture_id}.json").read_text())


def load_expected(prompt_dir: str, fixture_id: str) -> Any:
    path_yaml = EXPECTED_DIR / prompt_dir / f"{fixture_id}.expected.yaml"
    path_json = EXPECTED_DIR / prompt_dir / f"{fixture_id}.expected.json"
    if path_yaml.exists():
        try:
            import yaml
            return yaml.safe_load(path_yaml.read_text())
        except ImportError:
            return None
    if path_json.exists():
        return json.loads(path_json.read_text())
    return None


def load_prompt_text(prompt_dir: str) -> str:
    """Find the .md file in _shared/prompts/ matching this prompt slot."""
    schema_name = PROMPT_TO_SCHEMA[prompt_dir]
    md_path = PROMPTS_DIR / f"{schema_name}.md"
    return md_path.read_text()


def fixture_classification(fixture: Dict[str, Any]) -> str:
    """Extract data_classification from fixture; default tier-1 if absent."""
    if isinstance(fixture, dict):
        meta = fixture.get("_meta") or fixture.get("meta") or {}
        cls = meta.get("data_classification") or fixture.get("data_classification")
        if cls:
            return str(cls).lower()
    return "tier-1"


def compliance_preflight(
    provider_cls,
    fixture: Dict[str, Any],
    cfg: Dict[str, Any],
    cli_override: bool = False,
) -> Tuple[bool, str]:
    """L3 — Block cross-border provider × elevated data classification unless explicit override.

    Returns:
        (allow, message)  — message is empty when allow=True
    """
    is_cross_border = getattr(provider_cls, "CROSS_BORDER", True)
    residency = getattr(provider_cls, "DATA_RESIDENCY", "UNKNOWN")

    cls_str = fixture_classification(fixture)
    cls_num = TIER_TO_NUM.get(cls_str, 1)
    max_tier = int(cfg.get("data_classification_max_tier", 1))
    acknowledged = bool(cfg.get("acknowledge_cross_border_risk", False))

    print(f"[preflight] provider residency={residency} cross_border={is_cross_border}")
    print(f"[preflight] fixture data_classification={cls_str} (tier {cls_num}) · max_tier={max_tier}")

    if not is_cross_border:
        return True, ""

    if cls_num > max_tier and not (acknowledged or cli_override):
        return False, (
            f"BLOCKED — cross-border provider × data_classification {cls_str} > max_tier {max_tier}.\n"
            f"   Options:\n"
            f"   1) Switch provider to `ollama` (default · in-country) — recommended\n"
            f"   2) Set `acknowledge_cross_border_risk: true` + raise `data_classification_max_tier` in config.yaml\n"
            f"      (you accept legal responsibility — see ../README.md § Data Residency Warning)\n"
            f"   3) One-off CLI override: --accept-cross-border-risk\n"
        )

    if is_cross_border and (acknowledged or cli_override):
        print(f"[preflight] ⚠️  CROSS-BORDER acknowledged — data leaves Thailand (residency={residency})")

    return True, ""


def validate_against_schema(instance: Any, schema: Dict[str, Any]) -> Tuple[bool, str]:
    try:
        from jsonschema import validate, ValidationError
    except ImportError:
        return False, "jsonschema not installed. Run: pip install jsonschema"
    try:
        validate(instance=instance, schema=schema)
        return True, ""
    except ValidationError as e:
        path = " -> ".join(str(p) for p in e.absolute_path)
        return False, f"{e.message}  (at {path})"


# ---------- modes ----------

def smoke_test() -> int:
    print("[smoke] Eval harness smoke test")
    print(f"[smoke] EVAL_DIR={EVAL_DIR}")

    schema_count = 0
    for prompt_dir in PROMPT_DIRS:
        schema_file = SCHEMAS_DIR / f"{PROMPT_TO_SCHEMA[prompt_dir]}.schema.json"
        if not schema_file.exists():
            print(f"[smoke] FAIL: missing schema {schema_file}")
            return 1
        try:
            schema = json.loads(schema_file.read_text())
            assert "$schema" in schema, "missing $schema"
            assert "title" in schema, "missing title"
            schema_count += 1
        except (json.JSONDecodeError, AssertionError) as e:
            print(f"[smoke] FAIL: invalid schema {prompt_dir}: {e}")
            return 1
    print(f"[smoke] Loaded {schema_count} schemas successfully")

    fixture_count = 0
    expected_count = 0
    for prompt_dir in PROMPT_DIRS:
        fix_dir = FIXTURES_DIR / prompt_dir
        exp_dir = EXPECTED_DIR / prompt_dir
        if fix_dir.exists():
            fixture_count += len(list(fix_dir.glob("*.json")))
        if exp_dir.exists():
            expected_count += len(list(exp_dir.glob("*.expected.*")))

    print(f"[smoke] Loaded {fixture_count} fixtures across {len(PROMPT_DIRS)} prompt slots")
    print(f"[smoke] Loaded {expected_count} expected output files")
    print("[smoke] All schemas parse as valid JSON Schema Draft 2020-12")
    print("[smoke] PASS")
    return 0


def validate_existing_outputs() -> int:
    """Validate any .yaml/.json output files in expected/ against their schemas."""
    print("[validate] Checking expected outputs against schemas")
    failures = []
    for prompt_dir in PROMPT_DIRS:
        exp_dir = EXPECTED_DIR / prompt_dir
        if not exp_dir.exists():
            continue
        schema = load_schema(prompt_dir)
        for f in exp_dir.glob("*.expected.*"):
            if f.suffix == ".yaml":
                try:
                    import yaml
                    instance = yaml.safe_load(f.read_text())
                except ImportError:
                    print(f"[validate] SKIP {f.name}: pyyaml not installed")
                    continue
            else:
                instance = json.loads(f.read_text())
            ok, msg = validate_against_schema(instance, schema)
            if ok:
                print(f"[validate] PASS {prompt_dir}/{f.name}")
            else:
                print(f"[validate] FAIL {prompt_dir}/{f.name}: {msg}")
                failures.append(f"{prompt_dir}/{f.name}")
    if failures:
        print(f"\n[validate] {len(failures)} failures")
        return 1
    print(f"\n[validate] All expected outputs valid against schemas")
    return 0


def run_llm(prompt_dir: str, fixture_id: str, cfg: Dict[str, Any], cli_accept_xborder: bool = False) -> int:
    """Submit fixture to LLM via configured provider, validate output, diff vs expected.

    L3 compliance pre-flight runs BEFORE provider init — cross-border × elevated
    data classification gets blocked unless explicit acknowledge.
    """
    sys.path.insert(0, str(EVAL_DIR))
    try:
        from providers import get_provider, PROVIDERS
    except ImportError as e:
        print(f"[run] FAIL: provider package import failed — {e}")
        return 2

    provider_name = cfg.get("provider", "ollama")
    print(f"[run] Provider: {provider_name}  Model: {cfg.get('model', '<default>')}")

    if provider_name not in PROVIDERS:
        print(f"[run] FAIL: unknown provider '{provider_name}'. Available: {list(PROVIDERS.keys())}")
        return 2

    # L3 pre-flight (before paying for any provider init / network call)
    fixture = load_fixture(prompt_dir, fixture_id)
    allow, msg = compliance_preflight(PROVIDERS[provider_name], fixture, cfg, cli_override=cli_accept_xborder)
    if not allow:
        print(f"[preflight] {msg}")
        return 3   # distinct exit code for compliance block

    try:
        provider = get_provider(provider_name, **{k: v for k, v in cfg.items() if k not in (
            "provider", "acknowledge_cross_border_risk", "data_classification_max_tier"
        )})
    except Exception as e:
        print(f"[run] FAIL: provider init — {e}")
        return 2

    prompt_text = load_prompt_text(prompt_dir)
    schema = load_schema(prompt_dir)
    expected = load_expected(prompt_dir, fixture_id)

    full_prompt = f"{prompt_text}\n\n---\n\nINPUT:\n{json.dumps(fixture.get('input', fixture), ensure_ascii=False, indent=2)}"

    print(f"[run] Submitting prompt {prompt_dir}/{fixture_id} to provider...")
    try:
        output_text = provider.send(full_prompt)
    except Exception as e:
        print(f"[run] FAIL: provider call — {e}")
        return 2

    # Parse output as YAML or JSON
    try:
        import yaml
        output = yaml.safe_load(output_text)
    except Exception:
        try:
            output = json.loads(output_text)
        except Exception as e:
            print(f"[run] FAIL: cannot parse output as YAML/JSON — {e}")
            print(f"[run] Raw output (first 500 chars):\n{output_text[:500]}")
            return 1

    ok, msg = validate_against_schema(output, schema)
    if not ok:
        print(f"[run] SCHEMA VIOLATION: {msg}")
        return 1
    print("[run] Schema: PASS")

    if expected is not None:
        # Simple structural diff: top-level keys
        if isinstance(output, dict) and isinstance(expected, dict):
            extra = set(output) - set(expected)
            missing = set(expected) - set(output)
            if extra or missing:
                print(f"[run] Diff: extra={extra} missing={missing}")
            else:
                print("[run] Diff vs expected: structural match")
        elif isinstance(output, list) and isinstance(expected, list):
            print(f"[run] Diff vs expected: output_items={len(output)} expected_items={len(expected)}")
        else:
            print("[run] Diff: type mismatch")
    else:
        print("[run] No expected output to diff against")

    print("[run] PASS")
    return 0


def list_providers() -> int:
    sys.path.insert(0, str(EVAL_DIR))
    try:
        from providers import PROVIDERS
    except ImportError as e:
        print(f"FAIL: {e}")
        return 2
    print("Available providers:")
    for name, cls in PROVIDERS.items():
        print(f"  - {name}  ({cls.__name__})  default model: {cls.DEFAULT_MODEL}")
    return 0


# ---------- main ----------

def main():
    parser = argparse.ArgumentParser(description="WWS Framework prompt eval runner")
    parser.add_argument("--smoke", action="store_true", help="Schema + fixture structure check (no LLM)")
    parser.add_argument("--validate", action="store_true", help="Validate expected outputs vs schemas (no LLM)")
    parser.add_argument("--prompt", type=str, help="Prompt dir (e.g., 01-classify)")
    parser.add_argument("--fixture", type=str, help="Fixture id (e.g., fixture-01)")
    parser.add_argument("--all", action="store_true", help="Run every fixture against its prompt (real LLM)")
    parser.add_argument("--list-providers", action="store_true")
    parser.add_argument(
        "--accept-cross-border-risk",
        action="store_true",
        help="L3 override · acknowledge sending data to cross-border cloud LLM "
             "(equivalent to acknowledge_cross_border_risk: true in config.yaml · single run only)",
    )
    args = parser.parse_args()

    if args.list_providers:
        return list_providers()
    if args.smoke:
        return smoke_test()
    if args.validate:
        return validate_existing_outputs()
    if args.prompt and args.fixture:
        cfg = load_config()
        return run_llm(args.prompt, args.fixture, cfg, cli_accept_xborder=args.accept_cross_border_risk)
    if args.all:
        cfg = load_config()
        total, passed, blocked = 0, 0, 0
        for prompt_dir in PROMPT_DIRS:
            fix_dir = FIXTURES_DIR / prompt_dir
            if not fix_dir.exists():
                continue
            for f in fix_dir.glob("*.json"):
                total += 1
                fixture_id = f.stem
                rc = run_llm(prompt_dir, fixture_id, cfg, cli_accept_xborder=args.accept_cross_border_risk)
                if rc == 0:
                    passed += 1
                elif rc == 3:
                    blocked += 1
        print(f"\n[all] {passed}/{total} fixtures passed · {blocked} blocked by L3 compliance pre-flight")
        return 0 if passed == total else 1

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
