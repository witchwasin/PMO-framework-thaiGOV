# Shared Prompts Library

> AI prompts ที่ phase ต่างๆ ดึงไปใช้ — copy-paste ready

---

## 📚 Source

Prompts ที่นี่ adapt มาจาก [R10 ChatGPT Prompt List](../../../Research/ChatGPT-Prompt-List.md) (177 prompts) — เลือกเฉพาะที่ relevant กับ Thai gov context + customize

---

## 📂 Active Prompts (v0.3.0+ · 9 prompts · all have JSON Schema in `schemas/`)

| # | Prompt File | Used in | Output schema |
|---|---|---|---|
| 01 | `01-classify.md` | Phase 1.1.1 RAW Intake | classification.yaml (document taxonomy) |
| 02 | `02-section-extraction.md` | Phase 1.1.2 Section Parse | sections.yaml (S01-S20 taxonomy) |
| 03 | `03-bid-response-extraction.md` | Phase 1.1.2 (bid-response 3-layer) | bid-response.yaml |
| 04 | `04-requirement-tokenization.md` | Phase 1.2 RTM | requirements.yaml (atomic REQ tokens) |
| 05 | `05-ambiguity-detection.md` | Phase 1.1.3 | ambiguity-log.yaml |
| 06 | `06-glossary-extraction.md` | Phase 1.1.3 | glossary.yaml |
| 07 | `07-stakeholder-extraction.md` | Phase 1.1.4 | stakeholder-map.yaml (2-tier per v0.2.2) |
| 08 | `08-clarification-question.md` | Phase 1.1 (blocker) | questions.yaml |
| 09 | `09-compliance-cross-check.md` | Phase 1.3 | compliance-matrix.yaml |

> **Eval harness:** all 9 prompts have 1 fixture + 1 expected output in [`../eval/`](../eval/) (v0.5.0) · runnable via `python runner.py --prompt X --fixture Y`

---

## 📝 Prompt File Format (standard)

```markdown
# Prompt: <name>

**Use case:** ...
**Input expected:** ...
**Output expected:** ...
**Model recommendation:** GPT-4 / Claude Opus / Haiku (cost-quality trade-off)

---

## Prompt Template

\`\`\`
[Role]
[Context]
[Task]
[Constraints]
[Output format]
[Verification check]
\`\`\`

## Example Input
...

## Example Output
...
```

---

## 🚧 Status

**v0.3.0 (2026-05-16) — 9 prompts populated** · **v0.4.1 (2026-05-17) — JSON schemas added** (`schemas/`) · **v0.5.0 (2026-05-17) — eval fixtures + provider-agnostic LLM integration** (`../eval/`)
