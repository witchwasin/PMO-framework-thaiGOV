# Lesson 1 · Phase 1 — Pre-Project & TOR Decoding

> **เวลา:** 35 นาที (อ่าน + hands-on + checkpoint)
> **จะได้อะไร:** เดิน Phase 1 ของ SLIS ครบทั้ง 4 components และเห็น input → action → output → owner → pass-to ของทุก sub-task
> **ต้องผ่านอะไรมาก่อน:** Lesson 0.5 Prelude — รู้จัก SLIS แล้ว เข้าใจ 5-phase journey, 10 methods, 3-Layer, Mode Matrix
> **Hands-on level:** ลงมือ 1 sub-task (1.1.4 Ambiguity Detection) และทำ F-S20 anti-fab demo

---

## 🎬 ตอนนี้เรื่องดำเนินมาถึงไหน

ที่ Lesson 0.5 เราทิ้งไว้ว่า — คุณคือ PM ของ SLIS · TOR ลงมาเมื่อวานเย็น · เซ็นสัญญามูลค่า 80 ลบ. แล้ว · timeline 18 เดือนข้างหน้า

**วันนี้คือ Day 1 ของ Phase 1** ครับ ภารกิจของ Phase นี้คือ — decode TOR, map stakeholder, ระบุจุดกำกวม และ lock scope ให้เสร็จภายใน ~14 working days ก่อน Phase 2 Master Planning จะเริ่ม

---

## 🗺 แผนที่ Phase 1 · 4 Components × ~17 sub-tasks

```
Phase 1 (Pre-Project & TOR Decoding)
│
├── 1.1 TOR Ingestion (~7 day · 10 sub-tasks)
│   ├── 1.1.1 RAW Intake
│   ├── 1.1.2 Section Extraction
│   ├── 1.1.2.5 Deliverable Reconciliation  🇹🇭 Thai-gov-specific
│   ├── 1.1.3 Requirement Tokenization
│   ├── 1.1.4 Ambiguity Detection           🇹🇭 Thai-gov-specific (hands-on)
│   ├── 1.1.5 Glossary Extraction
│   ├── 1.1.5.5 Tech Assumption Extraction  🆕 v1.4.0 (SA-owned)
│   ├── 1.1.6 Stakeholder Map               🇹🇭 Thai-gov-specific (2-tier)
│   ├── 1.1.7 Clarification Drafting
│   ├── 1.1.8 Briefing Pack
│   └── 1.1.9 Tech Scale Scan (optional · SA-owned · v1.3.0)
│
├── 1.2 RTM Consolidation (~3 day)
│   └── 1.2.1 → 1.2.3 baseline RTM v1.0
│
├── 1.3 Compliance Checklist (~2 day · 🇹🇭 crown jewel)
│   ├── 1.3.1 Regulatory Inventory
│   ├── 1.3.2 Compliance Traceability Matrix
│   └── 1.3.3 Risk Register seed
│
└── 1.4 Boundary Matrix Synthesis (~2 day)
    └── Signed scope baseline → Phase 1 exit
```

**Deliverable ที่จะได้ตอนปิด Phase 1** มีประมาณ 16 artifacts ได้แก่ RTM v1.0, Compliance Checklist, Boundary Matrix, stakeholders.yaml, tech-assumptions.yaml, briefing-pack.md, phase-1-exit-signoff.md และอื่นๆ

ในบทเรียนนี้ผมจะพาเดินทุก sub-task โดยใช้ตารางรูปแบบเดียวกัน เพื่อให้คุณเห็น pattern ของ "ทำอะไร → input อะไร → ส่งต่อให้ใคร → ทำไมต้องทำ" ครับ ใช้ SLIS เป็น case ของจริง

---

> 🚀 **Accelerated path:** ถ้าเป็น BA / PM Sr ที่เคย decode TOR ไทย ≥ 5 ฉบับ · skim sub-task detail (1.1.1-1.1.9) ใน 5 นาที · ไป Hands-on ACTION 1 ที่ TOR-excerpt ตรงๆ ได้ · กลับมาอ่านละเอียดเฉพาะตัวที่ flag 🇹🇭 Thai-gov-specific (1.1.2.5 · 1.1.4 · 1.1.6)

## 📋 1.1 TOR Ingestion · 10 Sub-tasks (Day 1-7)

