<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# ThaiGOV GuideBook — Step-by-Step PM Operational Manual

> **คู่มือทำงานจริงสำหรับ PM ที่ทำโปรเจค IT กับหน่วยงานราชการไทย**
>
> **For:** Project Manager · ทั้งฝั่ง vendor ที่รับงานราชการ และฝั่ง customer (PM ของหน่วยงานเอง)
> **Style:** Chronological · เดินตาม timeline ของโปรเจคจริงตั้งแต่วันที่ TOR ลงโต๊ะถึงวันที่ปล่อย retention
> **Version:** 1.0 (2026-05-18 · ships with WWS Framework v1.4.4+)
> **Relation to WWS Framework:** เป็น operational view ของ 5-Phase framework — เน้น "วันนี้ต้องทำอะไรต่อ" มากกว่า "framework architecture"
> **Companion documents:**
> - [`GUIDEBOOK.md`](../GUIDEBOOK.md) — Framework architecture + why
> - [`IO-REFERENCE.md`](IO-REFERENCE.md) — Flat IO table (sub-task → input/output)
> - [`Onboarding-Course/`](../Onboarding-Course/) — Interactive 7-lesson course

---

## 📖 วิธีใช้คู่มือเล่มนี้

### คู่มือเล่มนี้คืออะไร

ถ้าคุณเป็น PM ที่เพิ่งจะรับงานกับราชการไทยครั้งแรก คู่มือเล่มนี้ตอบคำถามว่า:

> **"พรุ่งนี้ผมต้องทำอะไรต่อ? แล้วต่อจากนั้น? แล้วต่อจากนั้นอีก?"**

ไม่ใช่คำถามเชิงปรัชญาว่า framework คืออะไร · ไม่ใช่ภาพรวมเชิง academic · เป็น operational checklist ที่ทำตามได้เลย

### โครงสร้าง

แบ่งเป็น **14 stages** ตาม timeline จริงของโปรเจค:

```
[A] Pre-Award                  →  [B] Contract Signing
[C] Pre-Kickoff Preparation    →  [D] Project Kickoff
[E] Phase 1 — TOR Decode       →  [F] Phase 2 — Planning & SoW
[G] Requirement Refinement     →  [H] FSD/SRS Documentation
[I] System Design + ADR        →  [J] Build/Development Phase
[K] UAT Preparation            →  [L] UAT Execution + Committee Acceptance
[M] Go-Live + Hypercare        →  [N] Closure + Retention Release
```

แต่ละ stage จะมี:

- **เมื่อไหร่ทำ** (trigger event + ระยะเวลา)
- **ใครเป็นคนทำ** (PM, SA, BA, Vendor, Customer, Committee)
- **Input — ต้องมีอะไรในมือก่อนเริ่ม**
- **Action ทีละขั้น** (numbered list ของกิจกรรม)
- **Meetings ที่ต้องจัด** (with agenda template)
- **Documents ที่ต้องผลิต** (with naming convention)
- **Sign-off ที่ต้องเก็บ** (ใครต้องเซ็น)
- **Output → ส่งให้ใครต่อ**
- **Common pitfalls** (ที่ Thai gov เจอบ่อย)
- **ระเบียบ/กฎหมายที่อ้างได้** (ถ้ามี)

### Notation ที่ใช้

| สัญลักษณ์ | หมายความว่า |
|---|---|
| 📥 | Input — สิ่งที่ต้องมีก่อนเริ่ม stage นี้ |
| 📤 | Output — สิ่งที่จะออกมาจาก stage นี้ |
| 🤝 | Meeting — ต้องจัดประชุม |
| ✍️ | Sign-off — ต้องมีลายเซ็น |
| ⚠️ | Pitfall — จุดพลาดที่เจอบ่อย |
| 🇹🇭 | Thai-specific — เฉพาะบริบทไทย / ระเบียบราชการ |
| 📋 | Document deliverable |
| 🛠 | AI prompt / skill ที่ใช้ได้ใน WWS Framework |

### Mode ที่คู่มือเล่มนี้ครอบ

คู่มือเล่มนี้เขียนสำหรับ **mode `live + bid`** — เป็น engagement ใหม่ที่ผ่านการ bid มาแล้ว · เซ็นสัญญาเรียบร้อย · เดิน 5 phases เต็ม

ถ้าคุณรัน mode อื่น (audit, historical, learning) อ่านได้แต่ skip stage ที่ไม่เกี่ยวข้องตามที่ระบุไว้แต่ละ stage

---

## ⏱ Timeline ภาพรวม (สำหรับโปรเจค 18 เดือน · 80 ลบ.)

```
เดือนที่:        0────1────2────3────4────5────6────7────8────9────10───11───12───13───14───15───16───17───18
                 │                                                                                          │
[A] Pre-Award    ▓▓ (3-6 เดือนก่อนถึงตรงนี้)                                                                │
[B] Contract Sign│
[C] Pre-Kickoff  │▓
[D] Kickoff      │  ▓
[E] TOR Decode   │  ▓▓▓▓
[F] Plan + SoW   │      ▓▓▓▓▓▓
[G] Req Refine   │      ▓▓▓▓▓▓ (overlap กับ F)
[H] FSD/SRS      │           ▓▓▓▓▓▓
[I] Sys Design   │              ▓▓▓▓
[J] Build/Dev    │                  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
[K] UAT Prep     │                                                  ▓▓▓
[L] UAT + Accept │                                                     ▓▓▓▓
[M] Go-Live      │                                                          ▓▓
[N] Hypercare    │                                                            ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
                                                                                                  │
                                                                                       Retention release
                                                                                       (~เดือน 30)
```

**ขั้นตอน critical path:**

1. **เดือน 0-1:** Pre-Kickoff + Kickoff
2. **เดือน 1-3:** TOR Decode + Plan + SoW + เริ่ม Requirement Refinement
3. **เดือน 2-5:** FSD/SRS + System Design + ADR (overlap กับ Req Refine)
4. **เดือน 5-15:** Build (รวม sprint, walkthrough, mid-build review, audit)
5. **เดือน 15-17:** UAT + Committee Acceptance + Go-Live
6. **เดือน 17-30:** Hypercare (12 เดือนตาม warranty) → Retention release

---

# Part A — Pre-Award (ก่อนเซ็นสัญญา)

> **เมื่อไหร่:** 3-6 เดือนก่อน contract signing
> **ใครทำ:** Bid team ของ vendor (PM อาจร่วมหรือเข้ามาทีหลัง)
> **คู่มือเล่มนี้ครอบเฉพาะ:** ถ้า PM ถูกบรรจุก่อน award แล้วได้อ่าน TOR ตอนนี้

