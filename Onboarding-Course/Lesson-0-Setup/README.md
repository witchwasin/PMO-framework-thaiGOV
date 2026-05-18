<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# Lesson 0 · Setup Gate

> **เวลา:** 10-15 นาที (ทำครั้งเดียว ถ้า Claude Code กับ workspace พร้อมอยู่แล้วก็ข้ามได้เลย)
> **จะได้ verify อะไร:** Claude Code ติดตั้งหรือยัง · `/wws` skills โหลดได้ไหม · workspace clone มาหรือยัง · เข้าใจ pattern 2-window setup หรือเปล่า
> **ต้องรู้อะไรก่อน:** ไม่ต้องครับ — Lesson นี้คือ prerequisite gate
> **Hands-on level:** 🛠 system check + ติดตั้งเล็กน้อย (ถ้ายังไม่มี)

---

## 🎯 ทำไมต้องมี Lesson นี้

ตอน smoke test รอบ 17 พ.ค. 2026 พบว่า junior PM ที่ขาดอะไรสักอย่างใน 3 prereq (Claude Code, `/wws`, workspace clone) จะติดตั้งแต่ก่อน Lesson 1 จะเริ่มด้วยซ้ำ และไม่มีทางออกให้กลับมาต่อได้

Lesson 0 เลยเกิดมาเป็น **safety gate** ครับ — กันไว้ไม่ให้ใครเดินเข้า Lesson 1 ทั้งๆ ที่ environment ยังไม่พร้อม

> ถ้าทุกข้อใน checkpoint ของ lesson นี้ผ่าน ✅ แล้ว ข้ามไป Lesson 0.5 ได้เลยครับ ไม่ต้องอ่านจนจบ

---

## 📚 ปูพื้น (อ่าน 3 นาที)

### ทำไมต้อง Claude Code (ไม่ใช่ Cursor หรือ Copilot)?

WWS Framework ตั้งแต่ v1.4.2 เป็นต้นมา ออกแบบให้ทำงานเต็มประสิทธิภาพกับ Claude Code โดยเฉพาะครับ เหตุผลคือ 3 ระบบที่เป็นหัวใจ:

1. **Skills system** — คำสั่งอย่าง `/wws tor`, `/wws compliance-check`, `/start-onboarding` ต้องใช้ runtime ที่อ่าน SKILL.md เป็น
2. **Hooks system** — ใน workspace มี `.claude/hooks/scope-check.sh` คอย enforce HARD RULES (กัน leak ข้อมูลลูกค้าออก public) ซึ่ง Claude Code จะรันให้อัตโนมัติ
3. **Memory system** — `~/.claude/.../memory/` เก็บ context ข้าม session ให้ AI จำได้ว่าโปรเจคทำมาถึงไหน

> ⚠️ Cursor, Copilot หรือ harness อื่นๆ จะ "อ่าน" body ของ framework ได้ (อ่าน docs, ทำ method ตามตำรา) แต่ไม่ได้ skill ecosystem ที่เป็นตัวเร่งความเร็ว ใน v1.3 เป็นต้นมามี cross-harness support บางส่วน (`.cursor/`, `.codex/`, `GEMINI.md` มีให้แล้ว) แต่ skill ports ยังไม่ครบครับ — แนะนำให้เริ่มที่ Claude Code ก่อน

### 2-Window Setup คืออะไร

ตอนเรียน course นี้ และตอนทำงานจริงต่อจาก Lesson 2 เป็นต้นไป คุณจะเปิด terminal/IDE 2 หน้าต่างควบกัน:

```
┌─────────────────────────────┐  ┌─────────────────────────────┐
│  Window 1 · Course window   │  │  Window 2 · Workshop window │
│                             │  │                             │
│  cwd: Onboarding-Course/    │  │  cwd: (engagement folder    │
│       Lesson-N/             │  │        จริง · Lesson 2+)    │
│                             │  │                             │
│  • อ่าน lesson README       │  │  • รัน /wws skills          │
│  • ดู checkpoint            │  │  • Capture findings         │
│  • เปิด qa.md ถ้าติด        │  │  • พิมพ์ command hands-on  │
└─────────────────────────────┘  └─────────────────────────────┘
```

แนวคิดคือ Window 1 = "ตำรา" Window 2 = "workshop จริง" จะได้ไม่สับสนว่าตอนนี้กำลังอ่านอยู่หรือลงมือทำอยู่

> Lesson 1 ใช้แค่ Window 1 ก็พอครับ (ยังเป็น conceptual ไม่มี command) เริ่ม Lesson 2 ค่อยเปิด Window 2

---

## 🛠 ลงมือทำ (10 นาที)

### ACTION 1 · เช็คว่า Claude Code ติดตั้งแล้วหรือยัง

เปิด terminal แล้วพิมพ์:

```bash
claude --version
```

**STOP — ดูผลลัพธ์**

ควรจะเห็นบรรทัดประมาณ `claude version X.Y.Z`

- ❌ ถ้าขึ้น "command not found": Claude Code ยังไม่ติดตั้ง ลองโหลดจาก https://claude.com/claude-code ก่อนครับ Mac/Windows มีให้หมด ติดตั้งเสร็จแล้ว restart terminal แล้วลองใหม่อีกที
- ✅ ถ้าเห็น version: ผ่าน ไป ACTION 2 ต่อได้

### ACTION 2 · เช็คว่า workspace clone มาแล้วหรือยัง

ใน terminal เดิม พิมพ์:

```bash
ls ~/Documents/GitHub/witchwasin/02-WWSFramework/Onboarding-Course/
```

**STOP — ดูผลลัพธ์**

ต้องเห็น folder `Lesson-0-Setup/`, `Lesson-1-Foundations/` ไปจนถึง `Lesson-5-Closure-Learning/`

