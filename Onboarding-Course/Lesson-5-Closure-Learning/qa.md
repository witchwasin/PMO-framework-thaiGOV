# Lesson 5 · Common Stuck Points

---

## Q: "F-/L-/I- ของผม trivial เกินไป · ไม่ใช่ insight ใหญ่"

**A:** Normal · finding ส่วนใหญ่เริ่มจาก trivial · accumulate เป็น pattern

**Examples ที่ "trivial แต่ valuable":**

- ❌ "ผมงงตอน ACTION 3" (too vague)
- ✅ F-001 "Phase 1.1.5 prompt ใช้ 'ambiguity_type' enum 8 ค่า · ผม uncertain ระหว่าง 'scope_open' vs 'spec_undefined' สำหรับคำว่า 'เทียบเท่า'"

→ Specific = actionable · framework owner รับ + ปรับ prompt rationale ใน v1.x.y

---

## Q: "ทำไม findings ต้อง specific · ถ้าผมแค่บันทึก high-level pattern?"

**A:** Specific = mergeable · framework patch ตามตามได้

- High-level: "AI ตีความ ambiguity ไม่ดี"
- → ไม่ actionable · framework owner ไม่รู้จะแก้ตรงไหน

- Specific: "AI prompt 05 (ambiguity-detection) ไม่ flag 'รวมถึงแต่ไม่จำกัด' เป็น scope_open · ปัจจุบัน flag เป็น spec_undefined"
- → Actionable · framework owner เพิ่ม keyword pattern ใน prompt 05 rubric

---

## Q: "Phase 5.2 AI KB · ผมไม่เห็น value · ทำไมต้องมี?"

**A:** Value surface ใน engagement ที่ 2-3 · ไม่ใช่ engagement แรก

**Example:**
- Engagement #1 (Project SLIS): สร้าง KB entries ~100 จาก finding
- Engagement #2 (Hospital MIS · different domain): Phase 1.1.1 RAW Intake · KB suggest "TOR pattern ของ government IT มี keyword 'ตามที่หน่วยงานกำหนด' บ่อย · scan ก่อน"
- → ประหยัด ~3-5 hr ใน Phase 1.1.5

**Without KB:**
- Engagement #2 เริ่มจาก scratch · เจอ keyword issue ตอน Phase 2 entry · re-work

→ KB value = saving ใน future engagement · ไม่ใช่ engagement ปัจจุบัน

---

## Q: "ถ้าผม Global PM · adoption 1 engagement · KB ไม่ build up · framework worth ไหม?"

**A:** Worth · เพราะ:

1. **Framework body** (templates · prompts · methods) = immediate value · ไม่ต้องรอ KB build up
2. **Public KB** (จาก framework v1.x.y patches) = community-built · adopter ทุกคนได้ใช้ผ่าน framework updates
3. **Personal KB** (เฉพาะ engagement ของคุณ) = build over time · valuable ถ้ารับงานต่อเนื่อง

→ ถ้ารับ 1 engagement only · framework body ก็ช่วยมาก · KB เป็น bonus

---

## Q: "Day 1-7 plan ของผม · ทำไม Day 5 ต้อง compliance-check?"

**A:** Pre-bid clarification deadline ปกติ 5-7 วันก่อน bid submission

**Timeline ปกติ:**

```
Day 1: Clone + setup
Day 2: Drop TOR + smoke test
Day 3-4: Run wws tor (sub-tasks 1.1.1-1.1.6)
Day 5: Compliance scan + draft clarification questions (1.1.7-1.1.8)
       → Submit pre-bid clarification ผ่าน e-GP
Day 6: Phase 1.2 RTM
Day 7: Phase 1.3 compliance log + phase-exit gate

Day 8-10: Wait for clarification response
Day 11: Update RTM + compliance log based on responses
Day 12-14: Phase 2 entry (Master Planning start)
```

→ Compliance check ที่ Day 5 = ก่อน clarification deadline · มี time ส่ง question

---

## Q: "Confidence assessment ของผม < 3.5/5 · ต้องทำยังไง?"

**A:** Targeted re-run · ไม่ต้องเริ่มใหม่หมด

**Strategy:**

| Confidence ต่ำ | Action |
|---|---|
| 5-Phase Lifecycle | Re-read GUIDEBOOK Part I + IO-REFERENCE Gantt (~30 min) |
| `/wws tor` self-service | Re-run Lesson 2 ACTION 3 · ลอง TOR section อื่น |
| Committee De-risking | Re-run Lesson 4 ACTION 2-4 · เปิด `_methods/Committee-De-risking.md` full |
| 10 methods + 11 skills | เปิด `_methods/README.md` + `.claude/skills/` directory · skim 10 min |
| Real engagement readiness | Pair กับ mentor 1-2 engagement แรก · review weekly |

→ Confidence build จากการใช้งานจริง · course = foundation · real engagement = mastery

---

## Q: "ระหว่างเรียน Course มี progress file ในเครื่องไหม?"

**A:** ไม่มีครับ ตั้งแต่ instructor frame v1.3.0 เลิกใช้ `.progress.md` แล้ว — instructor จะถามคุณเองทุก session ว่า "เคยเรียนมาก่อนไหม? ถึง Lesson ไหนแล้ว?"

วิธีนี้ทำให้:
- ไม่มี file ค้างในเครื่อง
- คุณเป็นเจ้าของ progress เอง (จดเองเก็บเอง ถ้าอยากจำ)
- เริ่ม session ใหม่ได้ง่าย — แค่ตอบคำถาม instructor

ถ้าจะจดเองเพื่อ reference ใช้ note ส่วนตัวก็ได้ครับ — framework ไม่บังคับ format

---

## Q: "ผมส่ง feedback ไปแล้ว · framework จะ update เมื่อไหร่?"

**A:** Timeline:

- **Trivial (typo · word change):** ในวันที่รับ
- **Small (clarify wording · add example):** ภายใน 1 สัปดาห์
- **Medium (new section · new checklist item):** ภายใน 2-4 สัปดาห์ · ใน v1.x.y patch
- **Large (new method · new lesson):** ภายใน next major version (v1.3+)

→ Track ที่ GitHub releases page: https://github.com/witchwasin/witchwasin/releases

---

## Q: "ผมอยาก contribute · ส่ง PR ได้ไหม?"

**A:** ตอนนี้ framework = BDFL model (witchwasin = sole maintainer)

อ่าน `_methods/../CONTRIBUTING.md` + `GOVERNANCE.md` · มี process สำหรับ:
- Issue report
- Feature request
- Suggested edits

PR process จะเปิดเมื่อ recruit Trusted Reviewers 3+ คน · roadmap v1.5+

→ Feedback ผ่าน email ตอนนี้ = ดีที่สุด

---

## ยังติด?

```
/start-onboarding stuck <ปัญหา>
```

หรือ email: witchwasin@gmail.com (subject: "WWS Course Lesson 5 stuck")
