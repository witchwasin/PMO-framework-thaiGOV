<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# Post-Course · Week 1-12 Mentor Pairing Checklist

> **For:** Junior PM ที่เพิ่งจบ WWS Onboarding Course · กำลังจะเริ่ม engagement แรก
> **Pair with:** Senior PM (12+ yr exp · เคยทำ Thai gov IT ≥ 5 projects · เคยเป็นกรรมการตรวจรับ ≥ 1 ครั้ง)
> **Cadence:** Weekly 1-on-1 30 min · open this doc together · check items + decide next
> **Course version:** v1.3.0+ · introduced ใน "Sr PM Patch Pack" (per simulation review · 2026-05-19)

---

## 🎯 Why this exists

Course ทำให้คุณรู้ structure · แต่ engagement แรกของจริงต้องการ Sr ที่:

1. Catch สิ่งที่ course ครอบไม่ถึง (real-world friction)
2. Verify ว่าคุณ apply discipline ครบ (ไม่ default Option B · ไม่ skip F-S20)
3. Build credibility ของคุณกับ committee + vendor + customer ของจริง

> **Realistic timeline:** 6 เดือนแรกของ engagement แรก = pair density สูง · 6 เดือนหลัง = Sr observe silent ปล่อยให้ run · จบ engagement = ready to solo

---

## 📅 Week 1-2 · Phase 1 supported

**Theme:** "Sr observe junior run · catch ของพื้นๆ"

- [ ] Sr PM observe junior run `/wws tor` decode (TOR ของจริง)
- [ ] Junior produce `ambiguity-queue.yaml` · Sr verify **F-S20 catch rate** (ควร ≥ 70%)
- [ ] Joint stakeholder map session · verify **2-tier governance** ถูก captured (funding + operational)
- [ ] Junior identify ≥ 3 keyword traps (เทียบเท่า · ไม่น้อยกว่า · ตามที่กำหนด) · Sr critique severity
- [ ] **Red flag check:** ถ้า junior accept AI output โดยไม่ verify location · Sr intervene + re-train F-S20

**Exit criterion:** junior produce Phase 1.1 deliverables ที่ Sr accept โดยไม่ต้องแก้ใหญ่ · ผ่าน 80%+ ของ checkpoint Lesson 1

---

## 📅 Week 3-4 · Phase 1 exit + Phase 2 start

**Theme:** "Junior lead milestone meeting · Sr back up"

- [ ] Junior lead Phase 1 exit walkthrough (PM + Tech Lead + Customer rep) · Sr observe + intervene only if blocked
- [ ] WBS draft (junior) + **WBS Tech Review** (2.1.7.5 SA gate) · Sr + SA + junior joint run
- [ ] Junior present 8-category infra checklist results · Sr critique gap analysis
- [ ] **Tech Lead Interface Boundary #1** signed (PM + SA handoff · per Method 10)
- [ ] **Red flag check:** ถ้า junior skip 2.1.7.5 gate "เพราะคิดว่า WBS ครบแล้ว" · Sr intervene · gate ห้ามข้ามใน tech-aware engagement

**Exit criterion:** Phase 1 exit signed · Phase 2 baseline ที่ SA approve

---

## 📅 Week 5-8 · Phase 2-3 transition + dev start

**Theme:** "Joint review on technical artifacts"

- [ ] **System Design + ADR review** session (2.2.8.5) · Sr + SA + junior · ≥ 5 ADRs reviewed
- [ ] Junior facilitate **Walkthrough Approval** (formal 90-min sign-off ของ FSD) · Sr observe
- [ ] Sprint 0 → Sprint 1 **Detailed Design Review** (3.1.1.5) joint run · 10-item readiness checklist
- [ ] Junior log ≥ 3 ADRs ของตัวเอง · Sr critique pattern fidelity (Michael Nygard)
- [ ] **Tech Lead Interface Boundary #2 + #3** signed
- [ ] **Red flag check:** ถ้า junior pass design review โดย defect ≥ 5 หรือ readiness < 8/10 · Sr intervene → NO_GO