- ❌ ถ้าไม่เห็น folder เหล่านี้: workspace ยังไม่ได้ clone หรืออยู่คนละ path ลองถาม framework owner เรื่อง clone path/access หรือเช็ค email invitation (private repo) ดูครับ
- ✅ เห็นครบ: ไป ACTION 3 ต่อ

### ACTION 3 · เช็คว่า `/wws` skill โหลดได้

เปิด Claude Code ใน workspace ก่อน:

```bash
cd ~/Documents/GitHub/witchwasin/
claude
```

พอ Claude Code เปิดขึ้นมา พิมพ์:

```
/start-onboarding
```

**STOP — ดูว่า Claude ตอบยังไง**

ที่ควรเกิดคือ Claude ทักทายมา แล้วเริ่มโหลด **Lesson 0.5 Prelude** ให้ (course v1.2.0 เปลี่ยนมาเป็น flow 7 lessons แล้ว) ถ้าเจอ error "skill not found" แปลว่ายังมีปัญหา

- ❌ ถ้า skill not found: ลองเช็คก่อนว่ามีไฟล์ skill ไหม
  ```bash
  ls .claude/skills/start-onboarding/
  ```
  ถ้าไม่มี ลอง `git pull origin main` ดึง latest มาก่อน ยังไม่หาย ไปดู [`qa.md`](qa.md) หัวข้อ "skill not found"
- ✅ ถ้า Claude ทักทาย + เริ่ม course: setup ผ่านแล้ว พิมพ์ "stop ผมยังอยู่ Lesson 0 อยู่" เพื่อพักก่อนทำ checkpoint ครับ

### ACTION 4 · เช็คว่า case study อ่านได้

ใน Claude Code พิมพ์:

```
ขอ skim สรุป ../_case-study/engagement-brief.md ของ Onboarding-Course สัก 5 บรรทัด
```

**STOP — ดู keyword**

Claude ต้องอ่านไฟล์ได้ และสรุปออกมาแล้วมีคำพวก "SLIS", "220 ห้องสมุด", "80 ลบ.", "18 เดือน" ปรากฏอยู่ในนั้น

- ❌ ถ้า Claude บอก "file not found": working directory ไม่ตรง ลอง `cd 02-WWSFramework/Onboarding-Course/Lesson-0-Setup/` ก่อนเปิด Claude Code ใหม่
- ✅ ถ้าสรุปได้: environment พร้อมแล้ว ไปทำ Checkpoint ปิดท้ายเลยครับ

### ACTION 5 · บอก instructor หน่อย ว่า background คุณเป็นยังไง

ข้อนี้ไม่ใช่ test ครับ ตอบในใจก็ได้ — แค่อยากให้ instructor calibrate ความเร็วบทเรียนให้พอดี:

1. มี background PMBOK หรือ PRINCE2 ไหม? (มี / ไม่มี)
2. เคยทำ Thai gov IT project มากี่ปี? (>1 ปี / <1 ปี / ไม่เคย)
3. ใช้ Claude Code บ่อยแค่ไหน? (ทุกวัน / สัปดาห์ละครั้ง / ครั้งแรก)

**STOP — ดู path ที่เหมาะกับคุณ**

- ✅ PMBOK + Thai gov + Claude Code ทุกวัน → accelerated path (~1.5 ชั่วโมง)
- 🟡 2 ใน 3 ข้อคุ้นเคย → standard path (~2 ชั่วโมง)
- 🟠 คุ้นเคย 0-1 ข้อ → extended path (~3 ชั่วโมง) แนะนำให้พักเป็นช่วงๆ และอ่าน background ซ้ำได้

---

## ✅ Checkpoint (2 นาที)

เปิด [`checkpoint.md`](checkpoint.md) ตรวจ 4 ข้อก่อนไป Lesson 0.5 ครับ

---

## 🎬 ก้าวต่อไป · พบ SLIS (Lesson 0.5 Prelude)

ก่อนจะเข้า Phase 1 (Lesson 1) ขอแนะนำให้คุณรู้จักกับ **Project SLIS** ก่อน — เป็น engagement สมมติที่คุณจะรับบทเป็น PM ไปตลอด 5 บทเรียนข้างหน้า

Lesson 0.5 จะใช้เวลา 20-25 นาที พา set scene ของโปรเจค แล้วกางแผนที่ให้ดู 4 อย่าง: 5 phases ของโครงการ, 10 signature methods, Mode Matrix, และ 3-Layer (Method/Skill/Sub-task)

```
Start Lesson 0.5
```

หรือเปิด [`../Lesson-0.5-Prelude/README.md`](../Lesson-0.5-Prelude/README.md) ตรงๆ ก็ได้ครับ

> **สำหรับคนที่เคยผ่าน course v1.1.2 มาแล้ว:** Lesson 0.5 เป็นของใหม่ที่เพิ่มมาใน v1.2.0 เพื่อทำหน้าที่ scene-setting + cross-phase foundations (ของพวกนี้เดิมอยู่กระจัดกระจายใน Lesson 1) แนะนำให้อ่านสักครั้งก่อนเข้า Lessons 1-5 ที่เป็น walkthrough Phase 1-5 ครับ

---

## 🆘 ติดตรงไหน?

ลองเปิด [`qa.md`](qa.md) ก่อน มี 6 stuck-point ที่เจอบ่อย:

- ติดตั้ง Claude Code ไม่ผ่าน
- workspace clone ไม่ได้ (access denied)
- `/start-onboarding` skill not found
- relative path หาไฟล์ไม่เจอ
- Claude Code version เก่า
- Worth-it check (เริ่ม course ตอนนี้คุ้มไหม?)
