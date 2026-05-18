# Changelog — WWS Framework · ThaiGov-Sector Edition

All notable changes to this framework will be documented in this file.
Format: [Keep a Changelog](https://keepachangelog.com/) · Versioning: [Semver](https://semver.org/)
Brand: **WWS Framework** (Witchwasin's PMO Framework) — adopted 2026-05-16

---

## [Unreleased]

> Roadmap revised 2026-05-17 — strategy shift: build framework to feature-complete first, field test deferred to v1.0.0 gate.
> Numbering: v0.3.4 = bonus methods (was field test) · v0.4.0 = visualization (was v0.4.2) · v0.4.1 = productization (was v0.4.0) · v1.0.0 = field test entry point.

---

## [1.4.6] — 2026-05-19 (Onboarding Course v1.3.0 · Sr PM Patch Pack)

### Source
Post-simulation review (Junior PM auto-run · 2026-05-19) ที่ Junior PM (คุณนิว) self-rate before 1.55/5 → after 3.50/5 (+125% delta) · Senior PM expert review rate course ที่ 4.21/5 พร้อม 10 fixes แบ่ง 3 tiers (T1 material · T2 refinement · T3 polish) เพื่อ scale ไป junior PM 50+ คน/ปี ในหน่วยงานรัฐขนาดใหญ่

### Added — Course v1.3.0 Patch Pack

**Tier 1 · Material gaps (3 fixes):**

- **L0.5 Adoption Sequence callout** — Common stuck point warning ก่อน ACTION 2 · PMBOK/PRINCE2-background learners ตอบผิดเกือบทุกครั้งในรอบแรก · เพิ่ม value-velocity hint
- **L4 Difficulty warm-up box** — Acknowledge เป็น lesson ยากสุดของ course · แนะนำพัก 5-10 min ก่อนเริ่ม · normalize ติด ACTION 3 (3-Option draft + backfire heuristic)
- **L1 F-S20 Anti-pattern bank** — 3 patterns + 3 examples ใน ACTION 2 (AI-hallucinated location · severity drift · type mis-classification) + 3-step verification rubric · catch rate คาดว่าจะขึ้นจาก <50% เป็น ~75%

**Tier 2 · Refinements (4 fixes):**

- **Skip-able markers** (`🚀 Accelerated path:`) ใน 6 lessons (L0.5 · L1 · L2 · L3 · L4 · L5) · accelerated learners ข้าม background section ได้
- **Time estimate recalibration** ใน Course README · was "~3-3.5 hr" → 3 paths calibrated (Standard 3.5-4 hr · Accelerated 2-2.5 hr · Extended 4.5-5 hr) · ยอมรับว่า estimate เดิม optimistic ~20-30%
- **Mock workshop artifacts** ใน `Onboarding-Course/_assets/mock-artifacts/`:
  - `mock-RTM-snippet.yaml` (10 REQs · Phase 1.1.3 target output)
  - `mock-ADR-0001-database-choice.md` (Michael Nygard pattern · "เทียบเท่า" defense)
  - `mock-bid-response-layers.yaml` (5 clauses · 3 layers · 2 deltas)
  - `mock-evidence-pack-checklist.md` (8 docs + committee fear mapping)
  - Referenced from L1/L2/L4 ACTIONs
- **`POST-COURSE-MENTOR-PAIRING.md`** — Week 1-12 Sr PM pairing checklist · red flag signals · exit criteria 4 must-pass · linked จาก L5

**Tier 3 · Polish (3 fixes):**

- **L5 Confidence threshold** ปรับ 3.5 → 4.0 สำหรับ solo readiness · 3.5-4.0 = ready with high-density Sr pairing
- **`_assets/validate-findings.sh`** — Advisory schema validator สำหรับ F-/L-/I- findings · ไม่ block submission · smoke-tested OK
- **Cross-Harness Compatibility section** ใน Onboarding-Course/CLAUDE.md · matrix สำหรับ Cursor/Codex/Gemini limitations + workarounds · acknowledge Claude Code = optimal path

### Changed

- `Onboarding-Course/README.md` time budget table · 3-path matrix แทน single estimate
- `Onboarding-Course/CLAUDE.md` · append instructor frame v1.4.0 row + cross-harness section
- `.claude/skills/wws-course-runner/SKILL.md` · append v1.3.0 changelog row

### Migration Note

ไม่มี breaking change · ทั้งหมดเป็น additive · เปิด Course ใหม่หรือ resume session เดิมได้เลย · learners ที่จบ Course v1.2.1 ไม่ต้อง re-run · แต่แนะนำให้อ่าน `POST-COURSE-MENTOR-PAIRING.md` ก่อนเริ่ม engagement แรก

### Stats

- 4 commits (Phase A → D)
- 17 files modified · 7 new files
- ~620 LOC added · ~17 LOC removed
- Risk level: LOW (additive · no breaking changes)

---

## [1.4.5] — 2026-05-19 (ThaiGOV Step-by-Step Operational Manual)

### Source
User feedback ตรงๆ ว่า "อยากได้ขั้นตอนทำงานจริงๆ สำหรับ PM ที่ทำงาน IT Project กับราชการไทย · เน้น chronological flow · ทุก stage ต้องบอก input/action/output/sign-off/next-step · ใส่ระเบียบกฎหมายที่อ้างได้". GUIDEBOOK และ IO-REFERENCE มีอยู่แล้วแต่ architectural/academic · ต้องการ operational view ที่ทำตามได้เลย

### Added — New Document

**`ThaiGOV_GuidBook-StepByStep.md`** (2,070 บรรทัด · v1.0 internal · ships with framework v1.4.5)

Chronological 14 stages จาก Pre-Award ถึง retention release (เดือนที่ 30):

- A. Pre-Award (TOR clarification 3-6 เดือนก่อนเซ็น)
- B. Contract Signing (ระเบียบฯ ข้อ 161, 167 · 8 จุดตรวจก่อนเซ็น)
- C. Pre-Kickoff Prep (1-2 สัปดาห์ · internal handoff + formal contact)
- D. Project Kickoff (formal meeting + agenda template + 4 sign-offs)
- E. Phase 1 TOR Decode (14 working days · 16 artifacts)
- F. Phase 2 Master Planning + SoW + FSD v1 + System Design + ADR
- G. Requirement Workshop (8 topics typical · MOM cadence per workshop)
- H. FSD v2 Finalization + SRS + Test Plan + Progress Report 02
- I. Detailed Design Review (Pre-Build Gate · SA+TL joint · Sprint 1 Readiness Checklist 10 ข้อ)
- J. Build Phase (sprint cadence · walkthrough · mid-build · integration ·
  hardware audit · 11 เดือนทั่วไป)
- K. UAT Prep (data migration · 3rd-party PenTest · UAT script)
- L. UAT Execution + Committee Acceptance (3-Option Frame + Evidence Pack 8 docs +
  ระเบียบฯ ข้อ 175 (5) citation + ข้อสังเกต budget heuristic)
- M. Go-Live + งวด 4-5 Progress Report
- N. Hypercare 12 เดือน + warranty + retention release

7 Appendices:

- A. Document naming convention + folder structure (10 levels)
- B. Communication channel matrix (สารบรรณ vs informal · with anti-patterns)
- C. Document quick reference (60+ artifacts by phase)
- D. Thai regulations quick reference (พ.ร.บ.จัดซื้อ 2560 · PDPA · ITA · งานสารบรรณ)
- E. Top 20 common pitfalls
- F. Escalation decision tree
- G. Phase exit quick checklists (5 phases)

### Why this is part of framework

- เป็น 3rd discovery path เคียงกับ:
  1. **Interactive Course** (`Onboarding-Course/`) — 3-3.5 hr · hands-on with SLIS case study
  2. **GUIDEBOOK.md** — architectural/educational · "Why this framework exists"
  3. **ThaiGOV_GuidBook-StepByStep.md** 🆕 — operational · "วันนี้ต้องทำอะไรต่อ"

- คนละ audience: course สำหรับ deep learning · GUIDEBOOK สำหรับ understanding · Step-by-Step สำหรับ doing
- Synthesized from IO-REFERENCE + _methods + Onboarding-Course + Thai gov procurement law

### Changed — Cross-link in 6 discovery docs

- `02-WWSFramework/README.md` — Quick Path + Reading Map + Operational PM Path section ใหม่
- `02-WWSFramework/READING-ORDER.md` — Option C (Operational Step-by-Step) ใหม่
- `02-WWSFramework/GUIDEBOOK.md` — Where to Find Things + Day-by-day Playbook callout
- `02-WWSFramework/ThaiGov-Sector/README.md` — Architecture tree + new-member read order
- `02-WWSFramework/ThaiGov-Sector/ONBOARDING.md` — Step 5 ใน read order table
- `02-WWSFramework/ThaiGov-Sector/QUICK-REFERENCE.md` — header callout

### Why patch (1.4.4 → 1.4.5) not minor

- เป็น content addition (new doc) · ไม่ใช่ structural change ของ framework
- ไม่มี new method · new sub-task · หรือ new layer
- 100% backward-compatible · ทุก reference เก่ายังใช้ได้
- Net new line count = +2,070 (1 ไฟล์) + ~30 บรรทัด cross-link ใน 6 ไฟล์

---

## [1.4.4] — 2026-05-18 (Course Humanization + `.progress.md` Deprecation)

### Source
Post-v1.4.3 ship. ผู้ใช้ feedback ตรงๆ ว่า "ภาษาที่ใช้สอนใน Onboarding Course ไม่ใช่ภาษามนุษย์ — อยากให้ปรับการสื่อสาร" + เสนอเลิกใช้ `.progress.md` file-based progress tracking · ขอใช้ verbal-Q resume pattern แทน.

### Changed — 2 Phases (15 commits)

**Phase A — Deprecate `.progress.md` mechanism (1 commit · 62cd21c)**
- เลิกใช้ file-based progress tracking ทั่ว course
- แทนด้วย verbal-Q resume pattern: instructor ถามผู้เรียนเริ่มทุก session ว่า "เคยเรียนมาก่อนไหม? ถึง Lesson ไหนแล้ว?"
- เหตุผล: simple · ไม่ปนกับ engagement file จริง · ผู้เรียนเป็นเจ้าของ progress เอง · ไม่ต้อง maintain schema lifecycle
- ผลต่อไฟล์:
  - `Onboarding-Course/CLAUDE.md` → instructor frame v1.3.0 (resume decision table เป็น verbal Q)
  - `.claude/commands/start-onboarding.md` → ลบ subcommand `status` / `reset`
  - `.claude/skills/wws-course-runner/SKILL.md` → v1.2.0 (ถาม session start)
  - `Onboarding-Course/README.md` + `_assets/course-flow.md` sweep references
  - `Lesson-5-Closure-Learning/qa.md` rewrite Q "progress file"
  - `_assets/progress-schema.md` → archived as `archived/2026-05-18_progress-schema-deprecated-v1.0.md`

**Phase B — Voice humanization round 1 (7 commits · 7f113f4 → c618f11)**
- Rewrite voice ของ 7 README (L0, L0.5, L1-L5) จาก "spec-sheet language" เป็น "peer-teaching":
  - ลด chain `·` ที่ทำให้อ่านเหมือน bullet flat → ใช้ประโยคเต็มแทน
  - เปิด section ด้วยการ "เล่า" 2-3 บรรทัด ก่อนยัด table/list
  - ใส่ peer voice ตามที่ instructor frame กำหนดไว้ ("ผมจะพาเดิน", "ลองจินตนาการตามผม")
  - Jargon ทยอย warm-up · ไม่ยิงรัวพร้อมกัน
- Preserve structure: ทุก ACTION/STOP, table, ASCII diagram, fold-out `<details>` คงเดิม

**Phase B-2 — Voice polish round 2 (7 commits · 13586b2 → df04186)**
- หลัง honest readout บน L0.5 ที่ flag 3 ปัญหาที่ B-1 ยังไม่แก้:
  1. **ACTION numbering แตก flow ใน L0.5** — ACTION 1 (Scene reading) อยู่ห่างจาก ACTION 2-3 (Hands-on) 225 บรรทัด · fix โดยทำ Scene reading เป็น "warm-up reading" (ไม่นับ ACTION) แล้ว Hands-on เริ่มที่ ACTION 1 ใหม่
  2. **Table cells + frontmatter ยัง chain `·`** — sweep ใน table cell ของทั้ง 7 README (Action, Why, Pass to, Output cells) ให้เป็น comma + "และ" + sentence ที่อ่านได้
  3. **Bullet list "ที่จะได้ใน Lesson N+1"** — แปลง fragment เป็นประโยคที่มี subject + verb

### Course Internal Version
Onboarding Course bumped 1.2.0 → 1.2.1 (voice polish + `.progress.md` deprecation · no content restructure)

### Files Touched (Summary)
- 7 lesson READMEs (Lesson-0 ถึง Lesson-5 รวม Lesson-0.5)
- `Onboarding-Course/CLAUDE.md` (instructor frame v1.3.0)
- `Onboarding-Course/README.md`
- `Onboarding-Course/_assets/course-flow.md`
- `Onboarding-Course/Lesson-5-Closure-Learning/qa.md`
- `.claude/commands/start-onboarding.md`
- `.claude/skills/wws-course-runner/SKILL.md`
- Archived: `_assets/progress-schema.md`

### Not Changed
- 5-phase structure of course
- 10 signature methods
- All ACTION numbering/sequences in L1-L5 (already sequential · no jumps)
- Case study files in `_case-study/` (read-only per HARD RULES)
- Framework code/templates ใน `ThaiGov-Sector/_methods/`, `_shared/`, etc.

### Why this is patch (1.4.3 → 1.4.4) not minor (1.4 → 1.5)
- Content polish ของ existing course · ไม่ใช่ structural change
- ไม่มี new method · new sub-task · หรือ new layer
- Backward-compatible: ทุก reference เก่ายังใช้ได้ (filename, lesson numbering, structure ครบ)
- Removal: `.progress.md` schema file (archived · ไม่ delete · ของเดิม learner files ตกค้าง gitignored อยู่แล้ว)

---

## [1.4.3] — 2026-05-18 (Smoke Test #5 Junior PM blocker fixes)

### Source
Post-v1.4.2 ship · ran AI-simulated **Junior PM adversarial persona** (ณัฐ · 28 · corporate IT 3 yr · เพิ่งรับงานราชการครั้งแรก · PMBOK ❌ · Thai gov ❌ · Claude Code first time) through course v1.2.0 full walkthrough. 3 blockers surfaced + immediately fixed. Findings logged to `Onboarding-Course/_findings/2026-05-18_smoke-test-5_junior-deep-walkthrough.md`.

### Fixed — 3 blockers

**F-004 · Version inconsistency in L0**
- `Lesson-0-Setup/README.md:27` · "WWS Framework v1.2.4 ship" → "v1.4.2+ ship"
- Why: First-time learner reads · v1.2.4 vs current v1.4.2 = trust loss

**F-005 · L0 ACTION 3 outdated next-step**
- `Lesson-0-Setup/README.md:104` · "Claude ควรเริ่ม load Lesson 1" → "load Lesson 0.5 Prelude (since course v1.2.0 · 7-lesson flow)"
- Why: Conflict กับ v1.2.0 narrative arc (L0 → L0.5 → L1) · expectation mismatch

**F-016 · L3 brand inconsistency**
- `Lesson-3-Methods-Selection/README.md:234` · "## 🛠 9 Methods · Cross-Reference (preserved from old L3)" → "## 🛠 10 Methods · Cross-Reference"
- Why: Brand sweep v1.3.2 missed this · learner sees "9 methods" while L0.5 says "10 methods" · contradicts

### Added — Smoke Test #5 findings file

`Onboarding-Course/_findings/2026-05-18_smoke-test-5_junior-deep-walkthrough.md`
- Comprehensive 14-friction · 14-learning · 4-improvement-queued breakdown
- Walks all 7 lessons (L0 · L0.5 · L1 · L2 · L3 · L4 · L5)
- Junior PM voice "honest answer" section
- Exit criteria verification (5/5 pass)
- Deferred improvements queued for v1.2.1 / v1.3.0 / v1.4.0 patches

### Pedagogy verdict

**L4 Committee De-risking declared STRONGEST content in course** (per smoke test #5 Junior persona feedback):
- Legal grounding (ม.120-121 · ระเบียบฯ ข้อ 175)
- 3-Option Frame (A/B/C)
- BACKFIRES heuristic (0/1-3/4-5/>5/>8)
- Evidence Pack 8 docs with Phase 1-3 origin map

**Narrative arc lands** · L5 close (Day 0 → Day 540) declared emotional bookend.

### Migration notes (v1.4.2 → v1.4.3)

**No breaking changes** · documentation polish only:
- Existing engagements pinned to v1.4.2 = no migration required
- Course v1.2.0 structure preserved · 3 line-level fixes only

### Deferred to v1.2.1+ (per smoke test #5 I-XXX queue)

- **I-001 v1.2.1 patch** (~1.5-2 hr): F-001 What is WWS · F-007 acronym tooltips · F-008 defer Adoption Sequence · F-009 Visitor Pattern naming · F-012/F-013 anti-ghostwrite rationale
- **I-002 v1.3.0** (~2-3 hr): More F-S20 anti-fab demos in L2/L3/L4
- **I-003 v1.3.0** (~30 min): Concrete ADR-0001 example (address F-015 intimidation)
- **I-004 v1.4.0** (~3-4 hr): Junior fast-track path (extended path optimization)

### Strategic state unchanged

Battle-Tested 4/10 wall. Smoke test #5 = AI persona · ไม่ใช่ real Junior PM. v1.4.3 = trust-fix patch · doesn't unlock wall. U1 send still required.

---

## [1.4.2] — 2026-05-18 (Onboarding Course v1.2.0 Storytelling Restructure · per D-PCC10)

### Source
Course v1.1.2 → v1.2.0 · Full storytelling restructure per **D-PCC10 explicit override of Pause** · user chose "Full restructure L1-L5 = Phase 1-5" in Plan-mode AskUserQuestion. Advisor flag "build before validate" ack'd 5th time. Scope guard: course pedagogy only · NO new framework features/methods/prompts/schemas/sub-tasks.

### Pedagogy shift
**Before (v1.1.2):** 6 lessons · task-driven checkpoint loops · taxonomy + isolated phase samples · "5,000 lines reading replaced by hands-on"
**After (v1.2.0):** 7 lessons · narrative arc via SLIS engagement chronological spine · L1-L5 each = Phase 1-5 walkthrough with per-sub-task Input/Action/Output/Owner/Pass-to/Why tables · ~3-3.5 hr (was 2-2.5 hr)

### Added — Lesson 0.5 Prelude (NEW)
- `Onboarding-Course/Lesson-0.5-Prelude/README.md` (~250 lines)
- `Onboarding-Course/Lesson-0.5-Prelude/checkpoint.md` (5 Q · all `<details>` wrap)
- `Onboarding-Course/Lesson-0.5-Prelude/qa.md` (7 stuck-points)
- Scene-setting: "คุณคือ PM · TOR landed · 5 phases ahead"
- Hosts cross-phase foundations (migrated from L1):
  - 5-Phase Journey + Adoption Sequence (1→5→2→4→3) + orthogonality warning
  - 10 Signature Methods table (Meta · Operating Cadence · Tactical)
  - 3-Layer Method/Skill/Sub-task table
  - Mode Matrix 4-row
  - PMBOK/PRINCE2/Agile cross-walk (added v1.1.2 · preserved)
  - "Where WWS adds value" + "Where WWS doesn't apply"

### Rewritten — Lesson 1 (Phase 1 Pre-Project & TOR Decoding)
- `Lesson-1-Foundations/README.md` rewritten (~350 lines)
- 4 components walkthrough: 1.1 TOR Ingestion (10 sub-tasks incl. 1.1.5.5 SA + 1.1.9 optional) · 1.2 RTM · 1.3 Compliance · 1.4 Boundary Matrix
- Per-sub-task collapsible tables: Action · Tool · Input · Output · Owner · Pass-to · Why · Thai-gov value flag for crown jewels
- Hands-on (15 min):
  - ACTION 1: Spot 3-5 ambiguities in TOR-excerpt.md
  - **ACTION 2: NEW F-S20 anti-fab demo** (deferred from v1.1.2 · spot 3 factual errors in schema-valid AI output)
  - ACTION 3: Identify Phase 1 outputs used in Phase 4
- checkpoint.md NEW (5 Q · Phase 1 components · Bid-Response 3-layer · SA persona · Phase 1→4 trail · anti-fab discipline)
- qa.md NEW (8 Q · timeline · SA distinctions · PMBOK · prompts license · etc.)

### Rewritten — Lesson 2 (Phase 2 Master Planning)
- `Lesson-2-TOR-Decode/README.md` rewritten (~280 lines · directory name preserved for backward refs)
- 3 components walkthrough: 2.1 CPM (9 sub-tasks incl. **2.1.7.5 WBS Tech Review SA gate v1.4.0**) · 2.2 FSD/SOW (9 sub-tasks incl. **2.2.8.5 System Design + ADR SA-owned v1.4.0**) · 2.3 Resource Plan
- Hands-on: WBS Infrastructure Checklist walk-through (Integration category on SLIS · expected gap detection)
- checkpoint.md + qa.md NEW (5 Q + 8 Q)

### Rewritten — Lesson 3 (Phase 3 Execution & Unblocking)
- `Lesson-3-Methods-Selection/README.md` rewritten (~380 lines · directory name preserved)
- 3 components walkthrough: 3.1 Parallel Dev (9 sub-tasks incl. **3.1.1.5 Detailed Design Review SA+TL joint gate v1.4.0**) · 3.2 Walkthrough Approval · 3.3 Hardware Site Audit
- 9 Methods Cross-Reference (SLIS R-001 to R-005 → method match · relocated from old L3)
- Hands-on: Match scenarios A-D to methods · Phase 3 → Phase 4 evidence flow
- checkpoint.md + qa.md NEW (5 Q + 8 Q)

### Rewritten — Lesson 4 (Phase 4 UAT & Go-Live · Crown Jewel Preserved)
- `Lesson-4-Committee-Compliance/README.md` rewritten (~340 lines)
- 3 components walkthrough: 4.1 Master Data Migration · 4.2 PenTest · 4.3 UAT (incl. Committee Acceptance Meeting)
- **Crown jewel preserved**: Committee De-risking method (พรบ.จัดซื้อ ม.120-121 · ระเบียบฯ ข้อ 175 · 3-Option Frame A/B/C · ข้อสังเกต BACKFIRES heuristic v1.1.2)
- **Evidence Pack 8 docs** with explicit Phase 1-3 origin map (= storytelling tie-back)
- "Key insight: Phase 4 docs accumulate from Phase 1-3 · backbone = 1.1.2.5 + 1.3 + 2.2.8.5"
- Hands-on preserved with 2-step (learner draft → AI critique · anti-ghostwrite v1.1.2)
- checkpoint.md + qa.md preserved (v1.1.2 fixes intact)

### Rewritten — Lesson 5 (Phase 5 Closure & Hypercare · Close Narrative Arc)
- `Lesson-5-Closure-Learning/README.md` rewritten (~330 lines)
- 2 components walkthrough: 5.1 Hypercare Gap Analysis (5-dim coverage) · 5.2 Lessons Learned AI KB
- **Close Narrative Arc section (NEW)**: SLIS Journey 18-mo visualization (Day 0 to Day 540) · "Engagement N+1 จะเริ่มเร็วขึ้น" callback · feedback loop diagram
- **Crown jewel preserved**: F-/L-/I- 2-step reflection (learner solo → AI critique · anti-ghostwrite v1.1.2)
- NEW hands-on: Hypercare 5-dim check on SLIS · Mode Declaration Reflect (close arc to Lesson 0.5 Prelude)
- Course Complete ASCII box · v1.2.0 + WWS v1.4.2+
- checkpoint.md + qa.md preserved (v1.1.2 fixes intact)

### Changed — Course root README.md
- Version banner 1.1.2 → 1.2.0
- Add "🎬 Narrative Arc" section at top (7-lesson SLIS chronological journey)
- Time budget 6 lessons → 7 lessons · 2-2.5 hr → 3-3.5 hr
- Lesson list adds Lesson 0.5 + maps directory → Phase content for L2/L3 (directory names preserved for backward refs)
- Pointer to Lesson 0.5 (not Lesson 1) at start

### Changed — CLAUDE.md instructor frame
- "6 lessons (0-5)" → "7 lessons (0 · 0.5 · 1-5)"
- New Lesson → Phase mapping table (directory names preserved)
- Storytelling pedagogy note: maintain narrative continuity across lessons
- Greeting Pattern includes Lesson 0.5 step
- Resume Pattern decision tree updated for Lesson 0.5 transitions
- v1.2.0 version history entry

### Changed — Lesson 0 README
- "Next" section: now points to Lesson 0.5 Prelude (not Lesson 1)
- Adds "Meet SLIS" scene-setting hook
- Returning-learner note about Lesson 0.5 being new in v1.2.0

### Crown jewels preserved (per migration map)
- ✅ Mode Matrix · Adoption Sequence · 3-Layer Method/Skill/Sub-task · PMBOK cross-walk → migrated to Lesson 0.5 Prelude
- ✅ Bid-Response 3-Layer (1.1.2.5) · Ambiguity Detection (1.1.4) · Stakeholder 2-tier (1.1.6) · Compliance Checklist (1.3) → contextualized in Lesson 1
- ✅ Committee De-risking method · 3-Option Frame · BACKFIRES heuristic · Evidence Pack 8 docs → preserved in Lesson 4
- ✅ F-/L-/I- 2-step reflection · learner-first anti-ghostwrite → preserved in Lesson 5
- ✅ `<details>` answer-leak wrap (v1.2.4 fix) · across all checkpoints
- ✅ ACTION/STOP/Checkpoint pacing pattern · preserved
- ✅ Anti-fabrication discipline (v1.1.2 + NEW F-S20 demo in L1 v1.2.0)

### Decision log added
- (internal decision log)
- Documents explicit override of Pause
- Scope guard: pedagogy only · no new framework features
- Pattern: 5th "build before validate" override

### Migration notes (v1.4.1 → v1.4.2)
**No breaking changes:**
- ✅ Directory names preserved (`Lesson-1-Foundations/`, `Lesson-2-TOR-Decode/`, `Lesson-3-Methods-Selection/` — names retain backward refs · content evolved)
- ✅ Crown jewels findable in new locations (migration map · smoke test #4 verifies)
- ✅ No framework features removed · only re-organized for narrative
- ✅ Existing v1.4.1 engagements: course is teaching-layer · unrelated to engagement clone

### v1.2.0 success criteria

- [x] 7-lesson structure (0 · 0.5 · 1 · 2 · 3 · 4 · 5) live
- [x] Each phase lesson opens with scene-setting + walks sub-tasks with input/output table
- [x] SLIS engagement = continuous narrative across L0.5 → L5
- [x] All crown jewels preserved (per migration map)
- [x] Framework v1.4.2 tagged · CHANGELOG entry · memory updated
- [ ] Total time 3-3.5 hr (smoke test #4 verifies)
- [ ] Smoke test #4 exit criteria met

### Strategic state unchanged
Battle-Tested 4/10 wall. v1.2.0 course = stronger outreach material · ไม่ unlock wall. Pause resumes full effect post-v1.4.2. PM trial outreach still required (private author task).

### Author tasks (unchanged per D-PCC07/08/09)
- **U1** outreach send: action ของอาร์ม · 1-pager + Sample Artifact Pack + Send Action Sheet ready · target Thai gov PM 2-3 ท่าน · follow-up 2026-06-01
- **U2** strategic path commit · **U3** DGA/TDGA outreach

---

## [1.4.1] — 2026-05-18 (Polish + Debt Collection — 5-item session housekeeping)

### Source
Post-v1.4.0 within-session housekeeping pass · close debt from 7-release session · ไม่ใช่ feature release · ไม่ trigger advisor flag. Per user choice "Bucket 1 Framework Debt" after honest "what's left" check.

### Fixed — ThaiGeneral-Sector banner inconsistency (#1)
Banner across 6 docs said "v0.4.6 structural completeness" while VERSION file = 0.5.1. Updated all current-state references to v0.5.1 (v0.5.0 added eval harness + Rosetta · v0.5.1 LICENSE Section 12 correction). Historical entries preserved.

Files: `02-WWSFramework/README.md` · `02-WWSFramework/GUIDEBOOK.md` (3 spots) · `02-WWSFramework/Research/README.md` · `02-WWSFramework/ThaiGeneral-Sector/Phase-1-Discovery-Vision/README.md`

### Verified — wws-doctor health check (#2)
- Health score **95/100** · 21 pass · 1 warn (false positive `_input/` already in `.gitignore` via specific patterns) · 0 fail
- Schemas parity verified: 14 prompts · 14 schemas · 27 expected outputs
- No customer codes/names leaked (CB-16 + CB-17 enforced)
- Coverage: 204 markdown files · 43,048 lines · 154 substantive (≥100 lines · 75%) · 10 methods

Report: `02-WWSFramework/health-reports/2026-05-18_health-ThaiGov-Sector.md`

### Changed — HOW-TO-CLONE.md + ENGAGEMENT.md SA-aware (#3)
- Clone Step 5: add SA-aware engagement structure (`01-TOR-Decode/`, `02-Planning/adr/`, `02-Planning/diagrams/`, `03-Execution/`, `handoffs/`)
- ENGAGEMENT.md template: add Personas section (7 roles per v1.3.1 Roles & Personas)
- ENGAGEMENT.md status checklist: explicit reference to **2.1.7.5 WBS Tech Review** + **2.2.8.5 System Design + ADR** + **3.1.1.5 Detailed Design Review** gates
- ENGAGEMENT.md: 4 Tech Lead Interface boundary handoff checkboxes
- Smoke test note: "9 schemas" → "14 schemas + 27 fixtures + 27 expected · PASS (v1.4.0+)"

### Changed — LICENSE scope clarification for SA Track files (#4)
- `LICENSE.md` Section 1.1 Open Core: explicit mention of v1.4.0+ additions (Tech Lead Interface in `_methods/` · 1.1.5.5 SA Tech Assumption in Phase 1 · WBS infra checklist in `_shared/checklists/` · `_shared/references/` curated outbound links)
- `LICENSE.md` Section 1.2 Commercial: explicit mention of v1.4.0+ additions (prompts 10-14 SA Track in `_shared/prompts/` · ADR + System Design templates in `_shared/templates/` · 2.1.7.5 + 2.2.8.5 + 3.1.1.5 SA sub-tasks in Phase 2-3)
- "9 signature methods" → "10 signature methods" across Section 1.1 · 1.1 detail · Decision Table
- Boundary remains preserved by parent directory (Phase 1 = Open · Phase 2-5 = Commercial · `_methods/` = Open · `_shared/prompts/` = Commercial · `_shared/templates/` = Commercial · `_shared/checklists/` = Open)

### Changed — Brand sweep "9 methods" → "10 methods" (#5)

Updated current-state references in 11+ user-facing files:
- `02-WWSFramework/GUIDEBOOK.md` (5 spots · total summary · comparison table · reading list · license summary · folder index)
- `02-WWSFramework/README.md` · `02-WWSFramework/READING-ORDER.md` (folder index)
- `02-WWSFramework/ThaiGov-Sector/QUICK-REFERENCE.md` (Method Picker header · file tree)
- `02-WWSFramework/ThaiGov-Sector/IO-REFERENCE.md` (methods folder pointer)
- `02-WWSFramework/ThaiGov-Sector/Rosetta-Stone.md` (Thai gov-specific moat)
- `02-WWSFramework/ThaiGov-Sector/ONBOARDING.md` (license summary · reading list · file tree)
- `02-WWSFramework/ThaiGov-Sector/_shared/diagrams/README.md` (master-flow + method library refs)
- `02-WWSFramework/Onboarding-Course/Lesson-1-Foundations/README.md` (mental model + section header)
- `02-WWSFramework/Onboarding-Course/Lesson-3-Methods-Selection/README.md` (what-you-build + prerequisites)
- `02-WWSFramework/Onboarding-Course/Lesson-5-Closure-Learning/README.md` (IP moat · learned concepts · methods doc count)
- `02-WWSFramework/Onboarding-Course/Lesson-5-Closure-Learning/qa.md` (deep-dive reference)
- `02-WWSFramework/GUIDEBOOK.md` ThaiGov status table: `v1.2.3 PRODUCTION` → `v1.4.0 PRODUCTION` (scorecard 74/100 · SA Track · 10 methods · 13 templates · awaiting U1)

**Preserved (historical · intentionally not rewritten):**
- `_summary/v1.1.0-summary.md` · `_summary/v1.2.0-onboarding-course.md` · `_summary/2026-05-18_ThaiGov-Readiness-Scorecard-v1.2.3.md` — version snapshots
- `CHANGELOG.md` historical entries ("Method #9 · 8 → 9 methods" · "v1.2.3 PRODUCTION") — release history
- `Onboarding-Course/_findings/2026-05-18_smoke-test-{2,3}_*.md` — finding logs (timestamped)
- `GUIDEBOOK.md` version history table entry "1.1.0 | 8 → 9 methods" — release timeline
- `ThaiGov-Sector/ONBOARDING.md` Capability timeline entry "v1.1.0 | 9 methods (was 8)" — release timeline

### Migration notes (v1.4.0 → v1.4.1)

**No breaking changes** — documentation polish + correctness only:
- ✅ No file moves · no API changes · no schema changes
- ✅ All v1.4.0 SA Structural Track preserved (10 methods · 4 SA sub-tasks · RACI · ADR/SD templates · 14 prompts/schemas)
- ✅ Engagement clone (new) gets SA-aware ENGAGEMENT.md template
- ✅ Existing engagements pinned to v1.4.0 = no migration required

### Author next step (unchanged · per D-PCC07 + advisor advice)

- **U1** outreach send: 1-pager + Sample Artifact Pack ready (private author artifacts) · pick channel + send 2-3 Thai gov PM · follow-up 2026-06-01
- **U2** strategic path commit (A/B/C/D · 12-month bet)
- **U3** DGA/TDGA outreach plan (12-18 mo · politics-heavy)

### Strategic state

**Battle-Tested unchanged: 4/10.** Score wall ยังคงเดิม. v1.4.1 = housekeeping · doesn't move wall. U1 ส่งเสร็จ + PM ตอบ + completed trial = wall unlock condition.

---

## [1.4.0] — 2026-05-18 (SA Structural Track COMPLETE — D-PCC08 Stage 2 ✅)

### Source

Final closeout of D-PCC08 multi-session v1.4.0 plan. Ships:
- 4th SA sub-task (2.2.8.5 System Design + ADR)
- 2 templates (ADR + System Design)
- 1 final prompt + schema (13 System Design + ADR)
- Full RACI table per phase in GLOSSARY
- All v1.4.0 staged items now complete (per D-PCC08)

Author tag-strategy: batch-then-tag confirmed earlier session · v1.4.0 final tag now appropriate since all 4 SA sub-tasks shipped.

**Pattern note:** Advisor flag "build before validate" raised 3× this session. Author rationale consistent: framework completeness ก่อน field test = v1.0.0 strategy posture. Battle-Tested 4/10 wall still in place until U1 outreach lands real PM signal.

### Added — Sub-task 2.2.8.5 System Design + ADR (SA-owned)

- **`Phase-2-Master-Planning/2.2-FSD-SOW-Templates/2.2.8.5-System-Design-ADR.md`** (~570 lines)
- Owner: **SA (System Analyst)** · Reviewed by Tech Lead · PM facilitates joint sign-off
- Synthesizes FSD + tech-assumptions + NFR + integration spec into:
  - Component diagram (PlantUML · ~8-15 components for medium · ~15-30 for large)
  - 5-8 sequence diagrams for key flows (incl. error paths)
  - Deployment diagram (primary DC + DR + network zones + envs)
  - ADR set (12-25 for medium · 25-50 for large)
  - Coverage matrix (RTM · tech-assumptions · integrations · NFRs)
- 9-step procedure · joint sign-off form · Boundary #3 handoff (Tech Lead Interface)
- **Sub-task numbering note:** D-PCC08 originally referenced "2.2.6" but slot was occupied by SOW-Deliverable-List → renumbered to "2.2.8.5" (after Review Cycle · before Phase 2 exit · final synthesis after FSD reviewed)

### Added — 2 templates

- **`_shared/templates/adr-template.md.tmpl`** (~140 lines · ADR format adapted from Michael Nygard pattern)
  - Status · context · decision · alternatives (≥ 2 · real tradeoffs) · consequences (pos/neg/mitigation) · compliance check (TOR/PDPA/NFR traceability)
- **`_shared/templates/system-design.md.tmpl`** (~280 lines · 11-section structure)
  - Overview · Component view · Key flows · Data view · Deployment view · Cross-cutting · ADR index · Coverage matrix · Open questions · Revision history

### Added — Prompt 13 + Schema 13

- `_shared/prompts/13-system-design-adr.md` (~370 lines)
  - Few-shot: Oracle EE 19c TOR + ThaID OAuth + PDPA → 2 ADRs (Oracle adoption + Data Guard HA) + component/flow/deployment outline
  - Anti-fabrication: no strawman alternatives · status="proposed" by default · coverage citation specific
- `_shared/prompts/schemas/13-system-design-adr.schema.json` (~250 lines)
  - Validates system_design_outline · adrs (min 10 · min 2 alternatives each) · coverage_gaps

### Added — Full RACI Table per Phase (`GLOSSARY.md § Roles & Personas`)

5-phase RACI table covering:
- **Phase 1** (10 sub-tasks · incl. 1.1.5.5 SA + 1.1.9 SA)
- **Phase 2** (14 sub-tasks · incl. 2.1.7.5 SA gate + 2.2.8.5 SA design)
- **Phase 3** (8 sub-tasks · incl. 3.1.1.5 SA+TL joint)
- **Phase 4** (3 sub-tasks)
- **Phase 5** (2 sub-tasks)

7 roles per phase: PM · BA · SA · Solution Architect · Tech Lead · Vendor PM · Customer (Owner)

Replaces v1.3.1 forward note "RACI coming v1.4.0" with the actual table.

### Changed — Phase 2.2 README

- Sub-task list adds 2.2.8.5 (after 2.2.8 Review Cycle)
- Exit Criteria adds "System Design + ADR set complete + SA + TL joint-approved (2.2.8.5)"

### Changed — Decision log D-PCC08

- Marks Stage 2 ✅ complete
- All 4 sub-task numbering corrections documented (1.1.5.5 · 2.1.7.5 · 2.2.8.5 · 3.1.1.5)
- Pattern observation captured: D-PCC08 slot conflicts (3 of 4 had slot conflicts with existing sub-tasks · suggests checking existing structure before staging future plans)

### Migration notes (v1.3.4 → v1.4.0)

**No breaking changes** — additions only:
- ✅ Existing v1.3.x engagements adopt v1.4.0 opportunistically
- ✅ All sub-task numbering inserted (existing sub-tasks unchanged)
- ✅ AI prompts/schemas backward compatible (10 · 11 · 12 · 13 · 14 all work)
- ✅ Templates additive (not replacing existing)

### v1.4.0 done — D-PCC08 status

| Component | Status | File |
|---|---|---|
| 10th Method "Tech Lead Interface" | ✅ v1.3.2 | `_methods/Tech-Lead-Interface.md` |
| Sub-task 1.1.5.5 Tech Assumption | ✅ v1.3.3 | + prompt 11 + schema |
| Sub-task 2.1.7.5 WBS Tech Review | ✅ v1.3.3 | + prompt 12 + schema |
| Sub-task 3.1.1.5 Detailed Design Review | ✅ v1.3.4 | + prompt 14 + schema |
| Sub-task 2.2.8.5 System Design + ADR | ✅ v1.4.0 | + prompt 13 + schema + 2 templates |
| Full RACI table per phase | ✅ v1.4.0 | GLOSSARY § Roles & Personas |

### Deferred to v1.4.1+

- **Brand sweep continuation** — secondary "9 methods" mentions in Rosetta-Stone · _summary archives · stale status tables ("v1.2.3 PRODUCTION") — defer, not blocking v1.4.0 closure
- **Lesson 6 onboarding course add-on** — "Tech-aware PM + SA collaboration" lesson · needs course curriculum review · v1.4.1
- **ThaiGeneral-Sector port** — separate edition · different audience · separate release cycle
- **Eval harness fixtures** for prompts 10-14 — need real TOR samples from U1 trial

### Battle-Tested status

**Unchanged from v1.3.0:** 4/10 score wall · 75/100 pass threshold not crossed by framework build alone. v1.4.0 strengthens outreach material substantially (SA persona now first-class · 4 structural sub-tasks · 10th method · RACI · ADR + SD templates) but does NOT substitute for real PM signal.

→ **U1 outreach remains the score-wall unlocker** · v1.4.0 provides much stronger sample artifacts for outreach conversation.

### Author tasks (still pending · per D-PCC07)

- **U1** — find 2-3 external PMs to try v1.4.0 · framework now comprehensively ready
- **U2** — Strategic path commit (A/B/C/D)
- **U3** — DGA/TDGA outreach

---

## [1.3.4] — 2026-05-18 (v1.4.0 Stage 2 part 2 — 3rd SA sub-task shipped)

### Source
Within-session continuation after v1.3.3 ship · author chose 3.1.2 next (despite naming as "harder" — actually 2 more SA sub-tasks remain to fully complete v1.4.0 Stage 2: this one + 2.2.6 System Design which needs ADR template + System Design template authoring).

### Added — Sub-task 3.1.1.5 Detailed Design Review (SA + Tech Lead joint gate)

- **`Phase-3-Execution-Unblocking/3.1-Parallel-Dev-Workflow/3.1.1.5-Detailed-Design-Review.md`** (~480 lines)
- Owner: **SA + Tech Lead joint** · PM facilitates · Sprint Master contributes
- Gate before Sprint 1 start · cannot skip for tech-aware engagements
- 8-step procedure: walk 5 design sub-sections (class · sequence · DB · API · build/deploy) + Sprint 1 readiness checklist (10 items) + tech-assumption coverage
- Joint verdict states: GO | CONDITIONAL_GO | NO_GO
- Sign-off form template requires SA + TL + PM signatures
- **Sub-task numbering note:** D-PCC08 originally referenced "3.1.2" but slot was occupied by Integration-Point-Mapping → renumbered to "3.1.1.5" (between Workstream Definition and Integration Point Mapping · closer to "before dev start" intent · D-PCC08 amended)

### Added — Prompt 14 + Schema 14

- `_shared/prompts/14-detailed-design-review.md`
  - Few-shot example: 5 sub-section verdicts + Sprint 1 blocker (ThaID sandbox) + API mismatch (ThaID OAuth v1 vs v2) → NO_GO verdict
  - Anti-fabrication rules: verdict grounded in artifact citation · no schedule-pressure downgrade
- `_shared/prompts/schemas/14-detailed-design-review.schema.json`
  - Validates 5 sub-section verdicts + readiness counts + tech_assumption_coverage + joint_verdict

### Changed — Phase 3.1 README

- Sub-task list adds 3.1.1.5 (between 3.1.1 and 3.1.2)
- Exit Criteria adds "SA + Tech Lead Detailed Design Review approval (3.1.1.5) — gate before Sprint 1 start"

### Migration notes (v1.3.3 → v1.3.4)

**No breaking changes** — addition only:
- ✅ Existing v1.3.3 engagements can adopt 3.1.1.5 opportunistically
- ✅ Sub-task numbering preserved (existing 3.1.1-3.1.8 unchanged · 3.1.1.5 inserted)
- ⚠️ ENGAGEMENT.md framework_pin = v1.3.4 if want full SA structural · v1.3.3 still works for first 2 sub-tasks only

### v1.4.0 remaining (final Stage 2 piece)

Still pending per D-PCC08:
- **1 more sub-task:** 2.2.8.5 System Design + ADR (SA owner) — renumbered from "2.2.6" due to slot conflict
- **Full RACI table** per phase in GLOSSARY (extend Roles & Personas section)
- **2 templates:** ADR (`_shared/templates/adr-template.md`) · System Design (`_shared/templates/system-design-template.md`)
- **1 more prompt + schema** (13 System Design)
- **Brand sweep continuation** (Rosetta-Stone · stale status tables · secondary 9-methods mentions)
- **Lesson 6 onboarding course add-on** (v1.4.1)

### Decision log update

`D-PCC08` amended with:
- 3.1.2 → 3.1.1.5 (slot conflict)
- 2.2.6 → 2.2.8.5 (slot conflict noted · System Design pending)
- 3.1.1.5 marked ✅ shipped v1.3.4

---

## [1.3.3] — 2026-05-18 (v1.4.0 Stage 2 part 1 — 2 SA sub-tasks shipped)

### Source
Ships 2 of 4 SA sub-tasks planned in v1.4.0 Stage 2 per D-PCC08. Author chose batch-all-4 + tag-v1.4.0-only strategy → this release = work-in-progress checkpoint (no v1.4.0 tag yet). Author confirmed within-session continuation after v1.3.2 ship.

**Pattern continuation:** Advisor "build before validate" flag still in effect. Author rationale unchanged: framework completeness ก่อน field test = v1.0.0 strategy posture.

### Added — Sub-task 1.1.5.5 Tech Assumption Extraction (SA-owned)

- **`Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion/1.1.5.5-Tech-Assumption-Extraction.md`** (~450 lines)
- Owner: **SA (System Analyst)** with PM facilitating
- Deep TOR reading extracts 6 categories:
  1. hard_constraints (TOR mandates · stack · deploy · standard · integration · data · security)
  2. soft_assumptions (vendor proposal assumes · TOR open · risk amplifier)
  3. integrations (per partner system · 7 fields each)
  4. data_constraints (residency · retention · backup · ownership · classification · migration)
  5. security_compliance (auth · audit · PenTest · DPIA · ITA · regulation-specific)
  6. performance_availability (SLA · DR · concurrent · maintenance · disaster)
- 8-step procedure · AI prompt template · verification checklist · 7 anti-patterns
- Distinguished from 1.1.9 Tech Scale Scan: 1.1.9 = quick scan severity scoring · 1.1.5.5 = deep extraction structured artifact
- Feeds: 1.1.7 Clarification · Phase 2.1 WBS · 1.3 Compliance Checklist · Tech Lead Interface Boundary #1

### Added — Sub-task 2.1.7.5 WBS Tech Review (SA approval gate)

- **`Phase-2-Master-Planning/2.1-Master-Schedule-CPM/2.1.7.5-WBS-Tech-Review.md`** (~430 lines)
- Owner: **SA (System Analyst) — formal approver** · PM facilitates · Tech Lead contributes
- Gate before 2.1.8 Baseline Sign-off · cannot skip for tech-aware engagements
- 8-step procedure: walk 8-category infra checklist + cross-check tech-assumptions + classify gaps + verdict
- SA verdict states: ready_to_signoff | needs_revision | reject
- Sign-off form template · output gaps YAML · Boundary #2 handoff
- **Sub-task numbering note:** D-PCC08 originally referenced "2.1.4" but slot was occupied by Duration Estimation → renumbered to "2.1.7.5" (closer to "before WBS sign-off" intent · D-PCC08 amended)

### Added — Prompts + schemas (2 each)

- `_shared/prompts/11-tech-assumption-extraction.md` + `schemas/11-tech-assumption-extraction.schema.json`
  - Few-shot example (Oracle + ThaID + PDPA TOR snippet → 6-category YAML)
  - Anti-fabrication rules: verbatim phrases · no invented partners · explicit open questions
- `_shared/prompts/12-wbs-tech-review.md` + `schemas/12-wbs-tech-review.schema.json`
  - Few-shot example (WBS missing ThaID sandbox + PenTest → critical_gaps + needs_revision verdict)
  - Severity classification rules: blocker / major / minor grounded in tech-assumption impact

### Changed — Component README forward-refs

- `Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion/README.md` — sub-task list now includes 1.1.5.5 (after 1.1.5) and 1.1.9 (after 1.1.8 as optional · per v1.3.0 ship)
- `Phase-2-Master-Planning/2.1-Master-Schedule-CPM/README.md` — sub-task list includes 2.1.7.5 · Exit Criteria adds "SA WBS Tech Review approval" gate

### Migration notes (v1.3.2 → v1.3.3)

**No breaking changes** — additions only:
- ✅ Existing v1.3.2 engagements can adopt 1.1.5.5 + 2.1.7.5 opportunistically
- ✅ Sub-task numbering preserved (existing 2.1.1-2.1.8 unchanged · 2.1.7.5 inserted)
- ✅ Glossary v1.3.0 + Personas v1.3.1 + 10th Method v1.3.2 all referenced cleanly
- ⚠️ ENGAGEMENT.md framework_pin = v1.3.3 if want full SA structural · v1.3.2 still works for method-only adoption

### v1.4.0 remaining (Stage 2 part 2)

Still pending per D-PCC08:
- **2 more sub-tasks:**
  - 2.2.6 System Design + ADR (SA owner)
  - 3.1.2 Detailed Design Review (SA + Tech Lead)
- **Full RACI table** per phase in GLOSSARY
- **2 templates:** ADR (`_shared/templates/adr-template.md`) · System Design (`_shared/templates/system-design-template.md`)
- **2 more prompts + schemas** (13 System Design · 14 Detailed Design Review)
- **Brand sweep continuation** (Rosetta-Stone · stale status tables · secondary 9-methods mentions)
- **Lesson 6 onboarding course add-on** (v1.4.1)

### Decision log update

`D-PCC08` amended with:
- Sub-task numbering correction (2.1.4 → 2.1.7.5 with rationale)
- 1.1.5.5 and 2.1.7.5 marked ✅ shipped v1.3.3

---

## [1.3.2] — 2026-05-18 (10th Signature Method "Tech Lead Interface" — v1.4.0 staged piece)

### Source
Ships first piece of v1.4.0 SA Structural Track per D-PCC08 staging plan: the new method file. Author chose this piece because (a) advisor explicitly suggested "Tech Lead Interface method" as alternative cure at v1.3.0 design · (b) standalone usable without the 4 SA sub-tasks · (c) Smallest viable v1.4.0 chunk that breaks "9 Signature Methods" branding to "10 Signature Methods".

Advisor flag "build before validate" ack'd 3rd time in this session. Author pattern: framework completeness before field test (consistent with D-PCC07 + D-PCC08).

### Added — 10th Signature Method: Tech Lead Interface
- **`_methods/Tech-Lead-Interface.md`** (~280 lines) — structured PM↔SA/Tech Lead handoff at **4 phase boundaries**:
  - **Boundary #1** End of Phase 1.1 (TOR Decode) — Tech Assumption Handoff · 5 Q · PM + SA · 60 min
  - **Boundary #2** End of Phase 2.1 (WBS baseline) — WBS Tech Review · 5 Q · PM + SA + TL · 90 min
  - **Boundary #3** End of Phase 2.2 (FSD baseline) — FSD + ADR Handoff · 4 Q · PM + SA + TL + Vendor · 60-90 min
  - **Boundary #4** End of Phase 3.1 (Sprint 0) — Dev Readiness Handoff · 5 Q · PM + TL + Sprint Master · 45 min
- Each boundary: standard question list + structured Q+A meeting + sign-off form template
- Anti-patterns: 8 documented (assumption drift · async dodge · jargon non-paraphrase · etc.)
- Outcome signals: working / failing observable patterns
- Cross-refs: pairs with v1.3.0 Tech Glossary + v1.3.1 SA persona + v1.4.0 4 SA sub-tasks (when shipped)

### Changed — Brand: "9 Signature Methods" → "10 Signature Methods"

Updated brand canon across 7 primary user-facing files:
- `02-WWSFramework/GUIDEBOOK.md` (ToC line 23 · section header line 263 · feature list · skill ref · status table · 5 spots)
- `02-WWSFramework/README.md` (file index)
- `02-WWSFramework/READING-ORDER.md` (reading guide)
- `02-WWSFramework/HOW-TO-CLONE.md` (Step 3 · checklist · skill table · 3 spots)
- `02-WWSFramework/ThaiGov-Sector/README.md` (folder tree)
- `02-WWSFramework/ThaiGov-Sector/QUICK-REFERENCE.md` (banner · method picker section)
- `02-WWSFramework/ThaiGov-Sector/_methods/README.md` (catalog header · history entry · forward note)

**Preserved (historical · not rebrand-target):**
- `_summary/v1.2.0-onboarding-course.md` (v1.2.0 brand snapshot)
- `_summary/v1.1.0-summary.md` (v1.1.0 brand snapshot)
- CHANGELOG historical entries ("Method #9 · 8 → 9 methods" line 666 of GUIDEBOOK · etc.)
- `Rosetta-Stone.md` (deferred to v1.4.0 cleanup — line 96 still says "9 methods" with Committee De-risking context)

**Brand sweep continues in v1.4.0** — secondary mentions in deeper docs · stale "v1.2.3 PRODUCTION" status table entries · etc.

### Changed — `wws-method-pick` SKILL.md v0.3.0 → v0.4.0
- Description: 9 methods → 10 methods · adds "Tech Lead Interface" + "SA handoff" triggers
- Catalog table: was missing **Committee De-risking** (pre-existing bug) · now includes both Committee De-risking + Tech Lead Interface (10 rows total)
- Recommendation Decision Tree: adds "Non-tech PM ↔ Tech handoff" + "Acceptance committee" branches

### Migration notes (v1.3.1 → v1.3.2)
**No breaking changes** — additions only:
- ✅ Engagements pinned to v1.3.1 — can adopt Tech Lead Interface method opportunistically (no required sub-task yet)
- ✅ Course materials unchanged — Lesson 6 add-on covering this method = v1.4.1 (deferred)
- ✅ 9-methods references in deeper docs still valid (historical context preserved)

### Deferred to v1.4.0 (per D-PCC08)

Stage 2 of v1.4.0 SA structural rework still pending (multi-session · 4-6 day remaining):
- 4 new sub-tasks (1.1.5.5 · 2.1.4 · 2.2.6 · 3.1.2) — these formalize the boundary inputs/outputs that Tech Lead Interface method orchestrates
- Full RACI table per phase in GLOSSARY
- ADR + System Design templates
- 4 new prompts + schemas (11-14)
- Full brand sweep (Rosetta-Stone · stale status tables · secondary mentions)
- Lesson 6 onboarding course add-on (v1.4.1)

### Advisor flag

Same "build before validate" flag — **ack'd 3rd time this session** (D-PCC07 → D-PCC08 → now). Author rationale consistent: framework completeness ก่อน field test = v1.0.0 strategy posture. AI build doesn't block author U1 capacity.

---

## [1.3.1] — 2026-05-18 (SA Persona Disambiguation — patch · stages v1.4.0)

### Source
Author SA-coverage audit immediately post-v1.3.0 ship identified structural gap that v1.3.0 content layer did not address: framework lacks SA (System Analyst · นักวิเคราะห์ระบบ) persona definition · conflates SA work into "Tech Lead" + "PM" · 1.1.9 Tech Scale Scan owner set to "PM" was incorrect (should be SA-owned with PM facilitating).

Audit converges with advisor's earlier "wrong-cure framing" flag (raised at session start · ack'd in D-PCC07). Logged as D-PCC08 with rationale "Framework completeness ก่อน field test" + staged approach (v1.3.1 quick + v1.4.0 structural).

### Added — Roles & Personas section in GLOSSARY (Item #1)
- New `## 👥 Roles & Personas` section in `GLOSSARY.md`
- 7 core project roles defined: PM · BA · SA · Solution Architect · Tech Lead · Vendor PM · Customer
- Thai gov RFP terminology mapping ("นักวิเคราะห์ระบบ" · CV-attached · manpower table)
- 3 disambiguation rules: "SA ใน TOR" verification · SA vs BA · SA vs Tech Lead
- Forward note: v1.4.0 จะมี full RACI table + 4 SA sub-tasks + 10th method "Tech Lead Interface"

### Changed — 1.1.9 Tech Scale Scan owner: PM → SA (Item #2)
- `_shared/prompts/10-tech-scale-scan.md` v0.1 → v0.2 · ROLE block: "senior PM" → "senior SA (with PM facilitating)"
- `wws-tor-decode` SKILL.md v0.3.0 → v0.3.1 · 1.1.9 description: owner = "SA (System Analyst) — with PM facilitating session"
- Trigger keyword added: "SA tech scan"
- Reason: Tech reading requires tech persona · PM facilitation preserves schedule/scope ownership

### Changed — WBS Infrastructure Checklist participants (Item #3)
- `_shared/checklists/wbs-infrastructure-checklist.md` walk-through line:
  - Was: "Schedule 60-90 นาที กับ Tech Lead"
  - Now: "Schedule 60-90 นาที กับ SA + Tech Lead — PM facilitate"
- Added forward-reference box: v1.4.0 จะมี dedicated `2.1.4 WBS Tech Review` sub-task (SA formal approval gate)

### Migration notes (v1.3.0 → v1.3.1)
**No breaking changes** — clarification/owner-correction only:
- ✅ Engagement pinned to v1.3.0 — re-run 1.1.9 with SA owner (PM facilitating) instead of PM-only
- ✅ AI prompts — 10-tech-scale-scan v0.1 still works · v0.2 just clarifies persona
- ✅ Course materials — unchanged · SA topic deferred to v1.4.1 add-on lesson

### Deferred to v1.4.0 (per D-PCC08)

Staged v1.4.0 (multi-session · 5-7 day):
- **4 new sub-tasks:**
  - 1.1.5.5 Tech Assumption Extraction (SA owner) — broader scope than 1.1.9
  - 2.1.4 WBS Tech Review (SA formal approve) — closes WBS sign-off gap
  - 2.2.6 System Design + ADR (SA owner) — dedicated design sub-task
  - 3.1.2 Detailed Design Review (SA + Tech Lead) — gate before sprint 1
- **10th Signature Method** "Tech Lead Interface" — structured PM ↔ SA/TL handoff at 4 phase boundaries (rebrand from "9 Signature Methods" to "10 Signature Methods")
- **Full RACI table** per phase in GLOSSARY
- **4 new prompts + schemas** (11-14)
- **2 templates:** ADR · System Design

### Scope boundary

- v1.3.1 = ack gap publicly + reassign 1.1.9 owner + add persona section
- v1.3.1 does NOT add new sub-tasks · new methods · new prompts (those are v1.4.0)
- Decision rationale + staging plan: (internal decision log)

### Advisor flag

Same "build before validate" flag as D-PCC07 — acknowledged 2nd time. Author override rationale: framework completeness before field test (v1.0.0 strategy posture).

---

## [1.3.0] — 2026-05-18 (Tech-Aware Track — first non-social capability)

### Source
Author commissioned tech-aware enhancement to address stakeholder pain: *"PM ทำ task → ขาด tech knowledge → ต้องวิ่งถาม Tech Lead · ถ้ามีระบบแนะนำตั้งแต่แรกจะดีมาก"* (2026-05-18). Decision logged in (internal decision log) after 3 advisor flags surfaced + acknowledged (wrong-cure framing risk · strategic collision with U1 · audience mismatch).

**Source material licensed verification (2026-05-18):**
- ✅ system-design-primer (CC BY 4.0) → primary source for adaptation
- ❌ system-design-101 ByteByteGo (CC BY-NC-ND 4.0) → link-out only
- ❌ developer-roadmap kamranahmedse (all rights reserved · personal use only) → link-out only

### Added — Tech Glossary section (Item #1 · F-001 stakeholder pain)
- **`GLOSSARY.md` § 🔧 Tech Architecture** — ~38 terms across 4 sub-categories:
  - ⚙️ Component Categories (11 terms · LB · API Gateway · CDN · Cache · MQ · DB · Object Storage · Container · Orchestrator)
  - 🏗️ Architecture Patterns (7 terms · Monolith · Microservices · 3-tier · Event-driven · Serverless · ETL · Headless)
  - 📊 Quality Attributes (10 terms · Scalability · Latency · Throughput · Availability · Consistency · CAP · ACID · SLA/SLO/SLI · HA · DR)
  - 🔧 Operations & Delivery (10 terms · CI/CD · IaC · Observability · APM · Backup · Rate Limit · Auth protocols · mTLS · Zero-Trust)
- Each term: definition + **"PM ควรถามตอน..." practical trigger** filtered through Thai gov procurement reality
- 5 PM Survival Tips section · attribution footer to primer

### Added — WBS Infrastructure Checklist (Item #2 · F-002)
- **`_shared/checklists/wbs-infrastructure-checklist.md`** (~340 lines) — 8 categories × 5-8 yes/no questions:
  1. Compute & Hosting (5 Q)
  2. Data & Storage (6 Q)
  3. Integration (6 Q · Thai gov focus: ThaID · e-GP · กรมบัญชีกลาง)
  4. Security (7 Q · incl. PDPA DPIA · PenTest scope)
  5. Performance & Scale (7 Q · SLA → SLI · DR plan)
  6. CI/CD & Release (6 Q)
  7. Observability & Operations (7 Q · handover plan)
  8. Compliance & Audit (8 Q · ITA · สตง./ป.ป.ช. · audit log immutability)
- Walk-through process: 60-90 min with Tech Lead during Phase 2 Master Planning
- Output template: WBS Infrastructure Gap Report with RAID entries

### Added — TOR Tech Scale Detector (Item #3 · F-003)
- **`_shared/prompts/10-tech-scale-scan.md`** — new Phase 1.1.9 (optional) sub-task
- 10 signal categories: user_volume · geographic_spread · integration_count · real_time · mobile/multichannel · availability_sla · data_volume · compliance_complexity · public_facing · vendor_consortium
- Severity scoring (low/medium/high/x-large/unknown) per category with Thai-specific thresholds
- Overall scale tier verdict (Small/Medium/Large/X-Large) + concrete PM actions + vendor proposal red flags
- Anti-fabrication rules: ห้าม infer scale ที่ TOR ไม่ระบุ
- **`schemas/10-tech-scale-scan.schema.json`** — JSON Schema draft 2020-12 for output validation
- `wws-tor-decode` SKILL.md v0.2.0 → v0.3.0 · adds 1.1.9 in pipeline + trigger keywords ("tech scale scan" · "scale signal")

### Added — Tech Further Reading (Item #5)
- **`_shared/references/tech-further-reading.md`** (~120 lines) — curated outbound links
- 3-tier reading order: foundational (primer) → visual (101 link-out) → checklist (roadmap link-out)
- Per-source license verdict + WWS use boundary
- Reading-to-Action map: "ติดตอน X → เปิดที่ Y"
- Maintenance note: quarterly verification cadence

### Changed — NOTICE.md (Third-Party Attribution section)
- Add CC BY 4.0 attribution for system-design-primer · enumerate adapted files + modifications
- Preserve original license terms for adapted content (Section 3(a) compliance)

### Migration notes (v1.2.4 → v1.3.0)
**No breaking changes** — all additions:
- ✅ Existing engagements pinned to v1.2.4 — can stay (no removal/rename)
- ✅ Course learners — Lesson plans unchanged · v1.1.1 course doesn't reference new tech track yet (deferred to v1.4.0 add-on lesson)
- ✅ AI prompts/skills — `wws-tor-decode` v0.3.0 backward compatible · 1.1.9 is opt-in
- ✅ TOR decode workflow — 8/9 sub-tasks still mandatory · 1.1.9 optional sub-task documented

### Scope boundary (license-respecting)
- ❌ Did NOT copy/embed any content from ByteByteGo system-design-101 (CC BY-NC-ND blocks derivatives)
- ❌ Did NOT copy/embed any content from kamranahmedse developer-roadmap (all rights reserved)
- ✅ Adapted concepts from system-design-primer with attribution (CC BY 4.0 compliant)
- ✅ Link-out to all 3 as Further Reading with proper attribution

### Findings report

Coverage by Tech-Aware Track:

| Stuck moment | v1.2.4 baseline | v1.3.0 |
|---|---|---|
| PM อ่าน TOR เจอศัพท์ tech ไม่รู้ความหมาย | 🔴 ต้องวิ่งถาม Tech Lead ทุกครั้ง | 🟢 GLOSSARY § Tech (~38 terms) |
| PM แตก WBS ลืม infra task (CI/CD · observability · DR) | 🔴 พบ gap ตอน UAT/Go-Live | 🟢 WBS Infrastructure Checklist (8 cat × 49 questions) |
| TOR scale ใหญ่ · vendor proposal underestimate | 🔴 ต้องอาศัย gut feel | 🟢 Tech Scale Scan (10 signals · severity scoring) |
| PM อยาก deep dive tech topic | 🟡 Google เอง · cross-reference เอง | 🟢 Further Reading (curated · license-safe) |

### Also included — Course v1.1.1 → v1.1.2 (smoke-test-3 Senior PM fixes · commit `1f03ecf`)

Landed concurrently in v1.3.0 release (committed 2026-05-18 09:35 between v1.2.4 tag and v1.3.0 tag · ~830 insertions across 7 files):

- **F-S08** · Lesson 1 Background — PMBOK 7 / PRINCE2 cross-walk table + "Where WWS adds value" + "Where WWS doesn't apply" + Rosetta-Stone link
- **F-S17** · Lesson 1 top — Senior signposts to qa.md Q5 (PMBOK) + Q6 (Global PM) + ≥3-bid skim path
- **F-S30** · 7 STOP blocks wrapped in `<details>` across L3/L4/L5 · extends v1.2.4 checkpoint fix to lesson body
- **F-S34** · Lesson 4 — "When Option B BACKFIRES" warning · budget heuristic table · prevents post-acceptance debt trap
- **F-S36** · 2-step reflection refactor (L3.1 + L2.5 + L5.1) · learner solo draft first → AI critique on draft (anti-ghostwrite)
- Findings: `_findings/2026-05-18_smoke-test-3_senior.md` — 30 Senior-specific findings + 12 learning confirmations + 5 cross-lesson patterns
- Deferred: F-S20 (wrong-output demo) → v1.1.3

**Course version note:** Originally committed referencing "ships with WWS v1.2.5" · folded into v1.3.0 ship instead. Course README banner reflects v1.1.2.

### Deferred to v1.4.0+

- 10th Signature Method "Tech Lead Interface" (advisor-suggested · need field-test signal first)
- Onboarding Course Lesson 6 (optional) "Tech architecture for non-tech PM" — needs course curriculum review
- ThaiGeneral-Sector tech-aware port (different audience boundary)
- Eval harness fixtures for `10-tech-scale-scan` prompt (need real TOR samples from U1 trial)
- F-S20 wrong-output demo (Senior smoke-test-3 deferred · needs careful design)

### Author tasks (parallel · per D-PCC07 decision rationale)

- **U1 outreach** — find 2-3 external PMs to try v1.3.0 (Battle-Tested 4/10 score wall · still blocking 75/100 pass threshold)
- **U2** — Strategic path commit (A/B/C/D)
- **U3** — DGA/TDGA outreach

---

## [1.2.4] — 2026-05-18 (Smoke-test #2 remediation — course v1.1 → v1.1.1)

### Source
Post-v1.2.3 ship · author commissioned **second AI-simulated smoke test** (Junior PM "Tan" · extended-path simulation walked Lesson 0→5 incl. case study deep-dive) · surfaced 21 new friction + 10 T1-T7 coverage findings ใน `Onboarding-Course/_findings/2026-05-18_smoke-test-2_tan-junior.md` (31 F- · 14 L- · 2 Senior PM interventions). **Top-5 pre-launch blockers + 1 systemic answer-leak** remediated as patch release — no framework body / API change.

**Course state:** v1.1 → v1.1.1 · 6 lessons (0-5) unchanged · self-study readiness 30% → ~70% (per smoke-test #2 verdict)

### Fixed — Solution split for Lesson 4 (F-015 blocker · signature-lesson copy-paste risk)
- `_case-study/acceptance-scenario.md` now ends with STOP gate + pointer (was: full solution inline)
- New `_case-study/_solutions/acceptance-scenario-solution.md` (~97 lines) — self-check checklist + meta-callback prompt format
- Prevents Lesson 4 (Committee + Compliance signature lesson) from degrading into copy-paste exercise `[261de17]`

### Fixed — 9-methods canon reconciliation (F-022 blocker · method discoverability)
- `wws-method-pick` SKILL.md v0.2.0 → v0.3.0 — adds **Committee De-risking** as 9th method (was missing from picker)
- `GUIDEBOOK.md` ToC line 23 — "8 Signature Methods" → "9 Signature Methods"
- Restores Committee De-risking discoverability via `/wws method` skill (the method exists in `_methods/` but picker only surfaced 8) `[261de17]`

### Fixed — Case study timeline consistency (F-007 blocker · checkpoint answer key correctness)
- `_case-study/engagement-brief.md` Phase 3 = 11 mo (was 10) · Phase 4 = month 17-18
- Now matches `_case-study/TOR-excerpt.md` §3.2 milestone table (M4 UAT=17, M5 Go-Live=18)
- Lesson 1 checkpoint Q2 answer key now factually consistent with brief ASCII timeline `[261de17]`

### Fixed — Systemic solution-leak redaction across case study (F-008 / F-011 / F-025)
- `engagement-brief.md` Risk Owner column: removed "(use Committee De-risking)" + "(use wws-compliance-check)" hints — learners must derive method choice in Lesson 3, not read from Lesson 1
- `stakeholder-list.md`: redacted committee fear-profile preview (was Lesson 4 spoiler)
- `stakeholder-list.md`: removed "PM (use Committee De-risking)" Engagement Plan hint `[261de17]`

### Fixed — Lesson 0 qa.md wrong skill path (F-029 · learner stuck-moment guidance)
- Was: `ls .claude/skills/start-onboarding/` (folder does not exist)
- Now: `ls .claude/skills/wws-course-runner/` + `commands/start-onboarding.md`
- Removes misleading guidance at learner's stuck moment (skill is actually `wws-course-runner` · command is `start-onboarding`) `[261de17]`

### Changed — Checkpoint answer-leak wrap (F-006 + F-016 systemic · all 6 checkpoints)
- 54 inline `(ตอบ: X)` and `(เฉลย: X)` patterns wrapped in `<details><summary>เฉลย</summary>...</details>`
- Lesson 1 (14 · `_assets/checkpoint.md`) · Lesson 2 (7) · Lesson 3 (8) · Lesson 4 (14) · Lesson 5 (8)
- Lesson 0 unchanged — procedural environment verification, no knowledge-recall answers to hide
- Reader behavior: question visible · answer collapsed by default · click "เฉลย" disclosure to reveal — preserves retrieval-practice integrity (anti-Bloom pedagogy fix) `[f79321a]`

### Changed — v1.2.3 stale ref sweep (post-tag polish · 12 files)
Comprehensive doc sync catching refs missed in v1.2.3 release commit `a7a5eca`:
- Umbrella: `README.md` Start Here banner · `GUIDEBOOK.md` maturity table · `HOW-TO-CLONE.md` sample commit + framework_pin · `READING-ORDER.md` Option A heading
- ThaiGov-Sector: `ONBOARDING.md` (NEW banner + file tree + case study bullet) · `_shared/crosswalk/ISO-21502-Map.md` conformance claim
- Onboarding-Course: `README.md` ships with line · `CLAUDE.md` instructor role + greeting pattern (3 variants) · Lesson 5 closure ASCII box · Lesson 0 README + qa
- Skill registry: `commands/start-onboarding.md` · `commands/wws.md` · `skills/wws-course-runner/SKILL.md` v1.0.0 → v1.1.0 (Lesson 0 path · accelerated/standard/extended pacing) `[628890e]`

### Findings report

Updated self-study readiness scorecard:

| Scenario | v1.2.3 baseline | v1.2.4 post-remediation |
|---|---|---|
| Junior PM · setup ready · guided | 70% smooth | **~85%** (no solution-leak surprise · 9-methods discoverable) |
| Junior PM · self-study formal onboarding | 🔴 30% (checkpoint answer leaks defeat retrieval) | **~70%** (`<details>` wrap restores self-test integrity) |
| Returning learner · case study deep-dive | 65% (timeline mismatch confusion) | **80%** (brief↔TOR reconciled) |

Full findings: `02-WWSFramework/Onboarding-Course/_findings/2026-05-18_smoke-test-2_tan-junior.md`

### Migration notes (v1.2.3 → v1.2.4)

**No breaking changes.** All edits = content fixes + answer-leak redaction.

- ✅ Existing engagements pinned to v1.2.3 — can stay (no body change · all fixes are course UX)
- ✅ Course learners mid-flow — `.progress.md` schema unchanged · resume as-is
- ⚠️ If you authored derivative case studies — re-check for "(use X method)" hints in Risk Owner columns · pattern is now considered anti-Bloom leak

### Deferred to v1.3.0+

- 14 medium-tier findings from smoke-test-2 (Lesson 3 method-pick rubric refinement · Lesson 5 retrospective template · `_findings/` template prompt)
- Pre-existing ThaiGeneral-Sector banner inconsistency (`GUIDEBOOK.md` says v0.4.6 · VERSION file is 0.5.1) — not in scope for ThaiGov-Sector patch

---

## [1.2.3] — 2026-05-18 (Onboarding Course Hardening — smoke-test-driven remediation)

### Source
Post-v1.2.2 ship · author commissioned **AI-simulated smoke test** ของ Onboarding Course · ทำตัวเป็น Junior PM (no WWS background) เดิน Lesson 1-5 · จด 41 friction points (3 blockers + 12 significant + 12 polish + 8 strengths) ใน Findings Report (F-/L-/I- convention). 14 high-leverage findings remediated · pushed before any U1 real PM trial.

**Course state:** v1.0 → v1.1 · 5 lessons → 6 lessons (0-5) · time 2 hr → 2-2.5 hr (incl. Setup Gate)

### Added — Lesson 0 Setup Gate (P2 · was F-002 blocker)
- **`Onboarding-Course/Lesson-0-Setup/`** — 3 files (README + checkpoint + qa · ~340 lines · SPDX Apache-2.0)
- 5 ACTIONs: Claude Code install verify · workspace verify · `/wws` skill load · case study readable · background self-rating
- 4-item checkpoint + 6 qa stuck points (cmd not found · clone access · skill not found · path issues · old version · worth-it check) · Mac/Linux/Windows divergence · WSL2 recommendation
- Behavior change: `/start-onboarding` first run → loads Lesson 0 (was: Lesson 1) `[dd0d45b]`

### Added — F-/L-/I- preview in Lesson 2 (P1 · was F-038 blocker)
- Lesson 2 background: F-/L-/I- definition table (3 tags · 1 example each in PM voice) before Hands-on
- Resolves forward dependency where Lesson 2 ACTION 5 captured findings before Lesson 5 defined them
- Lesson 5 keeps deep-dive · adds Lifecycle column + passive/active/proactive distinction `[bc9f0f7]`

### Added — Evidence Pack 8 documents in Lesson 4 body (P1 · was F-034 friction)
- Previously listed only in checkpoint hint · learner had to guess in ACTION 2 then verify against unseen list
- Now: full 8 documents table (Compliance Traceability · Pen Test · UAT sign-off · ADR · Risk register · Vendor commit · Bid Response delta · Pre-acceptance walkthrough MOM) with purpose + fear-mapping in body before ACTION 2 `[bc9f0f7]`

### Added — Method vs Skill vs Sub-task 3-layer table (C4 · was F-018 friction)
- Lesson 1 background: new section before "9 Signature Methods overview"
- Resolves R-005 keyword traps → skill (not method) confusion
- ACTION 3 hint + checkpoint Q3.5 distinguish "method" vs "skill" questions `[efa5a30]`

### Added — Lesson Sequence vs Adoption Sequence disambiguation (C2 · conceptual confusion)
- Lesson 1: warning box clarifies 2 sequences are orthogonal:
  - Lesson Sequence (1→2→3→4→5) = pedagogy
  - Adoption Sequence (1→5→2→4→3) = framework rollout in real engagement `[efa5a30]`

### Added — `.progress.md` schema documentation (C1 · was undocumented)
- **`Onboarding-Course/_assets/progress-schema.md`** (~180 lines · SPDX Apache-2.0)
- YAML frontmatter spec + Markdown body append-only session log
- All field semantics + edge cases + concrete example + privacy note `[3acf0f9]`

### Added — Lesson 0 skip flag (C7 · returning learner UX)
- `setup_verified: true` flag in `.progress.md` after Lesson 0 pass
- `/start-onboarding` routing: skip Lesson 0 automatically for returning learners
- 3 greeting variants (first time · returning verified · returning unverified)
- CLAUDE.md instructor frame updated with decision tree `[3acf0f9]`

### Changed — Checkpoint scope audit (P1 · was F-020 blocker)
- Lesson 1 checkpoint Q2.4 reworded — was "Vendor warranty 18 vs TOR 12" requiring data outside ACTION 1 scope · now "Phase 5 warranty 12 เดือน" answerable from engagement-brief alone

### Changed — De-anchor specific numbers (P3 · was F-028 + F-035 friction)
- "หา 10 ambiguity" → "อย่างน้อย 5 · count varies per AI"
- "Total ~37 traps" → "หลายสิบจุด · 3+ categories · pattern matter"
- "Specification Ambiguity 12 จุด" → "มักเป็น Spec Amb · ผันแปร"
- "จำได้ 5 จาก 8" → "ลอง recall · เปิด body ดูได้ทุกเมื่อ"
- Preserves CASE STUDY CANON numbers (94.6% UAT · 4.7/1.9/1.5 per-sub-task · 5 committee) — those are frozen fixtures `[00ea30a]`

### Changed — Soften F-005 absolute claim (C6)
- "existing docs (GUIDEBOOK · IO-REFERENCE) เป็น reference · ไม่ใช่ required reading" → "พร้อมเริ่ม real engagement · existing docs ใช้เปิดเมื่อ need detail" + caveat about background `[efa5a30]`

### Findings report

Junior PM smoke test scorecard (predicted):

| Scenario | v1.2.2 baseline | v1.2.3 post-remediation |
|---|---|---|
| Thai gov 1+ yr · setup ready | 85% smooth | **94%** |
| Thai gov · missing 1 prereq | 🔴 stuck Day 0 | **88%** (Lesson 0 catches) |
| Global PM no Thai context | 65% | **76%** (less conceptual confusion) |
| Returning learner mid-course | – | **NEW: skip Lesson 0 auto** |

### Deferred (need U1 real PM signal)
- C3 — engagement-variation paths ใน Lesson 5 7-day plan
- C5 — 8 ambiguity types glossary
- F-037 — Lesson 4 split into 4a + 4b (need real PM time data)
- F-005 strong-claim validation (need real-engagement-readiness data)

### Bias disclosure
Smoke test conducted by same AI agent that co-authored multiple course files. Self-bias inevitable. Findings inventory may **understate** real Junior friction. U1 real PM trial remains critical · this v1.2.3 = de-risk + prep · ไม่ใช่ replace U1.

---

## [1.2.2] — 2026-05-17 (Scorecard remediation — dual-license + readiness uplift 61→~80)

### Source
Triggered by 2026-05-17 Honest Readiness Scorecard (`02-WWSFramework/_summary/2026-05-17_ThaiGov-Readiness-Scorecard.html` · 61/100) — author elected to execute all "AI quick-win" remediations (~+15-18 pts) + Option L2 dual-license restructure in single rollup before continuing field-test path.

### Added — License model
- **Dual-license (Open Core) restructure** · `LICENSE.md` rewritten as **router** + new `LICENSE-OPEN.md` (Apache 2.0 full text) + `LICENSE-COMMERCIAL.md` (current Custom Commercial Source-Available, scoped) + `NOTICE.md` (Apache 2.0 § 4(d)) — boundary preserves AI prompt moat: `_shared/prompts/`, `_shared/templates/`, `_shared/eval/`, Phase 2-5 = Commercial · methodology + 9 methods + Phase 1 + checklists + diagrams + scripts + onboarding = Open Core (Apache 2.0). Authorized by author license declaration. `[f7da048]` + `[e161839]`
- **Permitted Free Use Tier formalized** in `LICENSE-COMMERCIAL.md` § 2 — read/study/cite/internal-team-study free without contact.
- Governance docs (`CONTRIBUTING.md` · `GOVERNANCE.md` · `CLA.md`) rescoped to Open Core · CLA now dual-license redistribution grant (GitLab/MongoDB pattern).

### Added — Documentation (RF#3 fix · Documentation 6→9)
- **`QUICK-REFERENCE.md`** "WWS in 30 minutes" — 331-line single-page entry: 30-sec decision table · lifecycle picture · 5 phase summaries (sub-components + top 3 actions + exit checklist) · method picker · decision tree · crosswalk · file map · anti-patterns. Closes "37K lines = barrier" gap. `[3dfcce0]`

### Added — Templates (Templates dim 7→9)
- **`_shared/templates/Business-Case.md.tmpl`** · PRINCE2 Business Case + PMBOK 7 (Strategic rationale · Financial · Options Considered · Benefits realization).
- **`_shared/templates/Risk-Register.md.tmpl`** · ISO 31000 audit-grade companion to RAID-log · 8-category taxonomy · 5×5 likelihood×impact · risk reserve calc · heat map.
- **`_shared/templates/DPIA.md.tmpl`** · PDPA 2562 § 39+41 compliance · 8 data subject rights · cross-border transfer (§ 28-29) · breach 72-hr plan (§ 37). `[ca5e217]`

### Added — Crosswalks (Ecosystem 3→7 · ThaiGov 9→10 · Lifecycle 8→9)
- **`_shared/crosswalk/ThaiGov-Legal-Map.md`** · maps WWS artifacts ↔ พ.ร.บ.จัดซื้อจัดจ้าง 2560 มาตรา-level · PDPA 2562 · Cybersecurity Act 2562 · DGA Digital Gov Dev Plan 2023-2027 + EA-GE + GDX + Cloud First + TDGA · e-GP touchpoints. Audit defense + traceability + gap identification. `[0173509]`
- **`_shared/crosswalk/ISO-21502-Map.md`** · maps WWS ↔ ISO 21502:2020 clauses · 17/18 clause-6 + 7/8 clause-5 + 6/6 clause-4 mapped at artifact level · honest gap disclosure (5.8 + 6.13 partial) · audit defense statement template. `[4354285]`

### Added — AI Maturity (AI dim 8→10)
- **`.github/workflows/wws-prompt-eval-smoke.yml`** · auto CI on prompt/eval changes · runs `runner.py --smoke` + `guardrails.py --strict` · no LLM call · no secret.
- **`.github/workflows/wws-prompt-eval-live.yml`** · manual workflow_dispatch · Ollama in container (zero off-shore data risk per § 12) · full live eval.
- **`_shared/eval/guardrails.py`** + **`HALLUCINATION-GUARDRAILS.md`** · 4 measurable guardrails (strict schema · source citation · confidence threshold · empty-array tolerance) with `BASELINE_ALLOW` ratchet (3 known gaps allowed as warnings · new gaps fail CI). `[6f64561]`

### Changed
- `README.md` · license line dual-license · file tree adds LICENSE-OPEN/LICENSE-COMMERCIAL/NOTICE.
- `LICENSE.md` Section 1.1 lists `QUICK-REFERENCE.md` + `_shared/crosswalk/` after C2/C4-C5 additions. `[e161839]`

### Score projection
| Dimension | Was | Now | Driver |
|---|---|---|---|
| Lifecycle | 8 | 9 | ISO 21502 anchor |
| ThaiGov Specificity | 9 | 10 | Legal-clause mapping |
| AI Maturity | 8 | 10 | CI + guardrails |
| Templates | 7 | 9 | 3 templates added |
| Battle-Tested | 4 | 4 | (needs U1 · author task) |
| Tooling | 4 | 5 | CI workflows |
| Governance | 3 | 8 | Dual-license + rescoped |
| Documentation | 6 | 9 | Quick Reference |
| Ecosystem | 3 | 7 | Thai law + DGA + ISO |
| **TOTAL** | **61** | **~80** | +19 · clears Industry Standard 75 |

### Author tasks remaining (cannot be AI-automated)
- **U1**: 2-3 PM นอก Infinity ลองใช้ Open Core (Battle-Tested 4→7) · 6-12 mo
- **U2**: Strategic path commit (A/B/C/D) · 12-month bet
- **U3**: DGA/TDGA outreach as reference implementation · 12-18 mo

---

## [1.2.1] — 2026-05-17 (Housekeeping rollup — test-bed cleanup + doc banner sync)

### Source
Post-v1.2.0 release · 3 housekeeping commits accumulated on main:
- `4e47cc5` — My_project test bed cleanup (3 archetypes archived)
- `b17ba2a` — Stale My_project reference redirects (5 fixed)
- `286e4ca` — Doc banner version sync (3 files at v1.1.0 → v1.2.0)

User requested formal v1.2.1 release to communicate housekeeping to adopters.

### Changed

#### Test bed cleanup (commit 4e47cc5)
Three field test slots archived after v1.0.0 production · all findings already
synthesized into framework patches:

- `My_project/00-Project-test/` (B2B OMS · 68 findings · 4.7/sub-task) →
  drove v0.5.1-v0.6.1 (24 patches)
- `My_project/01-Project-test/` (Hardware/IoT · 21 findings · 1.9/sub-task) →
  drove v0.7.0-v0.7.1
- `My_project/02-Project-test/` (Cybersec Licensing · ~12 findings · 1.5/sub-task)
  → drove v0.8.0-v1.0.0

Removed 7 tracked files (READMEs + SNAPSHOTs) + local gitignored artifacts.
Updated `My_project/README.md` to reflect clean state + test history table.

#### Stale reference redirect (commit b17ba2a)
5 broken `My_project/*-Project-test/` references fixed (after cleanup):
- `READING-ORDER.md` line 165 — redirected to `/start-onboarding` + Onboarding-Course
- `ThaiGov-Sector/IO-REFERENCE.md` lines 16, 329 — redirected to Onboarding-Course/_case-study/
- `ThaiGov-Sector/ONBOARDING.md` lines 280-287 — rewritten "ดูตัวอย่าง" section
- `02-WWSFramework/README.md` status table — updated My_project entry + added Onboarding-Course/ row

Historical citations kept (semantically correct origin references in Phase-1
sub-task .md + CHANGELOG entries).

#### Doc banner sync (commit 286e4ca)
3 doc headers caught at v1.1.0 (missed during v1.2.0 sprint mid-flow):
- `HOW-TO-CLONE.md` header + ENGAGEMENT.md template framework pin → v1.2.0
- `READING-ORDER.md` header + Day 1 summary table link → v1.2.0
- `GUIDEBOOK.md` header → v1.2.0

VERSION bumped 1.2.0 → 1.2.1 to formalize this rollup.

### No new features
Patch-only · no methods · no skills · no schemas added. Framework body
functionally identical to v1.2.0.

### Privacy / scope-boundary
- 3 test bed folders + local _input/ PDFs cleared from disk (privacy hygiene)
- Synthetic Onboarding-Course/_case-study/ remains as safe learning artifact

---

## [1.2.0] — 2026-05-17 (Interactive Onboarding Course — ltd-ai-101 pedagogy adaptation)

### Source
User observation: "ถ้ามีแนวทางการสอนแบบ [ltd-ai-101] ก็จะได้ง่าย กว่าอ่านเอกสารเยอะๆ"

Post-v1.1.0 framework body มี ~5,000+ บรรทัด ของ docs (GUIDEBOOK · READING-ORDER · HOW-TO-CLONE · ONBOARDING · IO-REFERENCE · 9 methods · 11 skills) ที่ new PM ต้องอ่านก่อนใช้งาน → barrier to adoption.

Research: cloned & analyzed [`longtundiary/ltd-ai-101`](https://github.com/longtundiary/ltd-ai-101.git) (Paint's Claude Code teaching course · 5 lessons · 90 min · artifact-driven) → identified 5 pedagogy patterns to adapt.

### Added — Interactive Onboarding Course (~2 hr)

**Location:** `02-WWSFramework/Onboarding-Course/`

#### Course frame (3 files)
- `README.md` — course entry · prerequisite check · 5-lesson overview
- `CLAUDE.md` — instructor frame (peer voice · pacing rules · @imports parent HARD RULES)
- `_assets/course-flow.md` — ASCII visual flow + difficulty curve + session structure options

#### Synthetic case study (5 files · `_case-study/`)
"Project SLIS · Smart Library Information System" — fictional engagement that all 5 lessons reference:
- `engagement-brief.md` — 80 ลบ. · 18 mo · 220 branches · 5-committee · 5 known risks
- `TOR-excerpt.md` — synthetic TOR with **37 embedded keyword traps** across 8 categories
- `stakeholder-list.md` — 14 stakeholders · 2-tier mapping + committee fear profiles
- `bid-response-snippet.md` — vendor response with **delta vs TOR** (4 over · 3 narrow · 3 oppose)
- `acceptance-scenario.md` — Phase 4 mock acceptance meeting + 5 open items + recommended Option B solution

#### 5 Lessons (15 files · 3 per lesson: README + checkpoint + qa)

| # | Lesson | Time | Theme |
|---|---|---|---|
| 1 | Foundations | 20 min | Mental model · 5 phases · 9 methods · Mode Matrix · Adoption Sequence (1→5→2→4→3) |
| 2 | TOR Decode | 25 min | First commands · `/wws tor` simulation · AI-Output Human-Verification · first F-/L-/I- |
| 3 | Methods Selection | 25 min | Scenario→method matching · `/wws compliance-check` 8 categories · severity rating · mitigation drafting |
| 4 | Committee + Compliance | 25 min | พรบ.จัดซื้อ 2560 ม.120-121 · committee fear profile · Evidence Pack 8 docs · 3-Option Frame · ระเบียบฯ ข้อ 175 cite |
| 5 | Closure + Continuous Learning | 25 min | F-/L-/I- synthesis · RAID register · AI KB feedback loop · post-course 7-day plan |

#### Skill + command
- `.claude/commands/start-onboarding.md` — slash command launcher
- `.claude/skills/wws-course-runner/SKILL.md` — orchestrator (greet · pace ACTION/STOP · verify · track progress · handle stuck)
- `.claude/commands/wws.md` — added `/wws onboard` as alias

### Pedagogy patterns applied (from ltd-ai-101)

| Pattern | Adaptation for WWS |
|---|---|
| Artifact-driven | All 5 lessons reference synthetic SLIS engagement (single coherent artifact) |
| Checkpoint-driven (ACTION/STOP) | Every lesson body has ACTION/STOP pairs · checkpoint.md = 4-6 verify items |
| Two-window pattern | Mentioned · not enforced (engagement window vs course window) |
| Progressive scaffolding | L1 conceptual → L2 first command → L3-4 complex reasoning → L5 synthesis |
| Peer voice | "ผมเองตอนเริ่มก็งง" · "ลองดูครับ" · no guru tone |

### Patterns NOT applied (and why)

| ltd-ai-101 pattern | Why WWS skips |
|---|---|
| Single evolving artifact (`/brief TICKER`) | Engagement 6-18 mo · cannot evolve in 2 hr · use frozen case study instead |
| 90-min single-sitting | PM async work · each lesson = 25 min standalone · `.progress.md` tracks resume |

### Changed
- `02-WWSFramework/README.md` — "Start Here" section: 🆕 prominent course pointer at top
- `02-WWSFramework/READING-ORDER.md` — Day 1 section split: Option A (Interactive 2hr) vs Option B (Self-paced 3hr)
- `02-WWSFramework/ThaiGov-Sector/ONBOARDING.md` — top callout about course; doc framed as "reference after course"
- `.claude/commands/wws.md` — added `/wws onboard` shortcut (11 → 12 subcommands)
- VERSION bumped 1.1.0 → 1.2.0

### Privacy / scope-boundary
- All case study content 100% synthetic · sanitized · no real engagement references
- `.progress.md` per-learner gitignored · `_case-study/` framework-wide (committed · adopters can use)

### Acknowledged limits
Course shortens onboarding from "read ~5,000 lines" → "do 2 hr interactive" — but it's **first 2 hours** · not replacement for deep-dive reference docs. Existing docs (GUIDEBOOK · IO-REFERENCE · method files) remain critical for real engagement work.

---

## [1.1.0] — 2026-05-17 (Global-PM Robustness Sprint — Method #9 · skill #11 · Gap 1+2 fixes)

### Source
Post-v1.0.1 critique: "สำหรับ Global PM ที่ไม่มีบริบทภาครัฐไทยเลย Framework นำทางได้ ~80% · 20% ที่จะทำให้เขาตกม้าตายคือระเบียบพัสดุและศิลปะการรับมือคณะกรรมการ"

Split: ~12% Procedural gap (committee mechanics + keyword traps · framework-fixable) · ~8% Cultural/political nuance (framework cannot fully replace — needs local co-PM 6mo).

### Added — 4 deliverables

#### 1. GUIDEBOOK Executive Summary (Gap 1 fix)
- New 5-Phase one-screen table at GUIDEBOOK Part I (between Section 1 + 2)
- Phase names · sub-task counts · AI augmentation level · primary signature method per phase
- Adoption sequence + mode matrix footer
- Global PM can now see scope in 30 seconds without mudding into Phase folders

#### 2. AI-Output-Human-Verification checklist (Gap 2 fix)
- New `_shared/checklists/AI-Output-Human-Verification.md`
- Per-prompt (01-09) field-level verification checklist · sample vs all-required tagged
- **Top-10 Never-Miss fields** for Thai gov context (ค่าปรับ rate · delivery day type · liability cap · payment milestone · IP ownership · governing law · force majeure · termination)
- 3-step verification protocol (schema → top-10 → field-check)
- Effort budget table (small/medium/large engagement)

#### 3. Method #9 Committee De-risking
- New `_methods/Committee-De-risking.md` — Thai gov-specific method
- Root cause: committee personal liability under พรบ.จัดซื้อ 2560 มาตรา 120 (แพ่ง · อาญา · วินัย)
- Mechanism: wrap acceptance in regulatory armor + Evidence Pack + 3-option frame (A/B/C)
- **"ตรวจรับโดยมีข้อสังเกต"** (Option B per ระเบียบฯ ข้อ 175) as de-risk magic — งานไม่ค้าง · committee คุ้มกัน · payment trigger
- 5-step execution: 2wk-before Evidence Pack · 1wk-before walkthrough · meeting frame · sign-off lock · after-meeting RAID track
- 7 anti-patterns + outcome signals
- Updated `_methods/README.md`: 8 → 9 methods

#### 4. Skill #11 wws-compliance-check
- New `.claude/skills/wws-compliance-check/SKILL.md`
- Thai gov legal-risk keyword scanner — 8 categories × ~32 keyword patterns
- Categories: Spec Ambiguity · Scope Open-endedness · Timeline · Payment/Penalty · Liability · Regulatory · IP/Data · Acceptance
- 3-pass workflow: regex surface · bound vs unbound context judgment · severity rating (High/Med/Low)
- Output report format + integration hooks (Phase 1.1.5 · Phase 2 entry · Phase 4 entry · Phase 5 closeout)
- Differs from `wws-tor-decode` (structured extraction) — this is keyword-level legal-risk surface scan
- Updated `.claude/commands/wws.md` router: 8 → 11 subcommands

### Acknowledged limitations (~8% cultural gap not framework-fixable)
- Political nuance · negotiation style · personal relationship with commissioner = experience-driven
- Framework can **structure** these activities (Stealth Discovery · Visitor Pattern) but cannot **replace** local PM experience
- Recommendation: Global PM ใหม่ ควร pair กับ local co-PM Thai 6 เดือนแรก

### Changed
- VERSION bumped 1.0.1 → 1.1.0
- `_methods/README.md` status: v0.3.4 → v1.1.0 · 8 → 9 methods
- `_shared/checklists/README.md` status: v0.3.0 → v1.1.0 · 6 → 7 checklists
- `GUIDEBOOK.md` Scope section: "8 Signature Methods" → "9 Signature Methods"
- `02-WWSFramework/README.md` history table: 5 new rows (Method #9 · skill #11 · checklist · GUIDEBOOK Exec Summary · v1.1.0 release)

### Research basis
- พรบ.การจัดซื้อจัดจ้างฯ 2560 มาตรา 100-105 (การบริหารสัญญา) · มาตรา 120-121 (ความรับผิด + การคุ้มครอง)
- ระเบียบกระทรวงการคลังฯ 2560 ข้อ 175-178 (acceptance committee procedure)
- มาตรา 157 ประมวลกฎหมายอาญา (เจ้าพนักงานปฏิบัติหน้าที่โดยมิชอบ)
- Practitioner observation across 10+ Thai gov engagements (pre-framework era · generic patterns)

---

## [1.0.1] — 2026-05-17 (LICENSE correction — remove third-party employer framing from Section 13)

### Source
User flagged that v0.6.3 LICENSE Section 13 introduced third-party employer references (with named entity) that **violated CB-17 scope-boundary** + Personal Command Center HARD RULES (CLAUDE.md §1 + §3). Framework = personal own IP per HARD RULES — no employer carve-out needed.

### Root cause
AI accepted "Risk #4 license conflict" framing from critic agent without first checking CLAUDE.md HARD RULES (CB-04 Source of Truth First violated). HARD RULES §3 explicitly lists "PMO-Template framework" + "PMO-Agent Framework concept" as own IP eligible for public content — there is no employer conflict to resolve.

### Changed — LICENSE Section 13 rewritten (v1.2 → v1.3)

- **Removed** Section 13.2 "Employer Carve-out" (and all named-entity references)
- **Removed** Section 13.3 "No Implicit Employer IP Claim" (employer-framed wording)
- **Removed** Section 13.4 "Adopter Use vs Owner's Employer Use" matrix (employer column)
- **Removed** Section 13.5 "Recommended Internal Documentation" (CEO acknowledgment step)
- **Kept** Section 13.1 simplified: clean personal-IP assertion under พ.ร.บ.ลิขสิทธิ์ 2537 มาตรา 6 + 8
- **Added** Section 13.2 "Scope of Ownership Assertion" — generic methodology only · excludes engagement-specific deliverables
- **Added** Section 13.3 "Recommended Adopter Practice" — adopter due-diligence only · no Owner-side employer action

### Patched CHANGELOG entries

- v0.6.3 entry — collapsed superseded Section 13 details into single line · added correction note
- v1.0.0 "Ready for" — "Post-Infinity team launch" → "Future personal team launch"
- Equivalent fix applied to ThaiGeneral-Sector LICENSE Section 12 (v1.1 → v1.2)

### Why this matters

- **CB-17 restored** — workspace = personal hub only · no third-party org names in framework artifacts
- **Public-ready** — LICENSE no longer contains references that would awkward-fit if framework goes public
- **AI safety** — author behavioral rules updated to prevent recurrence (private hub feedback memory)

### Verification
- `grep -i "infinity\|employer\|- LICENSE scrubbed of private/employer references
- LICENSE Section 13 self-coherent · still cross-refs §3 (Commercial) + §7 (No Warranty)
- VERSION bump v1.0.0 → v1.0.1 (LICENSE-only patch · no methodology change)

---

## [1.0.0] — 2026-05-17 (Production release · 3-archetype portability proven · `VERSION` file = single source of truth)

### 🎉 First production release

After 3 distinct field tests + 5 patch cycles + 47 framework patches, the
WWS Framework ThaiGov-Sector edition is production-ready.

### Portability matrix (3 archetypes validated)

| Field test | Archetype | Findings | Patches shipped |
|---|---|---|---|
| **FT#1** OMS DITP | B2B platform / custom build | 68 | 24 (v0.5.1+v0.5.2+v0.6.0+v0.6.1) |
| **FT#2** Smart Traffic IoT | Hardware + integration / multi-site | 21 | 10 (v0.7.0) |
| **FT#3** Cybersec Licensing | Pure software subscription / SaaS | ~12 | 4 (v0.8.0 below) |
| **Totals** | 3 distinct shapes | ~101 | **43 framework patches** |

### Diminishing-returns curve validates maturity

```
Findings per sub-task:  FT#1 (4.7) → FT#2 (1.9) → FT#3 (~1.5)
Wall-clock:             FT#1 (325 min) → FT#2 (180 min) → FT#3 (~90 min)
Friction events:        FT#1 (9) → FT#2 (0) → FT#3 (0)
```

### v0.8.0 patches included in v1.0.0 (4 patches · subscription archetype)

- **I-044** — `_methods/Hypercare-Gap-Analysis.md` Step 1.6 Subscription/SaaS 6-dim variant · adds renewal price cap dimension
- **I-045** — `2.1.7-Milestone-Linkage.md` Step 3.7 multi-year/6-งวด CPM variant · audit-cycle tail pattern
- **I-046** — Schema 09 `compliance_frequency` field (one-time / annual / quarterly / per-renewal / per-incident / continuous)
- **I-047** — `stakeholder-map.yaml.tmpl` adds `SH-TENANT-*` multi-tenant template (different from `SH-SITE-*` geographic)

### `VERSION` file introduced (per ONBOARDING.md `single source of truth`)

`02-WWSFramework/ThaiGov-Sector/VERSION` now contains the canonical version string. README · ONBOARDING · CHANGELOG all point here. Reduces version drift across docs.

### Validation

- 9/9 schemas parse
- 27/27 fixtures PASS `runner.py --validate`
- All v0.5.x→v0.8.0 patches active and working
- Zero regressions across 47-patch cycle

### Production readiness checklist

| Pre-condition | Status |
|---|---|
| Framework feature-complete | ✅ v0.5.0 |
| LICENSE finalized (Custom Commercial Source-Available) | ✅ v0.5.0 |
| LLM provider-agnostic + L1-L4 data residency | ✅ v0.5.0 + v0.6.0 |
| Sample fixtures (27 across 9 prompts · 3 tiers) | ✅ v0.5.0 + v0.6.4 |
| Rosetta Stone (PMBOK 7 + PRINCE2 cross-walk) | ✅ v0.4.1 |
| Governance pack (CONTRIBUTING + GOVERNANCE + CLA + COC) | ✅ v0.6.2 |
| Visualization (6 swimlanes + master flow) | ✅ v0.4.0 |
| 8 methods library | ✅ v0.3.4 |
| 113+ sub-tasks (Phase 5 now 18 incl. v0.7.1 gov-closure) | ✅ v0.7.1 |
| **3 distinct field tests validating portability** | ✅ FT#1 + FT#2 + FT#3 |

### Ready for

- Future personal team launch (clone repo · invite team · execute)
- Commercial license inquiry (LICENSE §3 · contact witchwasin@gmail.com)
- Open-source release (with separate license decision · pending)
- Pitch to gov agency directly
- Multi-project orchestration (2-3 concurrent gov projects)

### What v1.0.0 does NOT promise

- Real live-engagement walk-through (still synthetic + historical · no actual customer signed off)
- Legal completeness of LICENSE (author note · review with counsel before commercial reliance)
- Coverage of all Thai gov archetypes (3 tested · M&A integration / fintech / health-IT untested)

### Forward (post-v1.0.0)

- v1.0.x — patches surfaced during live engagement adoption
- v1.1.0 — additional archetype coverage if new field tests run
- v2.0.0 — major shift if Option C (deliverable generator) ships · or EN i18n / SaaS productization

---

## [0.7.1] — 2026-05-17 (R2 mitigation — Phase 5 gov-closure-pain-point sub-tasks · 3 added)

### Source
2nd critic sweep Risk #2 claimed "Phase 5 atrophy (4 sub-tasks vs Phase 1 24)". Verified: actual Phase 5 sub-task count = **15** (5.1.x = 8 · 5.2.x = 7). Critic miscounted by counting components not sub-tasks. Real ratio 1.6× hypertrophy not 6× — much less severe. But genuine gov-closure gaps still exist for penalty + retention + AMC.

### Added — 3 Phase 5 sub-tasks (gov-closure pain points)

- **5.1.9-Penalty-Negotiation.md** — handle ค่าปรับ disputes when missed milestones · พ.ร.บ.จัดซื้อ §102 + ระเบียบกระทรวงคลัง §162 · defense narratives + settlement protocol
- **5.2.7-Retention-Release-Tracking.md** — track เงินประกัน 5-10% release · ระเบียบกระทรวงคลัง §165 · 5-milestone calendar (T-30 / T-0 / T+30 / T+90) · escalation
- **5.2.9-Annual-Maintenance-Handoff.md** — warranty → AMC transition · scope matrix (Bronze/Silver/Gold) · pricing model · 7-artifact handoff package + joint shadow week

All 3 follow standard sub-task structure: What/When · Input · Output · Workflow · Quality Gate · AI Augmentation · Anti-patterns · Cross-References.

### Phase 5 inventory (post v0.7.1)

| Component | Sub-tasks |
|---|---|
| 5.1 Hypercare Gap Analysis | 9 (5.1.1 ~ 5.1.9) — was 8 + new 5.1.9 |
| 5.2 Lessons Learned & AI KB | 9 (5.2.1 ~ 5.2.9) — was 7 + new 5.2.7 + 5.2.9 |
| **Total Phase 5** | **18** sub-tasks (was 15) |

Critic Phase 1 vs Phase 5 ratio: Phase 1 (24) vs Phase 5 (18) = **1.33×** (was 1.6× pre-fix · was claimed 6×).

R2 reduced 🟡 High → 🟢 Acceptable (real gap closed · live field test still encouraged for Field Test #2).

---

## [0.7.0] — 2026-05-17 (Field Test #2 patches · 10 v0.7.x candidates · framework portability hardened across archetypes)

### Source
Field Test #2 (Smart Traffic IoT · Hardware + integration archetype) closed
on 2026-05-17. Phase 1 + Phase 2-5 planning preview produced 21 findings
(0F + 21L + 10I). All 10 improvement candidates shipped in this release.

Framework now validated against **2 distinct archetypes:**
- B2B platform (FT#1 OMS DITP)
- Hardware + integration (FT#2 Smart Traffic IoT)

→ Portability **CONFIRMED** · 12/14 v0.6.x patches active in FT#2 · 0 friction events.

### Patched (3 tracks · 10 patches)

**Track 1 — Conditional logic (4 patches)**

- **I-034** — Schema 05 adds `conditional-compliance` category + `condition_text` field
- **I-035** — Prompt 05 adds conditional pattern detection ("หาก/ถ้า ระบบ..." pattern)
- **I-037** — Schema 07 adds `activation_condition` field (default: "always") · surfaces conditional stakeholders like สกมช.
- **I-039** — Schema 09 adds `conditional_on` field for branching compliance logic

**Track 2 — Multi-agency clearance (2 patches)**

- **I-036** — 1.3.7 new Step 2.6 "Multi-agency clearance dependency map" with explicit YAML schema
- **I-042** — 4.2.8 new Step 0 "Multi-clearance sequential gate" (DGA → CREST → สกมช. dependency graph)

**Track 3 — Hardware/multi-site archetype variants (4 patches)**

- **I-038** — `stakeholder-map.yaml.tmpl` v1.1 adds site-coordinator template + conditional gatekeeper template
- **I-040** — 3.3.1 new Step 2.5 "Site sampling plan generator" (4-dim stratification + YAML output)
- **I-041** — 4.1.1 new Step 0 "Greenfield vs Migration mode" (bootstrap variant for hardware/IoT)
- **I-043** — `Hypercare-Gap-Analysis.md` Step 1.5 splits Dim 4 spare parts into 4a inventory + 4b replacement

### Validation
- 9/9 schemas parse · 27/27 fixtures PASS `runner.py --validate` (0 regressions)
- Schema 05 + 07 + 09 backward-compatible (new fields optional)

### Field Test #2 outcome (referenced)

| Metric | FT#1 | FT#2 | Delta |
|---|---|---|---|
| Findings density per sub-task | 4.7 | 1.9 | -60% (framework maturity) |
| Friction events | 9 | 0 | -100% |
| Wall-clock | 325 min | 180 min | -45% |
| AMB → Q conversion | 83% | 100% | improved |

→ Framework maturity validated · stable enough for team rollout

---

## [0.6.4] — 2026-05-17 (R3 mitigation — test coverage 3× · edge + adversarial fixtures)

### Source
2nd critic sweep flagged Risk #3 "Test coverage = 1 fixture/prompt → regression blind spot · 9 fixtures total · happy-path only". User chose to continue mitigation track. Note: critic's "expected files don't exist" claim was FALSE — 9 YAML expected files already existed (runner.py --validate confirmed 9/9 PASS). Real risk = low fixture coverage.

### Added — 18 new fixtures (9 edge + 9 adversarial)

**Fixture coverage 9 → 27 (3×)** · all schema-compliant · all CB-16 synthetic

Each prompt slot now has 3-tier fixtures:
- **fixture-01** (happy-path) — well-formed input, predictable output (existed)
- **fixture-02 (NEW · edge)** — realistic boundary cases:
  - 01-classify: 1 unlabeled annex doc · classifier confidence 45
  - 02-section: intro-only TOR draft (Phase 1 cannot proceed yet)
  - 03-bid-response: pure-TOR pre-bid (no bidder layer · marker count 0)
  - 04-requirement: narrative-only section (empty REQ array valid)
  - 05-ambiguity: well-spec'd requirements (empty ambiguity array valid)
  - 06-glossary: pure Thai prose (no acronyms)
  - 07-stakeholder: vendor-only mention (funding/operational missing — Phase 1.1 blocker)
  - 08-clarification: 1 minor informational ambiguity
  - 09-compliance: internal-only system (no PII · narrow regulatory surface)
- **fixture-03 (NEW · adversarial)** — stress tests:
  - 01-classify: filename prompt-injection attempt + near-duplicate TORs + garbled OCR
  - 02-section: duplicate section numbering + non-monotonic ('3.' twice · '2.5' out-of-sequence)
  - 03-bid-response: marker spam (every line acknowledgement) — false-positive signal
  - 04-requirement: run-on sentence packs 5 atomic REQ + internal contradiction
  - 05-ambiguity: 5 categories cascade (vague-quality, vague-quantity, contradiction, vague-scope, missing-criteria)
  - 06-glossary: acronym collision (DGA = 2 meanings) + fictitious acronyms (XYZQ · FOO-2024) — anti-fabrication tested
  - 07-stakeholder: hidden Tier-3 regulator (สกมช.) + ghost stakeholder (deferred decision)
  - 08-clarification: 5 blockers → triggers Phase 1.1.7 Step 0 escalation gate (v0.6.0 I-030)
  - 09-compliance: worst-case scope (6 regulations × PDPA + cyber + Cloud First + e-GP + กองทุน + ITA)

### Schema gap surfaced (side finding)

Adversarial 07-stakeholder fixture surfaced **schema gap**: schema models only `funding | operational | vendor` tiers but framework v0.6.x methodology mentions regulator stakeholders (สกมช., สตง., ITA assessor). Worked around by mapping regulator → `tier: operational` with `authority: oversight_only` + extensive notes. **Future v0.7.0 schema upgrade candidate** — add `regulator` as 4th tier.

### Verification
- `runner.py --smoke` PASS (27 fixtures · 27 expected · 9 schemas)
- `runner.py --validate` PASS 27/27 (all schema-compliant after fix iteration)
- Iteration captured 4 schema-fit issues (operational → non-functional · deferred-decision → missing-criteria · regulator/unknown tier → operational · ESC-prefix id → Q-prefix)

### Why this matters (R3 mitigation status)

| Aspect | Before | After |
|---|---|---|
| Fixture count | 9 | 27 (3×) |
| Edge case coverage | 0 | 9 |
| Adversarial coverage | 0 | 9 |
| Prompt injection test | none | 01-classify |
| Anti-fabrication test | none | 06-glossary |
| Escalation gate test | none | 08-clarification |
| Cross-regulation test | none | 09-compliance |

R3 reduced from 🟡 High to 🟢 Acceptable. Future work: add `runner.py --regression` mode (diff LLM output vs expected · not just schema) — deferred to v0.7.0+.

---

## [0.6.3] — 2026-05-17 (Risk #5 doc rot fix · LICENSE Section 13 superseded by v1.3)

### Source
Second critic sweep surfaced "Risk #4 license conflict" framing that introduced third-party employer references into LICENSE — **violated CB-17 scope-boundary** + Personal Command Center HARD RULES (Framework = personal own IP per CLAUDE.md §3 eligible topics).

### Original entries (superseded · see correction note below)
- LICENSE Section 13 added (v1.2) — **later rewritten in v0.6.5** to remove third-party employer framing
- LICENSE bumped v1.1 → v1.2

### Added — VERSION file (R5 mitigation · doc rot)
- `VERSION` file at edition root = single source of truth (currently `0.6.3`)
- `ONBOARDING.md` header now references VERSION file (lag-tolerant)
- "What's new" table updated through v0.6.2 (was stuck at v0.5.0)

### Correction note (added retroactively in v0.6.5)
The "Risk #4 license conflict" framing was based on a faulty critic premise that conflated this personal workspace with the author's employment context. Per CLAUDE.md HARD RULES §1 (CB-17 Scope Boundary) + §3 (Eligible Topics: PMO/PMO-Agent Framework = own IP), the Framework was always personal own IP — no employer carve-out was ever needed. v1.2 Section 13 introduced employer references that should not have been written. v0.6.5 LICENSE v1.3 rewrites Section 13 to remove all third-party references and reverts to clean personal-IP assertion.

---

## [0.6.2] — 2026-05-17 (Risk #5 mitigation — governance pack · bus-factor reduction track started)

### Source
Critic findings flagged Risk #5 "Bus factor = 1 · framework dies if maintainer stops" (High severity). User chose Option A — CONTRIBUTING + governance pack to reduce single-maintainer risk + onboard external contributors.

### Added — 4 governance docs (ThaiGov-Sector edition)

- `CONTRIBUTING.md` — 8-step workflow · DCO sign-off mandatory · scope-boundary self-check · PR template · ThaiGov-specific regulatory awareness section (พรบ.จัดซื้อ · PDPA · ITA · DGA Cloud First · ระเบียบ ครม. · พ.ร.บ.มั่นคงไซเบอร์)
- `GOVERNANCE.md` — BDFL model · 4-tier decision process (Trivial / Minor / Major / Constitutional) · Trusted Reviewer pool (planned v0.7.0+) · succession plan · open-source path strategic decision (post-v1.0.0)
- `CLA.md` — Hybrid: DCO 1.1 verbatim + Individual CLA template + Corporate CLA template · 50 LOC threshold for formal CLA · single-signature covers both editions
- `CODE_OF_CONDUCT.md` — Contributor Covenant 2.1 + framework-specific privacy clauses (CB-16 violations = severe · CB-17 cross-workspace courtesy)

### Linked
- README.md — added § Contributing section + structure block entry
- All 4 docs cross-link consistently

### Why this matters (Risk #5 mitigation)

- Single-maintainer risk acknowledged in GOVERNANCE.md § Succession Plan (3 levels: short absence / inability / no successor + frozen-archive state)
- Trusted Reviewer pathway documented (5+ merged PRs · or field-test partnership)
- Bus-factor reduction roadmap: v0.7.0 recruit 3+ reviewers · v0.8.0 tribal knowledge documentation · v1.0.0 OSS path decision
- DCO + hybrid CLA chosen (over heavy formal CLA) — proven pattern for low contribution friction (Linux / Docker convention)

### Sibling parity

Same 4 docs added to ThaiGeneral-Sector edition with adapted content (faster cadence · Outcome Officer role · competitive-disclosure caution). See [`../ThaiGeneral-Sector/CHANGELOG.md`](../ThaiGeneral-Sector/CHANGELOG.md).

### Planned

(see released sections below for v0.4.0 visualization layer)

**v0.4.1 — Productization base** 🟠 P1 (rule-as-code layer)
- Gap #2 — JSON schemas for 9 prompt outputs (`*.schema.json` per prompt)
- Gap #3 — Prompt eval harness: fixtures + expected output + regression test
- Gap #5 — Rosetta Stone: WWS phase ↔ PMBOK 7 process ↔ PRINCE2 stage cross-walk

**v1.0.0 — Field-tested 3+ TORs** (entry point for v0.3.4 Field Test reslotted here)
- Pre-condition: v0.4.0 + v0.4.1 done
- LICENSE finalized · multi-engagement maturity proven

### Deferred (no roadmap slot until trigger)
- **EN i18n** (Gap #6) — trigger: pitch foreign agency / open-source / global commercial
- **CLI tooling / SaaS** (Gap #7) — separate `WWS-Tools/` track post-v1.0.0; requires v0.4.0 schemas as pre-condition

---

## [0.6.0] — 2026-05-17 (Field Test #1 audit-push patches · 6 high-yield + data residency hardening)

### Source
Field Test #1 audit push (full lifecycle truncated audit · `Phase-Full-EXIT-SUMMARY.md`)
surfaced 10 v0.6.0 candidates. Ship 6 highest-yield (1 CRITICAL + 1 HIGH + 4 MEDIUM).
Remaining 4 deferred to v0.6.1 cleanup OR Field Test #2 driven.

### Patched (framework)

**I-028 CRITICAL — 1.1.2.5 → 3-way diff (TOR + Contract + Acceptance Plan)**
- `Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion/1.1.2.5-Deliverable-Reconciliation.md` v0.2.2 → v0.6.0
- Added Step 0 diff-mode determination (1-way / 2-way / 3-way per inventory)
- Step 1 expanded to extract Layer 2 (signed contract · HIDDEN AMENDMENT LAYER)
- Step 2 example expanded to 3-column diff with `total_duration_cross_check` block
- Step 3 source-of-truth matrix expanded per-dimension × 4 scenarios
- Closes most consequential v0.2.2 gap (per L-022 90-day hidden amendment caught)

**I-030 HIGH — Phase 1.1.7 mandatory escalation gate**
- `Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion/1.1.7-Clarification-QA-Drafting.md` v0.2.0 → v0.6.0
- New Step 0: blocker ambiguity inventory + escalation gate before drafting
- Gate logic: 0 blockers proceed · 1-3 must answer · 4-5 sponsor review · 6+ STOP
- Anti-pattern explicit prohibition: defer blocker as "interpret in MOM" (Field Test #1 UAT-006 root cause)

**I-027 — Mode-strategy revisit at Phase 2 + Phase 4 entry**
- `_shared/checklists/phase-2-exit.md` v1.0 → v1.1 — new "PHASE 2 ENTRY" section
- `_shared/checklists/phase-4-exit.md` v1.0 → v1.1 — new "PHASE 4 ENTRY" section
- Prevents F-009 recurrence (mode-strategy locked at Phase 1 only · too conservative)

**I-024 — Phase 2 CPM 3-source date alignment**
- `Phase-2-Master-Planning/2.1-Master-Schedule-CPM/2.1.7-Milestone-Linkage.md` Step 3 expanded
- Now 3-source verification: TOR vs Contract vs Acceptance Plan
- 4 v0.6.0 rules: ingest acceptance plan history · uniform-slip detector · hidden-amendment flag · 2-milestone-per-งวด template

**I-029 — Phase 4 UAT entry hard requirement (bundled with I-027 in phase-4-exit)**
- UAT entry refuses without quantitative pass criteria
- AMB-001-class blockers must be resolved (cross-ref I-030)
- Anti-pattern: enter UAT with `รายงาน Load Test` requirement but no thresholds (Field Test #1 UAT-001)

**I-031 + I-032 — Hypercare Gap method 2-tier run + SaaS variant**
- `_methods/Hypercare-Gap-Analysis.md` adds 2 sections
- 2-tier run procedure for fund-supported projects (per L-024)
- SaaS variant 5-dim template (replaces "spare parts" with "cloud hosting cost passthrough" per L-025)
- Captures DITP-sandwiched risk class · bid-pricing implication for software vendors

### Patched (eval harness — data residency hardening · v0.6.0 bundle)

Auto-applied by hook (response to L-018 cross-border concern surfaced in field test):

**Data residency 4-layer compliance (L1-L4):**
- **L1** — `providers/base.py` declares `DATA_RESIDENCY` + `CROSS_BORDER` attributes (default safe: UNKNOWN + True)
- **L2** — each provider declares: ollama=`LOCAL/False` · anthropic+openai=`US/True` with prominent warnings
- **L3** — `runner.py` reads `acknowledge_cross_border_risk` + `data_classification_max_tier` from config · blocks tier ≥ 2 to cloud without explicit ack
- **L4** — `config.yaml.example` defaults to `ollama` (in-country · zero off-shore risk) · all 9 sample fixtures auto-tagged `_meta.data_classification: tier-1` (synthetic data)

**Documentation:**
- `_shared/eval/README.md` v0.5.2 → v0.6.0 with prominent Data Residency Warning section
- Cites DGA Cloud First Classification · PDPA §28-29 §41 · ระเบียบ ครม. · พ.ร.บ.ไซเบอร์ 2562
- Adopter Responsibility Statement explicit · ADR-NNNN-llm-provider-choice template referenced

### Deferred to v0.6.1+ (4 candidates)
- I-014 auto-generate bid-response-layer.yaml script (separate WWS-Tools track)
- I-025 CPM uniform-slip detector formalization (partial in I-024 Step 3)
- I-026 CPM two-milestone-per-งวด template (mentioned in I-024 rule 4 only)
- I-033 Phase 1.3 auto-flag missing training refresh

### Validation
- All 9 schemas still parse · all 9 expected fixtures still PASS `runner.py --validate`
- Schemas backward-compatible · `_meta` additions don't break schema (additionalProperties: true where set)
- Framework version bump v0.5.2 → v0.6.0

### Field Test #1 cycle COMPLETE
After v0.6.0 ship: **all v0.6.x candidates from Field Test #1 audit push are either shipped (6) or formally deferred (4)**. Framework v0.6.0 = full closure of Field Test #1 continuous-learning loop. NEXT = Field Test #2 (new archetype OR live execution mode).

---

## [0.5.2] — 2026-05-17 (Field Test #1 cleanup batch — 5 remaining v0.5.x candidates · I-014 deferred to v0.6.0 tooling)

### Patched

**I-015 — PenTest verifies vendor-introduced security commitments**
- `Phase-4-UAT-GoLive/4.2-Security-PenTest-SignOff/4.2.2-PenTest-Scoping.md` — new Step 2.5
- Pulls `bid-response-layer.yaml` bidder commitments (phase-4-uat scope) into PenTest in-scope list
- 6 commitment patterns + verification approach table (TDE · ISO 27001 · K8s · EDR · OAuth2/JWT · encryption-at-rest/in-transit)
- Couples Visitor-Pattern QA Sampling persona with concrete checklist items

**I-017 — Formal "ตามที่[หน่วยงาน]กำหนด" deferred-decision detector**
- `Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion/1.1.4-Ambiguity-Detection.md` — new Step 3.5
- grep-based structural scan + 6-dimension scope-impact classifier
- Pareto rule: top 5 by impact → clarification queue · remaining log only
- Promotes v0.5.1 partial CoT (in prompt 05) to full procedural step

**I-018 — Prompt 06 english-tech-term one-entry rule**
- `_shared/prompts/06-glossary-extraction.md` v1.0 → v1.1
- Explicit rule: English-only tech terms in Thai prose = ONE glossary entry (term_thai="")
- Examples: OAuth2 + JWT + Kubernetes + TDE + Microservices
- Anti-pattern flagged: splitting "Kubernetes" + "K8s" into 2 entries

**I-021 — Prompt 08 separate question_text vs rationale**
- `_shared/prompts/08-clarification-drafting.md` v1.0 → v1.1
- TWO distinct field groups: PUBLIC (submitted verbatim) vs INTERNAL ONLY (private)
- Schema 08 already supported both — prompt now explicitly instructs to keep separated
- Anti-pattern: internal language leaking into question_text

**I-022 — Schema 09 sub_tasks_affected field**
- `_shared/prompts/schemas/09-compliance-check.schema.json`
- Added `sub_tasks_affected[]` (e.g., ["2.2.3", "4.2.3"]) on top of existing `phase_affected[]`
- More precise compliance-to-sub-task linkage
- Backward-compatible (optional field)

**I-023 — Schema 09 coverage_estimate + coverage_notes fields**
- `_shared/prompts/schemas/09-compliance-check.schema.json`
- Added `coverage_estimate: "70%"` + `coverage_notes` (free text)
- Helps audit trail distinguish "partial scan" vs "full check"
- Surfaces L-018 (historical-mode partial scan is not failure)

### Deferred to v0.6.0+
- **I-014** — Auto-generate `bid-response-layer.yaml` via script
- Needs more thought — should be part of tooling track (CLI / SaaS post-v1.0.0)
- Manual procedure still serves single-PM workflow well enough

### Validation
- All 9 schemas still parse · all 9 fixtures still PASS `runner.py --validate`
- Backward compatible: schema 09 new fields are optional · schema 07 v1.1 default-false flag
- Framework version bump v0.5.1 → v0.5.2

### Field Test #1 closeout — fully landed
After v0.5.2 ship: all 9 v0.5.1 candidates from Field Test #1 are either
shipped (8 across v0.5.1+v0.5.2) or formally deferred to v0.6.0+ (1 tooling).
Continuous-learning loop COMPLETE for Field Test #1 cycle.

---

## [0.5.1] — 2026-05-17 (field-test-driven patches · 4 high-yield improvements from Field Test #1)

### Source
Field Test #1 closeout (`My_project/00-Project-test/Phase-1-EXIT-SUMMARY-v2.md`)
identified 9 v0.5.1 candidates. Ship 4 highest-yield first; remaining 5 deferred
to v0.5.2 cleanup batch.

### Patched

**I-013 — Schedule-revision detection in 1.1.2.5**
- `Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion/1.1.2.5-Deliverable-Reconciliation.md`
- New **Step 1.5** — detect "(กำหนดเดิม) vs (กำหนดใหม)" annotations + acceptance
  plan version (draft.5+) + computed slip patterns
- 4 detection patterns + severity rules + action playbook
- Origin: Field Test #1 D004 acceptance plan v7 showed ~4-month slip in งวด 3+4

**I-016 — Prompt 05 auto-probe pass criteria**
- `_shared/prompts/05-ambiguity-detection.md` v1.0 → v1.1
- Added CoT Step 5: keyword-trigger scan for รายงาน / ทดสอบ / รับประกัน / ค่าปรับ /
  ฝึกอบรม / เข้ารหัสข้อมูล → ALWAYS verify quantitative pass criteria → flag as
  missing_threshold ≥ major
- Pattern hit 25%+ of ambiguities in Field Test #1 (3 of 12 AMBs)
- Also added Step 6 for "ตามที่[หน่วยงาน]กำหนด" circular-reference scan (per I-017)

**I-019 — Schema 07 external_api_dependency field**
- `_shared/prompts/schemas/07-stakeholder-extraction.schema.json`
- Added `external_api_dependency: boolean` (default false)
- True when stakeholder is vendor-tier BUT vendor has no direct authority
  (marketplace operators, payment gateways, public registries, DOPA ThaID,
   BoT eKYC, NDID)
- Surfaces L-016 risk class — "vendor-mediated-but-not-vendor-controlled"
- `_shared/prompts/07-stakeholder-extraction.md` v1.0 → v1.1 with corresponding
  field instruction

**I-020 — Mandatory สตง. default stakeholder template**
- NEW `_shared/templates/stakeholder-map.yaml.tmpl` (first stakeholder template)
- Pre-populated SH-AUDIT-001 (สตง.) latent auditor as mandatory default entry
- 1.1.6 sub-task gets new **Step −1** — initialize from template with defaults
- Prevents Phase 5 PIR audit surprise · framework discipline auto-generates
  evidence

### Deferred to v0.5.2 (5 candidates)
- I-014 auto-generate bid-response-layer.yaml script (v0.6.0 tooling)
- I-015 PenTest checklist verify vendor-introduced security claims
- I-017 "ตามที่กรมกำหนด" structural detection (partially done in I-016 CoT)
- I-018 Prompt 06 english-tech-term + Thai-context one-entry rule
- I-021 Schema 08 explicit rationale field separation
- I-022 Schema 09 sub_tasks_affected (vs phase_affected)
- I-023 Schema 09 coverage_estimate field

### Validation
- All 9 schemas still parse (`json.load` smoke pass)
- Schema 07 v1.1 backward-compatible (new field is optional with default)
- Framework version bump v0.5.0 → v0.5.1

---

## [0.5.0] — 2026-05-17 (polish-complete · LICENSE finalized · LLM integration · sample fixtures · glossary refreshed)

### Added — LICENSE.md finalized

- Replaced "TBD placeholder" with **Custom Commercial Source-Available License** (Copyright © 2026 Witchwasin · All Rights Reserved)
- 11 sections: definitions · personal use grant · commercial requires separate license · prohibited acts · attribution · no warranty · liability limit · termination · governing law (Thailand) · entire agreement · severability
- Patterns drawn from BUSL · PolyForm Noncommercial · Elastic License 2.0 — adapted to Thai law and personal IP
- Author's note flags need for legal counsel review before commercial reliance
- Updated `README.md` license reference (removed "(TBD)")

### Added — Eval harness LLM integration (`_shared/eval/`)

**Provider-agnostic design (3 built-in adapters):**
- `providers/anthropic_provider.py` — Claude (default `claude-opus-4-7`)
- `providers/openai_provider.py` — GPT (default `gpt-4o`, supports custom `base_url` for LiteLLM proxy)
- `providers/ollama_provider.py` — local LLM (default `llama3.1:8b`, no API key needed)
- `providers/base.py` — abstract `LLMProvider` class (subclass + register to add new providers)
- `providers/__init__.py` — registry + `get_provider()` factory
- `config.yaml.example` — config template (provider + model + API key + temperature)
- `config.yaml` — gitignored (per `.gitignore` v0.5.0 update)

**Runner.py modes expanded:**
- `--smoke` (existing) — schema + fixture structure check
- `--validate` (new) — validate expected outputs vs schemas (no LLM call)
- `--prompt X --fixture Y` (new) — real LLM run via configured provider
- `--all` (new) — run every fixture against its prompt
- `--list-providers` (new) — show available providers

### Added — 9 sample fixtures + 9 expected outputs

All synthetic — no engagement names per `feedback_test-data-strict-privacy`:
- `01-classify/fixture-01` — 3 documents (TOR + acceptance plan + scanned signed-contract)
- `02-section/fixture-01` — 5 sections (S01/S02/S04/S05/S11 taxonomies)
- `03-bid-response/fixture-01` — 3-layer pattern + 12 acknowledgement markers + 2 bidder commitments
- `04-requirement/fixture-01` — 4 requirements (performance + integration + security ×2)
- `05-ambiguity/fixture-01` — 2 cases (vague-quality + contradiction)
- `06-glossary/fixture-01` — 4 terms (DOPA + ThaID + ETDA + สกมช.)
- `07-stakeholder/fixture-01` — 3 stakeholders (funding-tier + operational + vendor)
- `08-clarification/fixture-01` — 1 blocker question (concurrent user contradiction)
- `09-compliance/fixture-01` — 3 items (PDPA + e-GP + ระเบียบ กองทุน)

All 9 expected outputs **pass `--validate`** (schema-compliant).

### Updated — GLOSSARY.md (3 new sections)

- **Framework-Specific:** WWS Framework brand · Rosetta Stone · Scope-Boundary Lock · Adoption Sequence · Engagement Archetype
- **Methods Library (`_methods/`):** all 8 methods documented
- **AI Augmentation Vocab:** JSON Schema · Eval Harness · Provider Adapter · Fixture · Golden Output · Smoke Test · Bid-Response 3-Layer · 2-Tier Stakeholder · Intake × Execution Mode Matrix

### Status promotion

- ThaiGov-Sector v0.4.1 (feature-complete) → **v0.5.0 (polish-complete)**
- Remaining for v1.0.0: field-tested with 3+ TORs (no other gaps)
- LLM integration in CI deferred to v0.6.0 (when CI infrastructure is set up)

---

## [0.4.1] — 2026-05-17 (productization base — schemas + eval harness + Rosetta Stone)

### Added — `_shared/prompts/schemas/` (10 files)

JSON Schema (Draft 2020-12) per prompt output:
- `01-classify-documents.schema.json` — inventory.yaml documents[] · 13-type taxonomy enum
- `02-section-extraction.schema.json` — sections.yaml · S01-S20 + S99-* taxonomy
- `03-bid-response-layer-detection.schema.json` — 3-layer model output
- `04-requirement-tokenization.schema.json` — RTM.yaml requirements[]
- `05-ambiguity-detection.schema.json` — ambiguity records for clarification queue
- `06-glossary-extraction.schema.json` — Thai-EN term mapping
- `07-stakeholder-extraction.schema.json` — 2-tier stakeholder map (SH-FT-* funding tier)
- `08-clarification-drafting.schema.json` — formal Q-and-A queue (Q-YYYYMMDD-### IDs)
- `09-compliance-check.schema.json` — Thai gov regulatory scan (PDPA / ITA / e-GP / etc.)
- `README.md` — schema index + validation guide

All 9 schemas pass `python3 -c "json.load(open(f))"` syntax check.

### Added — `_shared/eval/` (eval harness scaffold)

- `runner.py` — Python runner (smoke mode validates schemas + fixture structure)
- `README.md` — usage guide + anti-fabrication discipline + roadmap
- `results.md` — rolling log per run
- `fixtures/.gitkeep` · `expected/.gitkeep` — directory structure for v0.4.2+ sample fixtures

Smoke test passes: `python3 runner.py --smoke` → 9 schemas loaded, JSON Schema Draft 2020-12 valid.

Roadmap:
- v0.4.1 (this) — scaffold + smoke test + schemas
- v0.4.2 — sample fixtures (synthetic data per prompt)
- v0.5.0 — Anthropic API integration + full eval mode
- v0.6.0 — CI integration

### Added — `Rosetta-Stone.md` (new root file)

WWS Framework ↔ PMBOK 7 ↔ PRINCE2 cross-walk:
- Phase-level mapping (5 WWS phases ↔ PMBOK Performance Domains + Process Groups ↔ PRINCE2 Stages + Themes)
- Component-level mapping (13 WWS components)
- Methods cross-walk (8 WWS methods ↔ PMBOK Tools and Techniques ↔ PRINCE2 Themes)
- Where WWS adds value beyond international standards (Thai gov regulatory grounding · AI augmentation · 2-tier governance · bid-response 3-layer)

### Anti-fabrication discipline
- All schemas use synthetic-only fixture format (memory `feedback_test-data-strict-privacy`)
- Rosetta Stone cites Research/ source files, not engagement details
- Scope-boundary compliance maintained — no engagement names in schemas, eval, or Rosetta

---

## [0.4.0] — 2026-05-17 (visualization layer — 6 swimlanes + master flow)

### Added — `_shared/diagrams/` (new folder, 7 files)

- `master-flow.puml` — 5-phase master flow with adoption sequence 1→5→2→4→3 · all 5 personas shown
- `phase-1-swimlane.puml` — Pre-Project & TOR Decoding (Curious Learner persona)
- `phase-2-swimlane.puml` — Master Planning (Co-Designer persona)
- `phase-3-swimlane.puml` — Execution & Unblocking (QA Sampling Visitor persona)
- `phase-4-swimlane.puml` — UAT & Go-Live (User Proxy Visitor persona)
- `phase-5-swimlane.puml` — Closure & Hypercare (Coach persona)
- `README.md` — diagram index + render instructions + verification commands

### Method touchpoints visualized

Each diagram shows where the 8 `_methods/` apply:
- **Visitor-Pattern** (meta) → persona declared at every phase entry · transition at milestone
- **Walkthrough-Approval** → Phase 3 (primary home) · Phase 4 (UAT variant) · Phase 5 (hypercare exit)
- **Time-Box-Method** → Phase 2 (workshop) · Phase 3 (ceremony enforcement)
- **Black-Box-Initiative** → Phase 3 (operating culture)
- **Stealth-Discovery** → Phase 1 (covert intel)
- **Undercover-Audit** → Phase 1 (req validation) · Phase 3 (3.3 HW audit primary) · Phase 4 (UAT readiness)
- **50-Reports-Method** → Phase 1 (scope reality check) · Phase 2 (scope trade-off)
- **Hypercare-Gap-Analysis** → Phase 1 (pre-sign review) · Phase 5 (primary home, 5-dim coverage)

### Compliance — `swimlane` skill 11 rules

All 6 .puml files pass the 11 mandatory rules:
- Rule 1-7 (Lark Docs rendering): FLAT CODE · no ampersand · `start` keyword · single-line action · elseif labels · no legend · ASCII only
- Rule 8-11 (Layout quality): skinparam block · single `stop` at end · max 2 elseif per chain · text width ≤ 35 chars

Verification command in `_shared/diagrams/README.md`.

### Updated
- 5 Phase READMEs (`Phase-{1-5}-*/README.md`) — embedded pointer to corresponding swimlane

### Roadmap renumbering
- v0.4.0 = visualization (this) — was v0.4.2
- v0.4.1 = productization base (was v0.4.0) · next pickup

---

## [0.3.4] — 2026-05-17 (bonus methods · `_methods/` library 5 → 8)

### Added — 3 bonus methods in `_methods/`

- **`Time-Box-Method.md`** — Force-decision via fixed-duration constraint
  - Source: `Research/Agile-Reference.md` §7.9 (Scrum theory: Sprint Planning 2h, Daily 15min, Review 1h, Retro 45min) + practitioner pattern from B2B ERP turnaround
  - Pair with: Walkthrough Approval (90-min enforcement) · Black Box (Rule 1)
  - Anti-pattern: "ขอเวลาอีก 5 นาที" pattern detection
- **`Hypercare-Gap-Analysis.md`** — Coverage gap detection (5-dim template)
  - Lifted from Phase 5.1 component → cross-phase method
  - 5 dimensions: duration · response time SLA · on-site visits · spare parts · training refresh
  - Pair with: Phase 1 compliance check (pre-sign review) · Phase 5 warranty period
  - Anti-pattern: read only customer-side contract, miss vendor-side gap
- **`Black-Box-Initiative.md`** — Operating culture (eliminate single-owner bottleneck)
  - Source: Practitioner pattern (Memoir Case 2) + Walkthrough Approval cadence rules (already cross-referenced)
  - 3 rules: time-box review · PO/PM takes ambiguous task · sync-only sessions
  - Pair with: Walkthrough (event) · Time Box (enforcement) · Visitor Pattern (cross-phase posture)
  - Lesson: "Bottleneck = waiting-for-one-person, ไม่ใช่ effort shortage"

### Updated
- `_methods/README.md` — categorized 8 methods into 3 groups (Meta · Operating cadence · Tactical) + roadmap revised
- Scope-boundary compliance maintained (no engagement names · archetype descriptors only)

### Roadmap renumbering (strategy shift)
- v0.3.4 = bonus methods (this) — was originally "Field test #2"
- v0.4.0 = visualization layer (was v0.4.2)
- v0.4.1 = productization base (was v0.4.0)
- v1.0.0 = field test entry point (Field Test #2 reslotted here)
- Rationale: คุณอาร์ม chose "build to feature-complete first, field test as v1.0.0 gate"

---

## [0.3.3] — 2026-05-16 (`_methods/` restoration — regression fix · 5th meta-method authored)

### Added
- **`_methods/` folder restored** (removed in v0.3.0 over-correction during scope-boundary cleanup)
- 5 generic methodology files + README:
  - `Visitor-Pattern.md` — **meta-method** · persona/posture rotation across 5 phases (NEW · authored fresh, not in deleted v0.2.x)
  - `Stealth-Discovery.md` — political-savvy investigation pattern (Phase 1)
  - `Undercover-Audit.md` — hands-on integrity check (Phase 1/3/4)
  - `50-Reports-Method.md` — data-driven volume pattern (Phase 1-2)
  - `Walkthrough-Approval.md` — formal approval cadence (Phase 3-4)
  - `README.md` — library overview + scope-boundary compliance rules
- Each method: tagline · when-to-use · why-it-works · step-by-step · anti-patterns · outcome signal · cross-refs · evidence ref pointer

### Visitor Pattern (meta-method) — design notes
- Persona × Phase mapping: Curious Learner (P1) → Co-Designer (P2) → QA Sampling Visitor (P3) → User Proxy (P4) → Coach (P5)
- Wraps the other 4 methods: Stealth Discovery uses Curious Learner · Undercover Audit uses QA Sampling · Walkthrough uses Facilitator
- Transition rule: persona switch must happen at milestone boundary + must be explicit (declared in MOM/kickoff)
- Anti-incongruence check: tactic must match current persona — incongruent pairing predicts failure

### Scope-Boundary Compliance
- All engagement names stripped (5 customer/partner names redacted — see private portfolio for mapping)
- Replaced with engagement **archetype** descriptors (B2B manufacturing ERP turnaround / national EV fleet rollout)
- Outcome numbers preserved (e.g., ~100 mandays saved, ~200-300 unit audit, 2-month cycle reduction) — abstracted from engagement context
- Evidence ref pointers route to owner workspace `01-Portfolio/Case-Studies/` (private — not part of framework distribution)

### Rationale
- Methods = framework IP differentiator (per `project_signature-stories` memory)
- v0.3.0 deletion was over-correction · v0.3.1 scope-boundary intent was to remove engagement names · not to remove methodology procedures
- Restored library satisfies both: methodology content present **AND** no engagement leak
- 5th method (Visitor Pattern) ties together tactics that previously stood independent → coherent framework story

### Files
- `_methods/Visitor-Pattern.md` (new — meta-method)
- `_methods/Stealth-Discovery.md` (new)
- `_methods/Undercover-Audit.md` (new, renamed from `Visitor-Undercover-Audit.md`)
- `_methods/50-Reports-Method.md` (new)
- `_methods/Walkthrough-Approval.md` (new)
- `_methods/README.md` (new)

---

## [0.3.2] — 2026-05-16 (folder rename for clearer Thai scope)

### Changed
- Folder rename: `02-WWSFramework/Public-Sector/` → `02-WWSFramework/ThaiGov-Sector/`
- Sibling rename: `02-WWSFramework/Private-Sector/` → `02-WWSFramework/ThaiGeneral-Sector/`
- All cross-references updated (workspace `CLAUDE.md` · `02-WWSFramework/README.md` · Research/* · My_project/* · sibling edition refs)

### Rationale
"Public-Sector" / "Private-Sector" are international concepts. This edition is Thai-specific (พรบ.การจัดซื้อจัดจ้าง 2560 · e-GP · ป.ป.ช. · งวดงาน · พรบ.คอมฯ 2550). Renaming makes scope explicit + prevents misuse on non-Thai gov engagements.

### Note
Brand name "ThaiGov-Sector" supersedes "Public-Sector" — historical CHANGELOG entries below retain original wording for traceability.

---

## [0.3.1] — 2026-05-16 (clean-pass: scope boundary lock)

### Removed
- Engagement-name mentions (4 customer/partner names redacted) removed from framework body

### Changed
- `<engagement>/05-Logs/` path placeholder → `<engagement>/logs/` (generic)

### Rationale
Framework scope locked to `02-WWSFramework/` only · self-contained · no cross-folder leakage to portfolio/personal-workspace · sub-task .md files retain methodology content (walkthrough, audit, etc.) as generic procedure without engagement-specific anecdotes

---

## [0.3.0] — 2026-05-16 (shared library populated)

### Added — `_shared/` fully populated

**`_shared/prompts/` (9 prompts):**
- `01-classify-documents.md` (1.1.1) · `02-section-extraction.md` (1.1.2)
- `03-bid-response-layer-detection.md` (1.1.2 Step 2.5 — v0.2.2 finding)
- `04-requirement-tokenization.md` (1.1.3) · `05-ambiguity-detection.md` (1.1.4)
- `06-glossary-extraction.md` (1.1.5) · `07-stakeholder-extraction.md` (1.1.6)
- `08-clarification-drafting.md` (1.1.7) · `09-compliance-check.md` (1.3)

**`_shared/checklists/` (6 checklists):**
- `phase-1-exit.md` (mode-aware: live+bid / live+audit / historical+audit / historical+learning)
- `phase-2-exit.md` · `phase-3-exit.md` (with bidder commitments verification) · `phase-4-exit.md` (with final audit) · `phase-5-exit.md`
- `sub-task-verification.md` (universal 4-gate quality check)

### Status
- F-001 (open since Sprint 2) — **resolved** ✅
- `_shared/` v0.2 backlog fully cleared

---

## [0.2.3] — 2026-05-16 (template library)

### Added — `_shared/templates/` populated (8 templates) + scripts (1)

**Templates:**
- `inventory.yaml.tmpl` (1.1.1) · `sections.yaml.tmpl` (1.1.2) · `deliverable-diff.yaml.tmpl` (1.1.2.5)
- `RTM.yaml.tmpl` (1.2) · `RAID-log.md.tmpl` · `MOM.md.tmpl` · `status-report.md.tmpl` · `decision-log.md.tmpl` · `clarification-queue.md.tmpl`

**Scripts:**
- `generate-section-md.sh` — implements 1.1.2 Step 4 spec (resolves field-test F-007)

### Field-test backlog resolved
- I-005 (inventory schema starter) ✅
- I-010 (section MD generator) ✅

---

## [0.2.2] — 2026-05-16 (field-test driven upgrade)

> **Source:** WWS v0.2.1 first field test at `My_project/00-Project-test/` (OMS DITP archive, 4 docs / 460 pages). 7 Friction + 8 Learnings + 13 Improvement candidates surfaced. Applied 8 v0.2.2-priority improvements below.

### Added

**`Phase-1-Pre-Project-TOR-Decoding/README.md`:**
- 🆕 Intake Mode × Execution Mode matrix (I-012, from L-008) — 4 valid run profiles: `live+bid` (default), `live+audit`, `historical+audit`, `historical+learning`
- 🆕 Mode declaration mandatory at Phase 1 entry (top-level field in `inventory.yaml`)
- 🆕 Per-mode Phase Exit Criteria (different exit conditions per run profile)

**`1.1.1-RAW-Intake.md`:**
- 🆕 Prerequisites section (poppler, ocrmypdf, tesseract-lang, pandoc)
- 🆕 Step 0 — Mode declaration (5 min)
- 🆕 Step 5.5 — OCR Fallback for scanned PDFs (15-30 min) with `ocrmypdf --skip-text -l tha+eng` (I-004, from L-006 + F-002)
- 🆕 Taxonomy extended with `bid-response-document`, `annex-inline`, `signed-contract` (subtypes: `grant-agreement` / `service-contract`), `acceptance-plan`, `progress-report` (I-001, I-002)
- 🆕 `inventory.yaml` schema v2: `filename_original` + `filename_canonical` (decoupled disk vs logical naming — I-003); `text_layer`, `ocr_status`, `embedded_annexes` fields; mode declaration block

**`1.1.2-Section-Extraction.md`:**
- 🆕 Taxonomy extended S01 → S20 (+ `S99-<DESC>` fallback) — added S12 responsible-agency, S13 bid-submission, S14 infosec, S15 confidentiality, S16 ip-ownership, S17 reservations, S18 amendment, S19 cross-ref, S20 other (I-009, from F-006)
- 🆕 Step 2.5 — Bid-Response Layer Detection (15 min) — 3-layer model: `tor-clause` / `bidder-acknowledgement` / `bidder-response` with `บริษัทฯ\s+รับทราบ` marker regex (I-006, from L-004)
- 🆕 `bidder_commitments_extracted` field in sections.yaml → unlocks Phase 4-5 audit-trail use case
- Thai numeral pattern added to heading detection (`๑.`, `๒.`)

**`1.1.2.5-Deliverable-Reconciliation.md`** (new sub-task):
- 🆕 Cross-document deliverable diff (TOR ↔ Acceptance Plan ↔ Signed Contract) — I-011, from L-007
- Source-of-truth decision matrix (5 scenarios → declared authority for schedule / payment / scope)
- Severity classification (Blocker / Major / Minor / Informational) + escalation path
- Outputs: `deliverable-diff.yaml` + `deliverable-reconciliation.md`

**`1.1.6-Stakeholder-Map.md`:**
- 🆕 Step 0 — Detect funding-tier stakeholders (15 min) — 3-tier model (funding / operational / vendor) — I-008, from L-005
- 🆕 `SH-FT-*` prefix for funding-tier · `tier` + `authority` (`oversight_only` / `direct_management`) fields
- 🆕 Anti-pattern: "Ignore funding tier when project uses กองทุน"
- Compliance hook: funding-tier มี ระเบียบ เพิ่มเติม ที่ Phase 1.3 ต้อง check

### Status promoted
- 1.1.1, 1.1.2, 1.1.6 sub-tasks: v0.2.0 → v0.2.2
- 1.1.2.5 sub-task: new (v0.2.2)
- Phase 1 README: v0.2.0 → v0.2.2 (mode matrix)
- Component count: 13 (unchanged) · Sub-task count: 112 → 113 (+1.1.2.5)

### Field-test evidence (validates v0.2.2 changes)

| Improvement | Source learning | Evidence file |
|---|---|---|
| I-012 (mode matrix) | L-008 historical-mode natural exit | `My_project/00-Project-test/Phase-1-EXIT-SUMMARY.md` |
| I-006 (bid-response layers) | L-004 bid-response document pattern | `Phase-1-outputs/01-extracted/sections.yaml` |
| I-004 (OCR fallback) | L-006 OCR Thai contracts · F-002 | `Phase-1-outputs/00-RAW/working/D002,D003.txt` |
| I-009 (taxonomy S20) | F-006 35% sections missing code | `sections.yaml` `S99-*` improvisations |
| I-001 (contract subtypes) | L-005 2-tier governance · F-004 | `inventory.yaml` D002/D003 entries |
| I-002 (annex-inline) | L-001 inline annex pattern · F-005 | `sections.yaml` `embedded_annexes` |
| I-011 (1.1.2.5 new) | L-007 deliverable discrepancy | `section-map.md` (D001 §9 4 งวด vs D004 3 งวด) |
| I-008 (2-tier stakeholder) | L-005 funding tier oversight | `sections.yaml` D002 (grant) + D003 (service) |

### Deferred to v0.2.3+
- I-005 (inventory schema starter) → `_shared/templates/`
- I-007 (post-OCR LLM normalize pass) → v0.3.0
- I-010 (section MD generator script) → `_shared/scripts/`

---

## [0.2.0] — 2026-05-16 (sub-task deep-dive)

### Added — All 5 phases deep-dived to sub-task level

**112 sub-task files across 13 components · ~27,600 lines · adoption sequence 1 → 5 → 2 → 4 → 3**

Each sub-task file follows the reference template established in `1.1.1-RAW-Intake.md`:
- Mission · metadata · What & When · Inputs/Outputs tables
- 5-8 Step-by-Step procedures with time estimates + concrete snippets (YAML/code)
- AI Prompt Template (where AI augmentation applies — Few-shot + CoT + format constraint)
- Verification Checklist · Anti-patterns (5+ with Why)
- Exit Criteria · Cross-References (Prev/Next, Method, Research, Compliance) · Metrics

**Per-phase breakdown:**

| Phase | Components | Sub-tasks | AI Augmentation |
|---|---|---|---|
| Phase 1 — Pre-Project & TOR Decoding | 3 (TOR Ingestion, RTM, Compliance) | 24 | 🤖🤖🤖 Highest |
| Phase 2 — Master Planning | 3 (CPM, FSD/SOW, Resource Plan) | 24 | 🤖🤖 High |
| Phase 3 — Execution & Unblocking | 3 (Parallel Dev, Walkthrough, HW Audit) | 24 | 👤 Human-led |
| Phase 4 — UAT & Go-Live Readiness | 3 (Data Migration, PenTest, UAT) | 24 | 🔀 Mixed |
| Phase 5 — Closure & Hypercare | 2 (Hypercare, Lessons KB) | 16 | 🤖🤖 High (RAG) |

**Thai gov context grounded throughout:**
- พรบ.การจัดซื้อจัดจ้าง 2560 + e-GP workflow (Phase 1.3, 4.x sign-offs)
- PDPA 2562 (cross-cutting — Phase 1.3.4, 4.1.3, 4.3.3)
- ITA framework + ป.ป.ช. (Phase 1.3.5)
- พรบ.คอมฯ 2550 + ไซเบอร์ 2562 + สกมช. (Phase 4.2)
- งวดงาน + payment trigger (Phase 2.1.7, 2.2.6)
- สารบรรณ 2526 + MOM as official record (Phase 3.2)
- DGA / ETDA / ThaiCERT / สตง. references

**Concrete technical anchors:**
- CPM: 7-activity worked example with ES/EF/LS/LF/TF + PERT (2.1.6)
- RAG: pgvector + BGE-M3 (1024 dim, Thai-friendly) + LlamaIndex + LangGraph + hybrid BM25/vector search (5.2.6)
- Integration: DOPA ThaID OAuth2 + BoT eKYC + DGA Linkage (2.2.4)
- Security: OWASP Top 10 2021 + NIST SP 800-115 + CVSS v3.1 (4.2.x)

### Status promoted
- Phase 1-5 component READMEs: v0.1 Skeleton → v0.2.0 Sub-tasks detailed
- ThaiGov-Sector README: v0.1.0 → v0.2.0

### Process notes
- Multi-agent parallel execution (5 phase agents + 6 recovery agents) — file generation took ~3 hours wall-clock with watchdog stalls handled via component-level recovery scope

---

## [0.1.1] — 2026-05-16 (audit + branding)

### Branding
- Adopted name **"WWS Framework"** (Witchwasin's PMO Framework) across the edition
- README, LICENSE, CHANGELOG updated to reference brand

### Research integration
- R11 International-Doc-Patterns added (3-repo synthesis: 18F, GDS, GovTech SG)
- R12 Thai-GovTech-Resources added (DGA, ETDA, NDID, Cloud First Policy)

### Fixed
- Stale PDF cross-references in PMBOK-Overview, Agile-Reference, Quality-Risk-Reference (PDFs deleted after digestion)

---

## [0.1.0] — 2026-05-16

### Added
- Framework skeleton — 6-layer architecture
- Root meta-files: README, CHANGELOG, LICENSE (TBD), ONBOARDING, GLOSSARY
- `_shared/` — prompts, templates, checklists structure
- 5 phases × 13 components (level-2):
  - Phase 1: TOR Ingestion, RTM, Compliance Checklist
  - Phase 2: Master Schedule CPM, FSD/SOW Templates, Resource Plan
  - Phase 3: Parallel Dev Workflow, Walkthrough Approval, Hardware/Site Audit
  - Phase 4: Master Data Migration, Security/PenTest Sign-Off, UAT Script
  - Phase 5: Hypercare Gap Analysis, Lessons Learned AI KB
- Each component README includes anticipated 5-8 sub-tasks (placeholders for v0.2+)

### Foundation
Built on Research/ R01–R10 (Thai gov lifecycle, PMBOK, AI-PMO landscape, prompt library)