ส่วนนี้คือหัวใจของ Phase 1 — ทยอย decode TOR 220 หน้าให้เป็น artifact ที่ downstream ใช้ต่อได้ ทุก sub-task ผมเก็บไว้ใน `<details>` ครับ คุณ skim ผ่านก่อนก็ได้ แล้วค่อยกดเปิดเฉพาะอันที่อยากรู้ลึก

<details>
<summary>📌 1.1.1 RAW Intake — Day 1 ตอนเช้า</summary>

| Field | Detail |
|---|---|
| **Action** | จัดประเภทเอกสารทุกฉบับ (primary TOR vs annex) แล้ว log provenance + checksum ไว้ |
| **Tool** | AI prompt `01-classify-documents` (Commercial scope) |
| **Input** | TOR.pdf (220 หน้า) + annex 5 ฉบับ (BoQ, Tech-Spec, Penalty, DataModel, Hardware) |
| **Output** | `inventory.yaml` — เอกสาร 6 ฉบับ พร้อม type, size, hash |
| **Owner** | PM |
| **Pass to** | ตัวเอง (input ของ sub-task ต่อไปทั้งหมด) |
| **Why** | เป็น marker ของ Bid-response 3-layer pattern (TOR vs bidder-ack vs bidder-response) — เป็น pattern เฉพาะของ e-bidding ไทย ที่ PMBOK สากลไม่จัดการให้ |
</details>

<details>
<summary>📌 1.1.2 Section Extraction — Day 1-2</summary>

| Field | Detail |
|---|---|
| **Action** | Parse TOR ออกเป็น section มาตรฐาน (intro, scope, functional, NFR, deliverable, criteria, penalty, annex refs) |
| **Tool** | AI prompt `02-section-extraction` |
| **Input** | TOR.pdf ที่ classify แล้ว |
| **Output** | `sections.yaml` + ไฟล์ MD แยกราย section (เช่น `sections/04-scope.md`) |
| **Owner** | PM |
| **Pass to** | 1.1.2.5, 1.1.3, 1.1.5 |
| **Why** | รู้จัก section convention ของ TOR ไทย ("ขอบเขตของงาน", "หลักเกณฑ์การตรวจรับ", "ค่าปรับ") — framework สากล default เป็น section ภาษาอังกฤษ ใช้ไม่ตรง |
</details>

<details>
<summary>🇹🇭 1.1.2.5 Deliverable Reconciliation — Day 2 (Crown Jewel)</summary>

| Field | Detail |
|---|---|
| **Action** | ตรวจจับ pattern "บริษัทฯ รับทราบ" / "ทางบริษัทเสนอ..." แล้วจัดประเภทแต่ละ clause (TOR / bidder-ack / bidder-response) ระบุ delta ที่ vendor commit เกิน TOR หรือต่ำกว่า |
| **Tool** | AI prompt `03-bid-response-layer-detection` |
| **Input** | TOR + bidder document (จาก SLIS Vendor Alpha bid) |
| **Output** | `bid-response-layers.yaml` — clause 156 ตัวที่ tag แล้ว มี delta ~23 จุดถูก flag |
| **Owner** | PM |
| **Pass to** | 1.1.3 + 1.4 Boundary Matrix + **Phase 4 acceptance evidence** |
| **Why** | 🇹🇭 **Crown jewel ที่ไม่มีใน framework สากล** — ถ้า bid-response layer หาย ตอน Phase 4 ตรวจรับจะเจอกรณี vendor commit เกิน scope แล้ว committee เอาไปใช้ argue เพื่อลด payment |
</details>

<details>
<summary>📌 1.1.3 Requirement Tokenization — Day 2-3</summary>

| Field | Detail |
|---|---|
| **Action** | แตก section ออกเป็น REQ (REQ-001, REQ-002, ...) แล้วใส่ attribute 4 ตัว — must/should, category, priority, tor_reference |
| **Tool** | AI prompt `04-requirement-tokenization` |
| **Input** | sections + bid-response layers |
| **Output** | `RTM.yaml` v0.1 — 156 REQs structured |
| **Owner** | PM + BA |
| **Pass to** | 1.1.4, 1.1.7, Phase 2 RTM consolidation, Phase 4 UAT script |
| **Why** | Field `tor_reference` (section + page) ทำให้ audit-friendly · ตอน สตง./ป.ป.ช./ITA มา audit ขอ traceability เราตอบได้ทันที |
</details>

