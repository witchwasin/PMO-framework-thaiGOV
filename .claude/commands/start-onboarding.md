---
description: Launch WWS Framework Onboarding Course — 7 interactive lessons 0/0.5/1-5 (~3-3.5 hr · ltd-ai-101 pedagogy · Lesson 0 Setup Gate)
---

# /start-onboarding — WWS Onboarding Course Launcher

Use this command to enter the WWS Framework interactive onboarding course.

## Subcommands

| Syntax | Behavior |
|---|---|
| `/start-onboarding` | ทักทาย + ถามผู้เรียนว่าเคยเรียนถึง Lesson ไหน · แล้ว load lesson ที่เหมาะ |
| `/start-onboarding lesson 0` | โหลด Lesson 0 (Setup Gate) ตรงๆ — verify Claude Code + workspace + skills |
| `/start-onboarding lesson 0.5` | โหลด Lesson 0.5 Prelude (scene + map) |
| `/start-onboarding lesson N` (N=1..5) | โหลด Lesson N ตรงๆ |
| `/start-onboarding checkpoint` | โหลด checkpoint.md ของ lesson ปัจจุบัน |
| `/start-onboarding stuck <topic>` | โหลด qa.md · ค้นคำที่ใกล้เคียง `<topic>` · suggest fix |

> **เลิกใช้ `.progress.md` แล้ว (instructor frame v1.3.0)** — progress tracking ใช้วิธีถามผู้เรียนเริ่มทุก session แทน · ไม่มี subcommand `status` / `reset` แล้ว

## Implementation

This command routes to skill **`wws-course-runner`** which orchestrates:

1. **Reading lesson files** in order (README → checkpoint → qa)
2. **Pacing learner** through ACTION/STOP checkpoints
3. **Verifying** before proceeding
4. **Asking resume question** at session start (no file-based tracking)
5. **Suggesting next steps** at end of each lesson

## Course Content

| Lesson | Time | Topic |
|---|---|---|
| **0** | **10-15 min** | **Setup Gate — verify Claude Code + workspace + skills + case study readable (one-time · skip if already verified)** |
| **0.5** | **20-25 min** | **Prelude — meet SLIS + 5-phase journey + 10 methods + Mode Matrix + 3-Layer (foundation for L1-L5)** |
| 1 | 35 min | Phase 1 Pre-Project & TOR Decoding (walkthrough 17 sub-tasks · F-S20 anti-fab demo) |
| 2 | 30 min | Phase 2 Master Planning (WBS · FSD · System Design · ADRs · incl. SA Track 2.1.7.5 + 2.2.8.5) |
| 3 | 30 min | Phase 3 Execution & Unblocking (incl. 3.1.1.5 Detailed Design Review SA+TL) |
| 4 | 30 min | Phase 4 UAT & Go-Live — Evidence Pack 8 docs · 3-Option Frame · Committee De-risking ⭐ |
| 5 | 25 min | Phase 5 Closure & Hypercare — F-/L-/I- 2-step · close narrative arc |

**Total:** ~3-3.5 hr (incl. ~30-40 min Lesson 0 + 0.5 first time)

## Prerequisites

**Hard prereq (verified by Lesson 0 Setup Gate):**
- Claude Code installed + working
- Workspace cloned at `~/Documents/GitHub/witchwasin/`
- `/wws` command available (verify with `/wws status`)
- Case study file readable from Lesson folders

→ If any of these fail, Lesson 0 will guide the learner to fix before Lesson 1.

## Resume Pattern · ถามผู้เรียนทุก session

When `/start-onboarding` invoked · open with a greeting + resume question. Instructor uses learner's answer to decide which lesson to load. No file is read or written for progress tracking.

```
สวัสดีครับ คุณ {name}

ผมจะเป็น instructor นำคุณผ่าน WWS Framework Onboarding Course
7 lessons (0 · 0.5 · 1-5) · ~3-3.5 ชม.

ขออนุญาตถามก่อนนะครับ:
เคยเรียน course นี้มาก่อนไหม? ถ้าเคย ทำถึง Lesson ไหนแล้ว?

- "ไม่เคย / ครั้งแรก"      → จะเริ่มที่ Lesson 0 Setup Gate (10-15 นาที)
- "เคย ถึง Lesson N แล้ว"  → ทำต่อ Lesson N+1 หรือทบทวน N ก่อนก็ได้ครับ
- "จำไม่ค่อยได้"           → แนะนำเริ่มที่ Lesson 0.5 Prelude (refresher 20-25 นาที)
```

**Decision table (in-session · no file):**

| Learner answer | Instructor action |
|---|---|
| First-time | Load `Lesson-0-Setup/README.md` |
| Done Lesson 0 only | Ask "ต่อ Lesson 0.5 Prelude ไหมครับ?" |
| Done Lesson 0.5 | Ask "ต่อ Lesson 1 (Phase 1) เลยไหมครับ?" |
| Done Lesson N (1-4) | Ask "ทำต่อ Lesson {N+1} หรือทบทวน {N} ก่อนครับ?" |
| Done Lesson 5 | Course complete · suggest `HOW-TO-CLONE.md` / `GUIDEBOOK.md` / real engagement |
| Can't remember | Suggest Lesson 0.5 Prelude (light refresh) |

→ Schema file `_assets/progress-schema.md` archived ตั้งแต่ v1.3.0 (ไม่ใช้แล้ว)

## On lesson completion

After learner passes checkpoint:

```
🎉 Lesson N complete ครับ

Checkpoint summary:
✅ ข้อ 1: <verify>
✅ ข้อ 2: <verify>
...

Ready for Lesson N+1? พิมพ์ "Start Lesson N+1" หรือพักก่อนก็ได้ครับ
```

> **No file write.** ถ้าผู้เรียนจะกลับมา session ถัดไป · instructor จะถาม "เคยเรียนมาก่อนไหม ถึง Lesson ไหนแล้ว?" อีกครั้ง · ผู้เรียนตอบ `"จบ Lesson N"` · ทำต่อจาก {N+1} ได้

## See Also

- `02-WWSFramework/Onboarding-Course/README.md` — course entry
- `02-WWSFramework/Onboarding-Course/CLAUDE.md` — instructor frame (v1.3.0 + verbal-Q resume)
- `02-WWSFramework/Onboarding-Course/_assets/course-flow.md` — visual flow
- `/wws onboard` — shortcut alias from main wws router (same skill)
