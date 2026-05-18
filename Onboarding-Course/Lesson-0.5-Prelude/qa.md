# Lesson 0.5 · Prelude — Q&A

> Common stuck points + fixes

---

## ❓ Q1 · ไม่เข้าใจ "Adoption Sequence"

**ติดตรง:** ทำไม Phase 1 → 5 → 2 → 4 → 3 · ไม่ใช่ 1 → 2 → 3 → 4 → 5?

**Fix:**

ลำดับเลข phase = **pedagogy/lifecycle** ลำดับการเรียน + การสร้าง output dependency
- Phase 1 output (RTM) ↓ feeds Phase 2 input
- Phase 2 output (FSD) ↓ feeds Phase 3 input
- ฯลฯ

แต่ **Adoption Sequence** = **value-velocity** สำหรับ PM ที่กำลัง adopt framework ครั้งแรก
- Phase 1 = easiest + AI-heavy → เห็น value ทันที (RTM · Compliance Checklist)
- Phase 5 = knowledge capture → low-friction · ทำได้แม้ project ปัจจุบันยังไม่จบ
- Phase 2-3-4 = heavier content · adopt หลังเห็น value แล้ว

**Pitfall ที่ pattern แก้:** PM ลอง adopt framework โดยเริ่ม Phase 2 (Planning) ก่อน · ติดที่ WBS decomposition · abandon framework ก่อนถึง Phase 4-5 ที่เป็น crown jewel

**Course note:** Lesson 1-5 = pedagogy sequence · adoption sequence จะลึกใน Lesson 5

---

## ❓ Q2 · งง Method vs Skill — ต่างกันยังไง?

**ติดตรง:** Stealth Discovery vs `/wws tor` · เหมือนกันหรือเปล่า?

**Fix:**

**Stealth Discovery = Method** = วิธีคิด · "ทำยังไงให้ได้ political intel จาก stakeholder โดยไม่ alert"
- เป็น strategy · ไม่ใช่ tool
- ใช้ใน Phase 1 (pre-bid intel) + Phase 4 (committee fear discovery)
- ไม่มี command พิมพ์ตรงๆ · เป็น approach

**`/wws tor` = Skill** = automated command
- พิมพ์ใน Claude Code · run 9 sub-tasks ของ Phase 1.1 อัตโนมัติ
- ใช้ AI prompts + JSON schemas
- **Skill executes sub-tasks · Method guides PM thinking**

**Hierarchical relation:**
- Stealth Discovery (Method) อาจ use `/wws tor` (Skill) เพื่อ run 1.1.6 Stakeholder Map sub-task
- หรือไม่ใช้ skill เลย · just informal coffee chat (also valid Stealth Discovery)

→ Method = how-to-think · Skill = how-to-execute · Sub-task = what-to-do

---

## ❓ Q3 · Mode Matrix งง · ทำไมต้อง declare?

**ติดตรง:** "Historical/archive intake → produce synthetic deliverables" หมายความว่ายังไง?

**Fix:**

**Scenario:** มีคน engineering manager ส่ง archive folder ของ project ที่จบ 2 ปีแล้วให้คุณ · ขอให้ run "WWS Phase 4 acceptance review"

**ถ้า declare Live + Audit:**
- ❌ ผิด · เพราะ live team ไม่มีให้ interview · live telemetry ไม่มีให้วัด
- Output จะเป็น "fabricated · educated guess" · ไม่ valid framework run

**ถ้า declare Historical + Audit:**
- ✅ ถูก · Phase 4 truncated to "what artifacts say · without live verification"
- Output = audit narrative · documentable · honest about what cannot be verified

**ถ้าไม่ declare เลย:**
- Default = Live + Bid · run full Phase 2-5 · จะ produce fake deliverables · auditor catch

→ **Declare = honest scope-setting** · ป้องกัน synthetic output ที่ fail audit

---

## ❓ Q4 · 10 methods · จำไม่หมด