<details>
<summary>🇹🇭 1.1.4 Ambiguity Detection — Day 3 (Crown Jewel · ตัวที่จะลงมือทำ)</summary>

| Field | Detail |
|---|---|
| **Action** | สแกนหาคำกำกวมแบบ keyword-triggered — คำว่า **"รายงาน"**, **"ทดสอบ"**, **"รับประกัน"**, **"ค่าปรับ"**, **"ฝึกอบรม"**, **"เข้ารหัส"** ที่ไม่มี pass criteria เชิงปริมาณกำกับ และ pattern `ตามที่[หน่วยงาน]กำหนด` ที่จะถูก flag เป็น circular reference |
| **Tool** | AI prompt `05-ambiguity-detection` |
| **Input** | RTM v0.1 |
| **Output** | `ambiguity-queue.yaml` — โดยปกติเจอ ~37 จุด (12 blocker, 18 major, 7 minor) |
| **Owner** | PM |
| **Pass to** | 1.1.7 Clarification (formal Q), 1.3 Compliance, RAID Register |
| **Why** | 🇹🇭 **Crown jewel** — TOR ของหน่วยงานรัฐไทยมักกำกวมที่ pattern เฉพาะ ("เทียบเท่า", "ไม่น้อยกว่า", "ตามมาตรฐาน") · framework รู้จัก pattern เหล่านี้แต่แรก ช่วยกัน scope dispute ตอน acceptance |

> 🛠 **ACTION 1 · Hands-on** — Lesson นี้จะให้คุณลองทำ sub-task 1.1.4 ด้วยตัวเอง (ดู section ล่าง)
</details>

<details>
<summary>📌 1.1.5 Glossary Extraction — Day 3</summary>

| Field | Detail |
|---|---|
| **Action** | สกัด term ออกมา 6 หมวด — system_name (e-GP, ThaID, GFMIS), acronym, regulation, role (เช่น ผู้ตรวจรับ), process (เช่น ตรวจรับโดยมีข้อสังเกต), data_term |
| **Tool** | AI prompt `06-glossary-extraction` |
| **Input** | sections + RTM |
| **Output** | `glossary.yaml` (~87 term) + `glossary-unknowns.md` (~8 term ที่ต้อง clarify) |
| **Owner** | PM + BA |
| **Pass to** | 1.1.7 + team briefing + Phase 2 FSD |
| **Why** | Vocabulary ของหน่วยงานรัฐไทยถูก canonicalize ให้ vendor กับ dev team อ่านตรงกัน · กัน case อย่าง "ระบบลงทะเบียน" ที่ vendor ตีความเป็น email signup แต่หน่วยงานหมายถึง KYC ThaID |
</details>

<details>
<summary>🆕 1.1.5.5 Tech Assumption Extraction — Day 3-4 (v1.4.0 · SA-owned)</summary>

| Field | Detail |
|---|---|
| **Action** | **SA** อ่าน TOR ลึกๆ แล้วสกัด 6 หมวด — hard_constraints (Oracle EE, on-prem), soft_assumptions (เช่น vendor เสนอ microservices แต่ TOR เปิด), integrations (ThaID, e-GP), data_constraints (PDPA), security_compliance, performance |
| **Tool** | AI prompt `11-tech-assumption-extraction` |
| **Input** | sections + RTM + glossary |
| **Output** | `tech-assumptions.yaml` + `tech-assumptions.md` (1 หน้า brief สำหรับ PM) |
| **Owner** | **SA** ฝั่ง customer (System Analyst) · PM เป็นคน facilitate |
| **Pass to** | Phase 2.1 WBS + 1.3 Compliance + **Tech Lead Interface Boundary #1** (method 10) |
| **Why** | ปิด gap "PM แตก WBS แล้วลืม infra task" — SA อ่านฝั่ง tech, PM ดูภาพรวม, แล้วส่งต่อให้ Phase 2 |
</details>

<details>
<summary>🇹🇭 1.1.6 Stakeholder Map — Day 4 (Crown Jewel)</summary>

| Field | Detail |
|---|---|
| **Action** | Map **2-tier governance** — funding tier กับ operational tier, acceptance committee 5 ท่านพร้อม role, vendor consortium split, และ power-interest grid |
| **Tool** | AI prompt `07-stakeholder-extraction` + Visitor Pattern (Curious Learner persona) |
| **Input** | sections + glossary + informal intel (จาก Stealth Discovery) |
| **Output** | `stakeholders.yaml` — โดยปกติ map ได้ ~22 stakeholder |
| **Owner** | PM |
| **Pass to** | 1.1.7 + Phase 2 communication plan + **Phase 4 committee de-risking** |
| **Why** | 🇹🇭 **Crown jewel** — 2-tier governance + โครงสร้างกรรมการตรวจรับคือความจริงของ B2G ไทย · framework สากล default เป็น "sponsor + steering committee" 1 tier เลยพลาดของจริงเสมอ |
</details>

