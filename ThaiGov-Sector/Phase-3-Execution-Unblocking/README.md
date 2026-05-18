# Phase 3 — Execution & Unblocking

> **Mission:** Build จริง — parallel dev + force decisions + verify ground truth
> **Mapped to R03:** Phases 9-11 (Design + Build + Test)
> **AI Augmentation:** 👤 Human-led — signature methods dominate here
> **📊 Visual flow:** [`../_shared/diagrams/phase-3-swimlane.puml`](../_shared/diagrams/phase-3-swimlane.puml) (QA Sampling Visitor persona · render via Lark Docs per `swimlane` skill)
> **📥📤 IO reference:** [`../IO-REFERENCE.md#-phase-3`](../IO-REFERENCE.md)

---

## 📥 Input → Output (quick)

```
INPUT:  FSD + Sprint backlog + Bidder commitments (from 1.1.2 Step 2.5)
   │
   ├─ 3.1 Parallel Dev (8 sub-tasks) ──► Sprint MOMs · workstream defects · build stabilization
   ├─ 3.2 Walkthrough Approval (8 sub-tasks) ──► walkthrough sign-offs · action tracking · post-walk comms
   └─ 3.3 Hardware/Site Audit (8 sub-tasks) ──► audit findings · vendor commitment trace · discrepancy log
   │
OUTPUT: Production-ready code · accepted milestones · audit evidence → Phase 4 UAT ready
```

## 📊 Maturity Gantt (Phase 3 · 24 sub-tasks)

```
3.1 Parallel Dev Workflow      ░░░░░░░░  0/8 📝
3.2 Walkthrough Approval       ░░░░░░░░  0/8 📝  (method `_methods/Walkthrough-Approval.md` ✅)
3.3 Hardware/Site Audit        █░░░░░░░  1/8 ✅  (3.3.1 audit plan · with v0.7.0 site sampling)
─────────────────────────────────────────────────
                              1/24 ✅ battle-tested · 23/24 📝 documented · 0 gaps
```

> **Method-driven phase:** Sub-tasks documented but methods are the IP differentiator — Walkthrough Approval · Undercover Audit · Black Box · Time Box · Visitor Pattern (QA Sampling persona).

---

## 🎯 Phase Goal

จบเฟสนี้ → ระบบ **build เสร็จ + test ผ่าน** + พร้อมเข้า UAT (Phase 4)

ทำไม human-led? — Execution คือที่ที่ "signature methods" ทำงาน (Walkthrough Approval, Visitor Undercover) — AI ช่วยรอบข้างได้แต่ decision อยู่ที่คน

---

## 📥 Phase Entry Criteria

- Phase 2 complete (CPM + FSD + Resource locked)
- Environment ready (dev / staging)
- Customer governance set (steering committee + change control)

## 📤 Phase Exit Criteria

- All build deliverables complete (per WBS)
- Internal test passed (unit + integration + SIT)
- Defects triage'd และ resolve threshold (e.g., ไม่มี Severity-1 / Severity-2 ค้าง)
- พร้อม enter UAT

---

## 🧩 Components (3)

| # | Component | Method Used | Source from R05 |
|---|---|---|---|
| 3.1 | [Parallel Development Workflow](3.1-Parallel-Dev-Workflow/) | — | ✅ |
| 3.2 | [Walkthrough Approval](3.2-Walkthrough-Approval/) | Walkthrough Approval | ✅ |
| 3.3 | [Hardware & Site Audit](3.3-Hardware-Site-Audit/) | Visitor Undercover Audit | ✅ "niche" finding |

---

## 🚧 Status

**Framework: v0.5.0 (polish-complete · 2026-05-17)** · Phase content first detailed at v0.2.0 (3 components · sub-tasks) · Methods integration: Walkthrough Approval + Undercover Audit + Black Box (v0.3.4) · Swimlane diagram v0.4.0
