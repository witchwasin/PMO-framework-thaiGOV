# Lesson 4 · Phase 4 — UAT & Go-Live (Committee De-risking Crown Jewel) ⭐

> **เวลา:** 30 นาที (อ่าน + hands-on + checkpoint)
> **จะได้อะไร:** เดิน Phase 4 ของ SLIS · UAT + Go-Live + **Committee De-risking method แบบเจาะลึก** · Evidence Pack 8 docs · 3-Option Frame · ระเบียบฯ ข้อ 175
> **ต้องผ่านอะไรมาก่อน:** Lesson 3 (Phase 3) เรียบร้อย · build stabilized แล้ว · defect register clean · output ของ Phase 1-3 อยู่ในมือ
> **Hands-on level:** ⭐ **บทเรียนที่ซับซ้อนที่สุด** — committee fear analysis + regulatory cite

---

> 🏔 **Heads up · Lesson 4 = บทที่ยากที่สุดของ course**
>
> หนากว่าบทอื่น ~40% · มี 4 ACTIONs + 6 checkpoint items · เกี่ยวข้องกับ legal citations (พรบ.จัดซื้อ 2560 ม.120 · 121 · ระเบียบฯ ข้อ 175 (5) · ป.อาญา ม.157)
>
> **แนะนำ:**
> - **พักก่อนเริ่ม 5-10 นาที** ถ้าเพิ่งจบ Lesson 3 ครับ — สมองล้าจะ retain ไม่ค่อยอยู่
> - **มีโอกาสติด ACTION 3 (3-Option draft)** — ปกติครับ · backfire heuristic เป็น aha moment ของหลายคน
> - **ถ้ารู้สึก overload ตอนกลาง Background section** · อ่านครึ่ง · พัก · กลับมาต่อ (ห้ามฝืนรวด · efficiency ลด)
> - **ไม่ต้องจำทั้งหมด** · ระเบียบ + มาตรา · ใน real engagement เปิด lesson + `_methods/Committee-De-risking.md` ดูได้ตลอด

---

## 🎬 ตอนนี้เรื่องดำเนินมาถึงไหน · Phase 3 → Phase 4 transition

Phase 3 จบไปแล้ว ตอนนี้ของในมือคุณคือ:

- ✅ Build stabilized แล้ว · code freeze · regression test pass
- ✅ Defect register clean (No Sev-1/2 open)
- ✅ Integration test results pass
- ✅ Mid-build review MOM ที่ signed แล้ว
- ✅ Hardware site audit (ถ้ามี HW component)

**Day 130+ ครับ · Phase 4 เริ่ม** ภารกิจของ phase นี้คือ — data migration, PenTest, UAT, และ committee acceptance ภายใน 4-8 สัปดาห์ ก่อน go-live ปลายเดือน 18

Phase 4 คือ "the gate" ของทั้ง project ครับ — output ของ Phase 1-3 ทุกอย่างจะกลายเป็น Evidence Pack ที่ใช้ defend ตอน committee acceptance

---

## 🗺 แผนที่ Phase 4 · 3 Components

```
Phase 4 (UAT & Go-Live · 4-8 weeks)
│
├── 4.1 Master Data Migration (~2-3 wk)
│   └── Extraction · cleansing · transformation · validation · cutover plan
│
├── 4.2 Security PenTest Sign-off (~2 wk)
│   └── Scope · 3rd-party vendor · fix critical/high · re-test · cert
│
└── 4.3 UAT Script + RTM (~3-4 wk)
    ├── UAT script per REQ (RTM-linked)
    ├── UAT execution + defect log
    ├── **Committee Acceptance Meeting** ⭐ (Committee De-risking method)
    │   └── Evidence Pack 8 docs + 3-Option Frame (A/B/C)
    └── Go-Live + payment trigger
```

**Deliverable ตอนปิด Phase 4:** UAT pass, PenTest cert, Evidence Pack, acceptance MOM ที่ signed, go-live announcement

---

## 📋 4.1 Master Data Migration · Day 130-145 (~2-3 สัปดาห์)

<details>
<summary>📌 4.1 Master Data Migration (5 sub-tasks)</summary>