<details>
<summary>📌 1.1.7 Clarification Drafting — Day 4-5</summary>

| Field | Detail |
|---|---|
| **Action** | รวบรวมเอกสาร clarification แบบ formal · group ตาม section, prioritize blocker, แล้ว format ตามระเบียบงานสารบรรณ (เลขที่หนังสือ, ผ่าน, เรียน) |
| **Tool** | AI prompt `08-clarification-drafting` |
| **Input** | ambiguity-queue + glossary-unknowns + tech-assumption open_questions |
| **Output** | `clarification-questions.md` (Q ~47 ข้อ ในจำนวนนี้เป็น blocker 18 ข้อ) — เป็น formal letter ที่ส่งได้เลย |
| **Owner** | PM |
| **Pass to** | TOR owner ผ่านกลุ่มจัดซื้อ ภายในเวลาที่ระเบียบกำหนด |
| **Why** | Format ตรงกับระเบียบสำนักนายกฯ ว่าด้วยงานสารบรรณ ไม่ใช่แค่ Q&A spreadsheet · ฝั่งหน่วยงาน accept ได้เลย |
</details>

<details>
<summary>📌 1.1.8 Briefing Pack — Day 5</summary>

| Field | Detail |
|---|---|
| **Action** | สังเคราะห์ output ของทุก sub-task เป็น team briefing 1 หน้า — top 5 risk, top 5 decision, top 5 question |
| **Tool** | Markdown synthesis (ไม่ใช้ AI prompt เพราะเป็น human curation) |
| **Input** | output จาก 1.1.1 ถึง 1.1.7 |
| **Output** | `briefing-pack.md` |
| **Owner** | PM |
| **Pass to** | Kickoff meeting · ทีม internal + vendor อ่าน 15 นาทีเข้าใจ scope หลัก |
| **Why** | เป็นเรื่องของ productivity ทั่วไป แต่ structure มี Thai context (committee, vendor + customer split) ผูกอยู่แล้ว |
</details>

<details>
<summary>🆕 1.1.9 Tech Scale Scan (optional) — Day 5-6 (v1.3.0 · SA-owned)</summary>

| Field | Detail |
|---|---|
| **Action** | SA สแกน 10 scale signal (user_volume, geo, integration_count, real_time, mobile, availability, data, compliance, public_facing, vendor_consortium) แล้ว verdict tier |
| **Tool** | AI prompt `10-tech-scale-scan` |
| **Input** | TOR ทั้งฉบับ |
| **Output** | `tech-scale-scan.yaml` ที่มี verdict X-Large/Large/Medium/Small + PM action |
| **Owner** | **SA** · PM เป็นคน facilitate |
| **Pass to** | Phase 2.1 WBS Infrastructure Checklist walkthrough |
| **Why** | Quick severity scoring ที่คู่กับ 1.1.5.5 (deep extraction) · SLIS scan ออกมาเป็น X-Large (50K concurrent + nationwide + 3 integrations + public-facing + SLA 99.5%) |
</details>

> 🤝 **จบส่วน 1.1 → Tech Lead Interface Boundary #1** (method 10, v1.3.2): PM + SA นั่งคุยกัน 60 นาที แล้วใช้ sign-off form สำหรับ "tech assumption handoff" ที่จะส่งต่อให้ Phase 2

---

## 📋 1.2 RTM Consolidation · Day 7-9

หลังจากแตก REQ ใน 1.1.3 ได้ RTM v0.1 มาแล้ว ตอนนี้ต้อง enrich field ที่ขาด + freeze เป็น baseline v1.0 เพื่อให้ Phase 2-5 ใช้ต่อ

<details>
<summary>📌 1.2 RTM v0.1 → v1.0 baseline (3 sub-tasks)</summary>

