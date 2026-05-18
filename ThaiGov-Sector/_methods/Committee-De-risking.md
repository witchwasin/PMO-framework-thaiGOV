# Method: Committee De-risking

> **Tagline:** "Make the committee feel safe to sign — wrap acceptance in regulatory armor"
> **Status:** v1.1.0 (2026-05-17) — generic methodology · scope-boundary compliant
> **Context:** Thai gov-specific · พรบ.การจัดซื้อจัดจ้างฯ 2560 personal liability framework

---

## 🎯 เมื่อไหร่ใช้

**Primary use cases (Thai gov-specific):**
- คณะกรรมการตรวจรับพัสดุ มีลังเลที่จะ sign-off งานที่จริงๆ พร้อม sign แล้ว — กลัวผิดระเบียบ · กลัวถูก audit · กลัว personal liability
- Vendor ส่งมอบ "ตรงตาม TOR" แต่ committee รู้สึก "ไม่มั่นใจ" · ขอเอกสารเพิ่ม · เลื่อน meeting รอบ 2-3
- งาน IT ที่กรรมการ **ไม่ใช่ technical** · ตัดสิน technical merit ไม่ได้ · เลือก default = "ไม่เซ็น ปลอดภัยกว่า"
- ตอนต้องการ "ตรวจรับโดยมีข้อสังเกต" — โปรเจคเดินต่อได้ · กรรมการได้คุ้มกัน · ไม่ใช่ pass-fail แบบ binary
- เคสที่ส่งมอบล่าช้า · ค่าปรับใกล้ trigger · ทุกคนต้องการ "หาทางลง" ให้ committee

**ไม่เหมาะ:**
- งานที่ deliverable จริงๆ ไม่ครบ · ไม่ใช่เรื่องกรรมการกลัว · เรื่อง vendor ไม่ส่ง
- เอกชน / corporate (single PO) — ใช้ `Walkthrough-Approval.md` แทน
- งานที่ committee มี veto จากเหตุผลทาง political (ใช้ `Stealth-Discovery.md` ก่อน)

---

## 💡 Why it works

### Root cause analysis · ทำไม committee ไม่กล้าเซ็น?

ภายใต้ **พรบ.การจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560** กรรมการตรวจรับพัสดุมี **ความรับผิด 3 ทาง:**

| ทาง | Risk to committee member |
|---|---|
| **แพ่ง** | ชดใช้ค่าเสียหาย ถ้าตรวจรับงานที่ไม่ครบสมบูรณ์ |
| **อาญา** | ตามมาตรา 157 ประมวลกฎหมายอาญา (ปฏิบัติหน้าที่โดยมิชอบ) |
| **วินัย/ปกครอง** | ตามระเบียบของหน่วยงาน · พรบ.ระเบียบข้าราชการ |

**Section 121** ของ พรบ. มี nuance สำคัญ — ผู้ปฏิบัติหน้าที่โดยสุจริต ตามอำนาจ ตามระเบียบ = ได้รับการคุ้มครอง

→ Committee ที่ลังเล = **ไม่ใช่เพราะงานไม่ดี · เพราะรู้สึกไม่มีหลักฐานว่าได้ทำ "by-the-book"** เพียงพอที่จะ defend ได้ถ้าถูก audit ภายหลัง

### Mechanism · de-risking ทำงานยังไง

```
ความเสี่ยงรับรู้ของกรรมการ                      หลัง De-risking
─────────────────────────                       ─────────────────
                                                
   ❌ "ถ้าเซ็นแล้วเกิดปัญหา                       ✅ "ผมเซ็นเพราะมี
       ผมจะรับผิดเองหรือเปล่า?"                       evidence pack · 
                                                       traceability · 
                                                       ระเบียบรองรับ — 
                                                       sec.121 คุ้มครอง"
   
   ❌ "ไม่มีใครฟันธง ผมเลย                        ✅ "Vendor มี certified
       ฟันธงไม่ได้"                                   evidence · เราเช็คตาม
                                                       checklist · มี ADR"
   
   ❌ "ถ้าเลื่อนไปอีกรอบ · ปลอดภัย"                ✅ "ตรวจรับโดยมีข้อสังเกต
                                                       (per ระเบียบฯ ข้อ 175) — 
                                                       conditional accept · 
                                                       งานไม่ค้าง · risk 
                                                       managed"
```

**De-risking ไม่ใช่ "ทำให้ committee approve โดยไม่ดูคุณภาพ"** · มันคือ **"ทำให้ committee มีเอกสารและกระบวนการรองรับ ที่ถ้าถูก audit ภายหลัง · จะ defend ได้"**

---

## 🔧 How to execute

### Step 1 · 2 weeks before acceptance meeting — Build Evidence Pack

PM ต้อง prepare **ก่อน** meeting ตรวจรับ · ไม่ใช่หวังว่ากรรมการจะหา evidence เอง

**Evidence Pack ประกอบด้วย:**

