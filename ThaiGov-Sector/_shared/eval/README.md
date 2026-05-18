# Prompt Eval Harness

> Regression test framework สำหรับ 9 prompts ใน `_shared/prompts/`
> **Status:** v0.5.2 (2026-05-17) — provider-agnostic LLM integration + 9 sample fixtures + **compliance pre-flight (L1+L2+L3 data residency guards)**
> **Privacy:** synthetic-only data per `feedback_test-data-strict-privacy` memory

---

## 🚨 CRITICAL — Data Residency Warning (read before using cloud LLM)

**Thai Government IT projects** มัก involve TOR / spec / requirement data ที่ **ห้ามส่งออกนอกประเทศ** ตาม:

- **DGA Cloud First Classification** — Tier 2/3 ห้าม off-shore data transfer
- **พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล (PDPA) 2562** — section 28-29 + section 41 (cross-border)
- **ระเบียบ ครม. ว่าด้วยการรักษาความมั่นคงปลอดภัยด้านสารสนเทศของหน่วยงานของรัฐ**
- **พ.ร.บ. การรักษาความมั่นคงปลอดภัยไซเบอร์ 2562** — critical info infrastructure

### ⚠️ Default behavior (v0.5.2+)

| Provider | Status | Data residency |
|---|---|---|
| **`ollama`** | ✅ **DEFAULT** | 🇹🇭 In-country (local machine / self-hosted) — safe for any tier |
| `anthropic` | ⚠️ Opt-in only | 🇺🇸 USA — cross-border |
| `openai` | ⚠️ Opt-in only | 🇺🇸 USA — cross-border |

### 🛡️ Compliance Pre-Flight (L3)

`runner.py` จะ **block** การส่ง fixture ที่ `data_classification: tier-2 | tier-3 | restricted` ไปยัง cloud provider · ต้อง override อย่างชัดเจน:

```bash
# Option 1 — set in config.yaml
acknowledge_cross_border_risk: true   # must be explicit
data_classification_max_tier: 1       # block anything higher than tier-1

# Option 2 — CLI flag (single run)
python runner.py --prompt 01-classify --fixture fixture-01 --accept-cross-border-risk
```

**You are accountable for compliance.** Framework provides guard rails — แต่ legal responsibility = adopter/operator

---

## 📌 Adopter Responsibility Statement

Cloning this framework + using cloud LLM = you accept:

1. Reviewing your engagement's TOR data classification ก่อนรัน
2. Obtaining customer consent ก่อน send data off-shore (if required)
3. Documenting compliance decision ใน `_decisions/ADR-NNNN-llm-provider-choice.md`
4. Logging actual provider usage in audit trail (results.md auto-logs)

ถ้าไม่แน่ใจ → ใช้ `ollama` (local) ครับ — built-in default · zero off-shore risk

---

## 🎯 Purpose

1. **Catch prompt regression** — change prompt wording → run eval → see if output structure breaks
2. **Catch model drift** — same prompt + new model version → validate output still matches schema
3. **Lock golden output** — known-good expected output per fixture → diff to detect drift
4. **Provider-agnostic** — works กับ Anthropic / OpenAI / Ollama (local) · เพิ่ม provider ใหม่ได้ง่าย

---

## 📁 Structure

```
_shared/eval/
├── README.md              ← this file
├── runner.py              ← evaluator (smoke / validate / real-LLM modes)
├── results.md             ← rolling log per run
├── config.yaml.example    ← provider config template (copy to config.yaml)
├── config.yaml            ← your local config (gitignored)
├── providers/             ← LLM provider adapters
│   ├── __init__.py        ← registry + factory
│   ├── base.py            ← abstract LLMProvider class
│   ├── anthropic_provider.py
│   ├── openai_provider.py
│   └── ollama_provider.py
├── fixtures/              ← input examples per prompt (synthetic)
│   ├── 01-classify/fixture-01.json
│   ├── 02-section/fixture-01.json
│   └── ...
└── expected/              ← golden output per fixture
    ├── 01-classify/fixture-01.expected.yaml
    └── ...
```

---

## 🚀 How to run

### 1. Smoke test (no LLM call — fastest)

```bash
python3 runner.py --smoke
```

Validates: 9 schemas parse · 9 fixtures load · 9 expected outputs load.

### 2. Schema validation (no LLM call)

```bash
python3 runner.py --validate
```

Validates all expected outputs against their schemas. Catches schema drift.

### 3. List available providers

```bash
python3 runner.py --list-providers
```

### 4. Real LLM run (single fixture)

```bash
# Setup config first
cp config.yaml.example config.yaml
# Edit config.yaml to choose provider + model
# Or use env vars

# Run
python3 runner.py --prompt 01-classify --fixture fixture-01
```