| Field | Detail |
|---|---|
| **Action** | Enrich RTM field: acceptance_criteria, linked_clarification, vendor_commit_status, test_strategy, ownership_role |
| **Tool** | 1.2 sub-tasks ที่มีอยู่แล้ว — 1.2.1 bootstrap, 1.2.2 enrich, 1.2.3 baseline |
| **Input** | RTM v0.1 (จาก 1.1.3) |
| **Output** | `RTM.yaml` v1.0 ที่ freeze แล้ว — REQ 156 ตัวมี field ครบ 8 ตัวต่อตัว และ traceable กลับไป TOR section ได้ 100% |
| **Owner** | PM + BA |
| **Pass to** | Phase 2 FSD, Phase 4 UAT, และตลอด project (เป็น single source of truth ของ scope) |
| **Why** | RTM คือสิ่งที่ใช้ defend ตอน สตง./ป.ป.ช./ITA มา audit · audit ถามว่า "ใครตรวจรับ REQ-89?" คุณตอบได้ภายใน 5 วินาที |
</details>

---

## 📋 1.3 Compliance Checklist · Day 9-11 🇹🇭 Crown Jewel

ส่วนนี้คือจุดที่ WWS เด่นเหนือ framework สากลครับ — มี map ตรงกับกฎหมายไทยที่ต้อง comply

<details>
<summary>🇹🇭 1.3 Compliance Checklist (3 sub-tasks)</summary>

| Field | Detail |
|---|---|
| **Action** | 3 sub-tasks ครับ — (1.3.1) Regulatory Inventory list กฎหมายที่ใช้ (พรบ.จัดซื้อ 2560, PDPA, ITA, พรบ.คอมฯ, ระเบียบกระทรวงการคลัง), (1.3.2) Compliance Traceability Matrix map กฎหมาย → REQ → evidence, (1.3.3) seed Risk Register |
| **Tool** | `_shared/crosswalk/ThaiGov-Legal-Map.md` + AI prompt `09-compliance-check` |
| **Input** | RTM v1.0 + tech-assumptions |
| **Output** | `compliance-checklist.yaml` (~94 ข้อ) + `risk-register-v1.md` |
| **Owner** | PM + BA + DPO (PDPA) |
| **Pass to** | **Phase 4.2 PenTest scope** + **Phase 4 acceptance Evidence Pack** + ITA quarterly audit |
| **Why** | 🇹🇭 **Crown jewel ที่ PMBOK/PRINCE2 ไม่มี** — map กฎหมายไทยชัดเจน เป็น ป.ป.ช./ITA audit-defensible และประหยัด 2-3 วันที่ปกติต้องเสียไปกับการ reverse-engineer compliance ตอน UAT |
</details>

---

## 📋 1.4 Boundary Matrix Synthesis · Day 11-13

ส่วนสุดท้ายของ Phase 1 — sign-off ขอบเขตของจริงระหว่าง PM กับ vendor lead เพื่อใช้เป็น contract scope baseline

<details>
<summary>📌 1.4 Boundary Matrix (signed scope baseline)</summary>

| Field | Detail |
|---|---|
| **Action** | กำหนด in-scope vs out-of-scope ในตารางต่อหมวด (functional, NFR, integration, data, security, operations, training, documentation, warranty) ระบุเป็น IN / OUT / OPTIONAL พร้อม TOR clause + bid-response delta |
| **Tool** | `_shared/checklists/phase-1-exit.md` + Boundary Matrix template |
| **Input** | RTM v1.0 + clarification responses + bid-response-layers + boundary input |
| **Output** | `boundary-matrix.md` ที่ PM + vendor lead เซ็นแล้ว = **contract scope baseline** |
| **Owner** | PM · sign-off กับ vendor lead |
| **Pass to** | Phase 2 FSD, **Phase 4 acceptance committee**, และ contract amendment ถ้ามี scope change |
| **Why** | เป็นเอกสาร defense ตัวจริง · ตอน committee acceptance ใช้อ้าง "out-of-scope X ตามที่ระบุใน Boundary Matrix v1.0 ลงนาม YYYY-MM-DD" ได้เลย · กัน scope creep และ dispute ของ committee |
</details>

---

## 🚪 Phase 1 Exit · Day 13-14

| Field | Detail |
|---|---|
| **Action** | รัน `_shared/checklists/phase-1-exit.md` (mode = `live+bid`) จำนวน 38 ข้อ แล้ว sign exit decision |
| **Tool** | `/wws phase-exit` skill |
| **Input** | deliverable ทั้งหมดจาก 1.1 + 1.2 + 1.3 + 1.4 |
| **Output** | `phase-1-exit-signoff.md` ที่ PM + Tech Lead + Customer rep เซ็น |
| **Owner** | PM |
| **Pass to** | **Trigger Phase 2 Master Planning** (ต่อใน Lesson 2) |

