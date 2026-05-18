# Lesson 2 · Phase 2 — Master Planning

> **เกี่ยวกับชื่อ folder:** ยังใช้ชื่อเดิม `Lesson-2-TOR-Decode/` เพื่อกัน reference เก่าค้าง · เนื้อหาเปลี่ยนเป็น Phase 2 Master Planning ตั้งแต่ v1.2.0 ครับ

> **เวลา:** 30 นาที (อ่าน + hands-on + checkpoint)
> **จะได้อะไร:** เดิน Phase 2 ของ SLIS ครบ · เห็น input → action → output ของทุก sub-task รวม **2 SA Track sub-tasks ใหม่** (2.1.7.5 + 2.2.8.5)
> **ต้องผ่านอะไรมาก่อน:** Lesson 1 (Phase 1) เรียบร้อย · มี RTM v1.0 + tech-assumptions + boundary matrix อยู่ในมือ
> **Hands-on level:** เดิน WBS Infrastructure Checklist walk-through 1 ครั้ง

---

## 🎬 ตอนนี้เรื่องดำเนินมาถึงไหน · Phase 1 → Phase 2 transition

Phase 1 จบไปแล้ว ตอนนี้คุณมีของในมือ:

- ✅ `RTM.yaml` v1.0 (REQ 156 ตัว baseline แล้ว)
- ✅ `compliance-checklist.yaml` (94 ข้อ)
- ✅ `boundary-matrix.md` (scope locked)
- ✅ `stakeholders.yaml` (map ไว้ 22 คน)
- ✅ `tech-assumptions.yaml` (SA สกัดไว้ พร้อมป้อนเข้า Phase 2)
- ✅ Tech Lead Interface Boundary #1 เซ็นแล้ว (PM + SA handoff)

**วันนี้คือ Day 14+ ครับ · Phase 2 เริ่ม** ภารกิจของ phase นี้คือ — WBS, Schedule, FSD, System Design, ADRs, Resource Plan ให้เสร็จภายใน 4-6 สัปดาห์ ก่อน vendor จะเข้า build phase

Output ของ Phase 2 จะกลายเป็นทุกอย่างที่ vendor commit ต่อ ที่ customer ใช้ตรวจรับ และที่ Phase 3 จะ build ออกมาครับ ฉะนั้นถ้า phase นี้พลาด phase หลังพังหมด

---

## 🗺 แผนที่ Phase 2 · 3 Components × ~24 sub-tasks

```
Phase 2 (Master Planning · 4-6 weeks)
│
├── 2.1 Master Schedule CPM (10 day · 9 sub-tasks)
│   ├── 2.1.1 WBS Decomposition (REQ → Work Package)
│   ├── 2.1.2 Activity Definition
│   ├── 2.1.3 Dependency Mapping
│   ├── 2.1.4 Duration Estimation (Three-point/PERT)
│   ├── 2.1.5 Resource Loading
│   ├── 2.1.6 Critical Path Analysis
│   ├── 2.1.7 Milestone Linkage (contract payment)
│   ├── 2.1.7.5 WBS Tech Review            🆕 v1.4.0 (SA approval gate)
│   └── 2.1.8 Baseline Sign-off
│
├── 2.2 FSD/SOW (15 day · 9 sub-tasks)
│   ├── 2.2.1 FSD Outline
│   ├── 2.2.2 Functional Section Drafting
│   ├── 2.2.3 Non-Functional Spec
│   ├── 2.2.4 Integration Spec
│   ├── 2.2.5 Data Spec
│   ├── 2.2.6 SOW Deliverable List
│   ├── 2.2.7 Acceptance Criteria (per REQ · measurable)
│   ├── 2.2.8 Review Cycle (internal + customer)
│   └── 2.2.8.5 System Design + ADR        🆕 v1.4.0 (SA-owned)
│
└── 2.3 Resource Plan (~5 day)
    └── Team · skill matrix · onboarding · contractor mgmt
```