### 5. Run all fixtures

```bash
python3 runner.py --all
```

---

## 🔧 Provider setup

### Anthropic (Claude)

```bash
pip install anthropic
export ANTHROPIC_API_KEY="sk-ant-..."
```

Edit `config.yaml`:
```yaml
provider: anthropic
model: claude-opus-4-7
```

### OpenAI (GPT)

```bash
pip install openai
export OPENAI_API_KEY="sk-..."
```

Edit `config.yaml`:
```yaml
provider: openai
model: gpt-4o
# Optional — for LiteLLM or custom endpoint
# base_url: http://localhost:4000
```

### Ollama (local LLM — free, offline)

```bash
# Install Ollama from https://ollama.com
ollama serve     # starts daemon
ollama pull llama3.1:8b
```

Edit `config.yaml`:
```yaml
provider: ollama
model: llama3.1:8b
# Optional non-default host
# host: http://192.168.1.10:11434
```

### Adding a new provider

1. Create `providers/<name>_provider.py` subclassing `LLMProvider` from `base.py`
2. Implement `send(prompt: str, system: str = None) -> str`
3. Register in `providers/__init__.py` `PROVIDERS` dict
4. Smoke test: `python3 runner.py --list-providers` should show new entry

---

## 📝 Anti-fabrication discipline

ตาม memory `feedback_test-data-strict-privacy`:

- ❌ ห้ามใช้ TOR เนื้อหาจริงเป็น fixture (ลูกค้า/agency data)
- ❌ ห้าม commit ไฟล์ TOR (`.pdf` / `.docx` / `.xlsx`) — gitignored แล้วใน `My_project/00-Project-test/_input/`
- ✅ ใช้ **synthetic / anonymized** test data only — all 9 sample fixtures ใน folder นี้เป็น synthetic 100%
- ✅ Fictional agency names: "Synthetic Agency", "หน่วยงานทดสอบ"
- ✅ Anonymized clauses ที่ structure ครบแต่ entity-free

---

## 🧪 Fixture format

```json
{
  "prompt_id": "01-classify-documents",
  "fixture_id": "fixture-01",
  "description": "Synthetic primary-tor + acceptance-plan + scanned signed-contract",
  "input": {
    "documents": [
      {
        "filename": "Synthetic_TOR.pdf",
        "size_mb": 8.5,
        "first_2_pages_excerpt": "..."
      }
    ]
  }
}
```

---

## 🎯 Expected output format

YAML matching schema:

```yaml
# expected/01-classify/fixture-01.expected.yaml
- id: D001
  filename_original: "Synthetic_TOR.pdf"
  filename_canonical: "synthetic-tor.pdf"
  type: primary-tor
  pages: 87
  text_layer: present
  ocr_status: not-needed
  confidence: 92
```

---

## 📊 Sample fixtures coverage

All 9 prompts have 1 sample fixture each (v0.5.0 baseline):

| Prompt | Fixture covers |
|---|---|
| 01-classify | 3 documents (TOR + acceptance plan + scanned contract) |
| 02-section | 5 sections (S01 intro · S02 scope · S04 schedule · S05 eval · S11 annex) |
| 03-bid-response | 3-layer pattern + acknowledgement marker count + 2 commitments |
| 04-requirement | 4 requirements (performance + integration + security × 2) |
| 05-ambiguity | 2 cases (vague-quality + contradiction) |
| 06-glossary | 4 terms (DOPA · ThaID · ETDA · สกมช.) |
| 07-stakeholder | 3 stakeholders (funding tier + operational + vendor) |
| 08-clarification | 1 blocker question (concurrent user contradiction) |
| 09-compliance | 3 compliance items (PDPA + e-GP + ระเบียบ กองทุน) |

Run `python3 runner.py --validate` to verify all expected outputs match their schemas.

---

## 🛣️ Roadmap

- ✅ v0.4.1 — scaffold + smoke test + schemas
- ✅ **v0.5.0** (this) — provider-agnostic LLM integration + 9 sample fixtures + validate mode
- ⏳ v0.5.x — add more fixtures (2-3 per prompt covering edge cases)
- ⏳ v0.6.0 — CI integration (GitHub Actions running `--smoke` + `--validate` on every PR)
- ⏳ v0.7.0 — semantic diff (not just structural) for `--all` mode

---

## 🔗 Cross-references

- Prompts: [`../prompts/`](../prompts/)
- Schemas: [`../prompts/schemas/`](../prompts/schemas/)
- Templates: [`../templates/`](../templates/)
- Privacy memory: `memory/feedback_test-data-strict-privacy.md`
