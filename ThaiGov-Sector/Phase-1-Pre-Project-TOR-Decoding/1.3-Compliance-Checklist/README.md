# 1.3 Contract & Compliance Checklist

> **Mission:** ก่อนเซ็น — ระบุ regulation / law ทั้งหมดที่งานนี้ผูกพัน + วาง compliance plan

---

## 🎯 What & When

- **Trigger:** 1.1 + 1.2 มี structured req แล้ว
- **Owner:** PM + Legal/Compliance reviewer
- **Effort:** 2-4 วัน

## 📥 Inputs

- TOR (รวม annex + contract template)
- RTM v1.0
- Reference: [`../../Research/`](../../../Research/) — Thai law research

## 📤 Outputs

- `compliance-matrix.xlsx` — regulation × requirement
- `compliance-gap-log.md` — gap + mitigation
- `penalty-risk-assessment.md` — ค่าปรับที่ exposure
- `audit-trail-plan.md` — how to document for audit

## 🧬 Method Used

- (Primarily checklist-driven — methods optional)

## 🤖 AI Augmentation

- Regulation cross-check (RAG over พรบ./ระเบียบ corpus)
- Compliance gap detector
- Audit trail template generator

## ✅ Sub-tasks (detailed)

1. **1.3.1 Regulatory Inventory** — list ทุกกฎหมาย/ระเบียบที่ applicable (พรบ.จัดซื้อ, PDPA, ITA, สารบรรณ, มติ ครม.)
2. **1.3.2 Requirement × Regulation Matrix** — แต่ละ req กระทบ regulation ไหน
3. **1.3.3 Penalty Analysis** — ค่าปรับใน TOR + กฎหมาย → financial exposure
4. **1.3.4 PDPA Data Mapping** — data ที่จะ touch → consent / cross-border / retention plan
5. **1.3.5 ITA Requirements** — transparency / integrity touchpoints
6. **1.3.6 Audit Trail Design** — ระบุว่าทุก decision จะ document ที่ไหน format อะไร
7. **1.3.7 Compliance Gap Log** — gap + mitigation owner + due date
8. **1.3.8 Sign-off Package** — เอกสารชุดสำหรับ legal/compliance approve

## 🎯 Exit Criteria

- Compliance matrix ครบ
- ทุก gap มี mitigation owner
- Penalty exposure < acceptable threshold (หรือ priced into bid)
- Audit trail plan signed off

## ⚠️ Anti-patterns

- ❌ Treat compliance as paperwork — จริงๆมี penalty/criminal liability
- ❌ Outsource compliance ไป vendor ทั้งหมด — PM ต้องเข้าใจ
- ❌ Skip penalty analysis — เจอตอน execution = late

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