**Deliverable ตอนปิด Phase 2:** WBS baseline, CPM schedule, FSD + SOW, System Design + ADRs, acceptance criteria, resource plan, phase-2-exit-signoff

---

> 🚀 **Accelerated path:** ถ้าเคย run CPM + WBS หลายโครงการแล้ว · skim 2.1.1-2.1.7 (standard CPM) · focus ที่ **2.1.7.5 WBS Tech Review** + **2.2.8.5 System Design + ADR** ซึ่งเป็น SA Track ใหม่ v1.4.0 ที่อาจไม่เคยเจอ

## 📋 2.1 Master Schedule CPM · Day 14-23 (10 วัน)

<details>
<summary>📌 2.1.1 → 2.1.7 standard CPM sub-tasks</summary>

| Field | Detail |
|---|---|
| **Action** | แตก WBS, define activity, map dependency, estimate duration, load resource, run CPM, link milestone |
| **Tool** | ขั้นตอน 2.1.1-2.1.7 ที่มีอยู่แล้ว + AI prompt ช่วย |
| **Input** | RTM v1.0 + tech-assumptions + boundary matrix (output ของ Phase 1) |
| **Output** | `wbs.xlsx`, `cpm-schedule.xlsx` (หรือ MS Project), `dependency-map.md`, `critical-path-analysis.md`, `milestone-plan.md` |
| **Owner** | PM + Tech Lead (advise) |
| **Pass to** | 2.1.7.5 SA Tech Review (gate) |
| **Why** | CPM เป็น discipline ทั่วไป แต่ของ Thai gov จะมี payment milestone linkage ตามสัญญาเพิ่มเข้ามาด้วย |
</details>

<details>
<summary>🆕 2.1.7.5 WBS Tech Review · SA Approval Gate (v1.4.0)</summary>

| Field | Detail |
|---|---|
| **Action** | **SA + Tech Lead joint review** WBS baseline เทียบกับ tech-assumptions + checklist 8 หมวด — ห้าม skip ในงานที่ tech-aware |
| **Tool** | `_shared/checklists/wbs-infrastructure-checklist.md` (8 หมวด, 49 Q) + AI prompt `12-wbs-tech-review` |
| **Input** | WBS draft (จาก 2.1.1-2.1.7) + tech-assumptions.yaml + RTM |
| **Output** | `wbs-tech-review-signoff.md` + `wbs-tech-review-gaps.yaml` (verdict: ready_to_signoff / needs_revision / reject) |
| **Owner** | **SA (System Analyst) — เป็นคน formal approve** · PM facilitate, TL contribute |
| **Pass to** | 2.1.8 Baseline Sign-off (gated) · ผ่าน **Tech Lead Interface Boundary #2** (method 10) |
| **Why** | แก้ root cause ของ "PM แตก WBS แล้วลืม infra task" · 8 หมวดคือ Compute, Data, Integration, Security, Performance, CI/CD, Observability, Compliance · ช่วยกัน Sprint 3 stall เพราะ env/integration ไม่พร้อม |

> 🛠 **ACTION 1 · Hands-on** ของ Lesson นี้ = เดิน WBS infra checklist บน SLIS (ดู section ล่าง)
</details>

<details>
<summary>📌 2.1.8 Baseline Sign-off</summary>

| Field | Detail |
|---|---|
| **Action** | Freeze schedule, เริ่ม change control, แล้วให้ PM + Tech Lead + Customer rep เซ็น |
| **Input** | WBS ที่ SA approve แล้ว (จาก 2.1.7.5) + dependency + CPM analysis |
| **Output** | `phase-2-baseline-signoff.md` พร้อม schedule ที่ frozen แล้ว |
| **Owner** | PM (กับ SA + TL + Customer ร่วมเซ็น) |
| **Pass to** | งาน FSD ของ 2.2 เริ่ม (ทำ parallel ได้) |
| **Why** | ถ้าไม่ freeze · change control จะไม่ทำงาน แล้ว scope creep กับ budget overrun จะตามมาทันที |
</details>