| # | Document | Why committee needs it |
|---|---|---|
| 1 | **Compliance Traceability Matrix** | ทุก TOR requirement → linked to test evidence + vendor deliverable |
| 2 | **Pen Test results** (ถ้า security-relevant) | 3rd-party certified · มี cert + report |
| 3 | **UAT sign-off** จาก end user representative | แสดงว่า user level approve · ไม่ใช่กรรมการเดาเอง |
| 4 | **ADR (Architecture Decision Record)** สำหรับการ deviate จาก TOR | "vendor เปลี่ยน X เพราะ Y · เห็นชอบโดย Z" |
| 5 | **Risk register + mitigation log** | แสดง risk managed throughout · ไม่ใช่ขึ้นมาเฉพาะวันตรวจรับ |
| 6 | **Vendor commitment letter** (กรณี gap) | "เราจะแก้ X ภายในเดือน Y · มีหลักประกันที่จะ continue ทำต่อ" |
| 7 | **Reference to "Bid Response" delta** | ถ้า vendor เสนอเกิน TOR · ระบุชัด |
| 8 | **Pre-acceptance walkthrough MOM** | กรรมการสามารถดู artifact ก่อน formal meeting |

→ Goal: **กรรมการอ่าน Evidence Pack แล้วต้องไม่มีคำถามที่ไม่มีคำตอบ**

### Step 2 · 1 week before — Pre-acceptance walkthrough

- **Optional informal walkthrough** กับกรรมการที่สนใจ · ก่อน formal meeting
- Use **Walkthrough-Approval.md** method (90-min time-box · black-box framing)
- ห้าม pressure ให้ sign · purpose = let committee surface concerns ก่อน
- Capture concerns เป็น **list ของ "ข้อสังเกต"** ที่จะ address หรือ note ใน formal MOM

### Step 3 · Acceptance meeting — Frame the choice

กรรมการ ปกติ default คิดเป็น 2 ทาง: "เซ็นรับ" หรือ "ไม่เซ็น" — PM ต้อง **frame ทางเลือกที่ 3:**

| Option | What it means | When to suggest |
|---|---|---|
| **A. ตรวจรับ (Accept)** | งานครบสมบูรณ์ตาม TOR · sign โดยไม่มีเงื่อนไข | เคสจริงๆ ครบ · evidence pack complete |
| **B. ตรวจรับโดยมีข้อสังเกต** (per ระเบียบฯ ข้อ 175) | Conditional accept · ระบุ specific items ที่ vendor ต้อง remediate ภายใน X วัน | งานครบหลัก · มี minor gap · vendor commit แก้ |
| **C. ไม่ตรวจรับ** | Reject · vendor ต้องส่งใหม่ | งานไม่ครบ · vendor unwilling to commit |

**The "B" option = de-risk magic:**
- งานไม่ค้าง (vendor + PM ทำ work)
- กรรมการมีเอกสาร "ข้อสังเกต" คุ้มกัน (จะ audit ทีหลังก็มี evidence)
- Vendor บังคับ remediate (มี contractual hook)
- ค่าปรับ delay หยุด trigger (เพราะ "ตรวจรับ" คือ acceptance per contract)

### Step 4 · During meeting — Structure the sign-off

PM Run agenda · ห้ามให้กรรมการนำ:

```
Acceptance Meeting Agenda (90-120 min)
─────────────────────────────────────────
1. Open (5 min)
   - PM นำ · regulator-style: "ตามระเบียบฯ ข้อ 175 · วันนี้ประชุมเพื่อพิจารณาตรวจรับ..."
   - แจกแจง Evidence Pack (gave 1 week ago) · ทุกคนได้รับ
   
2. Walk Evidence Pack (45 min)
   - PM เดิน Compliance Traceability Matrix ทีละหมวด
   - Vendor present technical results · PM verify อ้างอิงระเบียบ
   - ไม่ debate · ไม่ defend · facts + evidence
   
3. Q&A (20 min)
   - กรรมการถาม · PM/Vendor ตอบ
   - ถ้าคำถามใหญ่เกินตอบสั้น → "บันทึกเป็นข้อสังเกต · จะ address ใน written response"
   
4. Decision frame (15 min)
   - PM present 3-option frame (A/B/C above)
   - ระบุ recommendation ตาม evidence
   - ถ้า "B" — ระบุ "ข้อสังเกต" และ remediation timeline
   
5. Sign-off (5 min)
   - กรรมการเซ็น MOM + acceptance form
   - ระบุ chosen option + ข้อสังเกต (ถ้ามี) ใน MOM
```

### Step 5 · After meeting — Lock the win

- **Within 24 hr:** Distribute signed MOM + ข้อสังเกต log ให้ทุก committee member
- **Within 1 week:** Update **RAID register** กับ "ข้อสังเกต" รายการ + assigned owner + due date
- **Track to closure:** กลับมา report progress ของ "ข้อสังเกต" ใน next steering meeting
- **Cite ระเบียบ:** ทุก document mention "ตามระเบียบฯ ข้อ 175 (5)" — กรรมการเห็น = ทำตามขั้นตอน

