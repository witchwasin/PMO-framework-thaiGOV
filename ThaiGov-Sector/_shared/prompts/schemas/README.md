# JSON Schemas — Prompt Output Validation

> 9 JSON Schema files (Draft 2020-12) ที่ validate output ของ 9 prompts ใน `_shared/prompts/`
> **Status:** v0.4.1 (2026-05-17) — rule-as-code layer
> **Standard:** [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12/schema)

---

## 📋 Schema Index

| # | Schema | Validates output of | Maps to template |
|---|---|---|---|
| 01 | [`01-classify-documents.schema.json`](01-classify-documents.schema.json) | `01-classify-documents.md` | `inventory.yaml.tmpl` documents[] |
| 02 | [`02-section-extraction.schema.json`](02-section-extraction.schema.json) | `02-section-extraction.md` | `sections.yaml.tmpl` |
| 03 | [`03-bid-response-layer-detection.schema.json`](03-bid-response-layer-detection.schema.json) | `03-bid-response-layer-detection.md` | (new) — feeds `sections.yaml` layers_detected |
| 04 | [`04-requirement-tokenization.schema.json`](04-requirement-tokenization.schema.json) | `04-requirement-tokenization.md` | `RTM.yaml.tmpl` requirements[] |
| 05 | [`05-ambiguity-detection.schema.json`](05-ambiguity-detection.schema.json) | `05-ambiguity-detection.md` | feeds `clarification-queue.md` |
| 06 | [`06-glossary-extraction.schema.json`](06-glossary-extraction.schema.json) | `06-glossary-extraction.md` | `GLOSSARY.md` per engagement |
| 07 | [`07-stakeholder-extraction.schema.json`](07-stakeholder-extraction.schema.json) | `07-stakeholder-extraction.md` | stakeholder-map.yaml (2-tier per v0.2.2) |
| 08 | [`08-clarification-drafting.schema.json`](08-clarification-drafting.schema.json) | `08-clarification-drafting.md` | `clarification-queue.md.tmpl` |
| 09 | [`09-compliance-check.schema.json`](09-compliance-check.schema.json) | `09-compliance-check.md` | compliance-checklist.yaml |

---

## ✅ Validate AI output against schema

### Python (recommended)

```bash
pip install jsonschema pyyaml
python3 << 'EOF'
import json, yaml, sys
from jsonschema import validate, ValidationError

schema = json.load(open('schemas/01-classify-documents.schema.json'))
output = yaml.safe_load(open('/path/to/ai-output.yaml'))

try:
    validate(instance=output, schema=schema)
    print("OK: output matches schema")
except ValidationError as e:
    print(f"FAIL: {e.message}")
    print(f"Path: {' -> '.join(str(p) for p in e.path)}")
    sys.exit(1)
EOF
```

### Eval harness (preferred for CI)

ดู [`../eval/README.md`](../eval/README.md) — runs validation + diff vs golden output for all 9 prompts in one go.

---

## 🎯 Why schemas matter

1. **Catch malformed AI output** before it pollutes downstream artifacts (RTM, compliance log)
2. **Lock taxonomy** — enums prevent improvised values (e.g., `S99-RANDOM` instead of `S99-<DESC>` pattern)
3. **Enforce required fields** — output without `confidence` field fails fast
4. **Document the contract** — schema = single source of truth for "what the prompt should return"
5. **Enable regression testing** — same prompt + same fixture = same output structure across model versions

---

## 🔗 Cross-references

- Prompts: [`../*.md`](../) (9 prompts)
- Templates: [`../../templates/`](../../templates/) (8 templates that schemas align with)
- Eval harness: [`../eval/`](../eval/) (fixtures + expected + runner)
- Checklists: [`../../checklists/sub-task-verification.md`](../../checklists/sub-task-verification.md) (uses schemas as part of quality gate)

---

## 📜 Versioning

- All schemas frozen at v0.4.1 (initial release)
- Schema changes follow framework SemVer — breaking change → major bump
- Backward compatibility: additionalProperties: true (where set) allows extra fields without breaking validation