ถ้าคุณเป็น PM ที่เพิ่งถูก assign **หลัง** award แล้ว → ข้ามไปอ่าน **[Part B](#part-b--contract-signing)** เลยครับ

## A.1 ถ้าได้อ่าน TOR ก่อน Submission

### 📥 Input ที่มี

- TOR ฉบับร่างที่ประกาศ (จาก e-GP หรือเว็บหน่วยงาน)
- Annex (Tech-Spec, BoQ, Penalty schedule, Hardware spec, Data model)
- เอกสารชี้แจง (ถ้ามีคำถามที่หน่วยงานตอบกลับ vendor list)
- กรอบงบประมาณ + timeline ที่ระบุใน TOR

### Action

**Step A.1.1 — Scan ambiguity แบบเบื้องต้น** (1-2 วัน)

- ใช้ checklist `_shared/checklists/AI-Output-Human-Verification.md` กับ TOR
- หา keyword พวก "ไม่น้อยกว่า / เทียบเท่า / ตามที่กำหนด / ตามมาตรฐาน" — เป็น blocker สำหรับ scope dispute หลัง award
- 🛠 ใช้ `/wws compliance-check` skill scan keyword traps

**Step A.1.2 — ตั้งคำถาม clarification ก่อนหมดเวลาขอชี้แจง**

- ตามระเบียบ e-bidding · vendor ต้องส่งคำถามชี้แจงภายในเวลาที่กำหนด (มัก 3-5 วันก่อนเปิดซอง)
- คำถามต้อง formal + ผ่าน e-GP / fax ตามที่ TOR ระบุ
- 📋 Document: `pre-bid-clarification-letter.docx`

**Step A.1.3 — Pre-bid site survey** (ถ้า TOR เปิด)

- บาง TOR อนุญาตให้ vendor เข้าดู site ก่อน bid
- เก็บข้อมูลที่ TOR ไม่ระบุ: hardware ที่ existing, network topology, integration partner
- 📋 Document: `pre-bid-site-survey-notes.md`

### ⚠️ Pitfalls

- ❌ คิดว่า "ค่อยถามตอน kickoff" — clarification หลัง award ใช้ argue scope ไม่ได้ตามระเบียบ (กลายเป็น change order)
- ❌ ส่งคำถามผ่าน email/Line — ไม่นับ formal · ใช้ defense ไม่ได้
- ❌ Skip site survey — เจอ hardware existing ตอนหลังที่ TOR ไม่ระบุ = scope creep

---

# Part B — Contract Signing (วันเซ็นสัญญา)

> **Trigger:** หน่วยงาน issue หนังสือแจ้งผล bid winner
> **ระยะเวลา:** 7-30 วันหลังประกาศผล (ตามระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้าง พ.ศ. 2560 ข้อ 161)

## B.1 เอกสารที่ต้องเตรียม

📋 **Documents ฝั่ง vendor:**

- สัญญาฉบับที่ลงนามแล้ว (ทุกหน้ามีลายเซ็นทั้ง 2 ฝ่าย + พยาน + ตราประทับ)
- หนังสือค้ำประกันสัญญา (5% ของวงเงิน · ตามระเบียบฯ ข้อ 167)
- หนังสือมอบอำนาจ (กรณีไม่ใช่กรรมการ บริษัทเซ็นเอง)
- สำเนาทะเบียนพาณิชย์ / หนังสือรับรองกระทรวงพาณิชย์
- สำเนาประจำตัวประชาชนของผู้ลงนาม

📋 **Documents ฝั่งหน่วยงาน:**

- หนังสือแจ้งผลการคัดเลือก (เลขที่หนังสือ + ลงวันที่)
- คำสั่งแต่งตั้งคณะกรรมการตรวจรับพัสดุ (จะใช้ใน Phase 4)
- คำสั่งแต่งตั้งผู้ควบคุมงาน (Project Owner ฝั่งหน่วยงาน)

## B.2 จุดที่ต้องตรวจก่อนเซ็น

🇹🇭 **ตรวจ 8 จุดนี้ใน contract draft ก่อนเซ็น:**

1. **วงเงิน + งวดการชำระเงิน** ตรงกับที่ bid ไหม
2. **Timeline** (วันเริ่ม + วันสิ้นสุด + งวดงาน)
3. **ขอบเขตงาน** อ้างอิง TOR ฉบับไหน (วันที่ + เลขเอกสาร)
4. **ค่าปรับ** (รายวัน + max cap)
5. **Warranty** กี่เดือน · ครอบคลุมอะไร
6. **Retention** กี่ % (มัก 5-10% ของแต่ละงวด)
7. **ค้ำประกัน** ระยะเวลา · เงื่อนไขคืน
8. **Penalty for early termination** · เหตุยกเลิกสัญญา

### ⚠️ Pitfalls

- ❌ เซ็นโดยไม่อ่าน annex ทุกฉบับ — ปกติ TOR ระบุ "เอกสารแนบเป็นส่วนหนึ่งของสัญญา"
- ❌ เซ็นที่ "วันเริ่มสัญญา" ก่อนเปิดงาน physical — clock เริ่มนับทันที
- 🇹🇭 ⚠️ **หนังสือค้ำประกันต้องส่งภายใน 7 วันหลัง notice of award** — ไม่งั้นริบ bid bond

---

# Part C — Pre-Kickoff Preparation (สัปดาห์แรกหลังเซ็น)

> **ระยะเวลา:** 7-14 วันหลัง contract signing · ก่อน formal kickoff
> **ใครทำ:** PM (vendor) + PM (customer) + SA (vendor)

## C.1 ภารกิจของสัปดาห์แรก

### 📥 Input ที่มี

- สัญญาที่เซ็นแล้ว + annex ทั้งหมด
- TOR ฉบับสุดท้าย (revision หลังชี้แจง · ถ้ามี)
- รายชื่อกรรมการตรวจรับ 5 ท่าน
- รายชื่อ project owner ฝั่งหน่วยงาน

### Action

**Step C.1.1 — Internal handoff meeting** (ฝั่ง vendor) — 1 วัน

- Bid team ส่งมอบให้ delivery team
- 🤝 **Meeting:** "Bid-to-Delivery Handoff"
  - **เข้าร่วม:** Bid lead, PM, SA, Tech Lead, Account Manager
  - **Agenda:** (1) Walk through bid proposal (2) Q&A ความคาดหวังที่ promise ไว้ (3) Risk transfer
- 📋 **Output:** `bid-to-delivery-handoff-MOM.md`

**Step C.1.2 — กำหนด team structure ภายใน** — 1 วัน

- จัด workstream ตาม WBS เบื้องต้น (เช่น Backend / Frontend / Integration / Hardware / QA)
- 📋 **Output:** `team-structure-v0.md` (จะ formalize เป็น RACI ใน Phase 2.3)

**Step C.1.3 — ติดต่อ Project Owner ฝั่งหน่วยงาน** — 1-2 วัน

- โทร + ส่ง email + ทำหนังสือทางการ formally แจ้งทีมที่จะทำงานด้วย
- 📋 **Document:** `project-team-introduction-letter.docx`
  - ระบุ: ชื่อ PM, SA, Tech Lead, Account Manager + เบอร์ติดต่อ + email
  - ส่งผ่าน: สารบรรณ (ลงเลขรับ)

**Step C.1.4 — ขอเข้าพบเพื่อ Pre-Kickoff** — 2-3 วัน

- 📋 **Document:** `request-pre-kickoff-meeting.docx`
  - เสนอ 2-3 วันที่สะดวก
  - ระบุวัตถุประสงค์: "เพื่อหารือก่อน Project Kickoff อย่างเป็นทางการ"
  - ส่งผ่าน: สารบรรณ

**Step C.1.5 — ขอเข้าศึกษา site (ถ้ายังไม่ได้ทำ)** — 1-3 วัน

- 📋 **Document:** `site-survey-request-letter.docx`
- ขอเอกสารเพิ่ม: network diagram, existing hardware inventory, integration partner contact

### 📤 Output ของ Part C

- Internal team formed + ready
- Customer contacted formally
- Pre-kickoff meeting scheduled

### ⚠️ Pitfalls

- ❌ ส่ง email ตรงไปยังเจ้าหน้าที่โดยไม่ผ่านสารบรรณ — ไม่นับ formal communication
- 🇹🇭 ⚠️ **หนังสือทุกฉบับต้องมีเลขที่หนังสือ + ลงวันที่ + ผ่าน + เรียน** ตามระเบียบสำนักนายกฯ ว่าด้วยงานสารบรรณ พ.ศ. 2526
- ❌ ส่งทีมที่ไม่ตรงกับที่ bid มา (เปลี่ยน key personnel) — ผิดสัญญา · ต้องขออนุญาตเป็นลายลักษณ์อักษร

---

# Part D — Project Kickoff (สัปดาห์ที่ 2-3)

> **Trigger:** Pre-kickoff prep เสร็จ + เจ้าหน้าที่หน่วยงานพร้อม
> **ระยะเวลา:** 1 วัน (formal meeting) + 3-5 วัน prep
> **ใครเข้า:** PM × 2 (ทั้ง 2 ฝ่าย) + SA + Tech Lead + Project Owner + กรรมการตรวจรับ (สังเกตการณ์) + ทีมหลักของหน่วยงาน

## D.1 ก่อน Kickoff Meeting (Prep · 3-5 วัน)

### 📋 เอกสารที่ต้องเตรียมล่วงหน้า

| Document | Purpose | ผู้เตรียม |
|---|---|---|
| `project-charter-v1.docx` | สรุปขอบเขต, งบประมาณ, timeline, team | PM (vendor) |
| `kickoff-agenda.docx` | วาระประชุม (เสนอให้หน่วยงานเห็นชอบล่วงหน้า) | PM (vendor) |
| `kickoff-presentation.pptx` | Slide deck สำหรับ present | PM + SA |
| `communication-plan-v0.md` | ช่องทาง + ความถี่ในการรายงาน | PM |
| `escalation-matrix-v0.md` | ใครติดต่อใครเมื่อมีปัญหา | PM |
| `risk-register-v0.md` (initial 5-10 risks) | risk ที่รู้ตั้งแต่ bid + risk จาก TOR ambiguity | PM + SA |

### Action

**Step D.1.1 — ส่ง Kickoff Package ล่วงหน้า 3-5 วัน**

- 📋 **Document:** `kickoff-package-v1.zip`
- ส่งผ่านสารบรรณ + email ทั้ง 2 ทาง
- ในนั้นมี: agenda, charter, slide deck preview, attendee list

**Step D.1.2 — Confirm attendee list 24 ชม. ก่อนประชุม**

- โทร/email ยืนยันแต่ละท่าน
- ขอ list ฝั่งหน่วยงานที่จะเข้า (ปกติคณะกรรมการตรวจรับมาฟังด้วย)

## D.2 Kickoff Meeting (ตัวจริง)

### 🤝 Meeting Structure

**ระยะเวลา:** 2-3 ชั่วโมง · 1 ห้องประชุม

### Agenda Template

```
1. กล่าวเปิด (Project Owner หรือ ผอ. ฝั่งหน่วยงาน)           — 5 นาที
2. แนะนำทีม (ทั้ง 2 ฝ่าย)                                       — 10 นาที
3. Review ขอบเขตงานตาม TOR + สัญญา                           — 30 นาที
4. Present แผนการดำเนินงานเบื้องต้น (CPM + งวดงาน)              — 30 นาที
5. Risk Register รอบแรก + Assumption ที่อยากให้ confirm        — 20 นาที
6. Communication Plan + Escalation Matrix                       — 15 นาที
7. Walkthrough Calendar + Progress Report Cadence              — 15 นาที
8. ข้อกำหนดที่ขอ clarify (จาก TOR ambiguity)                    — 20 นาที
9. Sign Project Charter                                          — 10 นาที
10. ปิดประชุม                                                    — 5 นาที
```

### ✍️ Sign-off ที่ต้องเก็บใน Kickoff

| Document | ใครเซ็น |
|---|---|
| `kickoff-mom.docx` (MOM ของ Kickoff Meeting) | PM ทั้ง 2 ฝ่าย + Project Owner หน่วยงาน |
| `project-charter-v1.docx` (signed) | PM ทั้ง 2 ฝ่าย + Project Owner |
| `communication-plan-v1.md` (signed) | PM ทั้ง 2 ฝ่าย |
| `assumption-confirmation-letter.docx` | Project Owner หน่วยงาน |

### 📤 Output ของ Kickoff Stage

1. **`kickoff-mom.docx`** — MOM ทางการ (ต้องส่ง draft ภายใน 3 วันทำการ ให้ทั้ง 2 ฝ่าย review · final ภายใน 7 วัน)
2. **`project-charter-signed.pdf`** — เป็น artifact หลักที่อ้างถึงตลอด project
3. **Authorized contact list** — ใครติดต่อใคร · ผ่านช่องทางไหน
4. **Kickoff broadcast** ใน communication channel ที่ทั้งทีมรู้เริ่มงานจริง

### ⚠️ Pitfalls

- ❌ ไม่ทำ MOM — kickoff = formal milestone · ต้องมี MOM signed ทุกครั้ง
- ❌ ทำ MOM แต่ไม่ confirm assumption — assumption ที่ไม่ confirm กลายเป็น scope dispute ตอน UAT
- ❌ Skip กรรมการตรวจรับ — ควรเชิญมาสังเกตการณ์ตั้งแต่ kickoff · จะรู้จัก project ก่อน Phase 4
- 🇹🇭 ⚠️ **เลขที่ MOM ต้องเป็นเลขที่หนังสือทางการของฝั่งหน่วยงาน** (ฝั่ง vendor ส่ง draft · หน่วยงานออกเลข)

---

# Part E — Phase 1 — TOR Decode + Compliance (สัปดาห์ที่ 3-6)

> **Mapping:** WWS Framework Phase 1 (Pre-Project & TOR Decoding)
> **ระยะเวลา:** 14 working days (~3 สัปดาห์)
> **Mission:** Decode TOR อย่างละเอียด · ระบุจุดกำกวม · สร้าง RTM baseline · ระบุ compliance gap
> **Output ที่จะมีตอนปิด phase:** ~16 artifacts รวม RTM v1.0, Compliance Checklist, Boundary Matrix, signed Phase 1 exit

## E.1 TOR Ingestion (Day 1-7 ของ Phase 1)

### Step E.1.1 — RAW Intake (Day 1 ตอนเช้า)

- **Action:** Classify ทุกเอกสาร (primary TOR vs annex) · log provenance + checksum
- **Tool:** 🛠 AI prompt `01-classify-documents`
- 📥 **Input:** TOR.pdf, annex 5 ไฟล์ (BoQ, Tech-Spec, Penalty, DataModel, Hardware)
- 📤 **Output:** `inventory.yaml`
- **Why:** Bid-response 3-layer pattern marker (TOR vs bidder-ack vs bidder-response)

### Step E.1.2 — Section Extraction (Day 1-2)

- **Action:** Parse TOR เป็น sections มาตรฐาน (intro, scope, functional, NFR, deliverable, criteria, penalty, annex refs)
- **Tool:** 🛠 AI prompt `02-section-extraction`
- 📤 **Output:** `sections.yaml` + ไฟล์ MD แยกราย section
- 🇹🇭 **Why:** จับ section convention TOR ไทย ("ขอบเขตของงาน", "หลักเกณฑ์การตรวจรับ", "ค่าปรับ")

### Step E.1.3 — Deliverable Reconciliation (Day 2) 🇹🇭 Crown Jewel

- **Action:** Detect "บริษัทฯ รับทราบ" / "ทางบริษัทเสนอ..." · classify clause (TOR / bidder-ack / bidder-response) · ระบุ delta
- **Tool:** 🛠 AI prompt `03-bid-response-layer-detection`
- 📤 **Output:** `bid-response-layers.yaml` — typical 156 clauses, ~23 deltas flagged
- **Why:** กัน Phase 4 ตรวจรับเจอ vendor commit เกิน scope แล้ว committee argue ลด payment

### Step E.1.4 — Requirement Tokenization (Day 2-3)

- **Action:** แตก section → REQ-001, REQ-002, ... · attributes: must/should, category, priority, tor_reference
- **Tool:** 🛠 AI prompt `04-requirement-tokenization`
- 📤 **Output:** `RTM.yaml` v0.1 — 156 REQs structured
- **Why:** `tor_reference` (section + page) = audit-friendly · ตอบ สตง./ป.ป.ช./ITA audit ได้

### Step E.1.5 — Ambiguity Detection (Day 3) 🇹🇭 Crown Jewel

- **Action:** สแกนคำกำกวม keyword-triggered: **"รายงาน", "ทดสอบ", "รับประกัน", "ค่าปรับ", "ฝึกอบรม", "เข้ารหัส"** ที่ไม่มี pass criteria เชิงปริมาณ + flag `ตามที่[หน่วยงาน]กำหนด` = circular reference
- **Tool:** 🛠 AI prompt `05-ambiguity-detection` + `/wws compliance-check` skill
- 📤 **Output:** `ambiguity-queue.yaml` — typical ~37 จุด (12 blocker, 18 major, 7 minor)

### Step E.1.6 — Glossary Extraction (Day 3)

- **Action:** สกัด term 6 หมวด — system_name (e-GP, ThaID, GFMIS), acronym, regulation, role, process, data_term
- **Tool:** 🛠 AI prompt `06-glossary-extraction`
- 📤 **Output:** `glossary.yaml` (~87 terms) + `glossary-unknowns.md` (~8 terms ต้อง clarify)

### Step E.1.7 — Tech Assumption Extraction (Day 3-4) 🆕 SA-owned

- **Action:** SA อ่าน TOR ลึก · สกัด 6 หมวด — hard_constraints, soft_assumptions, integrations, data_constraints, security_compliance, performance
- **Tool:** 🛠 AI prompt `11-tech-assumption-extraction`
- 📤 **Output:** `tech-assumptions.yaml` + `tech-assumptions.md` (1 หน้า brief)
- **Owner:** SA · PM facilitate
- **Why:** กัน "PM แตก WBS ลืม infra task"

### Step E.1.8 — Stakeholder Map (Day 4) 🇹🇭 Crown Jewel

- **Action:** Map 2-tier governance — funding tier vs operational tier · acceptance committee 5 ท่านพร้อม role · vendor consortium split · power-interest grid
- **Tool:** 🛠 AI prompt `07-stakeholder-extraction` + Visitor Pattern (Curious Learner persona)
- 📤 **Output:** `stakeholders.yaml` — typical ~22 stakeholders

### Step E.1.9 — Clarification Drafting (Day 4-5)

- **Action:** รวบรวม formal clarification doc · format ตามระเบียบงานสารบรรณ (เลขที่หนังสือ · ผ่าน · เรียน)
- **Tool:** 🛠 AI prompt `08-clarification-drafting`
- 📤 **Output:** `clarification-questions.md` (~47 Q, blocker 18 ข้อ)
- **Action ต่อ:** ส่งหนังสือทางการให้หน่วยงาน · ผ่านสารบรรณ
- ✍️ **Sign-off:** PM ของ vendor (เป็นผู้ส่ง)

### Step E.1.10 — Briefing Pack (Day 5)

- **Action:** สังเคราะห์ output ทั้งหมดเป็น 1 หน้า team briefing — top 5 risks, top 5 decisions, top 5 questions
- 📤 **Output:** `briefing-pack.md`
- **Use:** Kickoff สำหรับทีมทั้ง vendor + customer ที่ยังไม่ได้อ่าน TOR ละเอียด

### Step E.1.11 — Tech Scale Scan (optional, Day 5-6) 🆕 SA-owned

- **Action:** SA scan 10 scale signals — user_volume, geo, integration_count, real_time, mobile, availability, data, compliance, public_facing, vendor_consortium
- **Tool:** 🛠 AI prompt `10-tech-scale-scan`
- 📤 **Output:** `tech-scale-scan.yaml` · verdict X-Large/Large/Medium/Small + PM action

> 🤝 **End of 1.1 → Tech Lead Interface Boundary #1**
>
> PM + SA นั่งคุยกัน 60 นาที · ใช้ sign-off form สำหรับ "tech assumption handoff" ที่จะส่งเข้า Phase 2

## E.2 RTM Consolidation (Day 7-9)

### Action

**Step E.2.1 — Enrich RTM** (3 days)

- Enrich field 8 ตัวต่อ REQ — acceptance_criteria, linked_clarification, vendor_commit_status, test_strategy, ownership_role, etc.
- 📥 **Input:** RTM v0.1 (จาก E.1.4)
- 📤 **Output:** `RTM.yaml` v1.0 frozen — 156 REQs · traceable กลับ TOR section 100%
- **Owner:** PM + BA
- ✍️ **Sign-off:** PM (เป็น baseline ใช้ตลอด project)

## E.3 Compliance Checklist (Day 9-11) 🇹🇭 Crown Jewel

### Step E.3.1 — Regulatory Inventory

- List กฎหมายที่ apply:
  - **พรบ.การจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560** — สัญญา · งวดงาน · ค่าปรับ · ตรวจรับ
  - **PDPA (พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562)** — ถ้ามี personal data
  - **พ.ร.บ.ว่าด้วยการกระทำความผิดเกี่ยวกับคอมพิวเตอร์** — log retention, security
  - **ITA (Integrity & Transparency Assessment)** — ป.ป.ช. quarterly
  - **ระเบียบสำนักนายกฯ ว่าด้วยงานสารบรรณ พ.ศ. 2526** — เอกสารทางการ
  - **ระเบียบกระทรวงการคลังว่าด้วยการเบิกจ่ายเงิน** (ถ้าเกี่ยวข้อง)

### Step E.3.2 — Compliance Traceability Matrix

- Map: กฎหมาย → REQ → evidence
- 📤 **Output:** `compliance-checklist.yaml` (~94 items)
- **Tool:** 🛠 `_shared/crosswalk/ThaiGov-Legal-Map.md` + AI prompt `09-compliance-check`

### Step E.3.3 — Risk Register Seed

- Seed risk จาก: ambiguity + compliance gap + stakeholder politics + tech assumption open questions
- 📤 **Output:** `risk-register-v1.md` (typical 20-30 risks)

## E.4 Boundary Matrix Synthesis (Day 11-13)

### Action

- กำหนด in-scope vs out-of-scope · ตารางต่อ category (functional, NFR, integration, data, security, operations, training, documentation, warranty)
- ระบุ IN / OUT / OPTIONAL พร้อม TOR clause + bid-response delta
- 📤 **Output:** `boundary-matrix.md` ที่ PM + vendor lead เซ็น = **contract scope baseline**
- ✍️ **Sign-off:** PM + Vendor Lead

> **Why critical:** ตอน committee acceptance ใช้ argue "out-of-scope X · ตามที่ระบุ Boundary Matrix v1.0 signed YYYY-MM-DD"

## E.5 Phase 1 Exit (Day 13-14)

### 🤝 Phase 1 Exit Meeting

- **เข้าร่วม:** PM × 2 ฝ่าย, SA, Tech Lead, Customer Project Owner
- **Tool:** 🛠 `/wws phase-exit` skill (mode `live+bid` · 38 criteria checklist)
- **Decision:** GO / NO-GO ไป Phase 2

### ✍️ Sign-off

- 📋 **Document:** `phase-1-exit-signoff.md`
- เซ็นโดย: PM (vendor) + PM (customer) + Tech Lead + Project Owner

### 📤 Output ของ Part E (Phase 1)

**~16 artifacts หลัก:**

1. `inventory.yaml`
2. `sections.yaml` + per-section MD
3. `bid-response-layers.yaml` 🇹🇭
4. `RTM.yaml` v1.0
5. `ambiguity-queue.yaml` 🇹🇭
6. `glossary.yaml` + `glossary-unknowns.md`
7. `tech-assumptions.yaml` 🆕
8. `tech-scale-scan.yaml` 🆕 (optional)
9. `stakeholders.yaml` 🇹🇭
10. `clarification-questions.md` (formal letter ส่งแล้ว)
11. `briefing-pack.md`
12. `compliance-checklist.yaml` 🇹🇭
13. `risk-register-v1.md`
14. `boundary-matrix.md` ✍️ signed
15. `phase-1-exit-signoff.md` ✍️ signed
16. Tech Lead Interface Boundary #1 sign-off form ✍️

---

# Part F — Phase 2 — Master Planning + SoW (สัปดาห์ที่ 6-12)

> **Mapping:** WWS Framework Phase 2 (Master Planning)
> **ระยะเวลา:** 4-6 สัปดาห์ (parallel กับ Part G ที่เริ่ม overlap)
> **Mission:** สร้าง CPM schedule baseline · FSD/SoW · System Design + ADR · Resource Plan
> **Output:** ทุกอย่างที่ vendor commit · customer ตรวจรับได้ · Phase 3 build จากนี้

## F.1 Master Schedule CPM (Day 14-23 · 10 วัน)

### Step F.1.1 — WBS Decomposition (Day 14-16)

- 📥 **Input:** RTM v1.0 + tech-assumptions + boundary matrix
- **Action:** แตก WBS · activity · dependency · estimate duration · load resource · CPM · milestone linkage
- 📤 **Output:**
  - `wbs.xlsx`
  - `cpm-schedule.xlsx` (หรือ MS Project)
  - `dependency-map.md`
  - `critical-path-analysis.md`
  - `milestone-plan.md`
- **Owner:** PM + Tech Lead (advise)

### 🇹🇭 Step F.1.2 — Milestone Linkage to งวดงาน

**สำคัญ:** Thai gov มัก break payment เป็น 4-6 งวด ต่อ project

**Pattern ปกติ:**

| งวด | % เงิน | Deliverable Trigger | เมื่อไหร่ |
|---|---|---|---|
| งวด 1 | 15-20% | Kickoff + Phase 1 Exit + Phase 2 Plan signed | สัปดาห์ที่ 8-10 |
| งวด 2 | 20-25% | FSD signed + System Design + ADR set | สัปดาห์ที่ 14-16 |
| งวด 3 | 20-25% | Mid-build review pass + integration test pass | สัปดาห์ที่ 32-40 |
| งวด 4 | 20-25% | UAT pass + PenTest cert | สัปดาห์ที่ 60-65 |
| งวด 5 (acceptance) | 10-15% | Committee acceptance MOM signed | สัปดาห์ที่ 65-70 |
| งวด 6 (retention release) | 5-10% | หลัง warranty หมด | เดือนที่ 30 |

**Action:** Map milestone → งวด · ตามที่สัญญาระบุ
**Tool:** 🛠 `2.1.7 Milestone Linkage` (3-source: TOR + Contract + Acceptance Plan)
**📋 Output:** `milestone-linkage.yaml`

### Step F.1.3 — Baseline Sign-off (Day 22-23)

- Freeze schedule · เริ่ม change control
- ✍️ **Sign-off:** PM + Tech Lead + Customer Project Owner
- 📤 **Output:** `phase-2-baseline-signoff.md`

> 🤝 **Tech Lead Interface Boundary #2**
>
> ที่นี่จะมี **WBS Tech Review** (sub-task 2.1.7.5) ที่ SA + Tech Lead ทำ joint review · gated · ไม่ผ่านห้าม sign baseline

## F.2 FSD/SoW Drafting (Day 18-32 · 15 วัน · parallel)

### Step F.2.1 — FSD Outline (Day 18-19)

- 📥 **Input:** RTM v1.0 + tech-assumptions
- **Action:** สร้าง FSD outline · กำหนด section structure
- 📤 **Output:** `fsd-outline.md`

### Step F.2.2 — Functional Section Drafting (Day 19-22)

- 📥 **Input:** RTM (functional REQ)
- **Action:** Draft แต่ละ functional area
- 📤 **Output:** `fsd-functional.docx`

### Step F.2.3 — Non-Functional Spec (Day 22-24)

- 📥 **Input:** RTM (NFR)
- **Action:** Performance, security, scalability, availability specs
- 📤 **Output:** `fsd-nfr.docx`

### Step F.2.4 — Integration Spec (Day 24-26)

- 📥 **Input:** RTM (integration) + tech-assumptions integrations
- **Action:** Map API contract · sync/async · auth protocol · failure handling
- 📤 **Output:** `fsd-integration.docx`

### Step F.2.5 — Data Spec (Day 26-28)

- 📥 **Input:** RTM (data) + PDPA compliance map
- **Action:** Data model · retention · lifecycle · audit trail
- 📤 **Output:** `fsd-data.docx`

### Step F.2.6 — SoW Deliverable List (Day 28-29)

- 📥 **Input:** All FSD sections + งวดงาน structure
- **Action:** List ทุก deliverable พร้อม map → งวด
- 📤 **Output:** `sow.docx` + `sow-deliverables.md`

### Step F.2.7 — Acceptance Criteria per Deliverable (Day 29-31)

- **Action:** ทุก deliverable ต้องมี objective + measurable criteria
- ❌ ห้ามใช้คำ: "ดี" "สวย" "ใช้ง่าย" "ทันสมัย"
- ✅ ใช้คำ: "p95 response time < 2 วินาที at peak load", "uptime ≥ 99.5% per month"
- 📤 **Output:** `acceptance-criteria.xlsx`

### Step F.2.8 — Review Cycle (Day 31-32)

#### 🤝 FSD Review Meeting #1 (Internal)

- **เข้าร่วม:** PM, SA, Tech Lead, BA, QA Lead
- **Output:** internal review comments

#### 🤝 FSD Review Meeting #2 (with Customer)

- **เข้าร่วม:** PM × 2, SA, Tech Lead, Customer subject matter experts
- **Tool:** Walkthrough Approval method (90 นาที time-boxed)
- **Decision:** Accept / Accept with notes / Reject

### ✍️ FSD Sign-off

- 📋 **Document:** `fsd-reviewed-signed.md`
- เซ็นโดย: PM × 2 + Tech Lead + Project Owner

## F.3 System Design + ADR (Day 28-35 · ~1 สัปดาห์ · ทับ F.2 ตอนปลาย)

### Step F.3.1 — System Design Document 🆕 SA-owned

- **Owner:** SA
- 📥 **Input:** FSD baseline + tech-assumptions + RTM + WBS approved + NFR + integration spec + data spec
- **Action:** สังเคราะห์ออกมาเป็น:
  - **Component diagram** — ระบบประกอบด้วย module ไหนบ้าง
  - **Sequence diagram** 5-8 อัน — flow หลัก เช่น login, transaction, integration
  - **Deployment diagram** — environment, network, infrastructure
  - **Coverage matrix** — REQ → component map
- **Tool:** 🛠 AI prompt `13-system-design-adr` + template `_shared/templates/system-design.md.tmpl`
- 📤 **Output:** `system-design.md` + diagrams (PlantUML)

### Step F.3.2 — ADR Set 🆕 SA-owned

- **Owner:** SA
- **Action:** ทุก architectural decision ต้องมี ADR (Architecture Decision Record)
- ขั้นต่ำ 12-25 ADR per project ขนาด medium-large
- **Template:** `_shared/templates/adr-template.md.tmpl`
- 📤 **Output:** `adr/ADR-0001-*.md` ถึง `ADR-NNNN-*.md`
- **Why:** กัน "หลายเดือนผ่านไปจำไม่ได้ทำไมเลือก X" · audit-defensible · onboarding-friendly

### ✍️ Sign-off System Design + ADR

- เซ็นโดย: SA + Tech Lead + PM + Customer-side SA (ถ้ามี)
- 🤝 **Tech Lead Interface Boundary #3** — handoff package สำหรับ vendor build

## F.4 Resource Plan (Day 24-28 · 5 วัน · parallel)

- 📥 **Input:** WBS resource demand + stakeholders.yaml + ADR resource implications
- **Action:** กำหนด team composition · skill matrix · onboarding plan · contractor management · RACI matrix
- **Tool:** RACI table (v1.4.0 GLOSSARY § Roles & Personas)
- 📤 **Output:** `resource-plan.xlsx` + `raci-matrix.xlsx`

## F.5 Phase 2 Exit (Day 32)

### 🤝 Phase 2 Exit Meeting

- **Tool:** 🛠 `/wws phase-exit` skill
- 📥 **Input:** ทุก deliverable จาก F.1 + F.2 + F.3 + F.4
- ✍️ **Sign-off:** PM (vendor) + PM (customer) + Tech Lead + SA + Vendor Lead
- 📤 **Output:** `phase-2-exit-signoff.md`

### 🇹🇭 Progress Report ครั้งที่ 1 (Trigger งวด 1 payment)

หลัง Phase 2 sign · ทำ Progress Report ครั้งแรก:

📋 **Document:** `progress-report-01.docx`

โครงสร้าง:

1. ปก (เลขที่หนังสือ, วันที่, ผ่าน, เรียน)
2. สรุปสาระสำคัญ (1 หน้า)
3. ความก้าวหน้าตามแผน (% complete per WBS)
4. Deliverable ที่ส่งมอบ (link to artifacts)
5. Issues + Risks ที่ active
6. Action ที่ต้องการจากหน่วยงาน
7. แผนช่วงต่อไป
8. Annex: ทุก deliverable เป็นไฟล์แนบ

ส่งผ่าน: สารบรรณ → กรรมการตรวจรับ review → invoice งวด 1

### 📤 Output ของ Part F

- CPM baseline frozen
- FSD/SoW signed
- System Design + ~20 ADRs
- Acceptance criteria per deliverable
- Resource plan + RACI
- 🇹🇭 Progress Report 01 ส่งแล้ว · trigger งวด 1 payment

---

# Part G — Requirement Refinement (สัปดาห์ที่ 6-10 · overlap กับ F)

> **เมื่อไหร่:** เริ่มหลัง Phase 1 Exit · ทำ parallel กับ Phase 2 Planning
> **Mission:** เข้าพบเจ้าหน้าที่หน่วยงานทีละกลุ่ม · เก็บ requirement ที่ TOR ไม่ครอบ · resolve ambiguity

## G.1 ทำไมต้องมี Stage นี้

TOR ไทยมัก:

- ✅ ระบุ output ที่ต้องการ
- ⚠️ ไม่ระบุ business logic ใน detail
- ⚠️ ไม่ระบุ edge case
- ⚠️ ไม่ระบุ user role permission ละเอียด
- ⚠️ ไม่ระบุ data mapping ระหว่างระบบเก่า-ใหม่

ดังนั้น PM + BA ต้อง **เข้าพบเจ้าหน้าที่ "หน้างาน" จริง** เพื่อเก็บ requirement ที่หายไป

## G.2 Workshop Schedule

### Action

**Step G.2.1 — กำหนด workshop schedule** (1 สัปดาห์ก่อนเริ่ม)

- 📋 **Document:** `requirement-workshop-schedule.docx` — formal letter ขอเชิญ subject matter experts
- ขอจัด 1 workshop ต่อ module/function area

**Workshop topics ปกติ:**

| Workshop # | Topic | Attendees |
|---|---|---|
| 1 | User Management + Role/Permission | HR, IT Admin, Security Officer |
| 2 | Master Data Management | Domain experts |
| 3 | Core Business Process (Module A) | End-users + supervisor |
| 4 | Core Business Process (Module B) | End-users + supervisor |
| 5 | Reporting + Dashboard | Director, Analyst |
| 6 | Integration with Existing Systems | IT Officer + partner contact |
| 7 | Data Migration Strategy | DBA + data owner |
| 8 | Edge Cases + Exception Handling | End-users (senior) |

**Step G.2.2 — ส่งเอกสารล่วงหน้า 3-5 วันต่อ workshop**

- 📋 Workshop briefing pack (1-2 หน้า)
- ระบุ: วัตถุประสงค์, agenda, สิ่งที่อยากให้เจ้าหน้าที่เตรียมมา (ตัวอย่าง form, screenshot ระบบเก่า, ข้อกำหนดภายใน)

### 🤝 Workshop Structure (per topic)

- **ระยะเวลา:** 2-3 ชั่วโมง
- **Format:** Walkthrough + Q&A + Demo (ของระบบเก่า) + Whiteboard

**Agenda:**

```
1. Recap workshop ก่อนหน้า (ถ้ามี)                — 5 นาที
2. Topic introduction + RTM REQ ที่จะคุย           — 15 นาที
3. Walkthrough user journey ทีละ step              — 60 นาที
4. Edge case + exception handling                  — 30 นาที
5. Data point ที่ TOR ไม่ระบุ                       — 20 นาที
6. Open question + action items                    — 20 นาที
7. ปิด + confirm follow-up                         — 10 นาที
```

### Step G.2.3 — Capture + Document แต่ละ workshop

📋 **Per workshop:**

- `req-workshop-{N}-mom.md` — MOM with attendee + topic + decisions
- `req-additions-{N}.yaml` — new REQ ที่ surface ใน workshop (ID เริ่มที่ REQ-200+)
- `decisions-{N}.md` — สิ่งที่หน่วยงานตัดสินใจ (ขอบเขต, business rule)
- ✍️ **MOM signed by:** PM (vendor) + Lead attendee (หน่วยงาน) ภายใน 5 วันทำการ

### ✍️ Sign-off

ทุก workshop ต้องมี:

- MOM ที่ signed
- Action item list ที่ track ใน RAID register

## G.3 Update RTM v1.0 → v1.1

หลัง workshop ครบ:

- **Action:** Merge `req-additions-*.yaml` เข้า RTM
- 📤 **Output:** `RTM.yaml` v1.1 (+ new REQs · typical +30-60 REQs จาก workshop)
- 📋 **Document:** `RTM-changelog.md` — log การเปลี่ยนแปลง · เพื่อ defensible ตอน acceptance

### ⚠️ Pitfalls

- ❌ Skip workshop เพราะ "TOR ครบแล้ว" — TOR ไม่ครบเสมอ · เจอตอน UAT แพงกว่าเจอตอน workshop
- ❌ ทำ workshop แต่ไม่ผลิต MOM — ไม่มี audit trail · เจ้าหน้าที่ปฏิเสธทีหลังได้
- ❌ ไม่เชิญ end-user จริง · เชิญแต่ supervisor — end-user รู้ edge case ที่ supervisor ไม่รู้
- 🇹🇭 ⚠️ Workshop กับเจ้าหน้าที่ราชการ · ต้องตรวจสอบว่ามี **คำสั่งให้ทำหน้าที่** หรือไม่ · ถ้าไม่มี · sign-off อาจ challenge ได้

---

# Part H — FSD Finalization + Progress Report (สัปดาห์ที่ 10-13)

> **Trigger:** Workshop ครบ + RTM v1.1 พร้อม
> **ระยะเวลา:** 2-3 สัปดาห์
> **Mission:** Update FSD ให้ครอบ requirement ใหม่ + ส่งเป็น formal deliverable

## H.1 Update FSD v1.0 → v2.0

### Action

**Step H.1.1 — Merge new REQ เข้า FSD**

- 📥 **Input:** FSD v1.0 (signed ใน Phase 2) + RTM v1.1 + workshop MOM
- **Action:** Update FSD section ทุก area ที่กระทบ
- 📤 **Output:** `fsd-v2.docx`

**Step H.1.2 — Internal review**

- 🤝 PM + SA + Tech Lead + BA review ภายใน

**Step H.1.3 — Customer review**

- 🤝 Walkthrough Approval method (formal · 90 นาที time-boxed)
- เข้าร่วม: PM × 2 + SA + Tech Lead + Customer subject matter experts

### ✍️ Sign-off FSD v2.0

- 📋 **Document:** `fsd-v2-signed.pdf` (PDF + ลายเซ็นทุกหน้า)
- เซ็นโดย: PM × 2 + Tech Lead + Project Owner

## H.2 SRS (Software Requirements Specification)

> **Optional แต่ recommended สำหรับ project ใหญ่**

SRS = formal IEEE 830-style document · ต่างจาก FSD ที่ business-oriented

### Action

- **Action:** สังเคราะห์จาก FSD + RTM v1.1 + System Design
- 📤 **Output:** `srs.docx` (IEEE 830 format)
- **Section structure:**
  1. Introduction (purpose, scope, definitions)
  2. Overall description (product perspective, function, user characteristics, constraints, assumptions)
  3. Specific requirements (functional, non-functional, external interface, design constraint)
  4. Appendix (RTM, glossary)

### ✍️ Sign-off SRS

- เซ็นโดย: PM × 2 + SA + Tech Lead

## H.3 Test Plan v1.0

### Action

- 📥 **Input:** RTM v1.1 + acceptance-criteria.xlsx + System Design
- **Action:** สร้าง test plan ระดับ project
- 📤 **Output:** `test-plan-v1.docx`

**Test Plan section:**

1. Scope (in-scope / out-of-scope test)
2. Test strategy (unit, integration, system, UAT, performance, security)
3. Test environment requirement
4. Test data requirement
5. Pass/fail criteria
6. Defect management process
7. Test schedule (link to CPM)
8. Roles + responsibilities
9. Risk + assumption

### ✍️ Sign-off Test Plan

- เซ็นโดย: PM, QA Lead, Tech Lead, Customer rep

## H.4 🇹🇭 Progress Report ครั้งที่ 2 (Trigger งวด 2 payment)

หลัง FSD v2.0 + SRS + Test Plan signed:

📋 **Document:** `progress-report-02.docx`

ใส่ใน annex:

- `fsd-v2-signed.pdf`
- `srs.docx`
- `test-plan-v1.docx`
- `system-design.md` (PDF export)
- `adr/` (zipped)

ส่งผ่าน: สารบรรณ → กรรมการตรวจรับ review → invoice งวด 2

### ✍️ Sign-off เก็บ

- Progress Report 02 รับเข้าระบบสารบรรณ
- กรรมการตรวจรับ review + comment (มัก 7-14 วันทำการ)
- ✅ ผ่าน → invoice งวด 2 ส่งได้

### ⚠️ Pitfalls

- 🇹🇭 ⚠️ **กรรมการตรวจรับมีเวลาตามระเบียบ** — review งวดละ 5-7 วันทำการ · ถ้าเลย ถือว่าผ่าน · แต่ในทางปฏิบัติมักช้า · ต้อง follow up
- ❌ Submit Progress Report ไม่ครบ annex — กรรมการคืนใหม่ + delay payment 1-2 สัปดาห์
- ❌ ไม่ระบุเลขที่ ROC (Resolved Open Comment) จาก review รอบก่อน — กรรมการ argue ว่ายังไม่ได้ตอบ

---

# Part I — System Design + ADR (สัปดาห์ที่ 11-14 · overlap กับ H)

> **ส่วนนี้ overlap กับ Part H ส่วน F.3 ใน Phase 2 บางส่วนถูก finalize ที่นี่**
> **Mission:** Lock System Design + ADR baseline · prep handoff สำหรับ build phase

## I.1 Detailed Design Review (Pre-Build Gate)

### 🆕 sub-task 3.1.1.5 — SA + Tech Lead Joint Gate

### 📥 Input

- System Design (จาก F.3)
- ADR set
- Vendor detailed design package (class/module, sequence, DB schema, API contract, build/deploy plan)

### Action

**Step I.1.1 — Vendor submit detailed design package**

- Vendor ต้องส่ง:
  - Class/Module diagram
  - Sequence diagram (per major flow)
  - DB schema (DDL + ER diagram)
  - API contract (OpenAPI/Swagger format)
  - Build + Deploy plan

**Step I.1.2 — SA + Tech Lead Joint Review (2-3 วัน)**

- **Tool:** 🛠 AI prompt `14-detailed-design-review` + Walkthrough Approval method
- 📤 **Output:**
  - `detailed-design-review-report.md`
  - `detailed-design-gaps.yaml`
  - `sa-tl-design-signoff.md` — verdict: **GO** / **CONDITIONAL_GO** / **NO_GO**

### 🛠 Sprint 1 Readiness Checklist (10 ข้อ)

ก่อนจะ GO ต้องเช็ค:

1. Dev environment พร้อม
2. Repo access (Git) มี
3. Credential vault setup
4. CI/CD pipeline ขั้นต่ำ (lint + test + deploy to dev)
5. Sandbox access partner (ThaID, e-GP, etc.)
6. Sprint 1 backlog พร้อม
7. Definition of Done (DoD) ที่ทีมตกลง
8. Sprint cadence (planning, daily, review, retro)
9. Communication channels พร้อม
10. Sprint kickoff meeting scheduled

### ✍️ Sign-off

- 📋 `sa-tl-design-signoff.md`
- เซ็นโดย: SA + Tech Lead joint
- > 🤝 **Tech Lead Interface Boundary #4**

### ⚠️ Pitfalls

- ❌ Skip detailed design review → Sprint 1 idle 1-2 สัปดาห์ตอน env/credential ไม่พร้อม
- ❌ Combine with Sprint 1 kickoff → review ต้อง precede kickoff ≥ 3 วัน
- ❌ NO_GO ที่ไม่บันทึก → ทำใหม่รอบหน้า · loss tracking

---

# Part J — Build/Development Phase (สัปดาห์ที่ 14-58 · ~11 เดือน)

> **Mapping:** WWS Framework Phase 3 (Execution & Unblocking)
> **ระยะเวลา:** 11-16 สัปดาห์ ถึง 11 เดือน · แล้วแต่ project scope
> **Mission:** Vendor build + customer-side verify + unblock issues

## J.1 Sprint Cadence

### Setup ที่ Sprint 0

- **Cadence:** Sprint length ปกติ 2 สัปดาห์ (Thai gov medium-large project · ใช้ 2 หรือ 3 สัปดาห์)
- **Ceremonies:**
  - Sprint Planning (4 ชม.)
  - Daily Standup (15 นาที)
  - Sprint Review (2 ชม.)
  - Sprint Retro (1.5 ชม.)

### Action per Sprint

**Sprint Planning Day 1:**

- 📋 Sprint backlog → tasks
- Capacity check
- Risk new identified

**Daily Standup:**

- 3 questions: เมื่อวานทำอะไร · วันนี้ทำอะไร · ติดอะไรบ้าง
- Blocker → escalate ทันที

**Sprint Review:**

- Demo สิ่งที่ build เสร็จต่อ Product Owner (PM + Customer rep)
- Accept / Defer / Reject แต่ละ feature

**Sprint Retro:**

- What worked / What didn't / Action items

### 📋 Documents per Sprint

- `sprint-{N}-backlog.md`
- `sprint-{N}-review-mom.md`
- `sprint-{N}-retro-notes.md` (internal · ไม่ส่งหน่วยงาน)

## J.2 Walkthrough Approval Cadence

> **Method:** Walkthrough Approval (Cross-phase · per milestone)

Walkthrough ≠ Sprint Review · Walkthrough = **formal customer sign-off ceremony**

### When

- ทุก major deliverable (FSD module, integration, UI/UX phase, etc.)
- มัก 1-2 ครั้งต่อเดือน

### 🤝 Walkthrough Meeting Structure

- **ระยะเวลา:** 90 นาที time-boxed
- **Framing:** Black-box (ไม่ debate detail · มีแค่ 3 ตัวเลือก accept / accept with notes / reject)
- **เข้าร่วม:** PM × 2, SA, Tech Lead, Customer rep, ผู้แทนกรรมการตรวจรับ (สังเกตการณ์)

### Output per Walkthrough

- 📋 `walkthrough-approval-{N}-mom.md` — signed sign-off form
- ใส่ใน Phase 4 evidence trail

## J.3 Mid-Build Review (Day 90-100)

### 🤝 Formal Customer Checkpoint

**ระยะเวลา:** 1 วัน (2 ชม. demo + 4 ชม. Q&A + iteration)
**Why:** "อย่า surprise customer ตอน Phase 4" · catch scope drift กลาง build · ถูกกว่าแก้ตอน UAT

### Action

- **Step J.3.1:** Vendor prepare demoable build (1 สัปดาห์ก่อน)
- **Step J.3.2:** ส่ง mid-build briefing pack ล่วงหน้า
- **Step J.3.3:** Mid-build review meeting
- **Step J.3.4:** Capture feedback + action items

### ✍️ Sign-off

- 📋 `mid-build-review-mom.md`
- เซ็นโดย: PM × 2 + Tech Lead + Customer Project Owner

### 🇹🇭 Progress Report ครั้งที่ 3 (Trigger งวด 3 payment)

หลัง mid-build review pass:

📋 **Document:** `progress-report-03.docx`

ใส่ใน annex:

- Sprint review MOMs (last N sprints)
- Walkthrough approval MOMs
- Integration test results
- Defect register (with current status)
- Build demo recording (link)

ส่งผ่าน: สารบรรณ → invoice งวด 3

## J.4 Integration Testing Phase

### Action

- **When:** Day 60+ · sprint-aligned
- 📥 **Input:** Integration matrix + sandbox access + test data
- **Action:** Automated + manual integration tests · per partner · per workstream boundary
- 📤 **Output:** `integration-test-results.xlsx` · pass/fail per scenario
- **Owner:** QA Lead + Tech Lead

### Common Integration Partners ใน Thai Gov

| Partner | API/Service | Auth | Lead Time |
|---|---|---|---|
| **ThaID** (DGA) | Citizen authentication | OAuth 2.0 + mTLS | 2-4 สัปดาห์ขอ sandbox |
| **e-GP** (กรมบัญชีกลาง) | Procurement integration | mTLS + service token | 1-3 สัปดาห์ |
| **กรมบัญชีกลาง GFMIS** | Payment integration | mTLS + signed XML | 2-6 สัปดาห์ |
| **DGA Digital ID** | SSO | SAML / OIDC | 1-2 สัปดาห์ |
| **ETDA SSL** | Digital signature | PKI | 2-4 สัปดาห์ |
| **OEC Hub** | Education data | REST + token | varies |

### ⚠️ Integration Pitfalls

- ❌ ขอ sandbox access ช้า — partner lead time 2-6 สัปดาห์ · ต้องขอตั้งแต่ Phase 2
- ❌ Test กับ production credential — partner block ทันที
- ❌ ไม่มี failure mode test — partner down · ระบบ crash · committee จับได้ใน UAT

## J.5 Hardware Site Audit (ถ้ามี HW component)

> **Method:** Undercover Audit (cover story · hands-on integrity)

### Action

- 📥 **Input:** BoQ commit + vendor commit + hardware delivery
- **Action:** Audit ที่ site จริง · sample inspect spec/serial/warranty
- 📤 **Output:** `hardware-audit-report.md` · delta between BoQ vs site

### Tips

- 🇹🇭 ปกติ vendor ส่ง hardware ที่อาจไม่ตรง BoQ spec (cost optimization)
- Cover story: "มาเยี่ยมเพื่อ training" หรือ "ตรวจสภาพ pre-installation"
- Sample size: ≥ 10% ของ unit ทั้งหมด (เช่น 220 สาขา → ตรวจ 22 สาขา random)

### ✍️ Sign-off

- 📋 `hardware-audit-report.md` ที่ PM + Engineer (HW expert) เซ็น
- เก็บใน Phase 4 evidence pack

## J.6 Defect Triage (ongoing)

### Action

- **Cadence:** รายสัปดาห์
- **Tool:** Defect tracker (Jira, GitHub Issues, ฯลฯ)
- **Process:** Severity × Priority + assign + due

**Severity Matrix:**

| Severity | Definition | Target Resolution |
|---|---|---|
| **Sev-1 Critical** | System down · data loss · security breach | < 4 ชม. |
| **Sev-2 High** | Major function broken · workaround มี | < 1 วันทำการ |
| **Sev-3 Medium** | Minor function · cosmetic | < 5 วันทำการ |
| **Sev-4 Low** | Enhancement · nice-to-have | Next release |

### 📤 Output

- `defect-register.xlsx` · ongoing
- Weekly defect triage MOM

### Why critical

- **Phase 4 entry gate:** No Sev-1/Sev-2 open
- Audit-defensible: ใช้ defend กับ committee ว่า defect tracked + resolved

## J.7 Build Stabilization (Day 110-130 · ก่อน UAT)

### Action

- **Code freeze** — ห้าม commit feature ใหม่ · เฉพาะ bug fix
- **Regression test** — รัน test suite ครบ
- **Documentation prep** — User manual, admin manual, API doc, ER diagram final
- **UAT environment ready** — provision env, load test data, configure access

### ✍️ Sign-off

- 📋 `build-stabilization-signoff.md`
- เซ็นโดย: Tech Lead + QA Lead + PM

## J.8 Phase 3 Exit

### 🤝 Phase 3 Exit Meeting

- **Tool:** 🛠 `/wws phase-exit` skill
- ✍️ **Sign-off:** PM × 2 + Tech Lead + Customer Project Owner
- 📤 `phase-3-exit-signoff.md`

### 📤 Output ของ Part J

- Build stabilized · code frozen
- Defect register clean (no Sev-1/2)
- Integration test results pass
- Hardware audit report (ถ้ามี HW)
- Mid-build review MOM signed
- Multiple walkthrough approval MOMs
- 🇹🇭 Progress Report 03 ส่งแล้ว · งวด 3 payment received

---

# Part K — UAT Preparation (สัปดาห์ที่ 58-60)

> **Mapping:** WWS Framework Phase 4.1, 4.2, 4.3 (prep portion)
> **ระยะเวลา:** 2-3 สัปดาห์ก่อน UAT execution

## K.1 Master Data Migration (สัปดาห์ที่ 58-60)

### Action

**Step K.1.1 — Extract legacy data**

- 📥 **Input:** Legacy system data + new schema
- **Action:** Extract → cleansing → transformation → validation
- 📤 **Output:** Migrated data + validation report

**Step K.1.2 — Cutover plan**

- 📋 **Document:** `data-migration-runbook.md`
- ครอบคลุม: scheduling, rollback plan, communication, validation checkpoint

**Step K.1.3 — Dry run migration**

- ทำใน UAT environment ก่อน
- Validate row count, integrity, business rule

### ✍️ Sign-off

- 📋 `migration-validation-report.md`
- เซ็นโดย: DBA + Tech Lead + Data Owner

## K.2 Security PenTest

### Action

**Step K.2.1 — Select 3rd-party PenTest vendor**

- 🇹🇭 Thai gov มัก require 3rd-party (ห้าม PenTest โดย vendor ที่ build เอง)
- ขอใบรับรอง CISA / CEH / OSCP

**Step K.2.2 — Scope PenTest**

- Coverage: OWASP Top 10 + Thai-gov-specific (ITA, PDPA, พ.ร.บ.คอมฯ)
- 📋 **Document:** `pentest-scope.docx`

**Step K.2.3 — Execute PenTest**

- Duration: 1-2 สัปดาห์
- 📤 **Output:** `pentest-report.pdf` (draft)

**Step K.2.4 — Remediation**

- Critical + High ต้อง fix · re-test
- Medium + Low ส่งเข้า risk register · risk-accepted by Project Owner

**Step K.2.5 — Re-test + Certificate**

- 📤 **Output:** `pentest-certificate.pdf` (3rd-party signed)

### ✍️ Sign-off PenTest

- 📋 `pentest-final-report-signed.pdf`
- เซ็นโดย: Security Lead + Tech Lead + Project Owner + 3rd-party PenTest vendor

## K.3 UAT Script Generation

### Action

**Step K.3.1 — Generate UAT script per REQ**

- 📥 **Input:** RTM v1.1 + acceptance-criteria.xlsx
- 📤 **Output:** `uat-script.xlsx` · 1 script per REQ · RTM-linked
- Script structure: Test ID, REQ ID, Test scenario, Steps, Expected result, Pass criteria

**Step K.3.2 — Test data preparation**

- Sanitize production data หรือสร้าง synthetic
- 🇹🇭 ⚠️ PDPA — ห้าม use production data ที่มี personal info · ต้อง anonymize

**Step K.3.3 — Tester onboarding**

- Train end-user representative (5-10 คน)
- ให้ access UAT environment
- Walkthrough script

### ✍️ Sign-off

- 📋 `uat-script-approved.md`
- เซ็นโดย: PM + BA + QA Lead + Customer rep

---

# Part L — UAT Execution + Committee Acceptance (สัปดาห์ที่ 60-65)

> **Mapping:** WWS Framework Phase 4.3 (UAT + acceptance)
> **ระยะเวลา:** 4-5 สัปดาห์
> **Mission:** UAT execution · iterate until pass · committee acceptance meeting · sign-off

## L.1 UAT Execution (สัปดาห์ที่ 60-63)

### 🤝 UAT Kickoff Meeting

- **เข้าร่วม:** PM × 2 + QA Lead + Tester team + Customer Project Owner
- **Agenda:** Walkthrough UAT plan, schedule, defect process, escalation

### Action per UAT Day

1. **Tester run script** ตาม UAT plan
2. **Log defect** ใน UAT tracker
3. **Daily UAT standup** (15 นาที)
4. **Vendor fix defect** · re-deploy to UAT env
5. **Tester re-test**
6. **Repeat** จน UAT pass

### 📋 Documents per UAT

- `uat-execution-results.xlsx` · update daily
- `uat-defect-log.xlsx` · update daily
- Daily UAT standup notes (informal)

### UAT Exit Criteria

- ✅ ทุก Sev-1/Sev-2 defect resolved
- ✅ Sev-3/Sev-4 defect ที่เหลือ → tracked in risk register · accepted
- ✅ ≥ 95% of test scripts pass
- ✅ Critical user journey 100% pass

### ✍️ Sign-off UAT

- 📋 `uat-execution-signoff.md`
- เซ็นโดย: QA Lead + PM × 2 + Customer Project Owner + Tester lead

## L.2 ⭐ Committee Acceptance Meeting (Crown Jewel)

> **Method:** Committee De-risking · most signature Thai-gov-specific method ของ framework

### 🇹🇭 Why this is crown jewel

ภาครัฐไทยขับเคลื่อนด้วย **คณะกรรมการตรวจรับพัสดุ** 5-7 ท่าน · ไม่ใช่ Product Owner คนเดียว

**ปัญหา:**

- กรรมการ default = **"ไม่เซ็น"** ถ้า evidence ไม่ครบ — กลัวผิดผ่าน audit ภายหลัง
- Global PM อ่านผิดว่า committee ไม่ยอมรับงาน
- จริงๆ committee **อยากเซ็น** แต่ **กลัว personal liability**

### Legal grounding

| มาตรา | สาระสำคัญ |
|---|---|
| **พ.ร.บ.จัดซื้อจัดจ้างฯ ม.100-105** | การบริหารสัญญาและการตรวจรับพัสดุ |
| **พ.ร.บ.จัดซื้อจัดจ้างฯ ม.120** | ความรับผิดของผู้ปฏิบัติหน้าที่ — แพ่ง · อาญา · วินัย/ปกครอง |
| **พ.ร.บ.จัดซื้อจัดจ้างฯ ม.121** | **คุ้มครอง** ถ้าทำ **โดยสุจริต + ตามอำนาจ + ตามระเบียบ** |
| **ป.อาญา ม.157** | เจ้าพนักงานปฏิบัติหน้าที่โดยมิชอบ |
| **ระเบียบกระทรวงการคลังฯ ข้อ 175 (5)** | "ตรวจรับโดยมีข้อสังเกต" — option B |

### 3-Option Frame

| Option | ความหมาย | ใช้เมื่อไหร่ |
|---|---|---|
| **A. ตรวจรับ** | งานครบสมบูรณ์ · sign unconditional | งานครบจริงๆ + Evidence Pack complete |
| **B. ตรวจรับโดยมีข้อสังเกต** | Conditional accept · ระบุข้อที่ vendor ต้อง remediate | งานครบหลัก · มี gap เล็กน้อย · vendor commit ชัด |
| **C. ไม่ตรวจรับ** | Reject · vendor ส่งใหม่ | งานไม่ครบหลัก · vendor ไม่ commit |

### ⚠️ ข้อสังเกต Budget Heuristic

| จำนวนข้อสังเกต | Signal | Recommendation |
|---|---|---|
| **0** | งานครบ ไม่มี gap | **Option A** (full accept) |
| **1-3 ข้อ** | Minor gap · vendor commit ชัด | **Option B ✅ ideal** |
| **4-5 ข้อ** | Stretching · workload หลัง accept สูง | **Option B 🟡 stretch · multi-phase acceptance** |
| **>5 ข้อ** | งานหลักไม่ครบ · debt 6-12 เดือนหลัง accept | **Option C · reject + resubmit** |
| **>8 ข้อ** | Scope ขาดใหญ่ | **Option C + Steering escalation** |

### Evidence Pack — 8 Documents

ทุก doc มาจาก Phase 1-3 · **ไม่ได้สร้างใหม่ตอน UAT:**

| # | Document | Phase Origin | แก้ความกลัวของ |
|---|---|---|---|
| 1 | **Compliance Traceability Matrix** | Phase 1.3 | Legal + Chair (cite regulatory ได้) |
| 2 | **Pen Test Results** (3rd-party cert) | Phase 4.2 | Chair + Legal (external verify) |
| 3 | **UAT Sign-off** | Phase 4.3 | User rep + Chair (user accept แล้ว) |
| 4 | **ADR** (Architecture Decision Record) | Phase 2.2.8.5 | IT Director + Legal |
| 5 | **Risk Register + mitigation log** | Phase 1.3 + ongoing | Chair + ทุกท่าน |
| 6 | **Vendor commitment letter** (ถ้ามี gap) | Phase 4 acceptance prep | Finance + Chair |
| 7 | **Bid Response delta** | Phase 1.1.2.5 | Finance + Legal |
| 8 | **Pre-acceptance walkthrough MOM** | Phase 3 ongoing | Chair + ทุกท่าน |

### 🤝 Committee Acceptance Meeting

**ระยะเวลา:** 90-120 นาที
**เข้าร่วม:**

- คณะกรรมการตรวจรับ 5-7 ท่าน (เซ็น)
- PM × 2 (facilitate · ไม่เซ็น)
- SA, Tech Lead (support)
- Vendor lead (พยาน · ไม่เซ็น)

### Agenda

```
1. กรรมการ chair กล่าวเปิด                                 — 5 นาที
2. PM (vendor) present project recap + scope               — 15 นาที
3. PM (vendor) present Evidence Pack 8 docs                — 30 นาที
4. กรรมการซักถาม + verify evidence                          — 30 นาที
5. กรรมการประชุม internal (closed-door)                     — 15 นาที
6. กรรมการ announce verdict (Option A/B/C)                  — 5 นาที
7. ถ้า Option B → ระบุข้อสังเกต + vendor commit timeline    — 15 นาที
8. Sign acceptance MOM                                       — 10 นาที
9. ปิดประชุม                                                 — 5 นาที
```

### ✍️ Sign-off

📋 **Document:** `acceptance-mom-{date}.docx`

โครงสร้าง:

1. ปก (เลขที่หนังสือ + วันที่)
2. รายชื่อกรรมการที่เข้าประชุม + ตำแหน่ง
3. วาระประชุม
4. สรุป Evidence Pack ที่ presented
5. **Verdict:** Option A / B / C
6. **ถ้า Option B:** ระบุข้อสังเกต + timeline remediation
7. Citation: อ้างระเบียบกระทรวงการคลังฯ ข้อ 175 (5) + ม.121 ที่คุ้มครอง
8. ลายเซ็นกรรมการทุกท่าน + ตราประทับหน่วยงาน

### 🇹🇭 Important Notes

- กรรมการต้องเซ็นในห้องประชุม (ปกติไม่อนุญาตส่งกลับเซ็นทีหลัง)
- ถ้ามีกรรมการขาด → ต้องครบ quorum (ปกติ ≥ 3 จาก 5 หรือ ≥ 4 จาก 7)
- MOM ต้องออกเลขที่หนังสือทางการของหน่วยงาน
- Copy MOM ให้: PM (vendor), Project Owner, สำเนาเก็บที่ vendor + หน่วยงาน

### ⚠️ Pitfalls

- ❌ เตรียม Evidence Pack ไม่ครบ — กรรมการ refuse meeting · เลื่อน
- ❌ ใช้ Option B โดยไม่ชั่ง backfire risk — vendor walks away · audit จับ count ข้อสังเกต
- ❌ ไม่ cite ระเบียบฯ ข้อ 175 — กรรมการลังเลเซ็น · เพราะไม่มี legal cover
- ❌ Skip pre-acceptance walkthrough (Phase 3) — กรรมการเจอ surprise ตอน acceptance · refuse

---

# Part M — Go-Live + Hypercare Entry (สัปดาห์ที่ 65-67)

> **Mapping:** WWS Framework Phase 4 (Go-Live portion)
> **ระยะเวลา:** 1-2 สัปดาห์

## M.1 Cutover

### Pre-cutover Checklist

- ✅ Acceptance MOM signed
- ✅ PenTest cert valid
- ✅ Migration runbook approved
- ✅ Rollback plan ready
- ✅ Monitoring + alerting configured
- ✅ Hypercare team on-call schedule set
- ✅ Communication plan (user notification) ready

### Cutover Window

- **Timing:** ปกติ weekend หรือ off-peak hours
- **Duration:** 4-12 ชั่วโมง (depending on data volume)

### Action during Cutover

1. **T-2h:** Stop legacy system writes
2. **T-1h:** Final data migration
3. **T-0:** Switch DNS / load balancer to new system
4. **T+1h:** Smoke test critical path
5. **T+2h:** Open to limited users (canary)
6. **T+4h:** Open to all users
7. **T+24h:** First hypercare check

### 📋 Documents

- `cutover-execution-log.md`
- `smoke-test-results.xlsx`

## M.2 Go-Live Announcement

📋 **Document:** `go-live-announcement.docx`

- ส่งผ่าน: สารบรรณ + email broadcast
- Content: วันที่ go-live, ช่องทาง support, hypercare team contact

## M.3 🇹🇭 Progress Report ครั้งที่ 4-5 (Trigger งวด 4-5 payment)

หลัง committee acceptance + go-live:

📋 **Document:** `progress-report-04.docx` + `progress-report-05.docx`

ใส่ใน annex:

- `acceptance-mom-signed.pdf`
- `pentest-certificate.pdf`
- `uat-execution-signoff.pdf`
- `go-live-confirmation.docx`
- `cutover-execution-log.md`

→ Invoice งวด 4 (UAT acceptance) + งวด 5 (go-live)

### 🇹🇭 Payment Trigger Map (SLIS example)

- งวด 4 (20%) on UAT acceptance MOM signed
- งวด 5 (15%) on go-live confirmed + 7 วันหลัง stable

---

# Part N — Hypercare + Warranty (เดือนที่ 18-30)

> **Mapping:** WWS Framework Phase 5 (Closure & Hypercare)
> **ระยะเวลา:** 12 เดือน warranty period
> **Mission:** Hypercare support · SLA monitoring · lessons learned · retention release

## N.1 Hypercare Mode (เดือนที่ 18-21 · 3 เดือนแรก)

### Setup

- **War Room:** สำหรับ critical incident response (24/7 first 30 days · then business hours)
- **Hypercare team:** 2-4 คน on-call · escalation matrix ชัด

### Daily Operations

- Monitor SLA dashboard
- Triage incident
- Resolve + post-mortem (per Sev-1)
- Weekly report to Customer Project Owner

### 📋 Documents

- `daily-incident-log.xlsx`
- `weekly-sla-report.md`
- `monthly-hypercare-report.docx` — ส่งหน่วยงาน

## N.2 5-Dimension Gap Analysis 🛠 Method

> **Method:** Hypercare Gap Analysis

### Action (ทำต่อเนื่อง · check แต่ละเดือน)

**5 dimensions:**

1. **Duration** — warranty 12 เดือน · match สัญญา? · early warning ก่อน expiry
2. **SLA** — uptime · response time · resolution time per severity per contract
3. **On-site presence** — engineer on call? · response time?
4. **Spare parts** — hardware spares ready (ถ้ามี HW)?
5. **Training refresh** — train-the-trainer ongoing? · user community thriving?

### 📋 Output

- `hypercare-gap-report-monthly.md`
- Escalate gap to Steering committee

## N.3 SLA Monitoring (ongoing)

### Common SLA Terms (Thai gov)

| Metric | Typical Threshold |
|---|---|
| **System Availability** | 99.5% per month (≤ 3.6 ชม. downtime/month) |
| **Response Time (Sev-1)** | < 30 นาที (24/7) |
| **Response Time (Sev-2)** | < 2 ชม. (business hours) |
| **Resolution Time (Sev-1)** | < 4 ชม. |
| **Resolution Time (Sev-2)** | < 1 วันทำการ |
| **First Contact Resolution** | ≥ 70% |

### ⚠️ Penalty Calculation

- ปกติสัญญาระบุ: หาก SLA fail → ค่าปรับ % ของวงเงิน hypercare per month
- ต้อง track + dispute resolution process

## N.4 Lessons Learned + AI KB

### Action (ทำตอนใกล้จบ warranty)

**Step N.4.1 — Consolidate F-/L-/I-**

- Findings (F-) · Learnings (L-) · Improvements (I-) จากทุก phase
- Sanitize (per HARD RULES § scope-boundary)
- Ingest เข้า AI Knowledge Base

**Step N.4.2 — Post-Implementation Review (PIR)**

- 🤝 PIR Meeting (3 ชม.)
- **เข้าร่วม:** PM × 2, SA, Tech Lead, Product Owner, key stakeholders
- **Agenda:** What went well / What didn't / Recommendations

📋 **Document:** `lessons-learned.md` + `pir-mom.docx`

### Step N.4.3 — Contribute Back to Framework

- ส่ง `framework-feedback.md` ให้ framework owner
- Feed v1.x.y patches

## N.5 🇹🇭 Penalty Negotiation (ถ้ามี delay หรือ SLA fail)

> **Sub-task:** 5.1.9 Penalty Negotiation (พ.ร.บ.จัดซื้อ §102)

### Action (ถ้ามี penalty)

**Step N.5.1 — Document penalty calculation**

- คำนวณตามสัญญา: ค่าปรับ % × วันที่ delay × วงเงิน
- 📋 `penalty-calculation.xlsx`

**Step N.5.2 — Negotiate (ถ้ามีเหตุสุดวิสัย)**

- พ.ร.บ.จัดซื้อ §102 อนุญาตให้ขอลด/ยกเว้นค่าปรับได้ ถ้ามี:
  - เหตุสุดวิสัย (force majeure)
  - เหตุที่หน่วยงานเป็นผู้ก่อ
  - เหตุที่ไม่ใช่ความผิดของ vendor

**Step N.5.3 — Formal request letter**

- 📋 `penalty-reduction-request.docx`
- ส่งผ่านสารบรรณ · pre-MOM ก่อนเปิดประชุมพิจารณา

### 🤝 Penalty Negotiation Meeting

- กรรมการพิจารณา + Vendor PM + Customer PM
- **MOM ครั้งนี้เป็น formal record** — ห้ามตกลงด้วย email/Line อย่างเดียว
- Decision: ลด / ยกเว้น / ไม่อนุมัติ

## N.6 Warranty Expiry + Closeout (เดือนที่ 30)

### Action

**Step N.6.1 — Final hypercare review**

- ตัดสิน SLA verdict
- Calculate any accumulated penalty
- 📋 `hypercare-closeout-report.md`

**Step N.6.2 — Retention release request**

- 📋 `retention-release-request.docx`
- ส่งผ่านสารบรรณ
- Annex: hypercare-closeout-report + SLA verdict + penalty calculation

**Step N.6.3 — Final payment certification**

- 📋 `final-payment-certification.md`
- หน่วยงาน issue + ส่งให้ vendor (และส่งฝั่ง finance)

**Step N.6.4 — Contract closeout**

- 📋 `contract-closeout-mom.docx`
- ✍️ เซ็นโดย: Vendor PM + Customer Project Owner + Vendor Authorized

### 🇹🇭 Step N.6.5 — AMC Handoff (ถ้ามี Annual Maintenance Contract)

หลัง warranty หมด → ต้องตกลง AMC (Annual Maintenance Contract) ใหม่

- 📋 `amc-handoff-mom.docx`
- ถ่ายโอน: knowledge, documentation, escalation contact, monitoring access

### ✍️ Sign-off

- Retention release approved · final payment in
- Contract officially closed
- Archive ทุก artifact ใน vendor + customer side

---

# Appendix A — Document Naming Convention

## Naming Rules

```
{document-type}-{phase}-v{version}-{date}.{ext}
```

ตัวอย่าง:

| Type | Example |
|---|---|
| MOM | `mom-kickoff-v1.0-2026-05-20.docx` |
| Progress Report | `progress-report-01-v1.0-2026-08-15.docx` |
| Sign-off | `signoff-fsd-v2.0-2026-09-01.pdf` |
| Specification | `srs-v1.0-2026-09-15.docx` |

## Folder Structure (recommended)

```
project-{code}/
├── 00-contract/
│   ├── tor-original.pdf
│   ├── contract-signed.pdf
│   └── annex/
├── 01-phase-1-tor-decode/
│   ├── inventory.yaml
│   ├── sections/
│   ├── rtm-v1.0.yaml
│   ├── ambiguity-queue.yaml
│   ├── stakeholders.yaml
│   ├── compliance-checklist.yaml
│   ├── boundary-matrix.md
│   └── phase-1-exit-signoff.md
├── 02-phase-2-planning/
│   ├── wbs.xlsx
│   ├── cpm-schedule.xlsx
│   ├── fsd-v1.docx
│   ├── sow.docx
│   ├── system-design.md
│   ├── adr/
│   └── phase-2-exit-signoff.md
├── 03-requirement-workshops/
│   ├── workshop-01-mom.md
│   ├── workshop-02-mom.md
│   └── ...
├── 04-fsd-finalization/
│   ├── fsd-v2.docx
│   ├── srs.docx
│   ├── test-plan-v1.docx
│   └── progress-report-02.docx
├── 05-build/
│   ├── sprint-{N}/
│   ├── walkthrough-mom/
│   ├── mid-build-review-mom.md
│   ├── integration-test-results.xlsx
│   ├── defect-register.xlsx
│   ├── hardware-audit-report.md
│   └── progress-report-03.docx
├── 06-uat/
│   ├── migration-runbook.md
│   ├── pentest-report.pdf
│   ├── pentest-certificate.pdf
│   ├── uat-script.xlsx
│   ├── uat-execution-results.xlsx
│   └── acceptance-mom-signed.pdf
├── 07-go-live/
│   ├── cutover-execution-log.md
│   ├── go-live-announcement.docx
│   ├── progress-report-04.docx
│   └── progress-report-05.docx
├── 08-hypercare/
│   ├── daily-incident-log.xlsx
│   ├── monthly-hypercare-report-{YYYY-MM}.docx
│   ├── sla-monitoring-report-{YYYY-MM}.md
│   └── hypercare-gap-report-{YYYY-MM}.md
└── 09-closure/
    ├── hypercare-closeout-report.md
    ├── lessons-learned.md
    ├── retention-release-request.docx
    ├── final-payment-certification.md
    ├── contract-closeout-mom.docx
    └── amc-handoff-mom.docx
```

---

# Appendix B — Communication Channel Matrix

## ปกติของ Thai gov project

| Communication Type | Channel | Why |
|---|---|---|
| **Formal letter** | สารบรรณ (เลขที่หนังสือ) | Audit-defensible, legal validity |
| **Progress Report** | สารบรรณ + email | Trigger payment, formal record |
| **MOM** | สารบรรณ (within 7 days) + email | Decision record |
| **Daily standup** | Email digest + Line group (internal team) | Quick sync |
| **Sprint review** | Calendar invite + video conferencing | Demo + Q&A |
| **Walkthrough Approval** | Formal letter ขอเชิญ + room booking | Sign-off ceremony |
| **Incident report (Sev-1)** | Phone call → email confirmation → MOM | Speed + record |
| **Change request** | สารบรรณ (formal letter) | Contract amendment basis |

## ⚠️ Communication Anti-patterns

- ❌ Sign-off via Line/email อย่างเดียว — กฎหมายไม่นับ
- ❌ Verbal commitment กรรมการ — เปลี่ยนใจได้
- ❌ ส่ง deliverable ผ่าน Google Drive อย่างเดียว — ไม่มี audit trail
- 🇹🇭 ⚠️ ข้อตกลงเกี่ยวกับ scope/timeline/payment **ต้อง** มีเลขที่หนังสือทางการ

---

# Appendix C — Document Quick Reference (Outputs by Phase)

## Phase 1 (TOR Decode) — 16 artifacts

```
inventory.yaml
sections.yaml + per-section MD
bid-response-layers.yaml 🇹🇭
RTM.yaml v1.0
ambiguity-queue.yaml 🇹🇭
glossary.yaml + glossary-unknowns.md
tech-assumptions.yaml 🆕
tech-scale-scan.yaml 🆕 (optional)
stakeholders.yaml 🇹🇭
clarification-questions.md (formal letter)
briefing-pack.md
compliance-checklist.yaml 🇹🇭
risk-register-v1.md
boundary-matrix.md ✍️
phase-1-exit-signoff.md ✍️
tech-lead-boundary-1-signoff.md ✍️
```

## Phase 2 (Planning + SoW) — 15 artifacts

```
wbs.xlsx
cpm-schedule.xlsx
dependency-map.md
critical-path-analysis.md
milestone-plan.md
milestone-linkage.yaml 🇹🇭
fsd-v1.docx (functional + NFR + integration + data)
sow.docx
sow-deliverables.md
acceptance-criteria.xlsx
system-design.md 🆕
adr/ADR-*.md (~12-25 ADRs) 🆕
resource-plan.xlsx
raci-matrix.xlsx
phase-2-exit-signoff.md ✍️
```

## Phase 3 (Build) — ongoing artifacts

```
sprint-{N}-backlog.md (per sprint)
sprint-{N}-review-mom.md (per sprint)
walkthrough-approval-{N}-mom.md (per walkthrough)
mid-build-review-mom.md ✍️
integration-matrix.xlsx
integration-test-results.xlsx
defect-register.xlsx (ongoing)
code-review-log.md
hardware-audit-report.md (if HW)
build-stabilization-signoff.md ✍️
phase-3-exit-signoff.md ✍️
detailed-design-review-report.md 🆕
sa-tl-design-signoff.md 🆕 ✍️
```

## Phase 4 (UAT + Go-Live) — 12 artifacts

```
data-migration-runbook.md
cutover-checklist.md
migration-validation-report.md
pentest-scope.docx
pentest-report.pdf
pentest-certificate.pdf ✍️
uat-script.xlsx
uat-execution-results.xlsx
uat-defect-log.xlsx
uat-execution-signoff.md ✍️
acceptance-mom-signed.pdf ⭐ ✍️
go-live-announcement.docx
```

## Phase 5 (Hypercare + Closure) — ongoing + closeout

```
daily-incident-log.xlsx (ongoing)
weekly-sla-report.md (weekly)
monthly-hypercare-report-{YYYY-MM}.docx (monthly)
hypercare-gap-report-{YYYY-MM}.md (monthly)
penalty-calculation.xlsx (if penalty)
penalty-reduction-request.docx (if negotiation)
lessons-learned.md
pir-mom.docx
hypercare-closeout-report.md ✍️
retention-release-request.docx
final-payment-certification.md ✍️
contract-closeout-mom.docx ✍️
amc-handoff-mom.docx (if AMC)
framework-feedback.md (back to framework owner)
```

## Progress Reports (5-6 ครั้ง · ตามงวดงาน)

```
progress-report-01.docx — งวด 1 (after Phase 2 baseline)
progress-report-02.docx — งวด 2 (after FSD v2 + SRS + Test Plan)
progress-report-03.docx — งวด 3 (after mid-build review)
progress-report-04.docx — งวด 4 (after UAT acceptance)
progress-report-05.docx — งวด 5 (after go-live + stable)
progress-report-06.docx — งวด 6 (after warranty + retention release)
```

---

# Appendix D — Key Thai Regulations Quick Reference

## พ.ร.บ.การจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560

| มาตรา | สาระสำคัญ | เกี่ยวข้องกับ |
|---|---|---|
| **ม.100-105** | การบริหารสัญญา · การตรวจรับพัสดุ | Phase 4 acceptance |
| **ม.102** | ค่าปรับ · เหตุยกเว้น/ลด | Phase 5 penalty negotiation |
| **ม.103** | การคืนหลักประกันสัญญา | Phase 5 retention release |
| **ม.120** | ความรับผิดของผู้ปฏิบัติหน้าที่ | Phase 4 (committee fear) |
| **ม.121** | คุ้มครองโดยสุจริต/ตามอำนาจ/ตามระเบียบ | Phase 4 (Committee De-risking) |

## ระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560

| ข้อ | สาระสำคัญ | เกี่ยวข้องกับ |
|---|---|---|
| **ข้อ 161** | ระยะเวลาเซ็นสัญญาหลังประกาศผล | Part B |
| **ข้อ 167** | หลักประกันสัญญา | Part B |
| **ข้อ 175** | การตรวจรับ — 3 options (A/B/C) | Phase 4 |
| **ข้อ 175 (5)** | ตรวจรับโดยมีข้อสังเกต (Option B) | Phase 4 (crown jewel) |

## พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 (PDPA)

| สาระสำคัญ | Phase ที่กระทบ |
|---|---|
| Lawful basis for processing | Phase 1.3 + Phase 2 FSD |
| Data subject rights | Phase 2 FSD (specific function) |
| Data Protection Impact Assessment (DPIA) | Phase 1.3 |
| Data breach notification | Phase 4 security + Phase 5 incident |
| Cross-border transfer | Phase 2 integration spec |

## พ.ร.บ.ว่าด้วยการกระทำความผิดเกี่ยวกับคอมพิวเตอร์ พ.ศ. 2550 (และฉบับแก้ไข 2560)

| สาระสำคัญ | Phase ที่กระทบ |
|---|---|
| Log retention (มาตรา 26) — 90 วัน | Phase 2 FSD + Phase 4 deployment |
| Security incident reporting | Phase 5 incident management |
| Service provider liability | Phase 5 (DPO + IT Director) |

## ITA (Integrity & Transparency Assessment)

- ป.ป.ช. quarterly assessment
- Public-facing system ต้องมี integrity controls
- Evidence Pack ของ Phase 4 ต้องครอบ ITA criteria

## ระเบียบสำนักนายกฯ ว่าด้วยงานสารบรรณ พ.ศ. 2526

- เอกสารทางการต้องมี: เลขที่หนังสือ, ลงวันที่, ผ่าน, เรียน, อ้างถึง
- ไม่ทำตามรูปแบบนี้ = หน่วยงานคืนเอกสาร · delay

---

# Appendix E — Common Pitfalls Summary (Quick Reference)

## Top 20 Pitfalls ที่ PM ทำพลาดบ่อย

### Phase 1 (TOR Decode)

1. ❌ Skip ambiguity detection — เจอ scope dispute ตอน UAT
2. ❌ ไม่ map bid-response delta — vendor commit ลืม
3. ❌ Stakeholder map ขาด 2-tier — กรรมการตรวจรับไม่อยู่ใน plan
4. ❌ ไม่ส่ง clarification ผ่านสารบรรณ — argue ไม่ได้

### Phase 2 (Planning)

5. ❌ WBS ลืม infra task — Sprint 3 stall
6. ❌ Acceptance criteria เป็น "ดี/สวย" — committee dispute
7. ❌ ไม่มี ADR — "ทำไมเลือก X" ตอบไม่ได้
8. ❌ ไม่ map milestone กับ งวดงาน — payment delay

### Phase 3 (Build)

9. ❌ Skip Walkthrough Approval — customer surprise ตอน UAT
10. ❌ Defect register ไม่ track — Sev-1 หลง
11. ❌ Sandbox access ขอช้า — integration test fail
12. ❌ Hardware audit skip — BoQ mismatch

### Phase 4 (UAT + Acceptance)

13. ❌ PenTest โดย vendor ที่ build เอง — กรรมการ refuse
14. ❌ UAT data ไม่ anonymize — PDPA violation
15. ❌ Evidence Pack ไม่ครบ — committee refuse meeting
16. ❌ Option B โดยไม่ชั่ง backfire — vendor walks · audit จับ count

### Phase 5 (Hypercare)

17. ❌ Skip 5-dim gap analysis — training refresh gap → warranty extension
18. ❌ ไม่ track SLA — penalty calculation argue
19. ❌ Retention release request ไม่ครบ annex — เลื่อน 1-3 เดือน
20. ❌ ไม่มี AMC handoff — knowledge หาย · ลูกค้า support เอง

---

# Appendix F — When Things Go Wrong (Escalation Decision Tree)

```
มีปัญหา?
   │
   ├── Internal team (ฝั่ง vendor)
   │   └── Solve in daily standup → ถ้าไม่จบ → escalate to Tech Lead/SA
   │       └── ถ้าไม่จบ → escalate to PM (vendor)
   │
   ├── Customer issue (เจ้าหน้าที่ delay/refuse/dispute)
   │   ├── Document ที่ Action item list (with date)
   │   ├── Send formal letter (เลขที่หนังสือ)
   │   ├── ถ้า 7-14 วันไม่ตอบ → escalate to Project Owner (หน่วยงาน)
   │   └── ถ้า Project Owner ไม่ตอบ → escalate to Steering Committee
   │
   ├── Scope dispute
   │   ├── Reference Boundary Matrix v1.0 signed
   │   ├── Reference RTM tor_reference
   │   ├── Reference bid-response-layers (vendor commit)
   │   └── ถ้ายัง dispute → formal letter ขอ change order (contract amendment)
   │
   ├── SLA breach (Phase 5)
   │   ├── Calculate penalty per contract
   │   ├── Identify cause (vendor fault vs force majeure)
   │   ├── ถ้า force majeure → file penalty reduction request (§102)
   │   └── ถ้า vendor fault → accept penalty + remediation plan
   │
   └── Committee refuse acceptance
       ├── ถาม specific reason
       ├── Map กับ Evidence Pack 8 docs
       ├── Map กับ option A/B/C frame (do we hit > 5 ข้อสังเกต?)
       ├── ถ้า > 5 ข้อ → propose Option C + restoration plan
       └── ถ้า ≤ 3 ข้อ → propose Option B + vendor commitment letter
```

---

# Appendix G — Phase Exit Quick Checklists

## Phase 1 Exit (Day 14)

- [ ] RTM v1.0 baseline signed
- [ ] Compliance checklist complete (≥ 5 regulations mapped)
- [ ] Boundary matrix signed by PM + Vendor Lead
- [ ] Tech-assumption handoff signed (SA + PM)
- [ ] Clarification letter submitted (≥ 80% answered)
- [ ] Risk register seed (≥ 15 risks)
- [ ] Phase-1 exit MOM signed

## Phase 2 Exit (Day 32)

- [ ] WBS + CPM baseline signed
- [ ] WBS Tech Review (SA gate) approved
- [ ] Milestone-งวด linkage signed
- [ ] FSD v1 signed
- [ ] SoW + acceptance criteria signed
- [ ] System Design + ADR set complete (≥ 12 ADRs)
- [ ] Resource plan + RACI signed
- [ ] Tech Lead Interface Boundary #3 signed
- [ ] Progress Report 01 submitted
- [ ] Phase-2 exit MOM signed

## Phase 3 Exit (Day 130)

- [ ] Detailed design review approved (GO verdict)
- [ ] All sprints completed
- [ ] Integration test results pass
- [ ] Defect register clean (no Sev-1/2)
- [ ] Hardware audit complete (if HW)
- [ ] Mid-build review MOM signed
- [ ] Multiple walkthrough approval MOMs signed
- [ ] Build stabilization signoff
- [ ] Progress Report 03 submitted
- [ ] Phase-3 exit MOM signed

## Phase 4 Exit (Day 175)

- [ ] Master data migration validated
- [ ] PenTest cert (3rd-party) signed
- [ ] UAT execution complete (≥ 95% pass)
- [ ] UAT defect log clean (no Sev-1/2)
- [ ] Evidence Pack 8 docs ready
- [ ] Committee Acceptance MOM signed (Option A/B/C declared)
- [ ] Citation: ระเบียบฯ ข้อ 175 (5) included if Option B
- [ ] Go-live cutover executed
- [ ] Smoke test pass
- [ ] Progress Report 04 + 05 submitted

## Phase 5 Exit (Month 30)

- [ ] 12-month hypercare complete
- [ ] SLA verdict calculated
- [ ] Penalty negotiated (if any) per §102
- [ ] Lessons learned + PIR done
- [ ] Retention release request submitted
- [ ] Final payment certification signed
- [ ] Contract closeout MOM signed
- [ ] AMC handoff (if applicable)
- [ ] Framework feedback contributed back

---

# 📜 Version History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-18 | Initial — ships with WWS Framework v1.4.4 · 14 stages chronological · 7 appendices · synthesized from `IO-REFERENCE.md` + `_methods/` + Onboarding Course + Thai gov procurement law knowledge |

---

# 🆘 ติดอะไร · เปิดเล่มไหน

| ติดเรื่อง | เปิด |
|---|---|
| ไม่เข้าใจ method | [`_methods/`](_methods/) ลงลึกที่ละ method |
| ต้อง template ไฟล์เฉพาะ | [`_shared/templates/`](_shared/templates/) |
| ต้องการ AI prompt | [`_shared/prompts/`](_shared/prompts/) |
| ภาพรวม framework | [`GUIDEBOOK.md`](../GUIDEBOOK.md) |
| Sub-task ละเอียดที่สุด | [`Phase-{N}-*/`](.) |
| Term/glossary | [`GLOSSARY.md`](GLOSSARY.md) |
| Cross-walk PMBOK/PRINCE2 | [`Rosetta-Stone.md`](Rosetta-Stone.md) |

> 📧 **Feedback:** witchwasin@gmail.com (subject: "ThaiGOV GuideBook StepByStep Feedback")
