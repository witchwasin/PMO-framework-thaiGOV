# Lesson 3 · Phase 3 — Execution & Unblocking

> **เกี่ยวกับชื่อ folder:** ยังใช้ชื่อเดิม `Lesson-3-Methods-Selection/` เพื่อกัน reference เก่าค้าง · เนื้อหาเปลี่ยนเป็น Phase 3 Execution & Unblocking ตั้งแต่ v1.2.0 ครับ

> **เวลา:** 30 นาที (อ่าน + hands-on + checkpoint)
> **จะได้อะไร:** เดิน Phase 3 ของ SLIS ในช่วง build phase 11-16 สัปดาห์ · เห็น input → action → output ของทุก sub-task รวม **3.1.1.5 SA+TL joint gate** ใหม่
> **ต้องผ่านอะไรมาก่อน:** Lesson 2 (Phase 2) เรียบร้อย · มี WBS baseline + FSD + System Design + ADRs ในมือ
> **Hands-on level:** 🛠 Match SLIS risk → method (ปรับมาจาก L3 เดิม)

---

## 🎬 ตอนนี้เรื่องดำเนินมาถึงไหน · Phase 2 → Phase 3 transition

Phase 2 จบไปแล้ว ตอนนี้ของในมือคุณคือ:

- ✅ WBS baseline signed (พร้อม SA Tech Review approval)
- ✅ FSD/SOW ที่ customer เซ็นแล้ว
- ✅ `system-design.md` + ADRs ~20 รายการ · มี component / sequence / deployment diagram
- ✅ Acceptance criteria รายตัว per deliverable
- ✅ Resource plan + RACI
- ✅ Tech Lead Interface Boundary #3 signed (PM + SA + TL + Vendor lead)

**Day 32+ ครับ · Phase 3 เริ่ม** ภารกิจของ phase นี้คือ — vendor build, customer-side verify, unblocking ใน 11-16 สัปดาห์ (SLIS ตาม timeline อยู่ที่ ~11 เดือน) ก่อน Phase 4 UAT

Phase 3 เป็น phase ที่ยาวที่สุดของ project · เป็น phase ที่ defect ฝังตัวเยอะที่สุด · และเป็น phase ที่ vendor commit กับของจริงเริ่มห่างกันถ้าไม่ระวัง ครับ

---

## 🗺 แผนที่ Phase 3 · 3 Components × ~20 sub-tasks

```
Phase 3 (Execution & Unblocking · 11-16 weeks)
│
├── 3.1 Parallel Dev Workflow (~8-12 wk · 9 sub-tasks)
│   ├── 3.1.1 Workstream Definition (team boundary)
│   ├── 3.1.1.5 Detailed Design Review            🆕 v1.4.0 (SA+TL joint gate)
│   ├── 3.1.2 Integration Point Mapping
│   ├── 3.1.3 Dev Cadence (Sprint/Weekly/CD)
│   ├── 3.1.4 Code/Config Review Process
│   ├── 3.1.5 Integration Testing
│   ├── 3.1.6 Defect Triage (Severity × Priority)
│   ├── 3.1.7 Mid-Build Review (customer checkpoint)
│   └── 3.1.8 Build Stabilization (code freeze before UAT)
│
├── 3.2 Walkthrough Approval (cross-phase · per milestone)
│   └── 90-min time-boxed black-box sign-off cadence
│
└── 3.3 Hardware Site Audit (~1 wk · ถ้ามี HW component)
    └── On-site verify ของจริง vs BoQ commit
```

**Deliverable ตอนปิด Phase 3:** Build stabilized, defect register, integration test results, mid-build MOM, hardware audit, phase-3-exit-signoff

---

## 📋 3.1 Parallel Dev Workflow · Day 32-130 (~11 สัปดาห์สำหรับ SLIS)

<details>
<summary>📌 3.1.1 Workstream Definition — Day 32-35</summary>

