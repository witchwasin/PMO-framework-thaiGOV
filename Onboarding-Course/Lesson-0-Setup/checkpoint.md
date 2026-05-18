<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# Lesson 0 · Checkpoint

ตรวจ 4 ข้อก่อนเริ่ม Lesson 1

---

## ✅ 1. Claude Code installed

- พิมพ์ `claude --version` ใน terminal · เห็น version output ไหม? → _____ (yes/no)

→ ถ้า no · install ก่อน (ดู ACTION 1)

---

## ✅ 2. Workspace accessible

- `ls ~/Documents/GitHub/witchwasin/02-WWSFramework/Onboarding-Course/` แสดง 6 Lesson folders + README + CLAUDE.md + _assets + _case-study ไหม? → _____ (yes/no)

→ ถ้า no · ยังไม่ clone หรือ path ผิด (ดู ACTION 2)

---

## ✅ 3. `/start-onboarding` skill loads

- ใน Claude Code · พิมพ์ `/start-onboarding` · Claude ทักทาย + เริ่ม load Lesson 1 ไหม? → _____ (yes/no)

→ ถ้า "skill not found" · git pull + check `.claude/skills/start-onboarding/` (ดู ACTION 3 + qa.md)

---

## ✅ 4. Case study file readable

- ใน Claude Code · ลอง prompt ให้อ่าน `../_case-study/engagement-brief.md` · เห็น SLIS · 220 ห้องสมุด · 80 ลบ. ใน output ไหม? → _____ (yes/no)

→ ถ้า "file not found" · working directory ผิด · cd เข้า Onboarding-Course folder ก่อน

---

## 🎯 Background self-rating (optional)

- PMBOK / PRINCE2 background? → _____
- Thai gov IT experience? → _____
- Claude Code use frequency? → _____

→ ใช้ calibrate pacing · ไม่ใช่ test

---

## 🎉 ครบ 4 ข้อแล้ว?

```
Start Lesson 1
```

ถ้าตอบไม่ได้ครบ · เปิด `qa.md` หรือถามผู้ติดตั้ง framework owner

---

## 🚦 Estimated time to Lesson 1

| Setup status | Time to Lesson 1 ready |
|---|---|
| ✅ ทั้ง 4 ข้อ pass | 0 min · เริ่มได้เลย |
| 🟡 1-2 ข้อต้อง install/config | 15-30 min |
| 🔴 ทั้งหมดต้อง setup ใหม่ | 1-2 hr (incl. download · git clone · skill install) |
