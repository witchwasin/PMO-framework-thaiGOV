# Lesson 1 · Phase 1 Pre-Project & TOR Decoding — Q&A

---

## Q: 17 sub-tasks ใน 14 วัน · ทำทันเหรอ?

**A:** ทันถ้า leverage AI augmentation + parallel run

**Calendar:**
- Day 1: 1.1.1 + 1.1.2 (RAW + section · AI-heavy · ~2-3 hr each)
- Day 2: 1.1.2.5 + 1.1.3 (bid-response + tokenization)
- Day 3: 1.1.4 + 1.1.5 + 1.1.5.5 (ambiguity + glossary + SA tech assumption · parallel)
- Day 4: 1.1.6 + 1.1.7 (stakeholder + clarification draft)
- Day 5: 1.1.8 + 1.1.9 optional (briefing + scale scan)
- Day 6: Tech Lead Interface Boundary #1 + clarification round-trip wait
- Day 7-9: 1.2 RTM (3 sub-tasks · enrich)
- Day 9-11: 1.3 Compliance (3 sub-tasks · 🇹🇭 crown jewel · don't rush)
- Day 11-13: 1.4 Boundary Matrix + signed
- Day 13-14: Phase 1 exit gate

**Bottleneck:** 1.3 Compliance Checklist (~2 day · ThaiGov-Legal-Map ครบ 9 sources · ต้อง careful)

---

## Q: Sub-task 1.1.5.5 vs 1.1.9 · ใครต่างกัน?

**A:** Both SA-owned · แต่ scope ต่างกัน

| Sub-task | Type | When | Output |
|---|---|---|---|
| **1.1.9 Tech Scale Scan** | Quick scan (1-2 hr) | Early · before 1.1.5.5 | severity tier (Small/Medium/Large/X-Large) |
| **1.1.5.5 Tech Assumption Extraction** | Deep extraction (4-6 hr) | After 1.1.5 Glossary | 6-category structured artifact (hard_constraints · soft_assumptions · integrations · data · security · perf) |

**Pair:** 1.1.9 บอก "ใหญ่แค่ไหน" · 1.1.5.5 บอก "ต้องทำอะไรบ้าง"

→ SLIS = X-Large per 1.1.9 (50K concurrent + nationwide + 3 integration + public-facing + 99.5% SLA) → trigger 1.1.5.5 deep dive

---

## Q: เคย PMBOK / PRINCE2 มาก่อน · ต้องเรียนใหม่หมดไหม?

**A:** ไม่ครับ · มี Rosetta Stone cross-walk (อ่านที่ Lesson 0.5 Prelude · section 6)

WWS Phase 1 ~ PMBOK Process Group "Initiating" + part of "Planning":
- 1.1 TOR Ingestion ~ Collect Requirements + Identify Stakeholders
- 1.2 RTM ~ Define Scope + Create WBS (preparation)
- 1.3 Compliance ~ Plan Quality + Plan Risk
- 1.4 Boundary ~ Define Scope (formalize)

**Thai-gov additions ที่ PMBOK ไม่ครอบ:**
- 1.1.2.5 Bid-Response 3-layer (Thai e-bidding pattern)
- 1.1.4 Ambiguity keyword scan (Thai language patterns)
- 1.1.6 2-tier stakeholder governance (Thai B2G reality)
- 1.3 Compliance ThaiGov-Legal-Map (9 sources · จัดซื้อ 2560 · PDPA · ITA · etc.)

→ อ่าน `../../ThaiGov-Sector/Rosetta-Stone.md` (5 min) เพื่อ map ละเอียด

---

## Q: AI prompt 01-09 · ใช้ free ได้ไหม?

**A:** Prompts 01-14 = **Commercial scope** (per LICENSE.md)

**Free for personal study/citation:**
- ✅ Read prompts to understand structure
- ✅ Cite ≤ 200 words academic
- ✅ Use during this course (educational)

**Commercial license needed:**
- ⚠️ Use prompts in paid engagement
- ⚠️ Embed in commercial product
- ⚠️ Sell training using prompts

**Free for personal engagement (your own time):**
- 🟡 Boundary คือ "where money comes from" · ปรึกษา witchwasin@gmail.com if unclear

→ Course นี้ใช้ free under "Permitted Free Use Tier"

---

## Q: 1.1.4 Ambiguity Detection · ต้องเก่ง Thai law ไหม?

**A:** ไม่ต้องเก่ง · AI prompt 05 มี **8 keyword categories** built-in:

1. รายงาน (report · ต้องระบุ format + cadence)
2. ทดสอบ (test · ต้องระบุ pass criteria + concurrent + response time)
3. รับประกัน (warranty · ต้องระบุ duration + SLA per severity)
4. ค่าปรับ (penalty · ต้องระบุ amount + trigger + cap)
5. ฝึกอบรม (training · ต้องระบุ duration + participants + recording)
6. เข้ารหัส (encryption · ต้องระบุ standard + key mgmt)
7. ตามที่[หน่วยงาน]กำหนด (circular reference · ต้อง flag)
8. เทียบเท่า / ไม่น้อยกว่า / เหมาะสม (vague · ต้องระบุ measurable)

PM แค่ feed TOR เข้า prompt · output ออกมาเป็น `ambiguity-queue.yaml` · review + approve

→ skill เรียนรู้ Thai law นาน · ใช้ AI augmentation เป็น shortcut

---

## Q: F-S20 anti-fab demo · ทำไมสำคัญ?

**A:** เพราะ **schema validation ≠ factual accuracy** · = production-grade pitfall

**ตัวอย่าง:**
- ✅ Schema pass · format valid (YAML correct · all fields present)
- ❌ Content fabricated (AI เดา page+line · misclassify severity · invent stakeholder)

**ถ้าไม่ verify → feed downstream:**
- 1.1.4 output → 1.1.7 Clarification (formal letter ส่งหน่วยงาน)
- Letter contains fabricated reference → **embarrassment + credibility loss**

**Verification pattern (mandatory):**
1. Cite back to TOR exact location (verify page+line)
2. Re-check severity against business impact rule
3. Spot-check classification fit (type may overlap)
4. Sample-audit 10-20% of entries (especially first run)

→ ระบบ AI = augmentation · ไม่ใช่ autonomy · human-in-the-loop ต้องอยู่

---

## Q: 1.1.6 Stakeholder · 2-tier governance งง

**A:** Thai gov B2G ส่วนใหญ่มี 2-tier structure ที่ generic frameworks miss:

**Tier 1 — Funding/Oversight:**
- กองทุน X (มี budget · approve scope · ไม่ involve day-to-day)
- ปลัดกระทรวง (executive sponsor · sign-off final acceptance)

**Tier 2 — Operational:**
- กรม Y (direct management · own ระบบ · daily operations)
- คณะกรรมการตรวจรับ (formal acceptance · 5 ท่าน per พรบ.จัดซื้อ 2560)
- IT/ICT team (technical user)

**Why distinct:**
- Funding tier signal Phase 1 + Phase 4 sign-off · invisible during Phase 2-3
- Operational tier = day-to-day · approve milestones
- ถ้า miss tier 1 = สูญเงิน ตอน Tier 1 question scope กลางทาง

PMBOK Stakeholder Engagement = 1-tier "sponsor + steering committee" generic · พลาด Thai B2G

---

## Q: Bid-Response 3-layer · spot ยากไหม?

**A:** AI prompt 03 detects automatically · จับ pattern:

- **TOR clause:** "ระบบต้องมี ..." (หน่วยงานกำหนด)
- **Bidder acknowledgement:** "บริษัทฯ รับทราบ ..." (vendor ยอมรับ)
- **Bidder response:** "ทางบริษัทเสนอ ..." (vendor commit เกิน TOR หรือ < TOR)

**ค่า output:**
```yaml
- clause_id: B-001
  layer: bidder_response
  delta: vendor commit > TOR (e.g., "ทางบริษัทเสนอ 24/7 hotline" แต่ TOR ไม่ขอ 24/7)
  risk: scope_creep ใน Phase 4 acceptance
```

→ Layer 3 deltas = สำคัญสำหรับ Phase 4 committee defense · "vendor commit นี้ไม่ใช่ TOR scope · เป็น vendor bonus"

---

## Q: Phase 1 exit · ใครเซ็น?

**A:** 3 ท่านตามมาตรฐาน WWS:

1. **PM** (engagement owner · ฝั่งคุณ)
2. **Tech Lead** (verify tech-assumptions + WBS readiness)
3. **Customer rep** (acknowledge scope baseline · มัก = ประธานหน่วยงาน หรือ designee)

**ใช้ `_shared/checklists/phase-1-exit.md`** — 38 criteria · mode-aware (live+bid = full criteria · historical+audit = reduced)

→ ไม่เซ็น = Phase 2 ไม่เริ่ม (= change control discipline)

---

## ยังติด?

```
/start-onboarding stuck <ปัญหา>
```

หรือ email feedback: `witchwasin@gmail.com` (subject: "Lesson 1 Phase 1 stuck")
