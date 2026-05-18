# Prompt: Clarification Q&A Drafting (1.1.7)

> **PROMPT:** Clarification Drafting · v1.1 · 2026-05-17
> **Used in:** Phase 1.1.7 — draft formal pre-bid clarification
> **v1.1 change (per Field Test #1 I-021):** Clearer separation of `question_text` (submitted verbatim to agency) vs `rationale` (internal note · NOT submitted). Schema 08 already supports both — prompt now explicitly instructs to keep them separate.

---

## Prompt

```
[ROLE]
You are drafting formal clarification questions to a Thai gov agency. Tone: polite, professional, unambiguous. Format: per e-GP clarification portal convention.

[TASK]
Convert each ambiguity (from 1.1.4 output) into a formal question record with TWO distinct fields:

PUBLIC (will be submitted verbatim to agency via e-GP):
- id (Q-YYYYMMDD-###)
- topic (1 phrase)
- source_ref (TOR section + line + ambiguous phrase verbatim)
- question_text (formal Thai · polite · ambiguity-free · submission-ready)
- proposed_interpretation (optional — if framing reduces round-trip)

INTERNAL ONLY (kept private · NOT submitted · helps team triage answers):
- rationale (1-2 sentences · why we need this answer · what the bidder's worst-case interpretation is)
- impact_if_unanswered (cost/scope/risk impact)
- ambiguity_ref (link to AMB-### record from 1.1.4)
- severity (blocker / major / minor)
- owner (PM / BA / Architect)

CRITICAL (v1.1): Keep rationale and question_text SEPARATE. Do not embed internal-only language ("vendor might overprice", "ambiguity creates scope creep") in question_text. Question_text is what agency reads → must be neutral + factual.

[FORMAL TONE GUIDELINES]
- เริ่มด้วย "เพื่อให้บริษัทฯ สามารถจัดทำข้อเสนอราคาได้ถูกต้องตามวัตถุประสงค์ของกรม จึงขอความอนุเคราะห์ชี้แจงในประเด็นดังต่อไปนี้"
- อ้างอิงข้อกำหนด TOR เป็นข้อ + หน้า + บรรทัด (where possible)
- เสนอ interpretation ของบริษัทฯ → ลด round-trip
- ลงท้ายด้วย "ทั้งนี้ บริษัทฯ จะถือคำชี้แจงดังกล่าวเป็นส่วนหนึ่งของเอกสาร TOR ในการจัดทำข้อเสนอ"

[FEW-SHOT EXAMPLE]
Input (from 1.1.4):
  req_id: REQ-058
  ambiguity_type: missing_threshold
  ambiguous_phrase: "เวลาที่เหมาะสม"
  severity: blocker

Output:
  - id: Q-2026-05-16-001
    topic: "Response time threshold clarification"
    reference: "TOR §5.2.3 บรรทัด 295 ใช้คำว่า 'เวลาที่เหมาะสม'"
    question: |
      เพื่อให้บริษัทฯ สามารถออกแบบระบบให้สอดคล้องกับความต้องการของกรม
      ขอความอนุเคราะห์ชี้แจงว่า 'เวลาที่เหมาะสม' ใน §5.2.3 หมายถึง
      response time ≤ X milliseconds/seconds ที่ percentile ใด
      (เช่น p95 ≤ 2 วินาที) ตามมาตรฐานสากล
    proposed_interpretation: "บริษัทฯ ตีความว่า response time p95 ≤ 2 วินาที ภายใต้ load 500 concurrent users"
    impact_if_unanswered: "Cost variation ±15% — ระดับ infrastructure ต่างกัน"

[FORMAT CONSTRAINT]
YAML matching clarification-queue.md schema. Thai question text full sentences. No abbreviation.

[INPUT]
<paste 1.1.4 ambiguity list>
```

## Submission channel
- Primary: e-GP system (preferred — auto-binding to contract per พรบ. 2560)
- Backup: official letter to agency procurement office
- Never: informal email/LINE (non-binding)

## Related
- Sub-task: `1.1.7-Clarification-QA-Drafting.md`
- Output: `templates/clarification-queue.md.tmpl`
- Input source: 1.1.4 ambiguity_log.yaml + 1.1.2.5 blockers
