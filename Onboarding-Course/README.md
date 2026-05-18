# 🎓 WWS Framework — Onboarding Course

> **Interactive course · 7 lessons (0 · 0.5 · 1-5) · ~3.5-4 hr (standard) · 2-2.5 hr (accelerated) · 4.5-5 hr (extended)** · เปลี่ยนจาก "อ่าน docs 5,000 บรรทัด" → "เดินทุก phase ทีละ sub-task w/ input/output flow"
> **Pedagogy inspired by:** [`ltd-ai-101`](https://github.com/longtundiary/ltd-ai-101.git) (Paint, ลงทุน Diary) · enhanced with **storytelling narrative arc** (v1.2.0)
> **Version:** 1.3.0 (2026-05-19 · **Sr PM Patch Pack** — 10 fixes across 3 tiers · post-simulation review per junior + Sr PM dual-perspective rating · ships with WWS v1.4.6+)
> **Previous:** 1.2.1 (voice humanization + `.progress.md` deprecation · 2026-05-18 · ships with WWS v1.4.4+) · 1.2.0 (storytelling restructure · Lesson 0.5 Prelude + Phase 1-5 walkthroughs · per D-PCC10)

---

## 🎬 Narrative Arc

ทุก lesson follow SLIS engagement chronologically:

```
Lesson 0    → Setup Gate (verify environment)
Lesson 0.5  → Prelude (scene · map · before entering Phase 1)
Lesson 1    → Phase 1 Pre-Project & TOR Decoding (14-day flow)
Lesson 2    → Phase 2 Master Planning (4-6 wk · WBS · FSD · System Design)
Lesson 3    → Phase 3 Execution & Unblocking (12-16 wk · build · audit)
Lesson 4    → Phase 4 UAT & Go-Live (4-8 wk · Committee De-risking ⭐)
Lesson 5    → Phase 5 Closure & Hypercare (close arc · continuous learning)
```

→ Project SLIS = protagonist · ทุก phase ขับเคลื่อนเรื่องเดียวกันต่อเนื่อง

---

## 🎯 หลังจบ course นี้ คุณจะ...

- ✅ เข้าใจ WWS 5-Phase Lifecycle + 10 Methods + Mode Matrix (mental model · จาก Lesson 0.5 Prelude)
- ✅ เดิน Phase 1-5 ครบ · ทุก sub-task มี input/output/owner/pass-to/why
- ✅ Decode TOR ของจริงด้วย `/wws tor` 9 sub-tasks (Lesson 1)
- ✅ แตก WBS + FSD + System Design + ADRs (Lesson 2 · incl. SA Track sub-tasks 2.1.7.5 + 2.2.8.5)
- ✅ Execute build phase · walk through · audit (Lesson 3 · incl. 3.1.1.5 Detailed Design Review)
- ✅ Build Evidence Pack 8 docs · 3-Option Frame · Committee De-risking (Lesson 4 ⭐)
- ✅ Hypercare + capture F-/L-/I- findings · continuous learning loop (Lesson 5)
- ✅ NEW: Spot wrong AI output (Lesson 1 · F-S20 anti-fab demo)

→ **เป้าหมาย:** หลัง course นี้ · พร้อมเริ่ม real engagement · existing docs (GUIDEBOOK · IO-REFERENCE · ฯลฯ) ใช้เปิดเมื่อ need detail · ไม่ต้องอ่านจบก่อน start
> *(ระดับความพร้อมขึ้นกับ background · Course ช่วย accelerate · ไม่ใช่ replace experience)*

---

## 🛠 ก่อนเริ่ม

**ไม่ต้อง self-check อะไรด้วยตัวเอง** · Lesson 0 (Setup Gate) จะ verify ให้:
- ✅ Claude Code installed
- ✅ Workspace cloned
- ✅ `/wws` + `/start-onboarding` skills loadable
- ✅ Case study readable from Lesson folders

→ ใช้เวลา 10-15 นาที (ถ้า environment พร้อมแล้ว · ผ่านเร็ว)

**2-Window setup** (Lesson 0 อธิบาย · ใช้จริงตั้งแต่ Lesson 2):
- Window 1 = course window (อ่าน lesson + checkpoint + qa)
- Window 2 = workshop window (run commands · capture findings)

---

## 🚀 เริ่มยังไง

```bash
# ใน Claude Code (Window 1) พิมพ์
/start-onboarding
```

→ จะโหลด Lesson 1 ให้อ่าน · พร้อม STOP/ACTION checkpoints

**ถ้าไม่ใช้ command:** เปิดไฟล์ตามลำดับเอง:
0. [`Lesson-0-Setup/README.md`](Lesson-0-Setup/README.md) — Setup Gate (one-time · skip if already verified)
0.5. [`Lesson-0.5-Prelude/README.md`](Lesson-0.5-Prelude/README.md) — **Prelude · scene + map before Phase 1 (NEW v1.2.0)**
1. [`Lesson-1-Foundations/README.md`](Lesson-1-Foundations/README.md) — Phase 1 Pre-Project & TOR Decoding
2. [`Lesson-2-TOR-Decode/README.md`](Lesson-2-TOR-Decode/README.md) — Phase 2 Master Planning *(directory name preserved · content = Phase 2)*
3. [`Lesson-3-Methods-Selection/README.md`](Lesson-3-Methods-Selection/README.md) — Phase 3 Execution & Unblocking *(directory name preserved · content = Phase 3)*
4. [`Lesson-4-Committee-Compliance/README.md`](Lesson-4-Committee-Compliance/README.md) — Phase 4 UAT & Go-Live
5. [`Lesson-5-Closure-Learning/README.md`](Lesson-5-Closure-Learning/README.md) — Phase 5 Closure & Hypercare

---

## 📚 Course Structure

```
Onboarding-Course/
├── README.md                ← (this file)
├── CLAUDE.md                ← instructor frame (Claude reads to know how to teach)
├── _assets/
│   └── course-flow.md       ← visual flow (ASCII)
├── _case-study/             ← synthetic engagement "Project SLIS"
│   ├── engagement-brief.md
│   ├── TOR-excerpt.md
│   ├── stakeholder-list.md
│   ├── bid-response-snippet.md
│   └── acceptance-scenario.md
└── Lesson-0 (Setup Gate) + Lesson-1 ถึง Lesson-5/
    ├── README.md            ← lesson body (ACTION/STOP/Checkpoint)
    ├── checkpoint.md        ← 4-6 verify items
    └── qa.md                ← common stuck points + fixes
```

**Case study = "Project SLIS"** · synthetic · 80 ลบ. · 18 เดือน · 220 สาขาห้องสมุด · ทุก lesson reference engagement เดียวกัน

---

## ⏱ Time Budget · 7 Lessons (0 · 0.5 · 1-5)

> 📊 **3 paths calibrated per Course v1.3.0** — เลือก path ตาม background ที่ Lesson 0 ACTION 5 self-rate
> - 🚀 **Accelerated** = PMBOK Sr + Thai gov ≥ 1 yr + Claude Code daily (3/3 area)
> - 🟡 **Standard** = คุ้นเคย 2/3 area
> - 🟠 **Extended** = คุ้นเคย 0-1/3 area (มี break บ่อย · re-read background)

| # | Lesson | Phase Mapping | Standard | Accelerated | Extended |
|---|---|---|---|---|---|
| **0** | **Setup Gate** | — | 10-15 min | 5-10 min | 15-25 min |
| **0.5** | **Prelude** 🆕 v1.2.0 | Foundation | 25-30 min | 15-20 min | 35-45 min |
| **1** | **Foundations** | Phase 1 Pre-Project & TOR Decoding | 40-50 min | 25-30 min | 60-75 min |
| **2** | **TOR Decode** *(name preserved · content = Phase 2)* | Phase 2 Master Planning | 35-40 min | 20-25 min | 50-60 min |
| **3** | **Methods & Skills** *(name preserved · content = Phase 3)* | Phase 3 Execution & Unblocking | 35-40 min | 20-25 min | 50-60 min |
| **4** | **Committee & Compliance** ⭐ | Phase 4 UAT & Go-Live | 45-55 min | 30-35 min | 70-90 min |
| **5** | **Closure & Continuous Learning** | Phase 5 Closure & Hypercare | 30-35 min | 20-25 min | 40-50 min |
| | **Total** | 5 phases | **~3.5-4 hr** | **~2-2.5 hr** | **~4.5-5 hr** |

> ⚠️ **Time estimates ก่อน v1.3.0** ตั้งไว้ 3-3.5 hr ซึ่ง optimistic ~20-30% สำหรับ standard path
> · Standard learners มักใช้เวลาจริงประมาณ 3.5-4 hr (รวม Lesson 4 ที่หนาสุด)
>
> ทำต่อเนื่องในวันเดียว หรือแบ่งทำ 25-min slot ก็ได้ · มี skip-able section markers (`🚀 Accelerated path:`) สำหรับ Sr learners ที่อยากเร่ง

---

## 🧠 Pedagogy Notes

### Why this format vs reading docs?

**Reading 5,000+ lines:**
- ❌ Hard to know "ตอนนี้รู้พอใช้งานหรือยัง"
- ❌ Theory disconnected from practice
- ❌ ลืมง่าย · ไม่ stick

**This course:**
- ✅ Checkpoint ทุก lesson · รู้ทันทีว่าเข้าใจหรือไม่
- ✅ Hands-on กับ synthetic engagement จริงๆ
- ✅ Build skill in cumulative way — Lesson 1 → 5 ทุก lesson reference SLIS engagement เดียวกัน

### Pattern (จาก ltd-ai-101)

- **ACTION:** = ลงมือทำ · เปิดไฟล์ · พิมพ์ command
- **STOP:** = confirm ก่อนไปต่อ · "เห็น output X ไหม?"
- **Checkpoint:** = 4-6 verify items ตอนจบ lesson
- **Q&A:** = stuck points ที่พบบ่อย + fixes

---

## 🤖 Recommended way to use this course

### Single Claude Code window flow

```bash
# 1. เปิด workspace
cd ~/Documents/GitHub/witchwasin
claude

# 2. ใน Claude Code · พิมพ์
/start-onboarding

# Claude จะ:
# - โหลด Lesson 1 README
# - อ่าน CLAUDE.md (instructor frame)
# - นำ ACTION/STOP step-by-step
# - รอ user confirm ก่อนข้าม

# 3. หลัง Lesson 1 จบ · พิมพ์
/start-onboarding lesson 2
# หรือ
Start Lesson 2
```

### ถ้าติดตรงไหน

```bash
# ใน Claude Code · พิมพ์
/start-onboarding stuck <สิ่งที่ติด>
# เช่น
/start-onboarding stuck "ambiguity scan ไม่เจอ keyword"
```

→ Claude จะโหลด `qa.md` ของ lesson ปัจจุบัน · ค้นคำใกล้เคียง · suggest fix

### Resume เซสชันถัดไป

ตอนกลับมา session ถัดไป พิมพ์ `/start-onboarding` เหมือนเดิม Claude จะถามครับว่า:

> "เคยเรียน course นี้มาก่อนไหม? ถ้าเคย ทำถึง Lesson ไหนแล้ว?"

แล้วโหลด lesson ที่เหมาะให้คุณทำต่อ — ไม่มี progress file อะไรค้างไว้ในเครื่อง (เลิกใช้ `.progress.md` ตั้งแต่ instructor frame v1.3.0)

---

## 🔗 หลังจบ course · ทำอะไรต่อ?

1. **Real engagement first time:**
   - [`../HOW-TO-CLONE.md`](../HOW-TO-CLONE.md) — bootstrap engagement repo ใหม่
   - Run `/wws init` ใน folder ใหม่

2. **Reference reading (deep-dive · ตอน need detail):**
   - [`../GUIDEBOOK.md`](../GUIDEBOOK.md) — narrative + executive summary
   - [`../ThaiGov-Sector/IO-REFERENCE.md`](../ThaiGov-Sector/IO-REFERENCE.md) — Phase IO + sub-task Gantt
   - [`../ThaiGov-Sector/_methods/`](../ThaiGov-Sector/_methods/) — 9 method docs
   - [`../ThaiGov-Sector/Rosetta-Stone.md`](../ThaiGov-Sector/Rosetta-Stone.md) — PMBOK/PRINCE2 cross-walk

3. **Continuous learning:**
   - ทุก engagement → capture F-/L-/I- ใน `_engagement/_findings/_findings.md`
   - Framework v1.x.y patches ตาม learning ที่ feed back

---

## 📜 License & Privacy

- **License model (v1.2.2+):** Course is a **teaching layer** above the dual-licensed parent framework — see [`../ThaiGov-Sector/LICENSE.md`](../ThaiGov-Sector/LICENSE.md) router
  - **Course methodology + lesson text** = Open Core (Apache 2.0) — adapt freely
  - **`_case-study/` files** = covered by parent's Commercial scope (templates/prompts referenced) — read freely · don't redistribute case study text verbatim outside this course
  - **No progress file written per learner** (เลิกใช้ `.progress.md` ตั้งแต่ instructor frame v1.3.0 · instructor ถามผู้เรียนทุก session แทน)
- **Privacy:** Course content + case study = 100% synthetic · ปลอดภัยจาก privacy concern
- **Adaptation:** OK to customize course สำหรับ organization's specific engagement type · DO NOT redistribute as own competing onboarding product

---

## 🆘 Help & Feedback

- **ติดในระหว่าง course:** `/start-onboarding stuck <thing>` · จะเปิด qa.md ของ lesson ปัจจุบัน
- **General WWS question:** ดู [`../READING-ORDER.md`](../READING-ORDER.md)
- **Course feedback:** witchwasin@gmail.com (subject: "WWS Onboarding Course Feedback")

---

## 🚀 พร้อมเริ่ม?

```
/start-onboarding
```

หรือเปิด [`Lesson-0.5-Prelude/README.md`](Lesson-0.5-Prelude/README.md) เลย (ถ้าผ่าน Lesson 0 แล้ว)
