<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# Mock Workshop Artifacts · Course v1.3.0

> **Purpose:** Reference artifacts ที่ learner ใช้เปรียบเทียบ output ของตัวเองตอนทำ ACTION ใน Lessons 1-4
> **Source engagement:** Project SLIS (synthetic · 220 ห้องสมุด · 80 ลบ. · 18 เดือน)
> **Status:** Read-only · ห้าม redistribute เป็น case study แยก
> **License scope:** Open Core (Apache 2.0) สำหรับ structure · `_case-study/` original ของพ่อ Commercial scope

---

## 📁 Files in this folder

| File | Refer in | Purpose |
|---|---|---|
| `mock-RTM-snippet.yaml` | L1 ACTION 1 | Target output ของ Phase 1.1.3 Requirement Tokenization · 10 REQs จาก SLIS · พร้อม attribute 4 ตัว |
| `mock-ADR-0001-database-choice.md` | L2 ACTION 1 | ADR template · Michael Nygard pattern · ตัวอย่าง decision เลือก PostgreSQL vs Oracle |
| `mock-bid-response-layers.yaml` | L1 ACTION 1-2 | Output ของ Phase 1.1.2.5 Deliverable Reconciliation · 5 clauses · 3 layers (TOR / bidder-ack / bidder-response) พร้อม delta |
| `mock-evidence-pack-checklist.md` | L4 ACTION 2 | Evidence Pack 8 docs · SLIS scenario · fear mapping ของ committee 5 ท่าน |

---

## 🎯 How to use

### As reference (default)

อ่านดู structure แล้วเทียบกับ output ที่ AI ของคุณ generate ตอนทำ ACTION · ใช้เป็น "target ออกมาประมาณนี้" · ไม่ใช่ template ที่ copy-paste

### As portfolio starter (advanced)

หลังจบ course · clone artifact เก็บใน `_engagement/_input/` ของ engagement ตัวเอง · sanitize ให้ตรงกับโครงการจริง · ใช้เป็น starting point ของ Phase 1 deliverables

> ⚠️ **Do not redistribute** — Artifacts เหล่านี้อยู่ภายใต้ scope ของ Onboarding Course · เป็น teaching layer · ห้าม copy ไปทำ case study competing course

---

## 🆘 Stuck?

ถ้า output ของคุณต่างจาก mock artifact มาก · ลองดู:
- Lesson README · ACTION instruction ครบไหม
- `qa.md` ของ lesson นั้น · มี stuck point ที่ตรงไหม
- Email feedback ไป witchwasin@gmail.com (subject: "L{N} mock artifact diff")