---

## 📋 2.2 FSD/SOW · Day 18-32 (15 วัน · parallel กับช่วงท้ายของ 2.1)

<details>
<summary>📌 2.2.1 → 2.2.6 FSD + SOW core (6 sub-tasks)</summary>

| Field | Detail |
|---|---|
| **Action** | Outline FSD, draft functional + NFR + integration + data section, แล้ว compile SOW deliverable list |
| **Tool** | Template + AI ช่วย drafting จาก RTM REQ → spec |
| **Input** | RTM v1.0 + tech-assumptions + integration spec จาก Phase 1 |
| **Output** | `fsd.docx` (functional + NFR + integration + data) + `sow.docx` (deliverable list) |
| **Owner** | PM + Tech Lead + BA |
| **Pass to** | 2.2.7 Acceptance Criteria + 2.2.8 Review Cycle |
| **Why** | FSD บอกว่าสร้างอะไร · SOW บอกว่า deliverable list ในสัญญามีอะไรบ้าง · เป็น scope ที่ audit-defensible |
</details>

<details>
<summary>📌 2.2.7 Acceptance Criteria — ต้อง measurable</summary>

| Field | Detail |
|---|---|
| **Action** | ทุก deliverable ต้องมี objective + measurable acceptance criteria — ห้ามใช้คำอย่าง "ดี" "สวย" "ใช้ง่าย" |
| **Input** | SOW deliverable list + RTM |
| **Output** | `acceptance-criteria.xlsx` |
| **Owner** | PM + BA |
| **Pass to** | Phase 4 UAT script (linked กับ RTM) |
| **Why** | ตอน Phase 4 committee defense เราจะอ้างได้ว่า "criteria ตามที่ระบุใน acceptance-criteria.xlsx v1.0 ที่ signed แล้ว" ช่วยกัน subjective acceptance |
</details>

<details>
<summary>📌 2.2.8 Review Cycle — internal + customer</summary>

| Field | Detail |
|---|---|
| **Action** | Review FSD ภายในก่อน → ส่งให้ customer review → sign-off |
| **Tool** | Walkthrough Approval method แบบ formal + time-boxed |
| **Input** | FSD draft |
| **Output** | `fsd-reviewed-signed.md` |
| **Owner** | PM facilitate — Customer + Tech Lead เป็นคนเซ็น |
| **Pass to** | 2.2.8.5 System Design + ADR |
| **Why** | Sign-off กับ customer ก่อนเข้า build · catch gap ใน FSD ก่อน Phase 3 จะถูกกว่าแก้ตอน build เยอะ |
</details>

<details>
<summary>🆕 2.2.8.5 System Design + ADR · SA-owned (v1.4.0)</summary>

| Field | Detail |
|---|---|
| **Action** | **SA** สังเคราะห์ FSD + tech-assumptions + NFR + integration spec ออกมาเป็น: component diagram, sequence diagram 5-8 อัน, deployment diagram, **ADR set (~12-25 records)**, coverage matrix |
| **Tool** | AI prompt `13-system-design-adr` + template `_shared/templates/system-design.md.tmpl` + `adr-template.md.tmpl` |
| **Input** | FSD baseline + tech-assumptions + RTM + WBS ที่ approve แล้ว + integration/data/NFR spec |
| **Output** | `system-design.md` + `adr/ADR-0001-*.md` ... `ADR-NNNN-*.md` + diagram (PlantUML) + coverage matrix |
| **Owner** | **SA (System Analyst) — เป็น owner** · Tech Lead เข้า joint review · PM facilitate sign-off |
| **Pass to** | **Phase 2 exit (gated)**, **Tech Lead Interface Boundary #3**, และ Phase 3 detailed design |
| **Why** | มี 2 เหตุผลครับ — (1) ถ้า dev สร้างจาก FSD ตรงๆ จะเกิด architectural drift · System Design เลยต้องแยกชั้นออกมา · (2) ทุก architectural decision ต้องมี ADR กัน case "หลายเดือนผ่านไปจำไม่ได้ทำไมเลือก X" — เป็น audit-defensible + onboarding-friendly ด้วย |
</details>

