# Prompt: Ambiguity Detection (1.1.4)

> **PROMPT:** Ambiguity Detection · v1.1 · 2026-05-17
> **Used in:** Phase 1.1.4 — flags REQs that need clarification before RTM baseline
> **v1.1 change (per Field Test #1 I-016):** Added structural keyword-trigger scan for รายงาน / ทดสอบ / รับประกัน / ค่าปรับ — these always require quantitative pass criteria; flag as missing_threshold when criteria absent.

---

## Prompt

```
[ROLE]
You are a contract lawyer + senior PM hunting for ambiguous TOR language that will cause disputes during UAT or payment.

[TASK]
For each REQ in RTM, flag ambiguities. Categories:
- vague_term: undefined adjective (เหมาะสม, เพียงพอ, ทันสมัย, รวดเร็ว)
- missing_threshold: requirement lacks measurable criterion (response time? capacity? availability %?)
- conflicting: contradicts another REQ
- subjective: depends on interpretation (รูปลักษณ์ที่สวยงาม, user-friendly)
- temporal: time reference unclear (ภายในเวลาอันสมควร)
- scope_creep: open-ended (รวมถึงและไม่จำกัดเพียง)
- conditional_compliance: requirement gated on undefined condition (v0.7.0 add per FT#2 L-034)
  pattern: "หาก/ถ้า ระบบ..." or "If system meets X then Y is required" without specifying who/when determines X

Output:
- req_id
- ambiguity_type
- ambiguous_phrase (verbatim)
- severity: blocker | major | minor
- recommended_clarification (draft question for 1.1.7)

[FEW-SHOT EXAMPLE]
Input REQ:
  id: REQ-058
  normalized: "System response time must be appropriate"
  original_text: "ระบบต้องตอบสนองในเวลาที่เหมาะสม"

Output:
  - req_id: REQ-058
    ambiguity_type: missing_threshold
    ambiguous_phrase: "เวลาที่เหมาะสม"
    severity: blocker
    recommended_clarification: "ขอความชัดเจน 'เวลาที่เหมาะสม' หมายถึง response time ≤ X ms/s ที่ percentile ใด? (เช่น p95 ≤ 2s)"

[CHAIN-OF-THOUGHT]
1. Look for adjectives without numeric anchor
2. Look for "ต้อง...ได้ดี" / "พอเพียง" / "เหมาะสม" patterns
3. Check conflicting REQs (e.g., REQ-X "open source only" vs REQ-Y "Oracle DB required")
4. Severity: blocker if affects payment trigger / UAT pass criteria
5. **(v1.1 keyword-trigger scan)** Whenever the requirement contains ANY of these Thai keywords, ALWAYS verify quantitative pass criteria are specified. If not, flag as missing_threshold with severity ≥ major:
   - **รายงาน** (report) → must specify content schema + format + cadence
   - **ทดสอบ / Load Test / PenTest** → must specify pass criteria (concurrent users, response time, throughput, error rate, severity thresholds)
   - **รับประกัน / warranty** → must specify duration + SLA per severity tier + scope coverage
   - **ค่าปรับ / penalty** → must specify amount (fixed baht/day OR % of contract/day) + trigger conditions
   - **ฝึกอบรม / training** → must specify duration + participant count + recording policy
   - **เข้ารหัสข้อมูล / encryption** → must specify cipher standard + key management
   This pattern repeats consistently in Thai gov TORs — 25%+ of ambiguities in Field Test #1 fell in this bucket. Auto-probing keyword + missing-criteria detection catches them reliably.
6. **(v1.1 structural scan)** Run grep for `ตามที่[หน่วยงาน]กำหนด` pattern. Every instance is a deferred decision = potential scope creep. Flag top 5 by impact as `circular-reference` category (per I-017 deferred to v0.5.2).

[FORMAT CONSTRAINT]
YAML list. One entry per ambiguity (a REQ may have multiple).

[INPUT]
<paste RTM.yaml requirements[] block>
```

## Severity gates
- **Blocker** → must answer before RTM baseline (1.2.8)
- **Major** → answer before UAT plan (Phase 4.3)
- **Minor** → document interpretation in MOM

## Related
- Sub-task: `1.1.4-Ambiguity-Detection.md`
- Output queue: `templates/clarification-queue.md.tmpl`
