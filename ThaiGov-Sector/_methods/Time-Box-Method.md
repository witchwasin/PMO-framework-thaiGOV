# Method: Time Box

> **Tagline:** "Fixed duration · variable scope — ทำเท่าที่ได้ในเวลาที่ให้ ที่เหลือเข้า backlog"
> **Status:** v0.3.4 (2026-05-16) — generic methodology · scope-boundary compliant

---

## 🎯 เมื่อไหร่ใช้

- Meeting / review / decision cycle ที่ "ทุกอย่างต้อง 100% ก่อนเริ่ม" — บีบให้ตัดสินใจ
- Sprint / ceremony cadence (Scrum events ทุกตัวมี time box ตามมาตรฐาน)
- Walkthrough · workshop · feedback session ที่ feedback ไม่จบ
- ใช้คู่กับ `Walkthrough-Approval.md` (time box คือ enforcement mechanism ของ walkthrough)
- ทุกครั้งที่ "ขอข้อมูลเพิ่ม / ขอแก้ก่อน / ขอ review รอบเดียว" → กำลังจะลื่นไถลเป็น infinite loop

## 💡 Why it works

- **Fixed duration > variable scope** — เลือก lock เวลา ไม่ใช่ lock งาน · ที่เหลือเข้า backlog
- งาน complex ไม่ใช่ "ทำไม่เสร็จเพราะ effort น้อย" — มัก stuck เพราะ **รอข้อมูล / รอคน / รอ approval แบบไร้ deadline**
- Time box = **deadline ที่ตกลงล่วงหน้า** · ทำให้ stakeholder เตรียมตัว + จัด priority เอง
- การ time-box แบบเข้มงวด ป้องกัน scope creep + ป้องกัน analysis paralysis
- Scrum framework ใช้ pattern นี้กับทุก ceremony (Sprint Planning, Daily, Review, Retro) — proven across decades

## 🔧 How to execute

### Step 1 — Declare time box ล่วงหน้า

- Communicate **duration + cutoff time** ก่อนเริ่ม session
- ใส่ใน calendar invite + agenda
- ตัวอย่าง:
  - Walkthrough = **90 min** (15 + 45 + 20 + 15 segmentation per `Walkthrough-Approval.md`)
  - Sprint Planning = **2 hr per week of sprint**
  - Daily Scrum = **15 min**
  - Backlog Refinement = **5-10% ของ sprint** (~3 hr / 2-week sprint)

### Step 2 — Run within box (no overtime)

- Facilitator **บังคับเวลา** — ถึง cutoff = end · ไม่ว่างานเสร็จมั้ย
- ใช้ visible timer (clock บน screen หรือ physical timer)
- ห้าม "ขอเวลาอีก 5 นาที" — เพราะนั่นคือเริ่มของ scope creep
- ถ้าใครยังพูดไม่จบ → เข้า backlog → schedule follow-up box ใหม่

### Step 3 — Capture overflow → backlog

- งานที่ค้าง (review item · question · decision pending) → **เข้า backlog ทันที**
- Owner + due date + next box scheduled
- เป็น formal action item (ใน Jira/Trello/ticket) · ไม่ใช่ verbal "เดี๋ยวมาคุยต่อ"

### Step 4 — Next box = next opportunity

- ถ้างานไม่จบใน box แรก → schedule box ที่ 2 · **ห้ามขยาย box เดิม**
- Box หลายตัวเรียงกัน > 1 box ยาวเดียว (energy drop, decision quality drop)
- Limit: 3 boxes max ต่อ topic · เกินกว่านั้น = escalate (ติด blocker จริง · ไม่ใช่ time box ผิด)

### Step 5 — Reflect box quality (per cadence)

- หลัง 3-5 boxes → review: box ขนาดเหมาะมั้ย / facilitator บังคับเวลามั้ย / scope ใหญ่เกินกว่า box รับมั้ย
- ปรับ box duration ตาม actual observation · ไม่ใช่ assumption

## ⚠️ Anti-patterns

- ❌ **"ขอเวลาอีก 5 นาที"** — เปิดประตูให้ box เสีย discipline · ครั้งต่อไปจะหลวมขึ้น
- ❌ Time box ที่ **ไม่บังคับ cutoff** — กลายเป็น guideline, ไม่ใช่ rule
- ❌ Box ที่ **ใหญ่เกินไป** (3+ hr) — energy หมด · decision quality drop · เหมือนไม่มี box
- ❌ Box ที่ **เล็กเกินไป** (15 min สำหรับ complex topic) — frustration · นัดใหม่ตลอด
- ❌ ใช้ Time Box กับงานที่ **ต้องการ depth จริง ๆ** (research deep-dive · architecture deep-think) — ตัด quality
- ❌ Box ไม่มี **agenda ชัด** ก่อนเริ่ม — กลายเป็น chat session ไม่มีจุดจบ
- ❌ Box ที่ stakeholder สำคัญไม่มา — ตัดสินใจไม่ได้ · reschedule แทน

## ✅ Pair with other methods

- **Walkthrough Approval** — time box คือ enforcement ของ walkthrough cadence (90 min)
- **Black Box Initiative** — time box + sync session = no async overflow back to single-owner
- **50 Reports Method** — meeting ที่ใช้ data-driven trade-off ต้องมี time box (1 hr) ป้องกัน feature debate ไม่จบ
- **Visitor Pattern** — persona declaration ทำใน first 10 min ของ box

## 📊 Outcome signal (จาก field application)

- Review cycle ลดจาก "infinite email loop" → finite-N boxes (typically 1-3 boxes ต่อ milestone)
- Sprint ceremonies ใช้เวลา ~10-15% ของ sprint duration (ตามมาตรฐาน Scrum) · ไม่ overflow
- Team confidence สูงขึ้น — รู้ว่า meeting จบเมื่อไหร่ · เตรียมตัวมาดีขึ้น

## 🔗 Cross-References

- **Theory background:** `../Research/Agile-Reference.md` §7.9 (Scrum Events Time Box reference table)
- **Pair tactics:**
  - `_methods/Walkthrough-Approval.md` (time box ใน walkthrough = 90 min)
  - `_methods/Black-Box-Initiative.md` (time box + sync-only = anti-bottleneck)
- **Phase touchpoints:**
  - Phase 2 — `2.1-Master-Schedule-CPM/` (sprint cadence sizing)
  - Phase 3 — `3.1-Parallel-Dev-Workflow/` (ceremony cadence)
  - Phase 3 — `3.2-Walkthrough-Approval/` (primary enforcement)

> **Evidence ref:** Practitioner pattern observed across multi-engagement archetypes (B2B manufacturing ERP turnaround 2022-2023) — Time Box used to break async review loops that previously stalled discovery cycles by 2-4 months. Theory backing from `Research/Agile-Reference.md` Scrum digest. Owner workspace `01-Portfolio/Case-Studies/` retains full narrative (private).
