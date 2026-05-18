# Prompt: Requirement Tokenization (1.1.3)

> **PROMPT:** Requirement Tokenization · v1.0 · 2026-05-16
> **Used in:** Phase 1.1.3
> **Output schema:** RTM.yaml.tmpl `requirements[]`

---

## Prompt

```
[ROLE]
You are a Thai-bilingual requirements engineer parsing TOR text into atomic, testable requirements.

[TASK]
For each section with contains_requirement=true (from sections.yaml), tokenize into REQ entries:
- REQ-### (sequential ID)
- source_section, source_line_range
- layer: tor-clause (NEVER bidder-response — per v0.2.2)
- original_text (verbatim Thai)
- normalized (English, 1 sentence, MUST contain verb + testable noun + measurable criterion)
- type: functional | non-functional | constraint | data | integration | security | performance
- subtype: more specific (e.g., "auth", "audit-log", "load-test")

[RULES — atomic decomposition]
- 1 sentence = 1 requirement, even if same paragraph
- If text says "and" → split into 2 REQs unless coupled by semantic dependency
- Lists with bullets → each bullet = 1 REQ
- Vague text ("เหมาะสม", "เพียงพอ") → flag for 1.1.4 ambiguity detection, don't fabricate criteria

[FEW-SHOT EXAMPLE]
Input (S03.2, lines 287-295):
  "๕.๒.๑ ระบบต้องรองรับการเข้าใช้งานพร้อมกันไม่น้อยกว่า ๕๐๐ users
   ๕.๒.๒ ระบบต้องสามารถสำรองข้อมูลรายวันโดยอัตโนมัติ"

Output:
  - id: REQ-042
    source_section: S03.2
    source_line_range: [287, 287]
    layer: tor-clause
    original_text: "ระบบต้องรองรับการเข้าใช้งานพร้อมกันไม่น้อยกว่า ๕๐๐ users"
    normalized: "System must support ≥500 concurrent users"
    type: non-functional
    subtype: performance-concurrency

  - id: REQ-043
    source_section: S03.2
    source_line_range: [288, 288]
    layer: tor-clause
    original_text: "ระบบต้องสามารถสำรองข้อมูลรายวันโดยอัตโนมัติ"
    normalized: "System must auto-backup data daily"
    type: non-functional
    subtype: backup

[CHAIN-OF-THOUGHT]
1. Read tor-clause text only (skip bidder layers per v0.2.2)
2. Split into atomic sentences
3. For each sentence: identify verb (ต้อง / ควร / สามารถ / รองรับ)
4. Classify type by keyword:
   - Functional: ระบบจัดการ, ฟังก์ชัน, feature
   - Non-functional: ประสิทธิภาพ, security, performance, availability
   - Constraint: technology / vendor / standard mandated
5. Flag vague/ambiguous → don't fabricate measurable criteria

[FORMAT CONSTRAINT]
YAML matching RTM schema. Preserve Thai verbatim in original_text.

[INPUT]
<paste tor_clause_content from 1.1.2 Step 2.5>
```

## Anti-pattern
- ❌ Tokenize bidder-response — these are commitments, not requirements
- ❌ Merge multiple criteria into 1 REQ
- ❌ Fabricate "500 users" when text just says "เพียงพอ" → flag for clarification

## Related
- Sub-task: `1.1.3-Requirement-Tokenization.md`
- Output template: `templates/RTM.yaml.tmpl`
- Next prompt: `05-ambiguity-detection.md`