| Field | Detail |
|---|---|
| **Action** | กำหนด workstream + boundary ให้แต่ละ team/individual เพื่อกันการ step on each other |
| **Tool** | RACI matrix + system-design component decomposition |
| **Input** | system-design.md + resource plan + ADRs |
| **Output** | `workstream-charter.md` รายตัวต่อ workstream (SLIS โดยปกติมี 3-5 workstream) |
| **Owner** | PM + Tech Lead |
| **Pass to** | 3.1.1.5 Detailed Design Review (gate) |
| **Why** | บอกชัดเจน "ใครทำอะไร ใครไม่ทำอะไร" กัน silo + duplicate work |
</details>

<details>
<summary>🆕 3.1.1.5 Detailed Design Review · SA + Tech Lead Joint Gate (v1.4.0)</summary>

| Field | Detail |
|---|---|
| **Action** | **SA + Tech Lead joint review** vendor detailed design (class/module, sequence, DB schema, API contract, build/deploy plan) + Sprint 1 Readiness Checklist 10 ข้อ แล้ว joint sign-off |
| **Tool** | AI prompt `14-detailed-design-review` + Walkthrough Approval method |
| **Input** | system-design.md + ADRs (จาก 2.2.8.5) + vendor detailed design package + Sprint 0 setup status |
| **Output** | `detailed-design-review-report.md` + `detailed-design-gaps.yaml` + `sa-tl-design-signoff.md` (verdict: GO / CONDITIONAL_GO / NO_GO) |
| **Owner** | **SA + Tech Lead เซ็นร่วมกัน** · PM facilitate, Sprint Master contribute |
| **Pass to** | 3.1.2 Integration Point Mapping (gated) ผ่าน **Tech Lead Interface Boundary #4** (method 10) |
| **Why** | Sprint 0 → Sprint 1 คือ boundary ที่ "build phase เริ่มจริงๆ" · gate นี้ catch ของพวก env ยังไม่พร้อม, cred ไม่มี, DB schema ยังไม่ approve · ช่วยกัน Sprint 1 idle ไป 1-2 สัปดาห์ |

> 🛠 Sprint 1 Readiness Checklist (10 ข้อ): Dev env · repo access · cred vault · CI/CD stage ขั้นต่ำ · sandbox access (ThaID/e-GP) · Sprint 1 backlog · DoD · sprint cadence · comm channels · kickoff scheduled
</details>

<details>
<summary>📌 3.1.2 Integration Point Mapping — Day 36-40</summary>

| Field | Detail |
|---|---|
| **Action** | Map ว่า workstream แต่ละอันมารวมกันเมื่อไหร่ที่ไหน แล้วเรียง sequence ของ integration test |
| **Tool** | Integration matrix (รายตัวต่อ partner ต่อ workstream) |
| **Input** | system-design integration spec + workstream charters |
| **Output** | `integration-matrix.xlsx` พร้อม sequence + dependency |
| **Owner** | Tech Lead + SA ช่วย |
| **Pass to** | 3.1.3 Dev Cadence + 3.1.5 Integration Testing |
| **Why** | ถ้าใช้ "big bang integration" จะเจ็บปวดมาก plan ละเอียดไว้ล่วงหน้าดีกว่าครับ |
</details>

<details>
<summary>📌 3.1.3 Dev Cadence — Day 40+ (ongoing)</summary>

| Field | Detail |
|---|---|
| **Action** | กำหนด cadence (sprint, weekly, หรือ continuous deployment) แล้วจัด ceremony schedule — sprint planning + daily + review + retro |
| **Input** | Sprint 1 backlog + DoD + cadence ที่ lock แล้ว |
| **Output** | Sprint Calendar + `dev-cadence.md` |
| **Owner** | PM + Sprint Master |
| **Pass to** | 3.1.4-3.1.8 ใช้ตลอด build phase |
| **Why** | Cadence consistent ทำให้ velocity predict ได้ และ catch slip ได้แต่เนิ่นๆ |
</details>

<details>
<summary>📌 3.1.4 Code/Config Review Process — ongoing</summary>

| Field | Detail |
|---|---|
| **Action** | Peer review ทุก PR · ถ้า high-impact ให้ Tech Lead approve และ check ว่าตรงกับ ADR |
| **Tool** | GitHub/GitLab PR + checklist + lint/test/security automation |
| **Input** | Code commits และ config changes |
| **Output** | `code-review-log.md` + merged code |
| **Owner** | Tech Lead + Sr Dev (peer review) |
| **Pass to** | Production deployment pipeline |
| **Why** | กัน quality regression และเป็น audit-defensible (PR history เก็บไว้หมด) |
</details>

