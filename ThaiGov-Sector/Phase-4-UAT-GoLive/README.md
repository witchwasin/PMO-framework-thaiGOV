# Phase 4 — UAT & Go-Live Readiness

> **Mission:** Customer-side validation + production cutover prep — งานสูง risk, ตัดสิน success/failure
> **Mapped to R03:** Phases 12-14 (UAT + Cutover + Go-Live)
> **AI Augmentation:** 🔀 Mixed — UAT generation (AI) + readiness audit (Human + AI)
> **📊 Visual flow:** [`../_shared/diagrams/phase-4-swimlane.puml`](../_shared/diagrams/phase-4-swimlane.puml) (User Proxy Visitor persona · render via Lark Docs per `swimlane` skill)
> **📥📤 IO reference:** [`../IO-REFERENCE.md#-phase-4`](../IO-REFERENCE.md)

---

## 📥 Input → Output (quick)

```
INPUT:  RTM + Acceptance criteria + PenTest scope + Bidder security commitments
   │
   ├─ 4.1 Data Migration (8 sub-tasks) ──► migration scripts · post-migration validation
   ├─ 4.2 Security & PenTest (8 sub-tasks) ──► PenTest report · multi-clearance gate · final sign-off
   └─ 4.3 UAT Script & RTM (8 sub-tasks) ──► UAT scripts · test execution · defect cycle · sign-off
   │
OUTPUT: Go-Live sign-off + accepted production system → Phase 5 hypercare entry
```

## 📊 Maturity Gantt (Phase 4 · 24 sub-tasks)

```
4.1 Data Migration              █░░░░░░░  1/8 ✅  (4.1.1 + v0.7.0 Greenfield mode)
4.2 Security & PenTest Sign-off ██░░░░░░  2/8 ✅  (4.2.2 vendor commitment + 4.2.8 multi-clearance)
4.3 UAT Script & RTM            ░░░░░░░░  0/8 📝
─────────────────────────────────────────────────
                               3/24 ✅ battle-tested · 21/24 📝 documented · 0 gaps
```

---

## 🎯 Phase Goal

จบเฟสนี้ → ระบบ **production ready** + customer signed off UAT + ระบบ live + hypercare เริ่ม

---

## 📥 Phase Entry Criteria

- Phase 3 complete (build done, internal test passed)
- No Sev-1/2 defect outstanding
- Production environment ready

## 📤 Phase Exit Criteria

- UAT signed off
- Migration complete
- Security/PenTest passed
- Production cutover complete
- Hypercare started (Phase 5)

---

## 🧩 Components (3)

| # | Component | AI Augmentation | Source from R05 |
|---|---|---|---|
| 4.1 | [Master Data Migration Kit](4.1-Master-Data-Migration/) | 🤖 Migration validator | ✅ |
| 4.2 | [Security & PenTest Sign-Off](4.2-Security-PenTest-SignOff/) | 🤖 Vulnerability triage | ✅ |
| 4.3 | [UAT Script Mapped to RTM](4.3-UAT-Script-RTM/) | 🤖🤖 UAT script generator (from RTM) | ✅ |

---

## 🤖 AI Strategy

- UAT script — auto-generate จาก RTM + FSD
- Defect classifier
- Migration data quality checker
- Security finding triage (severity × exploitability)

---

## 🔗 Related

- Customer success = Phase 4 success — Phase 4 ผิดพลาด = pay big penalty (gov contract)
- [`../Research/Quality-Risk-Reference.md`](../../Research/Quality-Risk-Reference.md) — risk management for go-live

## 🚧 Status

**Framework: v0.5.0 (polish-complete · 2026-05-17)** · Phase content first detailed at v0.2.0 (3 components · sub-tasks) · Swimlane diagram v0.4.0
