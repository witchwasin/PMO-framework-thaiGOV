# Lesson 2 · Phase 2 Master Planning — Checkpoint

> ✅ ตอบ 5 ข้อก่อนไป Lesson 3
> (Directory `Lesson-2-TOR-Decode/` · content = Phase 2 per v1.2.0)

---

## ☑ Q1 · Phase 2 Components

Phase 2 มีกี่ components? · ระบุ 2 sub-tasks ใหม่ใน v1.4.0 SA Track:

<details><summary>เฉลย</summary>

**3 components:**
1. **2.1 Master Schedule CPM** (9 sub-tasks)
2. **2.2 FSD/SOW** (9 sub-tasks)
3. **2.3 Resource Plan**

**2 SA Track sub-tasks ใหม่ v1.4.0:**
- **2.1.7.5 WBS Tech Review** (SA approval gate · ก่อน 2.1.8 Baseline Sign-off)
- **2.2.8.5 System Design + ADR** (SA-owned · ก่อน Phase 2 exit)

</details>

---

## ☑ Q2 · WBS Tech Review

ทำไมต้องมี 2.1.7.5 WBS Tech Review · ก่อน 2.1.8 sign?

<details><summary>เฉลย</summary>

**Root cause fix:** PM แตก WBS ลืม infra task (CI/CD · observability · DR · integration sandbox)

**SA + Tech Lead joint review:**
- 8-category infra checklist (Compute · Data · Integration · Security · Performance · CI/CD · Observability · Compliance · 49 Q total)
- Cross-check tech-assumptions (จาก 1.1.5.5) → WBS coverage
- Verdict: ready_to_signoff / needs_revision / reject

**Cannot skip for tech-aware engagements** (Medium+ tier per 1.1.9 Tech Scale Scan)

**Without this gate:** Phase 3 sprint 1 stall เพราะ env/integration ไม่พร้อม · re-baseline cost

</details>

---

## ☑ Q3 · ADR purpose

ADR (Architecture Decision Record) คืออะไร · ทำไมต้องมีใน Phase 2.2.8.5?

<details><summary>เฉลย</summary>

**ADR = formal artifact** ของทุก architectural decision · ใช้ Michael Nygard pattern adapted:
- **Status** (Proposed · Accepted · Superseded · Deprecated)
- **Context** (forces · constraints · stake)
- **Decision** (what was decided)
- **Alternatives** (≥ 2 real options · pros/cons/rejected_because)
- **Consequences** (positive · negative · mitigation)
- **Compliance check** (TOR · PDPA · NFR traceability)

**ทำไม:**
- "หลายเดือนผ่านไปจำไม่ได้ทำไมเลือก X" → ADR ป้องกัน
- Onboarding-friendly · new team member อ่าน ADR เข้าใจ "why"
- Audit-defensible · cite ADR ตอน committee question scope

**Typical engagement:** 12-25 ADRs (medium) · 25-50 (large) · SLIS ประมาณ ~20

</details>

---

## ☑ Q4 · System Design package

System Design ที่ 2.2.8.5 produce ประกอบด้วย 5 ส่วน · list ออกมา:

<details><summary>เฉลย</summary>

**5 ส่วนของ System Design package:**

1. **Component diagram** (PlantUML · ~8-15 components for medium engagement)
2. **Sequence diagrams** (5-8 key flows · including error paths)
3. **Deployment diagram** (primary DC + DR + network zones + envs)
4. **ADR set** (~12-25 records · Michael Nygard pattern)
5. **Coverage matrix** (RTM REQ · tech-assumptions · integrations · NFRs)

**Output to `<engagement>/02-Planning/`:**
- `system-design.md` (synthesis · 11-section structure)
- `adr/ADR-NNNN-*.md` (per-decision file)
- `diagrams/*.puml` (PlantUML · version-controlled)

</details>

---

## ☑ Q5 · Phase 2 → Phase 4 deliverables

ระบุ 3 deliverables จาก Phase 2 ที่ Phase 4 acceptance ใช้:

<details><summary>เฉลย</summary>

**3 deliverables Phase 2 → Phase 4:**

1. **`acceptance-criteria.xlsx`** (2.2.7) → Phase 4 UAT script · committee defense
2. **`adr/` set** (2.2.8.5) → Phase 4 Evidence Pack doc #4 (Architecture Decision Records · justify "เลือก X เพราะ Y" ตอน vendor deviate)
3. **`system-design.md`** (2.2.8.5) → Phase 4 acceptance · "deployed ตามที่ designed · ตรง approved baseline"

**+ Bonus:** `phase-2-baseline-signoff.md` (2.1.8) → contract baseline document

→ Pattern: Phase 4 docs accumulate ตั้งแต่ Phase 1 → 3 · ไม่สร้างใหม่ตอน UAT

</details>

---

## ✅ ผ่าน 5 ข้อ → Lesson 3 (Phase 3 Execution & Unblocking)

```
Start Lesson 3
```

ติด · เปิด [`qa.md`](qa.md)