---

## 📋 2.3 Resource Plan · Day 24-28 (~5 วัน · parallel)

<details>
<summary>📌 2.3 Resource Plan</summary>

| Field | Detail |
|---|---|
| **Action** | กำหนด team composition, skill matrix, onboarding plan, contractor management, และ RACI matrix |
| **Tool** | RACI table (v1.4.0 อยู่ใน GLOSSARY § Roles & Personas) |
| **Input** | WBS resource demand (จาก 2.1.5) + stakeholders.yaml + ADR resource implications |
| **Output** | `resource-plan.xlsx` + `raci-matrix.xlsx` |
| **Owner** | PM + Tech Lead + HR (contractor) |
| **Pass to** | Phase 3 team kickoff |
| **Why** | กัน Sprint 1 stall เพราะ skill gap หรือ contractor มี lead time ที่ไม่รู้ |
</details>

---

## 🚪 Phase 2 Exit · Day 28-32

| Field | Detail |
|---|---|
| **Action** | รัน `_shared/checklists/phase-2-exit.md` แล้ว sign exit decision |
| **Tool** | `/wws phase-exit` skill |
| **Input** | deliverable ทั้งหมดจาก 2.1 + 2.2 + 2.3 |
| **Output** | `phase-2-exit-signoff.md` signed |
| **Owner** | PM + Tech Lead + Customer rep |
| **Pass to** | **Trigger Phase 3 Execution & Unblocking** (Lesson 3) |

> 🤝 **Tech Lead Interface Boundary #3** (method 10, v1.3.2): PM + SA + TL + vendor lead นั่งคุยกัน 60-90 นาที แล้วใช้ sign-off form สำหรับ "FSD + ADR handoff" — vendor build จะเริ่มหลังจากนี้

---

## 🏗 Hands-on (10 นาที)

> 📁 **Mock artifact reference** (v1.3.0+): หลังจบ ACTION 1 · ดู [`../_assets/mock-artifacts/mock-ADR-0001-database-choice.md`](../_assets/mock-artifacts/mock-ADR-0001-database-choice.md) เพื่อเห็น ADR ตัวอย่างที่ใช้ Michael Nygard pattern เต็มรูปแบบ (context · decision · alternatives · consequences · compliance check)

### ACTION 1 · เดิน WBS Infrastructure Checklist

เปิด `_shared/checklists/wbs-infrastructure-checklist.md` แล้วเลือก 1 หมวด (แนะนำ **Integration**) มาลอง check coverage ของ SLIS WBS ดู:

```bash
# Window 2 (workshop window)
open ThaiGov-Sector/_shared/checklists/wbs-infrastructure-checklist.md
```

**คำถามในหมวด Integration (6 ข้อ):**

1. ระบบภายนอกที่ต้อง integrate — list ครบหรือยัง? (SLIS = ThaID + e-GP + กรมบัญชีกลาง · ครบไหม?)
2. แต่ละ integration เป็น sync, async, หรือ batch?
3. Authentication protocol คืออะไร? (OAuth, mTLS, API key)
4. ถ้า partner ฝั่งโน้น down · ระบบจัดการยังไง?
5. Integration testing strategy คืออะไร? · sandbox?
6. ต้องมี API Gateway / ESB ไหม?

**STOP — ลองตอบในใจตาม context ของ SLIS** (engagement-brief + tech-assumptions จาก Lesson 1)

<details>
<summary>📋 เฉลย (SLIS Integration walk-through)</summary>

**Q1: External systems**

- ✅ ThaID (citizen auth)
- ✅ e-GP (procurement integration)
- ✅ กรมบัญชีกลาง (payment data)
- 🟡 อาจมีเพิ่มอีก: National Library catalog API · open data initiative

**Q2: Sync/async**

