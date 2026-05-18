# Method: Undercover Audit

> **Tagline:** "อย่าเชื่อ paper — ไปดูเอง แต่อย่าให้รู้ตัว"
> **Status:** v0.3.3 (2026-05-16) — generic methodology · scope-boundary compliant

---

## 🎯 เมื่อไหร่ใช้

- ก่อนเซ็น TOR เพื่อยืนยัน scope (Phase 1)
- ระหว่าง execution เมื่อ vendor claim ว่า "ระบบทำได้" แต่ data บอกไม่ใช่ (Phase 3)
- ก่อน UAT เพื่อตรวจ readiness จริง (Phase 4)
- เมื่อ stakeholder report ไม่ตรงกับ field reality

## 💡 Why it works

- หน่วยงานรัฐ + ผู้รับเหมามี gap ระหว่าง **"สิ่งที่บอก"** (TOR/MOM/Report) กับ **"สิ่งที่เป็น"** (actual site/system)
- การไปดูแบบเปิดเผย → ทุกคนเตรียมหน้าฉาก (วัน site visit อย่างเป็นทางการ ทุกอย่าง "พร้อม")
- การไปดูแบบ undercover (สมมุติเป็น visitor / user / ผู้สนใจ) → ได้ **ground truth**
- Framing สำคัญ: **"verify the claim"** ไม่ใช่ **"catch the liar"**

## 🔧 How to execute

### Step 1 — Pre-visit prep

- ระบุ **specific question** ที่ต้องการคำตอบ (เช่น "device serial number ที่ติดอยู่จริง คือ batch ใหม่หรือ batch เก่า?")
- หา **cover story** ที่สมเหตุสมผล — เช่น ห้อยป้าย "Visitor" ของศูนย์บริการ · framing เป็นผู้สนใจระบบ
- เตรียม **note-taking ที่ไม่เด่น** (notebook ขนาดเล็ก · camera phone — ไม่ใช้ DSLR)
- **Sample plan:** random sites (อย่างน้อย 3-4 location, 2-3 unit per location) — ไม่บอกล่วงหน้า

### Step 2 — On-site

- **สังเกตก่อนถาม** (15-30 นาทีแรกแค่ observe)
- ใช้ user / casual perspective (ถ้าเป็น public service)
- จดเฉพาะ **fact** ไม่จด **interpretation**
- ถาม casual กับ operational staff: "ตัวนี้ของ batch ใหม่หรือเก่าครับ" — มักได้ admit ตรงๆ
- ถ่ายภาพ serial / spec sticker / configuration พอที่ casual visitor จะถ่ายได้

### Step 3 — Post-visit synthesis (ภายใน 2 ชม.)

- เขียน raw observation log ทันที (สดสุด → ข้อมูลแม่นสุด)
- แยก **fact** vs **inference**
- Cross-check กับ official document (vendor delivery report / commissioning record)
- ระบุ **gap** เป็น fact sheet พร้อม photo + serial list

### Step 4 — Committee escalation

- Present fact sheet → committee / sponsor (ไม่ใช่ vendor — กันโดน rebuttal preemptive)
- ถ้า gap ยืนยัน → propose remediation (ไม่ใช่แค่ blame)
- **Remediation pattern:** lab test / re-commissioning / partial accept with condition

## ⚠️ Anti-patterns

- ❌ ใช้กับ stakeholder ที่ trust แล้ว — เสีย relationship
- ❌ ใช้เมื่อ scope ไม่ politically sensitive — overkill
- ❌ Document ในที่ที่อาจ leak (group chat · email cc กว้าง)
- ❌ Framing เป็น "investigation" / "catch the liar" — ทีมลูกค้าจะ reject method
- ❌ ใช้แบบ adversarial — ต้อง pair กับ remediation proposal เสมอ

## ✅ Framing guardrails

- Position visit ใน **"QA / sampling"** frame (ไม่ใช่ "investigation")
- Visit หลัง vendor ส่ง paper report → frame เป็น **"verify the claim"**
- เตรียม remediation option ล่วงหน้า → ลูกค้า committee approve gap surfacing ง่ายขึ้น

## 📊 Outcome signal (จาก field application)

- Detected ~200-300 units ที่ผิด spec ที่ paper report ไม่จับ (1 engagement archetype: national EV fleet rollout, 2021)
- Project saved from full-tear-down via Lab Test buy-in (7 brand variant test plan)
- Schedule: ส่ง 4/7 vehicle types เร็วกว่าเป้า · เหลือ 1 type ติด external blocker (charging station readiness)

## 🔗 Cross-References

- Phase 1: `1.1-TOR-Ingestion/` (req validation)
- Phase 3: `3.3-Hardware-Site-Audit/` (primary use)
- Phase 4: `4.3-UAT-Script-RTM/` (UAT readiness check)

> **Evidence ref:** Field-tested in national EV fleet management rollout (2021, 4-province deployment). Owner workspace `01-Portfolio/Case-Studies/` retains full narrative (private).