**ติดตรง:** ทุก method ต้องจำชื่อ + use case ทั้งหมด?

**Fix:**

**ไม่ต้อง · จำแค่ 3 ก็พอตอนนี้:**

1. **Stealth Discovery** (Phase 1 · pre-bid intel)
2. **Committee De-risking** ⭐ (Phase 4 · acceptance armor)
3. **Tech Lead Interface** 🆕 (cross-phase · PM↔SA/TL handoff)

อีก 7 methods (Visitor Pattern · Walkthrough Approval · Time Box · Black Box · Undercover Audit · 50 Reports · Hypercare Gap) จะเจอใน Lesson 1-5 ตามที่ใช้

**Method picker shortcut:** พิมพ์ `/wws method-pick` ใน Claude Code · จะแนะนำ method ตาม scenario

---

## ❓ Q5 · จะรู้ได้ยังไงว่า engagement ของเรา "ใช้ WWS ได้"?

**ติดตรง:** SLIS = perfect fit · แต่ engagement ของผมเล็กกว่า · ใช้ได้ไหม?

**Fix:**

**WWS sweet spot:**
- ✅ TOR-driven IT procurement (มี TOR + vendor + committee)
- ✅ Budget 10-100M+ THB
- ✅ Timeline 12-24 เดือน
- ✅ มี integration (ThaID/e-GP/etc.)

**Smaller engagement (e.g., 5M THB · 6 เดือน · 1 vendor · no committee):**
- 🟡 ใช้ได้ในส่วน · adopt **Phase 1 only** (TOR decode) + skip Phase 4 committee de-risking (overkill)
- ใช้ Mode Matrix = `live + bid` แต่ phase_2_5_strategy = "lean" (custom subset)

**NOT fit:**
- ❌ Private SaaS · no procurement act
- ❌ Pure infrastructure (no software)
- ❌ Internal IT (no external bid)
- ❌ Failed-project rescue (no methodology in WWS)

→ Lesson 0.5 § "Where WWS doesn't apply" มี table

---

## ❓ Q6 · จะ jump skip Lesson นี้ได้ไหม?

**ติดตรง:** ผมมี PMBOK PMP cert + 5 ปี Thai gov experience · ต้องอ่าน Prelude ทั้งหมดไหม?

**Fix:**

**ขั้นต่ำที่ต้องอ่าน (เพื่อ context ตลอด course):**

1. **Scene · เปิดเรื่อง** (Project SLIS) — 1 นาที
2. **5-Phase Journey table** — 1 นาที
3. **Mode Matrix** — 1 นาที
4. **3-Layer Method/Skill/Sub-task table** — 1 นาที

= 4 นาที skim path

**ที่ skip ได้:**
- "Where WWS ต่างจาก PMBOK" (you already know)
- "7 problems WWS แก้" (you've seen patterns)
- "Adoption Sequence" (you can intuit value-first thinking)

แต่ **ACTION 1 · เปิด engagement-brief.md** ห้าม skip · เพราะ Lesson 1-5 จะอ้าง SLIS ตลอด

---

## ❓ Q7 · ไฟล์ engagement-brief.md เปิดไม่ได้

**Fix:**

```bash
# จาก workspace root
ls 02-WWSFramework/Onboarding-Course/_case-study/
# ควรเห็น: engagement-brief.md · TOR-excerpt.md · stakeholder-list.md · bid-response-snippet.md · acceptance-scenario.md
```

ถ้าไม่เห็น · กลับไป Lesson 0 (Setup Gate) · re-verify workspace clone

---

## 🆘 ติดอย่างอื่น?

ลอง:
1. กลับไปอ่าน README.md ของ Lesson 0.5 อีกรอบ
2. เปิด `../_case-study/engagement-brief.md` · re-read scene
3. ส่ง feedback: witchwasin@gmail.com (subject: "WWS Onboarding Course · Lesson 0.5 stuck")