**Exit criterion:** Sprint 1 GO verdict · Phase 3 build เริ่ม

---

## 📅 Week 9-12 · Independent operation milestone

**Theme:** "Junior solo · Sr silent observer"

- [ ] Junior run 1 **Walkthrough Approval** solo · Sr observe but ไม่ intervene (post-mortem only)
- [ ] Junior capture F-/L-/I- findings weekly · ≥ 5 findings ต่อสัปดาห์ · Sr critique pattern + actionability
- [ ] Junior handle 1 vendor escalation solo · ใช้ **Black-Box Initiative** ถ้ามี bottleneck
- [ ] Junior preview Phase 4 prep (Evidence Pack draft) · Sr critique fear-mapping
- [ ] **Decision point:** Junior ready solo? · หรือ extend pairing อีก 4 wk?

**Exit criterion (4 must-pass):**

- ✅ All 4 Tech Lead Interface boundaries operated successfully
- ✅ ≥ 1 committee meeting attended (any role · observer/note-taker OK)
- ✅ Findings backlog ≥ 5 captured per engagement
- ✅ Self-rating across 11 dimensions average **≥ 4.0** (per Course v1.3.0 confidence threshold)

---

## 🚩 Red flag signals (Sr should intervene immediately)

| Signal | Why dangerous | Sr action |
|---|---|---|
| Junior **default Option B** without checking budget heuristic | จะ backfire 3 ทาง (vendor walk · audit count · PM career hit) | Re-teach L4 Backfire heuristic · pair the next committee meeting |
| Junior **accept AI output** without F-S20 verify | Schema-pass content จะ feed downstream · embarrass องค์กร | Re-run L1 ACTION 2 anti-pattern bank · enforce verification rubric |
| Junior **skip Tech Lead Interface boundaries** | Handoff ที่ไม่ formal = ของหายตอน acceptance | Pair next 2 boundaries · ทำ post-mortem ของที่ skip ไป |
| **Confidence self-rating drops <3.0** in any dimension | Junior over-extended · burning out | Reduce engagement load · extend pairing 4 wk · re-run relevant lesson |
| Junior **bypass Phase exit gates** "เพื่อความเร็ว" | Change control พัง · scope creep ตามมา | Stop · reset gate · do Phase exit checklist together |

---

## 🎓 Handoff to solo operation

หลัง Week 12 · ถ้า exit criteria ครบ:

- ✅ Junior officially solo run engagement
- ✅ Sr availability บอกล่วงหน้า · "available 1-on-1 ทุกศุกร์ + ad-hoc ถ้าเจอ red flag"
- ✅ Joint capture L-/I- findings ลง framework feedback (witchwasin@gmail.com) · เป็น input ของ Course v1.x.y

---

## 🆘 Pair stuck? · adjust cadence

| Situation | Adjustment |
|---|---|
| Junior catch up เร็วกว่าคาด (จบ Week 6 ครบ exit) | Extend solo scope · Sr observe only post-mortem |
| Junior struggle ที่ specific phase (e.g., Phase 4 committee) | Pair density เพิ่ม specifically ที่ phase นั้น · 2-on-2 with subject expert |
| Sr availability ลด (engagement อื่น) | Document handoff to backup Sr · ห้ามให้ junior solo ก่อน Week 12 |
| Junior + Sr personality mismatch | Re-pair to new Sr · ห้ามฝืน · pair density ต่ำกว่ามาตรฐานจะ produce risk ใหญ่กว่า |

---

## 📜 Source

- Course v1.3.0 patch (per Sr PM expert review · simulation 2026-05-19)
- WWS Framework `_methods/Tech-Lead-Interface.md` (Method 10)
- Realistic Thai-gov engagement pairing pattern · field-validated FT#1-#3

---

*ถ้ามี feedback ของ checklist นี้ · email witchwasin@gmail.com (subject: "Post-course mentor pairing feedback")*