<details>
<summary>📌 3.1.5 Integration Testing — Day 60+ (sprint-aligned)</summary>

| Field | Detail |
|---|---|
| **Action** | Test integration ทั้ง automated และ manual · ทำรายตัวต่อ partner และต่อ workstream boundary |
| **Tool** | CI/CD test suite + manual scenario |
| **Input** | Integration matrix + sandbox access + test data |
| **Output** | `integration-test-results.xlsx` ที่ระบุ pass/fail per scenario |
| **Owner** | QA Lead + Tech Lead |
| **Pass to** | 3.1.6 Defect Triage (ถ้า fail) หรือ Phase 4 UAT (ถ้า pass) |
| **Why** | Integration defect ถ้าเจอตอน UAT แพงกว่าเจอตอน sprint ประมาณ 10 เท่า · ต้อง catch ให้ทันแต่เนิ่นๆ |
</details>

<details>
<summary>📌 3.1.6 Defect Triage — ongoing</summary>

| Field | Detail |
|---|---|
| **Action** | จัด Severity × Priority, assign, ใส่ due · ประชุม triage รายสัปดาห์ |
| **Tool** | Defect tracker (Jira, GitHub Issues, ฯลฯ) + triage rubric |
| **Input** | Failed tests + bug reports + integration issues |
| **Output** | `defect-register.xlsx` ที่ track open/closed status |
| **Owner** | QA Lead + Tech Lead + PM |
| **Pass to** | Phase 4 UAT entry criterion (No Sev-1/2 open) |
| **Why** | "Defect register clean" คือ Phase 4 entry gate และเป็น audit-defensible ด้วย |
</details>

<details>
<summary>📌 3.1.7 Mid-Build Review — Day 90-100 (customer checkpoint แบบ formal)</summary>

| Field | Detail |
|---|---|
| **Action** | Formal customer review ของ progress — demo + Q&A + sign-off ใน deliverable บางส่วน |
| **Tool** | **Walkthrough Approval method** (90 นาที time-boxed) |
| **Input** | Build ที่ demo ได้ + acceptance criteria จาก Phase 2.2.7 |
| **Output** | `mid-build-review-MOM.md` ที่ signed พร้อม customer feedback ที่ capture ไว้ |
| **Owner** | PM facilitate — Customer + Tech Lead เป็นคนเซ็น |
| **Pass to** | 3.1.8 Build Stabilization (พร้อม feedback) |
| **Why** | "อย่า surprise customer ตอน Phase 4" · catch scope drift กลาง build ถูกกว่าแก้ตอน UAT แน่นอน |
</details>

<details>
<summary>📌 3.1.8 Build Stabilization — Day 110-130 (code freeze ก่อน UAT)</summary>

| Field | Detail |
|---|---|
| **Action** | Code freeze, run regression test, เตรียม documentation, แล้วเตรียม UAT environment ให้พร้อม |
| **Tool** | Release readiness checklist |
| **Input** | Output ทั้งหมดจาก sprint + defect closure |
| **Output** | `build-stabilization-signoff.md` พร้อม release candidate ที่พร้อมส่ง |
| **Owner** | Tech Lead + QA Lead + PM |
| **Pass to** | Phase 4 UAT entry |
| **Why** | UAT จะกลายเป็น moving target ถ้าไม่ freeze · committee จะ accept ไม่ได้ |
</details>

---

## 📋 3.2 Walkthrough Approval (cross-phase · per milestone)

ส่วนนี้ไม่ใช่ sub-task ที่ทำครั้งเดียวจบ แต่เป็น cadence ที่ใช้ทุก milestone ใน Phase 3 และ Phase 4 ครับ

<details>
<summary>📌 3.2 Walkthrough Approval Method</summary>