| Field | Detail |
|---|---|
| **Action** | Extract legacy data → cleansing → transformation → validation → cutover plan ที่มี rollback ด้วย |
| **Tool** | ETL tools + validation rubric |
| **Input** | Data จาก legacy system (SLIS: 220 สาขาที่ใช้ Web 1.0 จากปี 2552) + new schema |
| **Output** | `data-migration-runbook.md` + `cutover-checklist.md` + validation report |
| **Owner** | Tech Lead + DBA + BA |
| **Pass to** | 4.3 UAT (ใช้ data ที่ migrate แล้ว) |
| **Why** | Migration พังตอนนี้จะทำให้ UAT fail · ต้อง catch data integrity issue ก่อน committee จะเห็น |
</details>

---

## 📋 4.2 Security PenTest Sign-off · Day 140-155 (~2 สัปดาห์)

<details>
<summary>📌 4.2 Security PenTest (scope · execute · remediate · cert)</summary>

| Field | Detail |
|---|---|
| **Action** | เลือก 3rd-party PenTest vendor · scope ตาม OWASP Top 10 + Thai-gov-specific (ITA, PDPA) · execute, remediate critical/high, re-test, แล้วขอ cert |
| **Tool** | OWASP Top 10 + NIST CSF + ThaiGov-Legal-Map (จาก Phase 1.3 compliance) |
| **Input** | Compliance checklist (จาก Phase 1.3) + system-design + UAT env ที่ deploy แล้ว |
| **Output** | `pentest-report.pdf` + remediation log + cert จาก 3rd-party |
| **Owner** | Security Lead + Tech Lead + vendor commit |
| **Pass to** | Phase 4 Evidence Pack doc #2 + committee acceptance |
| **Why** | เป็น entry gate ของ Phase 4 acceptance — committee + audit ต้องการ external cert ไว้เป็น audit-defensible |
</details>

---

## 📋 4.3 UAT Script + RTM + Acceptance · Day 145-175 (~3-4 สัปดาห์)

<details>
<summary>📌 4.3.1 UAT Script per REQ — Day 145-150</summary>

| Field | Detail |
|---|---|
| **Action** | สร้าง UAT script — 1 script ต่อ REQ link กลับ RTM และ acceptance criteria ต้อง measurable |
| **Tool** | RTM v1.0 (จาก Phase 1.2) + acceptance-criteria.xlsx (จาก Phase 2.2.7) |
| **Output** | `uat-script.xlsx` แตกรายตัวต่อ REQ |
| **Owner** | PM + BA + QA Lead |
| **Pass to** | 4.3.2 UAT Execution |
| **Why** | Script ทำหน้าที่เป็น audit trail ของ test scenario · ช่วยกัน UAT แบบ subjective |
</details>

<details>
<summary>📌 4.3.2 UAT Execution — Day 150-165 (~2 สัปดาห์)</summary>

| Field | Detail |
|---|---|
| **Action** | End-user representative ทดสอบ · log defect, re-test ของที่ fix, loop จน UAT pass |
| **Input** | UAT script + UAT env + user representative (SLIS: บรรณารักษ์ + patron representative) |
| **Output** | `uat-execution-results.xlsx` + defect closure log |
| **Owner** | PM facilitate — QA Lead กับ Customer rep เป็นผู้ทดสอบ |
| **Pass to** | 4.3.3 Committee Acceptance Meeting |
| **Why** | User acceptance ไม่ใช่ committee acceptance ครับ · UAT pass เป็นแค่ prerequisite ของ committee meeting อีกขั้น |
</details>

<details>
<summary>⭐ 4.3.3 Committee Acceptance Meeting (Crown Jewel · Committee De-risking)</summary>

| Field | Detail |
|---|---|
| **Action** | Acceptance meeting แบบ formal · กรรมการ 5-7 ท่าน ใช้เวลา 90-120 นาที ผ่าน 3-Option Frame แล้ว sign-off MOM พร้อม citation |
| **Tool** | **Committee De-risking method** (`_methods/Committee-De-risking.md`) + Evidence Pack 8 docs |
| **Input** | Evidence Pack 8 docs (ดู section ด้านล่าง) + UAT pass + PenTest cert |
| **Output** | `acceptance-MOM.md` ที่ signed (frame เป็น Option A/B/C ตามระเบียบฯ ข้อ 175 (5)) |
| **Owner** | PM facilitate — committee 5-7 ท่านเป็นคนเซ็น · vendor lead เป็นพยาน |
| **Pass to** | Phase 5 Hypercare + go-live + payment trigger |
| **Why** | **Crown jewel ที่เป็น Thai-gov-specific moat** — committee ลังเลเซ็นเพราะกลัว personal liability · De-risking method ห่อ acceptance ด้วยเกราะกฎหมายให้กรรมการมั่นใจที่จะเซ็น |