---

## ❌ Anti-patterns

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| "กรรมการกลัวเซ็น — let's pressure them" | Backfire · committee จะ defensive · postpone unanimously | Build Evidence Pack · let evidence convince |
| ใช้ "B. ข้อสังเกต" เป็น default escape | ทุก project ตรวจรับโดยมีข้อสังเกต = ค่าเสื่อมเร็ว · audit จะตาม | "A" preferred · "B" use เมื่อจริงๆ minor gap + commitment |
| ปกปิด minor gap หวังว่า committee ไม่เห็น | Audit ตามทีหลัง · ทั้ง PM + committee ผิด | Disclose ทุก gap ใน Evidence Pack · let "B" option ทำงาน |
| Push vendor commitment letter ก่อนคุยจริง | Vendor ฟัน → ไม่ทำตาม · committee เสียศรัทธา | Negotiate vendor commit ก่อน meeting · เซ็นในห้อง |
| ปล่อยให้ committee meeting ไม่มี agenda | Drift to discussions ที่ไม่ relevant · ไม่จบ | PM run agenda · time-box · referenced ระเบียบ |
| "Evidence Pack ส่งวันประชุม" | Committee ไม่มีเวลาอ่าน · panic + postpone | ส่ง 1 สัปดาห์ล่วงหน้า minimum |
| Frame เป็น binary (A or C เท่านั้น) | Committee ติด deadlock | Always present 3-option (A · B · C) |

---

## 🎯 Outcome Signal

**Working:**
- ✅ Acceptance meeting เสร็จใน 1 รอบ (ไม่ adjourn-reschedule)
- ✅ MOM ระบุ option ชัด (A · B · C) + ข้อสังเกต ถ้ามี
- ✅ Committee สามารถ defend ถ้าถูก audit ภายหลัง (Evidence Pack ก็มี)
- ✅ Vendor + PM + committee align on remediation timeline
- ✅ Payment trigger เปิด (B option ยังให้ payment % per contract)

**Failing:**
- ❌ Committee request adjourn → "ขอเวลาทบทวน" 2-3 ครั้ง
- ❌ Acceptance meeting เลื่อน 4+ สัปดาห์ · ค่าปรับ delay trigger
- ❌ Committee ขอ evidence ที่ Evidence Pack มีอยู่แล้ว → signal ว่าไม่ได้อ่าน → Step 2 (pre-walkthrough) miss
- ❌ Vendor หลังเซ็น "ข้อสังเกต" แต่ไม่ remediate ตาม timeline → RAID stuck

---

## 🔗 Cross-Refs

- `_methods/Walkthrough-Approval.md` — pair with Step 2 (pre-walkthrough)
- `_methods/Stealth-Discovery.md` — ถ้า committee ลังเลด้วยเหตุ political (ไม่ใช่ document gap) ต้อง stealth discovery ก่อน
- `_methods/Visitor-Pattern.md` — Phase 4 Coach persona = PM ใน Step 4 (frame the choice)
- `_shared/checklists/phase-4-exit.md` — UAT/Go-Live exit gate uses this method
- `_shared/checklists/AI-Output-Human-Verification.md` — Top-10 Never-Miss fields go into Evidence Pack
- `_shared/templates/RAID-log.md` — track "ข้อสังเกต" remediation

**Regulation reference (PM should verify exact wording per current version):**
- พรบ.การจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560
  - มาตรา 100-105: การบริหารสัญญาและการตรวจรับพัสดุ
  - มาตรา 120: ความรับผิดของผู้ปฏิบัติหน้าที่
  - มาตรา 121: การคุ้มครองผู้ปฏิบัติหน้าที่โดยสุจริต ตามอำนาจ ตามระเบียบ
  - มาตรา 157 ประมวลกฎหมายอาญา: เจ้าพนักงานปฏิบัติหน้าที่โดยมิชอบ
- ระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560
  - ข้อ 175 (5): การตรวจรับโดยมีข้อสังเกต
  - ข้อ 176-178: ขั้นตอนการตรวจรับ · บันทึก · เอกสาร

> ⚠️ **Cite verifier note:** Section numbers verified via secondary sources (search · cite) but PM should pull primary source (ratchakitcha.soc.go.th) per engagement · regulation may have amendments (e.g., 2566 changes for กรณีเร่งด่วน).

---

## 📈 Evidence base

- **R03 Thai-Gov-IT-Project-Lifecycle** — Phase 15 acceptance committee dynamics
- **R04 AI-PMO-Gov-Traditional-Research** — Thai law landscape · acceptance liability
- Practitioner observation: across 10+ engagements (pre-framework era · generic pattern · no specific customer cited per CB-17)

---

## 📜 Version

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-17 | Initial · v1.1.0 release · Method #9 (post-v1.0.1 critique fix) |