---

## 🏗 Hands-on (15 นาที)

### ACTION 1 · เลือก 1 sub-task ลองทำ (แนะนำ 1.1.4 Ambiguity Detection)

> 📁 **Mock artifact reference** (v1.3.0+): ดู [`../_assets/mock-artifacts/mock-RTM-snippet.yaml`](../_assets/mock-artifacts/mock-RTM-snippet.yaml) (10 REQ ตัวอย่าง · target output ของ 1.1.3) และ [`../_assets/mock-artifacts/mock-bid-response-layers.yaml`](../_assets/mock-artifacts/mock-bid-response-layers.yaml) (output ของ 1.1.2.5) ก่อนทำ · ใช้เป็น "ออกมาประมาณนี้" reference

เปิด TOR snippet ของ SLIS แล้วลอง spot ambiguity ดูครับ:

```bash
# Window 1 (course window) เปิดอ่าน:
Onboarding-Course/_case-study/TOR-excerpt.md
```

**STOP — ลอง spot 3-5 ambiguity** (คำกำกวม, circular reference, ขาด threshold)

ลองตา pattern พวกนี้:

- คำว่า "ไม่น้อยกว่า", "เทียบเท่า", "เหมาะสม", "ตามที่กำหนด"
- คำว่า "ทดสอบ / รับประกัน / ค่าปรับ / ฝึกอบรม" ที่ไม่มีตัวเลขกำกับ

<details>
<summary>📋 เฉลย (เปิดดูหลังลอง spot เอง)</summary>

**Ambiguity ตัวอย่างที่ควรเจอใน TOR-excerpt.md:**

1. **"ระบบที่พัฒนาขึ้นต้องมีความสามารถไม่น้อยกว่าดังต่อไปนี้"** — "ไม่น้อยกว่า" เปิดช่องให้ vendor over-deliver แล้ว claim เป็น scope · severity = blocker
2. **"การจัดการ catalog หนังสือ · วารสาร · สื่อโสตทัศน์"** — สื่อโสตทัศน์ ครอบคลุมแค่ไหน? audio file? video stream? VR content? · ambiguous_type = scope_creep
3. **"ทดสอบประสิทธิภาพ"** — ไม่มีตัวเลข concurrent user · ไม่มี response time threshold · severity = major
4. **"รับประกัน 1 ปี หลัง go-live"** — รับประกันอะไร? scope? SLA? response time ต่อ severity? · severity = major
5. **"ค่าปรับวันละ 0.1% ของวงเงิน"** — เงื่อนไข trigger? grace period? max cap? · severity = major

**SLIS โดยปกติเจอ ~37 จุด** (12 blocker · 18 major · 7 minor) — สแกน TOR-excerpt.md ทั้งฉบับจะเห็น 5-7 ข้อด้านบนนี้

→ ทั้งหมดส่งต่อเข้าไป 1.1.7 Clarification

</details>

### ACTION 2 · F-S20 Anti-fab Demo · จับ AI output ผิด

🆕 **NEW v1.2.0** — anti-fabrication discipline · "schema pass ≠ factual accuracy" ครับ AI ตอบ schema ถูก ไม่ได้แปลว่าข้อมูลถูก

**ลองอ่าน AI output ข้างล่างนี้** — schema = pass แต่มี factual error ซ่อนอยู่ ลอง spot ดู:

```yaml
# AI output for 1.1.4 Ambiguity Detection (จาก SLIS TOR scan)
ambiguities:
  - id: AMB-001
    location: "TOR section 2.1, page 3, line 12"
    text: "ระบบต้องรองรับผู้ใช้งานพร้อมกันไม่น้อยกว่า 50,000 คน"
    type: missing_threshold
    severity: blocker
    rationale: "ไม่ระบุ p50/p95/p99 percentile · undefined performance contract"
    recommended_clarification: "ขอให้ระบุชัดเจน — concurrent active users vs concurrent sessions? p95 response time at peak load?"

  - id: AMB-002
    location: "TOR section 4.3, page 17, line 8"
    text: "Vendor ต้องส่งมอบเอกสาร User Manual ภาษาไทยและภาษาอังกฤษ"
    type: vague_term
    severity: minor
    rationale: "ไม่ระบุ deliverable format · PDF? HTML? Confluence?"
    recommended_clarification: "ขอ format · scope · maintenance responsibility"
```