| Field | Detail |
|---|---|
| **Action** | พิธี sign-off 90 นาทีแบบ formal โดยใช้ black-box framing · customer + PM + Tech Lead เข้าร่วม |
| **Tool** | `_methods/Walkthrough-Approval.md` (formal cadence) |
| **Input** | Deliverable + acceptance criteria + เตรียม demo |
| **Output** | `walkthrough-approval-MOM.md` ทุกรอบ + signed sign-off form |
| **Owner** | PM facilitate — Customer + Tech Lead เป็นคนเซ็น |
| **Pass to** | Deliverable / milestone ถัดไป |
| **Why** | Framing แบบ "black box" ทำให้ไม่ต้อง debate detail · มีแค่ 3 ตัวเลือก (accept, accept with notes, reject) แบบ time-boxed |
</details>

---

## 📋 3.3 Hardware Site Audit (~1 สัปดาห์ · ถ้ามี HW component)

<details>
<summary>📌 3.3 Hardware Site Audit — เมื่อมี HW</summary>

| Field | Detail |
|---|---|
| **Action** | Verify hardware ที่ site จริง — เช็ค BoQ commit, spec, serial number, warranty · ใช้ Visitor Pattern persona "QA Sampling" |
| **Tool** | **Undercover Audit method** (มี cover story + hands-on integrity) |
| **Input** | BoQ + vendor commit + hardware delivery |
| **Output** | `hardware-audit-report.md` ที่แสดง delta ระหว่าง BoQ กับ site |
| **Owner** | PM + Tech Lead + Engineer (HW expert) |
| **Pass to** | Acceptance Evidence Pack (เอกสารใน Phase 4) |
| **Why** | กรณี vendor ส่ง hardware ไม่ตรง BoQ เป็น pattern ที่เจอบ่อยมากใน Thai gov · audit ตัวนี้ใช้ defense ได้ |
</details>

---

## 🚪 Phase 3 Exit

| Field | Detail |
|---|---|
| **Action** | รัน `_shared/checklists/phase-3-exit.md` แล้ว sign exit decision |
| **Tool** | `/wws phase-exit` skill |
| **Input** | Deliverable ทั้งหมดของ Phase 3 + defect register clean |
| **Output** | `phase-3-exit-signoff.md` signed |
| **Pass to** | **Phase 4 UAT entry** (Lesson 4) |

---

## 🛠 10 Methods · Cross-Reference

> 🚀 **Accelerated path:** ถ้า 10-method fluent (เคยใช้ Stealth/Undercover/Time-Box ในงานจริง) · skim table แล้วไป Hands-on ACTION 1 (Match SLIS scenario → method) เลย · เป็น checkpoint ที่ verify ความเข้าใจของคุณ

Phase 3 จะหยิบ method มาใช้หลายตัวครับ ลองดู map ระหว่าง risk → method ของ SLIS:

| SLIS Risk | Method ที่เหมาะที่สุด | ทำไม |
|---|---|---|
| R-001 (220 สาขา rollout coordination) | **Time-Box Method** | Force-decision ทีละสาขา · fixed cadence · variable scope |
| R-002 (บรรณารักษ์ resistance) | **Visitor Pattern** (Curious Learner → Co-Designer) | เปลี่ยน persona ตามเวลา · ไม่ force change |
| R-003 (legacy data รูปแบบไม่เหมือนกัน) | **Undercover Audit** (Phase 3.3) | Verify ground truth · sample data จริง |
| R-004 (committee fear · 5 ท่าน) | **Committee De-risking** (Phase 4 · Lesson 4) | ห่อ acceptance ด้วยเกราะกฎหมาย · preview ก่อนใน lesson นี้ |
| R-005 (TOR keyword traps) | **AI prompt `05-ambiguity-detection`** (Phase 1.3 + Phase 4) | Automated scanner · catch ambiguity ตั้งแต่เนิ่นๆ |

→ **Lesson 4** จะลงลึก Committee De-risking · เป็น crown jewel ของ Phase 4 ครับ

---

## 🏗 Hands-on (10 นาที)

### ACTION 1 · Match SLIS scenario เข้ากับ method

จาก scenario 4 อันข้างล่าง · ลองเลือก method ที่เหมาะที่สุดจาก 10 methods (list อยู่ใน Lesson 0.5 Prelude)

