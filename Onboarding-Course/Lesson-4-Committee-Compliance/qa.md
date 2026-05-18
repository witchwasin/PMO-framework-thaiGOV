# Lesson 4 · Common Stuck Points

---

## Q: "ทำไมต้องมี Option B · ไม่ใช่แค่ accept/reject?"

**A:** Option B = ทางลงที่ทำให้:

| Stakeholder | Win |
|---|---|
| **Committee** | มี "ข้อสังเกต" คุ้มกัน — defend ได้ถ้า audit |
| **Vendor** | ได้ payment trigger · ไม่ stuck ใน reject |
| **PM** | งานเดินต่อ · ไม่ delay 2-4 สัปดาห์ |
| **Customer** | ระบบ go-live ใกล้ schedule · minor gap remediate ภายหลัง |

→ Win-win-win-win · ตราบใดที่ minor gap เท่านั้น (ห้าม abuse B เป็น escape สำหรับ major gap)

---

## Q: "Real engagement · committee จะรู้จัก 'ตรวจรับโดยมีข้อสังเกต' ไหม?"

**A:** กรรมการ veteran รู้ (เคยใช้) · กรรมการใหม่อาจไม่รู้

**PM job:** educate ก่อน meeting

แนะนำ:
1. ใน pre-acceptance walkthrough (Step 2 ของ Committee De-risking) · นำเสนอ 3-Option Frame
2. แจกเอกสารอ้างอิง ระเบียบฯ ข้อ 175 (5) ก่อนประชุม
3. ใน formal meeting · PM นำเสนอ option ที่ recommend + cite ระเบียบ

→ ไม่ใช่ "บังคับ" committee · เป็น "เสนอ option ที่ existed ตามระเบียบอยู่แล้ว"

---

## Q: "Evidence Pack 8 documents · ทำยังไงให้ทันใน 2 สัปดาห์?"

**A:** PM ต้อง work back from milestone

**Timeline · 2 wk Evidence Pack:**

```
Week 1 (T-14 to T-7)
├── Day 1-3: Compliance Traceability Matrix (from RTM + delivery evidence)
├── Day 3-5: Vendor coordinate Pen Test + UAT sign-off
├── Day 5-7: ADR docs · Risk register update

Week 2 (T-7 to T-0)
├── Day 8-10: Vendor commitment letter (negotiate · sign)
├── Day 10-12: Bid Response delta · Pre-acceptance walkthrough
├── Day 12-14: Compile Evidence Pack · review · distribute
```

**Critical:** ส่ง Evidence Pack ให้กรรมการ **1 สัปดาห์ล่วงหน้า** · ห้ามส่งวันประชุม

---

## Q: "Committee #4 (Legal) ขอ cite ระเบียบทุกข้อ · เยอะมาก"

**A:** ขั้นต่ำ · ต้อง cite 3 ข้อ:

1. **พรบ.จัดซื้อ 2560 ม.120** — ตระหนักความรับผิด
2. **พรบ.จัดซื้อ 2560 ม.121** — invoke การคุ้มครอง (เราทำสุจริต · ตามอำนาจ · ตามระเบียบ)
3. **ระเบียบฯ ข้อ 175 (5)** — Option B authority

ถ้าต้องการ extra reassurance:
- **PDPA 2562** ถ้าเกี่ยวข้องข้อมูลส่วนบุคคล
- **พรบ.คอมพิวเตอร์ 2550** ถ้าเกี่ยวข้องระบบ IT
- **พรบ.การรักษาความมั่นคงปลอดภัยไซเบอร์ 2562** ถ้าเกี่ยวข้อง security

→ ใส่ใน MOM citation paragraph · ครบใน 1 paragraph

---

## Q: "ถ้า vendor ไม่ commit remediation timeline · ทำยังไง?"

**A:** Negotiate ก่อน meeting · ห้ามให้ vendor หา option ในห้องประชุม

**Pre-meeting negotiation:**

1. Send vendor: "เรามี 5 open items · เพื่อ Phase 4 acceptance · vendor ต้อง commit remediation timeline + penalty ถ้าไม่ทำตาม"
2. Vendor counter: timeline + acceptable conditions
3. PM finalize: เซ็น commitment letter ก่อน meeting
4. Meeting: present commit letter as part of Evidence Pack

ถ้า vendor ปฏิเสธทุก commit · = signal **Option C (reject)** · ไม่ใช่ Option B

---

## Q: "5 open items ของ SLIS · เลือก B ถูกไหม?"

**A:** ถูก · เพราะ:

- O-001 (5 UAT fail · mobile UI edge) = Severity 3 · minor · vendor commit fix
- O-002 (1 PenTest Medium) = remediation plan exist
- O-003 (cross-library slow) = performance tuning · vendor commit
- O-004 (0.3% data migration mismatch) = legacy data quality (not vendor fault)
- O-005 (2/30 training fail) = vendor commit retrain 1 week

ไม่มี item ไหนที่ severely blocking · vendor commit ทุกข้อ → **B is correct**

ถ้าเปลี่ยน scenario:
- O-001 เป็น Severity 1 (system unusable) · 50 UAT fail → **C** (reject)
- O-002 = 5 Critical PenTest findings open → **C**

---

## Q: "Committee เลื่อนพิจารณา 2 สัปดาห์ · ทำไงต่อ?"

**A:** Normal · ท่าน F. (Chair · fear สูง) อาจขอเลื่อนแม้ Evidence Pack ดี

**PM action:**
1. ยอมรับการเลื่อน (ห้ามขัดแย้ง)
2. ขอ specific concerns ที่ทำให้ delay
3. ใช้ 2 สัปดาห์ที่ได้ · address concerns ที่ระบุ
4. Re-schedule meeting · present + signed Evidence Pack v2

**Note:** การเลื่อนครั้งแรก = OK · ครั้งที่ 2-3 = signal ว่า PM ทำไม่ดี · escalate ไป Tier 1 stakeholder

---

## Q: "ผม Global PM · ไม่กล้า lead กรรมการไทย · ทำไงดี?"

**A:** Pair กับ local co-PM Thai สำหรับ Phase 4

**Distribution:**
- **Local co-PM:** lead meeting ใน Thai · cite ระเบียบ · handle political dynamic
- **Global PM (คุณ):** background prep · Evidence Pack quality · technical defense

หลัง 2-3 acceptance meetings · Global PM จะ pick up flow + ภาษา

→ Framework กล่าวว่า ~8% cultural gap = ต้องใช้คน · เรื่องนี้คือตัวอย่าง

---

## Q: "ข้อสังเกต ของผม Claude draft มาดู vague · จะ specific ยังไง?"

**A:** ใช้ pattern **"Item + Timeline + Consequence"**

❌ "Vendor จะแก้ UI edge cases" (vague)

✅ "Vendor commit fix 5 mobile UI edge cases ภายใน Sprint 15 (กำหนดเสร็จ 2 สัปดาห์หลังตรวจรับ) · ส่ง fixed build + UAT re-test report เป็น evidence · หากไม่ผ่าน · retain 5% ของ M4 payment จนกว่าจะแก้"

**Pattern:**
- **Item:** what + how much
- **Timeline:** specific date or X-day after acceptance
- **Consequence:** payment retention · penalty trigger · escalation

→ Vendor อ่านแล้วเข้าใจตรงกัน · committee อ่านแล้วเห็น remediation path ชัด

---

## ยังติด?

```
/start-onboarding stuck <ปัญหา>
```