**STOP — Spot ปัญหา 3 จุด** (ไม่ใช่ schema validation · เป็น factual)

<details>
<summary>📋 เฉลย (เปิดหลังลอง spot เอง)</summary>

**3 factual error ที่ schema catch ไม่ได้:**

1. ❌ **AMB-001 location ปลอม** — "page 3, line 12" เป็นที่ AI **เดาเอง** · TOR ของจริงไม่ได้ระบุ page+line ตรงนี้ · ต้องกลับไป verify ใน TOR ก่อน accept

2. ❌ **AMB-002 severity = minor แต่จริงๆ ควร major** — User Manual format เป็น deliverable ที่เกี่ยวกับ legal · ระเบียบงานสารบรรณบังคับ · ถ้า format ผิด vendor argue ตรวจรับไม่ได้ · ต้อง escalate severity

3. ❌ **AMB-002 type = vague_term แต่จริงๆ เป็น missing_threshold + scope_creep** — "ภาษาอังกฤษ" ไม่ระบุ scope · technical translation? legal? · เป็น scope_creep risk · AI mis-classify

**บทเรียน:**

- ✅ Schema pass = format ถูก ไม่ใช่ content ถูก
- ✅ AI confidence สูง ≠ accuracy
- ✅ ทุก AI output ต้องมี human verify ก่อนป้อนเข้า downstream
- ✅ Verify pattern: cite กลับไป location จริงใน TOR · cross-check severity · review classification

→ ใน engagement จริง ตั้ง verification rubric ทุกครั้ง อย่า trust AI output ตรงๆ

</details>

<details>
<summary>📚 Anti-pattern bank · 3 patterns ที่ AI พลาดบ่อย (อ่านเพิ่มเพื่อสร้าง muscle memory)</summary>

| Pattern | Symptom | Verify recipe |
|---|---|---|
| **AI-hallucinated location** | "page 3, line 12" ที่ AI generate · ไม่มีจริงใน TOR | Cite back to TOR exact line · ใช้ Ctrl+F หาคำใน TOR ก่อน accept · ถ้าหาไม่เจอ = flag เป็น `location_unverified` |
| **Severity drift** | minor/major/blocker classify ตาม keyword surface · ไม่ดู business impact จริง | Apply rubric · ถ้า block acceptance/payment → blocker · ถ้า delay >7d → major · cosmetic/format only → minor |
| **Type mis-classification** | "vague_term" assigned แทน "missing_threshold + scope_creep" (ของจริงเป็น multi-type) | Re-check · 1 issue สามารถ multi-type ได้ · AI prompt อาจ output single-type โดย default · ต้องเปิดดูทุกครั้ง |

**3 ตัวอย่างเพิ่ม** (ลอง spot anti-pattern ด้วยตัวเองก่อนเปิดเฉลย):

**Ex 1:**

```yaml
- id: AMB-EX1
  text: "Vendor ต้องมีประสบการณ์ที่เกี่ยวข้องไม่น้อยกว่า 5 ปี"
  type: vague_term
  severity: minor
```

<details>
<summary>📋 เฉลย Ex 1</summary>

- ❌ **severity ผิด** · ควรเป็น **major** (qualification gate · กระทบการประมูล · vendor ที่ไม่ qualify ส่งงานเข้าไม่ได้)
- ❌ **type ขาด** · ควรเพิ่ม **missing_threshold** ("ที่เกี่ยวข้อง" ไม่ระบุ scope · จะ "เกี่ยวข้อง" แค่ไหน · IT generic? · domain เดียวกัน? · ต้อง measurable)
- ✅ keyword "ไม่น้อยกว่า" จับถูก

</details>

**Ex 2:**

```yaml
- id: AMB-EX2
  location: "TOR Annex B, ข้อ 3.2.1"
  text: "ระบบต้องมี high availability"
  type: missing_threshold
```

<details>
<summary>📋 เฉลย Ex 2</summary>

- ⚠️ **location อาจ fabricated** · verify ว่า Annex B จริงๆ มี ข้อ 3.2.1 ก่อน accept · ถ้าไม่มี = AI hallucinated
- ❌ **ขาด `recommended_clarification`** · "high availability" = 99%? 99.5%? 99.9%? · uptime วัดยังไง · scope ครอบ RTO/RPO ไหม · ต้องระบุ MTBF / MTTR ด้วยหรือไม่
- 🟡 type ถูกแต่ไม่ครบ · เป็น missing_threshold + อาจเป็น vague_term ด้วย

