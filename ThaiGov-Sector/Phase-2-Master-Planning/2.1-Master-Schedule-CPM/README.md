# 2.1 Master Schedule (CPM)

> **Mission:** WBS → schedule with critical path + milestones + payment linkage

---

## 🎯 What & When

- **Trigger:** Phase 2 entry (contract signed, team formed)
- **Owner:** PM
- **Effort:** 5-10 วัน

## 📥 Inputs

- RTM (จาก Phase 1.2)
- Contract milestones + payment terms
- Team availability calendar
- Dependency on external systems (ถ้ามี)

## 📤 Outputs

- `wbs.xlsx` — Work Breakdown Structure
- `cpm-schedule.xlsx` (or MS Project) — full schedule
- `milestone-plan.md` — payment-linked milestones
- `dependency-map.md`
- `critical-path-analysis.md`

## 🤖 AI Augmentation

- WBS generator (จาก FSD + RTM)
- Duration estimator (three-point / analogous)
- Critical path analyzer
- Compression option recommender (fast-track vs crash)

## ✅ Sub-tasks (detailed)

1. **2.1.1 WBS Decomposition** — Project → phases → work packages (per [R06 WBS Reference](../../../Research/WBS-Reference.md))
2. **2.1.2 Activity Definition** — แต่ละ work package → activities (assignable)
3. **2.1.3 Dependency Mapping** — FS / SS / FF / SF + leads/lags
4. **2.1.4 Duration Estimation** — Three-point (PERT) / parametric / analogous
5. **2.1.5 Resource Loading** — assign people to activity + check leveling
6. **2.1.6 Critical Path Analysis** — CPM + float + risk on critical path
7. **2.1.7 Milestone Linkage** — link to contract payment milestone
7.5. **2.1.7.5 WBS Tech Review** 🆕 v1.4.0 — **SA-owned** formal approval gate before sign-off · 8-category infra checklist walk-through + tech-assumption coverage · per D-PCC08
8. **2.1.8 Baseline Sign-off** — schedule frozen → change control เริ่ม

## 🎯 Exit Criteria

- ทุก deliverable มี timeline + owner
- Critical path identified + risk-assessed
- Milestones aligned กับ payment
- **SA WBS Tech Review approval** (2.1.7.5) — gate before baseline sign-off (v1.4.0+)
- Baseline signed off

## ⚠️ Anti-patterns

- ❌ Skip dependency mapping — เจอ blocker ตอน execution
- ❌ Optimistic-only duration — ไม่มี contingency
- ❌ Baseline ไม่ freeze — change control ไม่ทำงาน

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