→ จะลงลึกใน section ถัดไปของ lesson นี้ครับ
</details>

<details>
<summary>📌 4.3.4 Go-Live + Payment Trigger</summary>

| Field | Detail |
|---|---|
| **Action** | Cutover production, monitor 24-48 ชั่วโมง, ส่ง go-live announcement, แล้ว trigger payment milestone |
| **Input** | Acceptance MOM ที่ signed + ops handover |
| **Output** | Go-live announcement + payment certification |
| **Owner** | PM + Tech Lead + Ops Lead |
| **Pass to** | Phase 5 Hypercare entry |
| **Why** | Payment milestone ของ SLIS = 30% ตอน UAT acceptance + 15% ตอน go-live · เป็นจังหวะ progression ของสัญญา |
</details>

---

## ⭐ Deep Dive · Committee De-risking Method (5 นาที)

### ทำไม Committee De-risking ถึงเป็น "signature method"?

ภาครัฐไทยขับเคลื่อนด้วย **คณะกรรมการตรวจรับพัสดุ** (5-7 ท่าน) ครับ — ไม่ใช่ Product Owner คนเดียวเหมือนเอกชน

**ปัญหาที่ method นี้แก้:**

- กรรมการ default คือ **"ไม่เซ็น"** ถ้า evidence ไม่ครบ — เพราะกลัวจะผ่าน audit ภายหลังไม่ได้
- Global PM ที่ไม่เข้าใจบริบทมักอ่านผิดว่า "committee ไม่ยอมรับงาน"
- จริงๆ committee **อยากเซ็นครับ** · แต่ **กลัว personal liability** ของตัวเอง

### Legal grounding · ที่ทำให้กรรมการกลัว

> 🚀 **Accelerated path:** ถ้าคุ้นกับ พรบ.จัดซื้อ 2560 ม.120/121 อยู่แล้ว · skip ไป "3-Option Frame" section ด้านล่าง · กลับมาอ่าน Legal grounding ก็ตอนติด ACTION 4 (citation paragraph)

**พรบ.การจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560:**

| มาตรา | สาระสำคัญ |
|---|---|
| **ม.100-105** | การบริหารสัญญาและการตรวจรับพัสดุ |
| **ม.120** | ความรับผิดของผู้ปฏิบัติหน้าที่ — กรรมการมีความรับผิด **3 ทาง** คือ แพ่ง, อาญา, และ วินัย/ปกครอง |
| **ม.121** | **คุ้มครอง** ถ้าทำ **โดยสุจริต + ตามอำนาจ + ตามระเบียบ** = ได้รับการคุ้มครอง |

**ประมวลกฎหมายอาญา ม.157** = เจ้าพนักงานปฏิบัติหน้าที่โดยมิชอบ

ดังนั้น ความลังเลของ committee ไม่ใช่ "ไม่อยากให้ผ่าน" ครับ แต่เป็น "ไม่มี evidence ที่จะใช้ defend ตัวเองภายหลังถ้าโดน audit"

### Solution · 3-Option Frame

PM ทั่วไปคิดอยู่แค่ 2 ทาง (A หรือ C) · แต่ระเบียบฯ ข้อ 175 (5) ให้ Option B ที่เป็น sweet spot:

| Option | ความหมาย | ใช้เมื่อไหร่ |
|---|---|---|
| **A. ตรวจรับ** | งานครบสมบูรณ์ · sign unconditional | งานครบจริงๆ และ Evidence Pack complete |
| **B. ตรวจรับโดยมีข้อสังเกต** | Conditional accept · ระบุข้อที่ vendor ต้อง remediate | งานครบหลัก มี gap เล็กน้อย และ vendor commit ชัด |
| **C. ไม่ตรวจรับ** | Reject · vendor ส่งใหม่ | งานไม่ครบหลัก หรือ vendor ไม่ commit |

**Option B = de-risk magic:**

- งานไม่ค้าง (vendor + PM ทำงานต่อได้)
- กรรมการมี "ข้อสังเกต" เป็นเกราะคุ้มกัน
- บีบให้ vendor remediate
- หยุด trigger ค่าปรับ delay

### ⚠️ เมื่อ Option B BACKFIRES — ข้อสังเกต Budget Heuristic

> **อย่าตกหลุม "Option B = always magic" นะครับ** — ถ้า list ข้อสังเกตยาวเกินไป มัน signal ว่า scope หลักไม่ครบ ควรไป Option C ดีกว่า