**Scenario A:** Sprint 6 กำลังรัน · vendor commit ว่าจะทำ "cross-library lending" แต่ tech-assumption ไม่ลึกพอ · QA test เริ่ม fail · ทีมเริ่ม blame กัน · PM ต้อง force decision

**Scenario B:** บรรณารักษ์ 3 สาขา push back ว่า "ระบบใหม่ยากกว่าเดิม" · เป็น resistance ที่อาจ block adoption ตอน Phase 4

**Scenario C:** Vendor ส่งมอบ hardware 220 unit · BoQ ระบุ "Server X · 32 core" · PM สงสัยว่า vendor ส่ง spec ต่ำกว่าที่ commit

**Scenario D:** Customer ICT manager เป็น bottleneck · ทุก decision ต้องผ่านท่าน · delay 2 สัปดาห์ทุก cycle

<details>
<summary>📋 เฉลย</summary>

**A: Time-Box Method** — Sprint 6 เป็น fixed cadence · force-decision · ปรับ scope ลงถ้า test fail (ตัด feature ไม่ใช่ slip date)

**B: Visitor Pattern · Curious Learner → Co-Designer** — เข้าไป observe sprint บรรณารักษ์ · ฟัง pain ของเขา · ปรับ workflow ตามนั้น · ห้าม force

**C: Undercover Audit · Phase 3.3 Hardware Site Audit** — ไปที่ site ใช้ cover story (เช่น "มา training") · sample inspect spec sticker บน hardware · compare กับ BoQ

**D: Black-Box Initiative · Anti-bottleneck** — เปลี่ยนเป็น sync-only sessions · escalate ว่า "decision queue ยาวเกินไป" · push ให้ตัดสินใจ parallel ได้

→ Methods คือ mental model ไม่ใช่ rigid playbook · adapt ตาม context ของเราเสมอ

</details>

### ACTION 2 · Spot evidence flow จาก Phase 3 → Phase 4

ระบุ 3 artifact จาก Phase 3 ที่จะถูกใช้ใน Phase 4

<details>
<summary>📋 เฉลย</summary>

**3 artifact จาก Phase 3 → Phase 4:**

1. **`integration-test-results.xlsx`** (3.1.5) → Phase 4 UAT entry criterion (integration ต้อง pass ก่อน)
2. **`defect-register.xlsx`** (3.1.6) → Phase 4 entry gate (No Sev-1/2 open)
3. **`hardware-audit-report.md`** (3.3) → Phase 4 Evidence Pack (defense ตอน committee)

**Bonus 2 อัน:**

4. **`mid-build-review-MOM.md`** (3.1.7) → Phase 4 acceptance trail
5. **`walkthrough-approval-MOM.md`** (3.2 ทุกรอบ) → Phase 4 evidence chain

→ Pattern: ทุก sign-off ใน Phase 3 = defense ตัวจริงตอน Phase 4 ครับ

</details>

---

## ✅ Checkpoint (5 นาที)

ตรวจ 5 ข้อใน [`checkpoint.md`](checkpoint.md) ก่อนไป Lesson 4 ครับ

---

## 📍 ก้าวต่อไป · Lesson 4 — Phase 4 UAT & Go-Live (Crown Jewel · Committee De-risking)

```
Start Lesson 4
```

หรือเปิด [`../Lesson-4-Committee-Compliance/README.md`](../Lesson-4-Committee-Compliance/README.md) ตรงๆ ก็ได้

**ที่จะได้ใน Lesson 4 (signature lesson):**

- จะเดิน Phase 4 ใน 3 ส่วน — 4.1 Master Data Migration, 4.2 PenTest, และ 4.3 UAT
- ⭐ เจาะลึก **Committee De-risking method** + 3-Option Frame (A/B/C) + การ cite ระเบียบฯ ข้อ 175
- จะ build Evidence Pack 8 docs แล้วเห็นว่า output ของ Phase 1-3 feed เข้า Evidence Pack ยังไง
- มี caveat สำคัญตอน "When Option B BACKFIRES" ที่ต้องระวัง

---

## 🆘 ติดตรงไหน?

```
/start-onboarding stuck <สิ่งที่ติด>
```

หรือเปิด [`qa.md`](qa.md) ก่อนก็ได้ครับ
