# Lesson 3 · Phase 3 Execution & Unblocking — Checkpoint

> ✅ ตอบ 5 ข้อก่อนไป Lesson 4

---

## ☑ Q1 · Phase 3 Components

Phase 3 มีกี่ components · sub-task ใหม่ใน v1.4.0 SA Track คือ?

<details><summary>เฉลย</summary>

**3 components:**
1. **3.1 Parallel Dev Workflow** (9 sub-tasks)
2. **3.2 Walkthrough Approval** (cross-phase · per milestone)
3. **3.3 Hardware Site Audit** (ถ้ามี HW)

**SA Track sub-task ใหม่ v1.4.0:**
- **3.1.1.5 Detailed Design Review** (SA + Tech Lead joint gate · ก่อน 3.1.2 Integration Point Mapping)

</details>

---

## ☑ Q2 · Detailed Design Review Verdicts

3.1.1.5 SA+TL joint gate มี 3 verdicts · ระบุ:

<details><summary>เฉลย</summary>

**3 verdicts:**
- **GO** — Sprint 1 may start as scheduled (all 5 design sub-sections pass + readiness checklist green)
- **CONDITIONAL_GO** — Sprint 1 starts but X open items tracked in RAID
- **NO_GO** — defer Sprint 1 · address blockers · re-review

**5 design sub-sections reviewed:** Class/module · Sequence diagrams · DB schema · API contracts · Build/deploy

**10-item Sprint 1 Readiness Checklist:** Dev env · repo access · cred vault · CI/CD min · sandbox access · backlog · DoD · cadence · comm · kickoff

</details>

---

## ☑ Q3 · Method to Scenario Match

R-001 (220 branches rollout coordination) ใช้ method ไหน · ทำไม?

<details><summary>เฉลย</summary>

**Time-Box Method**

**Why:**
- 220 branches × coordination = unbounded work
- Time-Box = fixed cadence per branch · variable scope (ตัด feature ถ้า test fail · fixed deadline ห้ามขยาย)
- Force-decision rhythm · ป้องกัน "perfect is enemy of good"

**Other method options:**
- Walkthrough Approval (formal sign-off per region) — slower · use สำหรับ acceptance
- Visitor Pattern (Co-Designer per branch) — too slow for 220 sites

</details>

---

## ☑ Q4 · Phase 3 → Phase 4 evidence chain

ระบุ 3 artifacts จาก Phase 3 ที่ Phase 4 ใช้:

<details><summary>เฉลย</summary>

**3 Phase 3 → Phase 4 artifacts:**

1. **`integration-test-results.xlsx`** (3.1.5) → Phase 4 UAT entry criterion (integration pass first)
2. **`defect-register.xlsx`** (3.1.6) → Phase 4 entry gate (No Sev-1/2 open)
3. **`hardware-audit-report.md`** (3.3) → Phase 4 Evidence Pack (committee defense · BoQ vs site)

**+ Bonus:**
- `mid-build-review-MOM.md` (3.1.7) → Phase 4 acceptance trail
- `walkthrough-approval-MOM.md` (3.2 each) → Phase 4 evidence chain

→ Pattern: Phase 3 sign-offs accumulate · Phase 4 ดึงมา defend

</details>

---

## ☑ Q5 · Walkthrough Approval vs Black-Box Initiative

ต่างกันยังไง · เมื่อไหร่ใช้ตัวไหน?

<details><summary>เฉลย</summary>

| Method | Pattern | When |
|---|---|---|
| **Walkthrough Approval** | Formal sign-off ceremony · 90-min time-boxed · customer + PM + TL present | Per milestone · per deliverable · sequential acceptance |
| **Black-Box Initiative** | Anti-bottleneck · sync-only sessions · escalate "decision queue too long" | When 1 person blocks decisions (e.g., ICT Director bottleneck · 2-week per decision) |

**Walkthrough = event** (scheduled · planned)
**Black-Box = operating culture** (continuous · structural anti-pattern fix)

→ Walkthrough has agenda; Black-Box has principle

</details>

---

## ✅ ผ่าน 5 ข้อ → Lesson 4 (Phase 4 UAT & Go-Live · Committee De-risking ⭐)

```
Start Lesson 4
```

ติด · เปิด [`qa.md`](qa.md)
