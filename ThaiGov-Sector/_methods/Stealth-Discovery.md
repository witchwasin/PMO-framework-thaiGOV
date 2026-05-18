# Method: Stealth Discovery

> **Tagline:** "Political-savvy req gathering — รู้ก่อนเซ็น TOR ว่าใครต้องการอะไรจริง"
> **Status:** v0.3.3 (2026-05-16) — generic methodology · scope-boundary compliant

---

## 🎯 เมื่อไหร่ใช้

- Pre-RFP / Pre-TOR phase — ก่อนเซ็นสัญญา
- เมื่อ stakeholder map ไม่ชัด / มี hidden agenda
- เมื่อ official requirement document conflict กับ real needs
- โครงการที่มีหลาย power center
- **โครงการ takeover / rescue** ที่ขาด baseline doc — ทำ formal discovery ไม่ได้เพราะจะเปิด gap

## 💡 Why it works

- งานรัฐ + B2B enterprise มี **2 layer ของ requirement** — "เขียนใน TOR" vs "จริงๆต้องการอะไร"
- การเก็บ req แบบเปิดเผย → ได้ official answer เท่านั้น
- Stealth channel (micro-conversation, observe coffee break, สัมภาษณ์ระดับ operational user) → ได้ unofficial truth
- Cross-check 2 layer = **real defensible requirement**

## 🔧 How to execute

### Step 1 — Stakeholder mapping (covert)

- Power-Interest matrix แบบไม่เปิดเผย
- หา **"informal influencer"** ที่ไม่อยู่ใน org chart (ช่างหน้างาน · supervisor ระดับกลาง · long-tenure staff)
- ระบุ "key man" 3-5 คนต่อ flow

### Step 2 — Micro-conversation campaign (2-3 สัปดาห์)

- ไม่จัด formal interview / workshop
- ใช้ casual setting: coffee chat · lunch · site walk
- **Framing:** "ผมเป็นน้องใหม่ที่ต้องเรียนรู้ระบบ — พี่ช่วยเล่าให้ฟังหน่อย"
- ใช้ **story-based question** แทน checklist:
  - ❌ "Process มีกี่ step?"
  - ✅ "ตอนที่ลูกค้าสั่งของ deadline กระชั้นที่สุด พี่ทำยังไง?"
- ห้าม record / note ระหว่าง chat · บันทึกหลังกลับเข้า office

### Step 3 — Field observation (1-2 สัปดาห์)

- เข้า site ในฐานะ "ผู้จะ implement ระบบ — มาดูบรรยากาศก่อน"
- สังเกต production board / work order / handoff ระหว่างไลน์
- ถ่ายภาพ workflow + cross-check กับสิ่งที่ key man เล่า

### Step 4 — Existing artifact as cover

- ใช้ document version เดิม (เช่น Service Blueprint, BRD draft) เป็น **"working baseline"**
- Present ใน meeting ว่า "เรา validate / refine baseline"
- เนื้อหาใหม่ที่ surface จาก channel 1-2 → map กลับเข้า baseline → present เป็น "การ refine" ไม่ใช่ "การสร้างใหม่"

### Step 5 — Triangulation rule

ทุก requirement ต้องผ่าน 3 sources:
1. มีใน official baseline — หรือ derivable
2. Key man อย่างน้อย 2 คน confirm flow + edge case
3. Field observation match

→ 2/3 confirm = include · 3/3 = high priority must-have · 1/3 = surface กับ Lead แต่ไม่ commit

### Step 6 — Synthesis → official requirement

- แปล insight เป็น req ที่ defensible
- ไม่ cite source ของ stealth info ใน official document
- Output: Product Backlog / FSD / RTM ที่ค่า traceable

## ⚠️ Anti-patterns

- ❌ ห้ามใช้กับ stakeholder ที่ rank สูงกว่า (เสี่ยงเสีย access ถ้าโดนจับได้)
- ❌ ห้ามใช้ปรากฏใน MOM / formal record
- ❌ ห้าม leak unofficial info ไป third-party (vendor, partner)
- ❌ ห้าม manipulate — ใช้ observe เท่านั้น
- ❌ ห้ามใช้ปกปิด **systemic risk / financial loss / compliance violation** จากลูกค้า
- ❌ ห้ามใช้ถ้า final output ไม่สามารถ verify กับ field reality ได้

## ✅ Ethical guardrails

Method นี้ใช้ได้เฉพาะเมื่อ:
- ✅ Final output (req) **ถูกต้อง verifiable** กับ field reality
- ✅ ไม่ปกปิด material defect / risk จากลูกค้า
- ✅ ผลลัพธ์ดีกว่าทางเลือก "เปิดเผย gap" (เช่น ทีมรอด · ลูกค้าได้ระบบที่ใช้งานได้จริง · ป้องกันการ blame ทีม dev เดิม)

## 📊 Outcome signal (จาก field application)

- Discovery & FSD Sign-off cycle ลดได้ ~25-30% (ภายใน 1 engagement archetype: B2B manufacturing ERP turnaround, 2022-2023)
- 3-source triangulation = req defect rate ลดลงเทียบกับ workshop-only baseline

## 🔗 Cross-References

- Phase 1: `1.1-TOR-Ingestion/` (req validation)
- Phase 1: `1.2-RTM/` (cross-check against official req)
- Phase 5: `5.2-Lessons-Learned-AI-KB/` (capture surfaced informal patterns)

> **Evidence ref:** Field-tested in B2B manufacturing ERP rescue (PIP-status engagement, 2022-2023). Owner workspace `01-Portfolio/Case-Studies/` retains full narrative (private).
