# Phase 2 — Master Planning & Document Preparation

> **Mission:** หลังเซ็นสัญญา / kickoff — สร้าง plan + spec ที่ทีมเดิน execute ได้จริง
> **Mapped to R03:** Phases 7-8 (Contracting/Kickoff + Detailed Planning)
> **AI Augmentation:** 🤖🤖 High — CPM scheduler, spec drafter, resource estimator
> **📊 Visual flow:** [`../_shared/diagrams/phase-2-swimlane.puml`](../_shared/diagrams/phase-2-swimlane.puml) (Co-Designer persona · render via Lark Docs per `swimlane` skill)
> **📥📤 IO reference:** [`../IO-REFERENCE.md#-phase-2`](../IO-REFERENCE.md) (full sub-task table · maturity Gantt)

---

## 📥 Input → Output (quick)

```
INPUT:  RTM (1.2 baseline) · Stakeholder map · Signed contract
   │
   ├─ 2.1 CPM (8 sub-tasks) ──► WBS · CPM diagram · 2-milestone-per-งวด · payment trigger
   ├─ 2.2 FSD/SOW (8 sub-tasks) ──► FSD outline · functional/NFR/integration spec · SOW
   └─ 2.3 Resource Plan (8 sub-tasks) ──► skill matrix · effort estimate · assignment · onboarding
   │
OUTPUT: CPM baseline · FSD v1 · SOW · Resource plan → Phase 3 execution ready
```

## 📊 Maturity Gantt (Phase 2 · 24 sub-tasks)

```
2.1 Master Schedule CPM   █░░░░░░░  1/8 ✅  (2.1.7 milestone linkage battle-tested via FT#1+#2)
2.2 FSD/SOW Templates     ░░░░░░░░  0/8 📝
2.3 Resource Plan         ░░░░░░░░  0/8 📝
─────────────────────────────────────────────────
                         1/24 ✅ battle-tested · 23/24 📝 documented · 0 gaps
```

> **Live-mode validation gap:** Phase 2 has only audit-mode test (no live engagement yet). First live engagement will likely convert 5-8 sub-tasks from 📝 → ✅ via F-/L-/I- discipline.

---

## 🎯 Phase Goal

จบเฟสนี้ → ทีมมี **CPM schedule + FSD/SOW + Resource Plan** ที่ approve แล้ว และพร้อมเริ่ม build

---

## 📥 Phase Entry Criteria

- Phase 1 complete (TOR decoded + RTM + Compliance)
- Contract signed
- Kickoff meeting completed
- Project team formed (RACI set)

## 📤 Phase Exit Criteria

- Master schedule (CPM) approved
- FSD + SOW approved
- Resource plan + assignment locked
- Baseline frozen → Change Control เริ่มทำงาน

---

## 🧩 Components (3)

| # | Component | AI Augmentation | Source from R05 |
|---|---|---|---|
| 2.1 | [Master Schedule CPM](2.1-Master-Schedule-CPM/) | 🤖🤖 CPM input prep + Critical path AI analysis | ✅ |
| 2.2 | [FSD & SOW Templates](2.2-FSD-SOW-Templates/) | 🤖🤖 Spec drafter from RTM | ✅ |
| 2.3 | [Data-Driven Resource Plan](2.3-Resource-Plan/) | 🤖 Resource estimator | ✅ |

---

## 🤖 AI Strategy ของ Phase นี้

- ใช้ RTM (จาก Phase 1) เป็น input → AI draft FSD section
- CPM analysis — AI ระบุ critical path + suggest compression
- Resource — AI cross-check skill × availability × phase load

---

## 🔗 Related

- [`../Research/Schedule-Cost-Quality-Reference.md`](../../Research/Schedule-Cost-Quality-Reference.md) — CPM + EVM techniques
- [`../Research/WBS-Reference.md`](../../Research/WBS-Reference.md) — WBS decomposition

## 🚧 Status

**Framework: v0.5.0 (polish-complete · 2026-05-17)** · Phase content first detailed at v0.2.0 (3 components · sub-tasks) · Swimlane diagram v0.4.0
