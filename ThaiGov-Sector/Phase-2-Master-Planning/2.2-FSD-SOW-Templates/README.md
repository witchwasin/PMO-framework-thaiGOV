# 2.2 FSD & SOW Templates

> **Mission:** แปลง requirement (RTM) → spec ที่ build ได้ + spec ที่สัญญายอมรับ

---

## 🎯 What & When

- **Trigger:** RTM v1.0 frozen + WBS complete
- **Owner:** PM + Tech Lead + BA
- **Effort:** 10-20 วัน (ขึ้นกับ scope)

## 📥 Inputs

- RTM (Phase 1.2)
- WBS (2.1)
- Current system architecture
- EA / security guideline ของหน่วยงาน

## 📤 Outputs

- `fsd.docx` — Functional Specification Document
- `sow.docx` — Statement of Work (formal deliverable list)
- `tech-design-outline.md` — input to detailed design (Phase 3)
- `acceptance-criteria.xlsx` — per deliverable

## 🤖 AI Augmentation

- FSD section drafter (จาก RTM)
- SOW deliverable formatter (gov-compliant)
- Acceptance criteria generator
- Spec consistency checker (FSD vs RTM)

## ✅ Sub-tasks (detailed)

1. **2.2.1 FSD Outline** — structure ตาม TOR + gov standard
2. **2.2.1 Functional Section Drafting** — แต่ละ functional area
3. **2.2.3 Non-Functional Spec** — performance, security, scalability, usability
4. **2.2.4 Integration Spec** — interface ระหว่างระบบ
5. **2.2.5 Data Spec** — data model + migration approach (high-level)
6. **2.2.6 SOW Deliverable List** — formal list with format + delivery date
7. **2.2.7 Acceptance Criteria** — per deliverable (objective + measurable)
8. **2.2.8 Review Cycle** — internal review → customer review → sign-off
8.5. **2.2.8.5 System Design + ADR** 🆕 v1.4.0 — **SA-owned** system design package (component · sequence · deployment) + ADR set · feeds Phase 3 detailed design + Tech Lead Interface Boundary #3 · per D-PCC08

## 🎯 Exit Criteria

- FSD covers RTM 100%
- SOW deliverables match TOR + contract
- Customer signed off
- Out-of-scope explicit (ป้องกัน scope creep)
- **System Design + ADR set complete + SA + TL joint-approved** (2.2.8.5) — v1.4.0+ tech-aware engagements

## ⚠️ Anti-patterns

- ❌ FSD ที่ paraphrase TOR ไม่เพิ่ม spec — ไม่มีค่า
- ❌ Acceptance criteria เป็น subjective ("ดี / สวย / ใช้ง่าย") — ตรวจรับไม่ได้
- ❌ Sign-off แค่ PM — ต้อง Tech Lead + Customer

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
