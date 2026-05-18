# 3.1 Parallel Development Workflow

> **Mission:** Multiple workstreams run in parallel ไม่ block กัน

---

## 🎯 What & When

- **Trigger:** Phase 2 sign-off + environment ready
- **Owner:** Tech Lead (delivery) + PM (coordination)
- **Effort:** ~60% of total project effort

## 📥 Inputs

- WBS (2.1) + CPM
- FSD (2.2)
- Resource assignment (2.3)
- Dev environment access

## 📤 Outputs

- Working software / config / deliverables per WBS
- Build artifacts + version tags
- Test results (unit + integration + SIT)
- Defect log

## ✅ Sub-tasks (detailed)

1. **3.1.1 Workstream Definition** — แต่ละ team / individual → workstream + boundary
1.5. **3.1.1.5 Detailed Design Review** 🆕 v1.4.0 — **SA + Tech Lead joint gate** before Sprint 1 start · 5-section design review + 10-item Sprint 1 readiness · per D-PCC08
2. **3.1.2 Integration Point Mapping** — เมื่อไหร่ + ที่ไหน workstream มารวมกัน
3. **3.1.3 Dev Cadence** — Sprint / weekly / continuous
4. **3.1.4 Code/Config Review Process** — peer review + Tech Lead approval
5. **3.1.5 Integration Testing** — automated + manual
6. **3.1.6 Defect Triage** — Severity × Priority + assignment
7. **3.1.7 Mid-Build Review** — formal checkpoint with customer
8. **3.1.8 Build Stabilization** — code freeze before UAT

## 🎯 Exit Criteria

- **SA + Tech Lead Detailed Design Review approval** (3.1.1.5) — gate before Sprint 1 start (v1.4.0+)
- ทุก deliverable complete + tested
- No Sev-1/2 defect open
- Documentation handover-ready

## ⚠️ Anti-patterns

- ❌ Big-bang integration — integrate late = pain
- ❌ Skip mid-build review — discover issue ตอน UAT
- ❌ No code freeze — UAT moving target

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