</details>

**Ex 3:**

```yaml
- id: AMB-EX3
  text: "ใช้ฐานข้อมูล Oracle หรือเทียบเท่า"
  type: vague_term
  severity: major
```

<details>
<summary>📋 เฉลย Ex 3</summary>

- ✅ severity ok
- ❌ **type ผิด** · "เทียบเท่า" เป็น **Thai-gov-specific keyword** ที่มี legal meaning · ควร tag เป็น `equivalence_clause` ไม่ใช่ generic `vague_term`
- 🔴 **Action ที่ขาด:** ต้อง raise formal clarification ขอ "เกณฑ์การพิจารณาเทียบเท่า" ก่อน bid submission · ไม่งั้น vendor argue ตอน acceptance ได้

</details>

### 📐 Verification rubric (ใช้ทุก AI artifact ใน Phase 1.1.4)

ทุก AI output ต้องผ่าน **3 verify steps** ก่อน feed downstream:

1. **Location truth** — cite back to TOR exact location · grep หาคำใน source ก่อน accept
2. **Severity rubric** — apply business impact rule ไม่ใช่ keyword-based
3. **Type completeness** — 1 issue อาจ multi-type · เปิด check ทุกตัว

→ ใน engagement จริง เก็บ rubric นี้ไว้ใน `_engagement/_findings/verify-rubric.md` · ทุกคนในทีมใช้ standard เดียวกัน

</details>

### ACTION 3 · ระบุ output ของ Phase 1 ที่ Phase 4 ต้องใช้

จาก artifact 16 ตัวที่ Phase 1 produce ออกมา ลองระบุ 3 ตัวที่จะถูกใช้ใน **Phase 4 Committee Acceptance** (Lesson 4)

<details>
<summary>📋 เฉลย</summary>

**3 artifact จาก Phase 1 ที่ Phase 4 ใช้:**

1. **`compliance-checklist.yaml`** (1.3) → Phase 4 Evidence Pack doc #1 (Compliance Traceability Matrix)
2. **`bid-response-layers.yaml`** (1.1.2.5) → Phase 4 Evidence Pack doc #7 (Bid-Response delta · argue scope · vendor commit ที่ตรง)
3. **`boundary-matrix.md`** (1.4) → Phase 4 committee defense ("out-of-scope X ตามที่ระบุ Boundary Matrix v1.0 ลงนาม")

**ของแถมอีก 1 ตัว:**

4. **`stakeholders.yaml`** (1.1.6) → ใช้เตรียม committee fear-profile (Committee De-risking method) ใน Phase 4

→ Lesson 4 จะลงลึก Evidence Pack 8 docs · คุณจะเห็นว่า "Phase 4 ไม่ได้สร้าง docs ใหม่ตอน UAT · มีพร้อมตั้งแต่ Phase 1-3 แล้ว"

</details>

---

## ✅ Checkpoint (5 นาที)

ตรวจ 5 ข้อใน [`checkpoint.md`](checkpoint.md) ก่อนไป Lesson 2 ครับ

---

## 📍 ก้าวต่อไป · Lesson 2 — Phase 2 Master Planning

```
Start Lesson 2
```

หรือเปิด [`../Lesson-2-TOR-Decode/README.md`](../Lesson-2-TOR-Decode/README.md) ตรงๆ ก็ได้

**ที่จะได้ใน Lesson 2:**

- จะเดิน Phase 2 ของ SLIS ใน 3 ส่วนใหญ่ — 2.1 Master Schedule CPM (รวม 🆕 **2.1.7.5 WBS Tech Review SA gate**), 2.2 FSD/SOW (รวม 🆕 **2.2.8.5 System Design + ADR** ที่ SA เป็นเจ้าของ), และ 2.3 Resource Plan
- คุณจะเห็นว่า output ของ Phase 1 (RTM, tech-assumptions, boundary matrix) ถูกป้อนเข้าเป็น input ของ Phase 2 ยังไง

---

## 🆘 ติดตรงไหน?

```
/start-onboarding stuck <สิ่งที่ติด>
```

หรือเปิด [`qa.md`](qa.md) ก่อนก็ได้ครับ