- ThaID = sync (login real-time)
- e-GP = async batch (reconcile รายวัน)
- กรมบัญชีกลาง = async (accounting feed รายเดือน)

**Q3: Auth**

- ThaID = OAuth 2.0 (DGA spec v2)
- e-GP + กรมบัญชีกลาง = mTLS + service token

**Q4: Failure handling**

- ⚠️ TOR ไม่ระบุ failure mode → ต้อง raise ใน 1.1.7 clarification · ต้องให้ vendor commit

**Q5: Integration testing**

- ⚠️ Sandbox access ต้องขอ DGA + กรมบัญชีกลาง · lead time 2-4 สัปดาห์ · เลยต้องเป็น **Day 1 task ของ Phase 3**

**Q6: API Gateway**

- 🟡 TOR ไม่บังคับ · vendor proposal มัก include เอง · review ADR-XXXX

**Gap ที่เจอ:**

- 🔴 **Integration testing sandbox = blocker** ถ้า Sprint 1 ของ Phase 3 ต้อง call ThaID · ต้องตั้งเป็น Day 1 task · เพราะ lead time 4 สัปดาห์
- 🔴 **Failure mode หายไป** = vendor + customer ยังไม่ commit · เสี่ยง incident หลัง go-live

→ **SA verdict:** needs_revision · sprint plan ของ Phase 3 ต้องเพิ่ม "sandbox access day 1 task"

</details>

→ นี่คือจังหวะที่ 2.1.7.5 WBS Tech Review catch gap ก่อน Sprint 1 จะเริ่มครับ — ถ้าไม่ทำ gate นี้ ของพวกนี้จะโผล่มาตอน Sprint 3 ที่แก้ยากแล้ว

### ACTION 2 · ระบุ output ของ Phase 2 ที่ Phase 4 จะใช้

จาก artifact ~15 ตัวที่ Phase 2 produce · ลองระบุ 3 ตัวที่ Phase 4 acceptance committee ต้องใช้

<details>
<summary>📋 เฉลย</summary>

**3 artifact จาก Phase 2 → Phase 4:**

1. **`acceptance-criteria.xlsx`** (2.2.7) → ใช้ใน Phase 4 UAT script · committee defense ("criteria ตรงตามที่ signed ใน Phase 2")
2. **`adr/` set** (2.2.8.5) → Phase 4 Evidence Pack doc #4 (Architecture Decision Record · ใช้ justify "เลือก X เพราะ Y" ถ้า vendor deviate)
3. **`system-design.md`** (2.2.8.5) → Phase 4 acceptance · "ระบบที่ deploy ตรงกับ design baseline ที่ approve แล้ว"

→ Phase 2 คือ phase ที่วาง foundation ให้ acceptance argument ของ Phase 4 ครับ — ของพวกนี้ Phase 4 จะหยิบมาใช้ตรงๆ

</details>

---

## ✅ Checkpoint (5 นาที)

ตรวจ 5 ข้อใน [`checkpoint.md`](checkpoint.md) ก่อนไป Lesson 3 ครับ

---

## 📍 ก้าวต่อไป · Lesson 3 — Phase 3 Execution & Unblocking

```
Start Lesson 3
```

หรือเปิด [`../Lesson-3-Methods-Selection/README.md`](../Lesson-3-Methods-Selection/README.md) ตรงๆ ก็ได้

**ที่จะได้ใน Lesson 3:**

- จะเดิน Phase 3 ใน 3 ส่วน — 3.1 Parallel Dev (รวม 🆕 **3.1.1.5 Detailed Design Review** ที่เป็น SA+TL joint gate), 3.2 Walkthrough Approval, และ 3.3 Hardware Site Audit
- คุณจะได้ฝึก match method เข้ากับ scenario แล้วเลือก method ที่เหมาะกับสถานการณ์

---

## 🆘 ติดตรงไหน?

```
/start-onboarding stuck <สิ่งที่ติด>
```

หรือเปิด [`qa.md`](qa.md) ก่อนก็ได้ครับ