| จำนวนข้อสังเกต | Signal | Recommendation |
|---|---|---|
| **0** | งานครบ ไม่มี gap | **Option A** (full accept) |
| **1-3 ข้อ** | Minor gap และ vendor commit ชัด | **Option B ✅ ideal** |
| **4-5 ข้อ** | Stretching — workload หลัง accept ของ PM จะสูง ยัง defensible ถ้า minor และ remediate ได้ภายใน 4 สัปดาห์ | **Option B 🟡 stretch · multi-phase acceptance** |
| **>5 ข้อ** | งานหลักไม่ครบ · ข้อสังเกตกลายเป็นบ่วงคล้องคอ · จะเกิด debt 6-12 เดือนหลัง accept | **Option C** — reject + resubmit |
| **>8 ข้อ** | Acceptance ไม่ควรเกิด · scope ขาดใหญ่ | **Option C** + Steering escalation |

**Backfire pattern จริงที่เคยเกิด 3 แบบ:**

1. **Vendor walks away** — bid won + ได้เงิน 80-95% + เดินจาก PM ไปทิ้งข้อสังเกตค้าง · contractual hooks อ่อน
2. **Audit จับ count ข้อสังเกต** — สตง. ถาม "ทำไมรับงานที่มี 7 ข้อสังเกต?" · เกราะ ม.121 อ่อนลง
3. **PM โดน career hit** — track record signal "low standards" · credibility ลด

→ **Senior PM rule:** "ถ้านับข้อสังเกตได้มากกว่านิ้วในมือเดียว · พิจารณา Option C เถอะครับ"

---

## 📦 Evidence Pack · 8 Core Documents

Phase 4 acceptance ใช้ docs 8 ตัวครับ · **และทุกตัวมาจาก Phase 1-3 ไม่ใช่สร้างใหม่ตรงนี้:**

| # | Document | Phase Origin | แก้ความกลัวของ |
|---|---|---|---|
| 1 | **Compliance Traceability Matrix** | Phase 1.3 | Legal + Chair (cite regulatory ได้) |
| 2 | **Pen Test Results** (3rd-party cert) | Phase 4.2 | Chair + Legal (มี external verify) |
| 3 | **UAT Sign-off** | Phase 4.3.2 | User rep + Chair (user จริง accept แล้ว) |
| 4 | **ADR** (Architecture Decision Record) | Phase 2.2.8.5 ⭐ | IT Director + Legal (อธิบายได้ว่าทำไม design แบบนี้) |
| 5 | **Risk Register + mitigation log** | Phase 1.3 + ongoing | Chair + ทุกท่าน (มี active risk mgmt) |
| 6 | **Vendor commitment letter** (ถ้ามี gap) | Phase 4 acceptance prep | Finance + Chair (มี timeline remediation) |
| 7 | **Bid Response delta** | Phase 1.1.2.5 ⭐ | Finance + Legal (เห็น vendor commit ชัด) |
| 8 | **Pre-acceptance walkthrough MOM** | Phase 3.1.7 + 3.2 | Chair + ทุกท่าน (มี evidence ต่อเนื่อง) |

> 🎯 **Insight สำคัญ (storytelling arc):** docs ของ Phase 4 **accumulate** มาตั้งแต่ Phase 1-3 ครับ · ไม่ใช่ rush เตรียมตอน UAT · **Phase 1.1.2.5 + 1.3 + 2.2.8.5 คือ backbone ของ Evidence Pack ทั้งชุด**

---

## 🏗 Hands-on (12 นาที)

### ACTION 1 · อ่าน scenario · ทำความรู้จัก committee profile

เปิด `../_case-study/acceptance-scenario.md` แล้วอ่านให้จบ (~5 นาที)

โฟกัสที่:

- 5 open items (O-001 ถึง O-005)
- ความคิดของกรรมการ 5 ท่าน (ท่าน F. · #2 · #3 · #4 · #5)
- Fear profile แต่ละท่าน

**STOP — ลองตอบในใจ**

- ใครมี fear สูงที่สุด? <details><summary>เฉลย</summary>ท่าน F. · เคยถูก สตง. flag เมื่อ 8 ปีก่อน</details>
- ใคร fear ต่ำสุด? <details><summary>เฉลย</summary>กรรมการ #2 · IT Director · มี technical confidence</details>
- กรรมการ #4 (Legal) จะ block ถ้า? <details><summary>เฉลย</summary>citation ระเบียบ/พรบ. ไม่ชัด</details>

> 📁 **Mock artifact reference** (v1.3.0+): หลัง draft Evidence Pack ของคุณเสร็จ · เทียบกับ [`../_assets/mock-artifacts/mock-evidence-pack-checklist.md`](../_assets/mock-artifacts/mock-evidence-pack-checklist.md) — มี fear mapping ของ committee 5 ท่าน + walkthrough cue ต่อ doc ที่ใช้ defend ได้

### ACTION 2 · Design Evidence Pack (ใช้ AI ช่วย)

ใน Claude Code · พิมพ์:

```
ผมเป็น PM ของ Project SLIS · กำลังจะ Phase 4 acceptance meeting (5 กรรมการ)
ดู acceptance-scenario.md · มี open items 5 ข้อ + committee fear profile

ช่วยผม design Evidence Pack 8 documents (per Committee De-risking method) ·
ระบุว่าแต่ละ document address fear ของกรรมการคนไหน:

| # | Document | Content summary | Addresses fear of |
|---|---|---|---|

จำกัด 1 document per row · 1 line per cell · 8 rows ทั้งหมด
```

**STOP — ตรวจ output**

ต้องมีครบ 8 rows + mapping ระหว่าง doc กับ fear ของกรรมการต้องสมเหตุสมผล

### ACTION 3 · 3-Option Decision · draft เองก่อนแล้วให้ AI critique

**ลองคิดเองก่อน อย่าเพิ่งถาม AI** ใช้เวลา 2-3 นาที:

จาก 5 open items ของ SLIS scenario · คุณจะ recommend Option A, B, หรือ C? เขียน rationale 3 bullets

**STOP — paste ให้ Claude critique**

```
ผม draft 3-Option decision สำหรับ SLIS acceptance ดังนี้:

[paste draft]

Critique draft ผม:
- Reasoning sound ไหม?
- มี anti-pattern ไหม? (เช่น default Option B โดยไม่ชั่ง backfire risk)
- ถ้า SLIS = 5 open items · stretched · ถูกผลักไป Option C ดีกว่าหรือไม่?
```

→ จุดสำคัญคือ Claude **ไม่ใช่ write-from-scratch** · เป็น Claude critique draft ของคุณครับ (anti-ghostwrite discipline)

### ACTION 4 · Cite ระเบียบฯ ข้อ 175 ใน MOM

ใน Claude Code · พิมพ์:

```
Draft citation paragraph สำหรับ MOM acceptance meeting
ที่อ้างถึง ระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้างฯ พ.ศ. 2560 ข้อ 175 (5)
ใน tone formal · ระบุว่าเป็น "ตรวจรับโดยมีข้อสังเกต" + ข้อสังเกต 5 ข้อข้างต้น
```

**STOP — Citation ต้องครบ 3 ส่วน**

<details>
<summary>📋 เฉลย</summary>

- ระบุ "ระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560 ข้อ 175 (5)"
- Acknowledge ว่าทำตาม ม.121 (โดยสุจริต + ตามอำนาจ + ตามระเบียบ)
- ระบุการ track "ข้อสังเกต" ใน RAID register + report ในประชุมเดือนถัดไป

</details>

---

## ✅ Checkpoint (5 นาที)

ตรวจ 6 ข้อใน [`checkpoint.md`](checkpoint.md) ก่อนไป Lesson 5 ครับ

---

## 📍 ก้าวต่อไป · Lesson 5 — Phase 5 Closure & Hypercare (ปิด narrative arc)

```
Start Lesson 5
```

หรือเปิด [`../Lesson-5-Closure-Learning/README.md`](../Lesson-5-Closure-Learning/README.md) ตรงๆ ก็ได้

**ที่จะได้ใน Lesson 5:**

- จะเดิน Phase 5 ใน 2 ส่วน — 5.1 Hypercare Gap Analysis + 5.2 Lessons Learned AI KB
- จะได้ทำ F-/L-/I- 2-step reflection ซึ่งเป็น crown jewel ของ phase นี้
- ปิด narrative arc ของ SLIS engagement ที่ทำมาทั้ง 5 lessons — engagement ถัดไปจะเริ่มได้เร็วกว่าเดิม

---

## 🆘 ติดตรงไหน?

```
/start-onboarding stuck <สิ่งที่ติด>
```

หรือเปิด [`qa.md`](qa.md) ก่อนก็ได้ครับ
