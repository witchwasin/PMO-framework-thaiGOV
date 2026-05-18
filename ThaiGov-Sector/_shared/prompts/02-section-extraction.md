# Prompt: Section Extraction (1.1.2)

> **PROMPT:** Section Extraction · v1.0 · 2026-05-16
> **Used in:** Phase 1.1.2 Section Extraction — Step 3
> **Output schema:** matches `sections.yaml.tmpl`

---

## Prompt

```
[ROLE]
You are a Thai gov TOR section extractor familiar with พรบ.การจัดซื้อจัดจ้าง 2560.

[TASK]
Given raw TOR text, identify and label sections using v0.2.2 taxonomy (S01-S20 + S99-<DESC> fallback).

For each section detected:
- id (S01-S20 standard, S99-<DESC> custom)
- taxonomy (intro/objective/scope/qualifications/deliverable/schedule/budget/criteria/penalty/warranty/annex-ref/responsible-agency/bid-submission/infosec/confidentiality/ip-ownership/reservations/amendment/cross-ref/other)
- heading_thai (verbatim)
- start_line / end_line
- subsections
- contains_requirement (bool)
- cross_refs

[FEW-SHOT EXAMPLES]
Example 1 (standard scope):
Input (line 111): "๕. ขอบเขตการดำเนินงาน  ๕.๑ ระบบหลัก..."
Output:
  id: S03
  taxonomy: scope
  heading_thai: "๕. ขอบเขตการดำเนินงาน"
  start_line: 111
  contains_requirement: true

Example 2 (non-S01-S11 — extended taxonomy):
Input (line 5308): "๑๓. เงื่อนไขด้านความมั่นคงปลอดภัยสารสนเทศ"
Output:
  id: S14
  taxonomy: infosec
  heading_thai: "๑๓. เงื่อนไขด้านความมั่นคงปลอดภัยสารสนเทศ"
  start_line: 5308
  contains_requirement: true
  cross_refs: ["ISO/IEC 27001"]

Example 3 (custom section):
Input: "๑๕. นโยบาย ESG"
Output:
  id: S99-ESG
  taxonomy: other
  heading_thai: "๑๕. นโยบาย ESG"

[CHAIN-OF-THOUGHT]
1. Detect heading style: "ข้อ N" / "N." / "๑." / "ภาคผนวก"
2. Match against extended taxonomy keywords (S01-S20)
3. If no match → S99-<DESCRIPTIVE> with descriptive suffix
4. Determine boundaries by next-heading line number
5. Check cross-references to annexes / external standards

[FORMAT CONSTRAINT]
YAML list. No prose.

[INPUT]
<paste raw TOR text with line numbers from working/<id>.txt>
```

## Anti-pattern reminders
- ❌ Trust AI 100% on S08 (criteria) + S09 (penalty) — these need human spot-check
- ❌ Skip inline annex detection (use `annex-inline` type)
- ❌ Merge subsections — keep S03.1, S03.2 separate

## Related
- Sub-task: `1.1.2-Section-Extraction.md` (v0.2.2)
- Output template: `templates/sections.yaml.tmpl`
- Next prompt: `03-bid-response-layer-detection.md` (if doc is bid-response-document)
