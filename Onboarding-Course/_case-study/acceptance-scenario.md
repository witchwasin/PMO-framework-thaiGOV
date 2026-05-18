# Acceptance Meeting Scenario — Phase 4 Sign-off

> **⚠️ SYNTHETIC** · scenario สมมติ · ใช้สำหรับ Lesson 4 (Committee De-risking)

---

## 📅 Setting

**ช่วงเวลา:** เดือนที่ 17 ของโครงการ Project SLIS · 2 สัปดาห์ก่อน scheduled go-live (เดือนที่ 18)

**เหตุการณ์:** Vendor Alpha ได้แจ้งว่าระบบพร้อมสำหรับ Phase 4 UAT acceptance · ขอ schedule acceptance meeting กับคณะกรรมการตรวจรับ 5 ท่าน

**WWS PM (คุณอาร์ม)** ต้อง:
1. Build Evidence Pack
2. Conduct pre-acceptance walkthrough
3. Run acceptance meeting
4. Lock the win (after-meeting)

---

## 🎬 Scenario Setup · สถานการณ์ก่อน meeting

### ที่ผ่านมา (Sprint 1-14 sum-up)

- **14 sprints complete** · scope per FSD ครบหมด
- **UAT scenarios:** 87 จาก 92 ผ่าน (94.6%) · 5 scenario ที่ fail = patron mobile UI edge cases (Severity 3)
- **PenTest #2 (post-UAT):** 18 findings · 17 ปิดแล้ว · เหลือ 1 Medium ที่ vendor commit จะ patch ใน sprint 15 (post-acceptance)
- **Performance test:** ผ่านทุก spec · เหลือ load test ที่ 8,000 concurrent (vendor commit) · จริงๆ test ได้ 9,200 · มี headroom

### ⚠️ Open Items (ที่อาจ trigger committee fear)

| Item | Status | Risk |
|---|---|---|
| **O-001** · 5 UAT scenarios fail (mobile UI patron edge cases) | Vendor commit fix in Sprint 15 (post-acceptance) | Committee #5 (user) จะถาม "ทำไมรับงานก่อน fix?" |
| **O-002** · 1 PenTest Medium finding open | Vendor remediation plan · target 2 weeks post-acceptance | Committee #4 (legal) จะถาม "Security gap accept ไหม?" |
| **O-003** · Cross-library lending feature ใช้งานช้า (5-7 sec response สำหรับ rare books) | Performance tuning ongoing · vendor commit optimize ก่อน go-live | Committee #2 (technical) จะถาม "ทำไมระบบช้าตรงนี้?" |
| **O-004** · Data migration validation: 99.7% rows match (legacy schema heterogeneity) | 0.3% เป็น duplicate records ใน legacy · vendor recommend manual review | Committee #3 (finance) อาจถาม "ใครรับผิดชอบ?" |
| **O-005** · Training: 28/30 trainers ผ่าน · 2 ท่านต้อง retrain | Vendor schedule retrain ใน 1 สัปดาห์ | Committee #1 (chair) จะถาม "ทำไมไม่ครบ?" |

---

## 🧠 ความคิดของแต่ละกรรมการ (ก่อนเข้าห้องประชุม)

(จาก Stealth Discovery ของ WWS PM)

### ท่าน F. (Chair · 25 yr civil service)

> "เคยเซ็นโครงการที่ถูก สตง. flag 8 ปีก่อน · ตอนนั้นโครงการก็ดูเหมือนเรียบร้อย · แต่หลัง audit ก็โดน · ครั้งนี้ขอดู evidence ให้ครบทุกจุดก่อน · ถ้ามี open item ขออ comprehensively documented + remediation timeline + ระเบียบรองรับ"

→ **Default behavior:** ขอ "เลื่อนพิจารณา" 2 สัปดาห์ ถ้าไม่เห็น evidence ครบ

### กรรมการ #2 (IT Director · technical)

> "ระบบ technical สมเหตุสมผล · O-003 (cross-library slow) ก็เข้าใจ technical reason · UAT pass 94.6% ก็โอเค · เคยทำโปรเจกต์ใหญ่ๆ มา · 100% UAT pass เป็นไปไม่ได้ · ที่สำคัญคือ vendor มีแผน remediation"

→ **Default behavior:** Will accept ถ้า technical justification ชัด · less fear

### กรรมการ #3 (Finance · accountant)

> "ค่าปรับ delay trigger ยังไง? ถ้าเราเซ็นรับ M4 (30% payment trigger) แล้ว vendor ไม่ทำตาม remediation · เราจะ withhold payment ได้ไหม? Liability ของ open item ใครรับ?"

→ **Default behavior:** จะถาม payment trigger + liability cap หลายรอบ · ต้องการ specific number + clause

### กรรมการ #4 (Legal · law degree)

> "Vendor over-spec hardware (96 cores vs 64) — ใครจ่าย overhead? Vendor narrowed 'เทียบเท่า' เป็น AWS only — TOR original spirit หาย? IP ของ 'เครื่องมือ' pre-existing — ต้องดู contract clause ชัด"

→ **Default behavior:** จะ block ถ้า cite ระเบียบ/พรบ. ไม่ชัด · ต้องการ specific section reference

### กรรมการ #5 (User · บรรณารักษ์ representative)

> "ระบบใช้งานจริงได้ไหม? บรรณารักษ์จริงๆ จะทำงานได้ไหม? 5 UAT fail ทำให้บรรณารักษ์ใช้ไม่ได้หรือเปล่า? Training 2/30 ไม่ผ่าน — มีผลกับ rollout ไหม?"

→ **Default behavior:** จะอ้างอิง T3-01 (head librarians feedback) · ตัดสินจากของจริง

---

## 🎯 Scenario for Lesson 4

ผู้เรียนจะต้อง (ใน Lesson 4):

1. **Read** scenario นี้ + ความคิดของ 5 กรรมการ
2. **Identify** ว่า open items แต่ละตัว trigger fear ของใคร
3. **Design** Evidence Pack ที่ address ทุก fear profile
4. **Decide** ว่าควรใช้ Option A (full accept) · B (accept with ข้อสังเกต) · C (reject)
5. **Draft** ข้อสังเกต list (ถ้า Option B) ที่กรรมการ 5 ท่านยอมรับได้
6. **Run** AI prompt `05-ambiguity-detection` บน acceptance MOM draft เพื่อ scan keyword traps

---

## 📋 Solution & Self-Check

🛑 **STOP — Try ACTIONs 2-5 in Lesson 4 yourself first.**

หลังจากที่คุณ draft ของคุณเองเสร็จแล้ว · ค่อยเปิด solution + self-check checklist ที่:

→ [`_solutions/acceptance-scenario-solution.md`](_solutions/acceptance-scenario-solution.md)

(file นี้ตั้งใจแยกออกใน v1.2.4+ เพื่อป้องกัน solution-leak · learner attempts solo first · self-check second)

---

## 🎓 Learning Objectives (Lesson 4)

หลังจบ Lesson 4 ผู้เรียนสามารถ:
- ✅ Identify committee fear profiles จาก background information
- ✅ Design Evidence Pack ที่ address heterogeneous fear
- ✅ Apply 3-Option Frame (A · B · C) ในการเสนอ committee
- ✅ Cite ระเบียบฯ ข้อ 175 (5) ใน MOM อย่างถูกต้อง
- ✅ Design "ข้อสังเกต" list ที่ specific · measurable · time-bound
- ✅ Run AI prompt `05-ambiguity-detection` บน MOM draft

---

**Next:** กลับไป Lesson 4 README · ทำ exercise
