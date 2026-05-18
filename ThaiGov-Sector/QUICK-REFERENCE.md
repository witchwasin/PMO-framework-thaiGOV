<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# WWS in 30 Minutes — Quick Reference Card

> **อ่านครั้งเดียว apply ได้** · 5 phases × 10 methods × 1 decision tree · ทุกอย่างที่ PM จำเป็นต้องรู้เพื่อเริ่มใช้ WWS Framework บนงาน Thai-gov IT.
>
> **For depth:** ไฟล์นี้คือสรุป · ของจริงอยู่ใน Phase folders + `_methods/` + `_shared/`. เปิดไฟล์ลึกเมื่อ stuck เท่านั้น.
>
> **สำหรับ chronological step-by-step ของจริง:** เปิด [`ThaiGOV_GuidBook-StepByStep.md`](ThaiGOV_GuidBook-StepByStep.md) 🆕 v1.4.5 — เน้น "วันนี้ต้องทำอะไรต่อ" · 14 stages · 7 appendices

**Version:** 1.0 (2026-05-17) · **Edition:** ThaiGov-Sector v1.4.5 · **License:** Apache 2.0 (Open Core)

---

## 🚀 30-second decision: "ผมต้องอ่านอันนี้ทำไม?"

| สถานการณ์ของคุณ | เปิดส่วนไหน | เวลาอ่าน |
|---|---|---|
| ได้รับ TOR ใหม่ · ยังไม่เริ่ม | [Phase 1 · TOR Decode](#phase-1--pre-project--tor-decoding) | 5 นาที |
| กำลังจะเขียน Master Plan | [Phase 2 · Planning](#phase-2--master-planning) | 5 นาที |
| โปรเจคอยู่ใน dev · ติด blocker | [Phase 3 · Execution Unblocking](#phase-3--execution-unblocking) | 5 นาที |
| กำลังจะ UAT / go-live | [Phase 4 · UAT/GoLive](#phase-4--uat--go-live) | 5 นาที |
| Warranty / Hypercare | [Phase 5 · Closure & Hypercare](#phase-5--closure--hypercare) | 5 นาที |
| ไม่รู้ว่าจะ approach situation ยังไง | [Method Picker](#-method-picker-9-signature-methods) | 3 นาที |
| ต้อง defense ในที่ประชุม audit | [Crosswalk Table](#-crosswalk-to-pmbok--prince2--iso--law) | 2 นาที |

---

## 🗺️ Lifecycle in One Picture

```
Pre-RFP/TOR  →  Master Plan  →  Execution  →  UAT/Go-Live  →  Hypercare  →  Closure
─────────────  ─────────────  ───────────  ─────────────  ────────────  ──────────
   Phase 1       Phase 2        Phase 3       Phase 4       Phase 5      (5.2 KB)
   ~3 wks        ~2 wks         varies        ~4-8 wks      ~3 months    week 1

   TOR Decode    Schedule       Parallel      Migration     Gap analysis Lessons KB
   RTM           FSD/SOW        Walkthrough   PenTest       SLA tracking
   Compliance    Resource       Site Audit    UAT-RTM       Margin check
   Boundary      Plan
```

**Phase exit rule:** ห้ามผ่านเข้า phase ถัดไปก่อน checklist exit ครบ (ดู `_shared/checklists/phase-N-exit.md`)

---

## Phase 1 · Pre-Project · TOR Decoding

> **Goal:** ถอด TOR หน้า 1–100 ให้กลายเป็น structured artifacts ที่ทีมใช้ทำงานได้ · ก่อน sign สัญญา
>
> **Time-box:** 2-3 สัปดาห์ · **Output:** RTM + Compliance checklist + Boundary matrix + Clarification Q&A

### Sub-components (4)

| # | Component | Output | Open Core? |
|---|---|---|---|
| 1.1 | TOR Ingestion (8 sub-tasks · RAW → Briefing pack) | RAW intake · sections · tokenized req · ambiguity log · stakeholder map · clarification Q&A · briefing pack | ✅ docs only · prompts in commercial |
| 1.2 | Requirements Traceability Matrix (RTM) | Inventory · normalized req · mapping to deliverable/test · owner · priority · baseline | ✅ |
| 1.3 | Compliance Checklist | Regulatory inventory · req↔regulation matrix · penalty analysis · PDPA mapping · ITA · audit trail | ✅ |
| 1.4 | Boundary Matrix Synthesis | In-scope vs out-scope · responsibility split · assumption log | ✅ |

### Top 3 actions in Phase 1

1. **`1.1.4-Ambiguity-Detection`** (commercial prompt) — scan `เทียบเท่า · ไม่น้อยกว่า · ตามที่กำหนด · ค่าปรับ · รายงาน · ทดสอบ · รับประกัน` → จับคำเสี่ยงทุกตัว
2. **`1.2 RTM baseline sign-off`** — ห้ามให้ stakeholder บอก "เดี๋ยวเพิ่ม req ทีหลัง" หลัง 1.2.8
3. **`1.3.3 Penalty analysis`** — คำนวณ `ค่าปรับ/วัน × delay risk` ก่อนเซ็น

### Phase 1 exit checklist (ย่อ)

- [ ] ทุก req ใน TOR มี ID + owner + acceptance criteria
- [ ] Ambiguity log มีคำตอบ (หรือ recorded assumption) ทุก row
- [ ] Compliance gap log มี mitigation per gap
- [ ] Stakeholder map · 2-tier governance ระบุชัด
- [ ] Boundary matrix sign-off (in-scope vs out-scope · who owns gap)

→ Full: `_shared/checklists/phase-1-exit.md`

---

## Phase 2 · Master Planning

> **Goal:** เปลี่ยน RTM + Boundary → Schedule + FSD/SOW + Resource plan ที่ defensible
>
> **Time-box:** 2 สัปดาห์ · **Output:** CPM master schedule + FSD + SOW + Resource matrix

### Sub-components (3)

| # | Component | Output |
|---|---|---|
| 2.1 | Master Schedule (CPM) | Network diagram · critical path · float analysis · baseline (commercial) |
| 2.2 | FSD/SOW Templates | Functional spec doc · statement of work · acceptance criteria per deliverable (commercial) |
| 2.3 | Resource Plan | RACI · skill matrix · external dep · backup plan (commercial) |

### Top 3 actions in Phase 2

1. **Build the schedule from RTM**, not from wishful thinking — every leaf task → RTM row
2. **Critical-path = political path** — ที่ delay คือสิ่งที่ commit ต่อ stakeholder
3. **Resource backup** — every named role ต้องมี backup name (ไม่งั้น single-point-of-failure)

### Phase 2 exit checklist (ย่อ)

- [ ] CPM baseline sign-off
- [ ] FSD covers every RTM row (no orphan req)
- [ ] SOW acceptance criteria measurable
- [ ] Resource plan has backup for every role
- [ ] Risk register linked to schedule risk

→ Full: `_shared/checklists/phase-2-exit.md` (commercial scope)

---

## Phase 3 · Execution Unblocking

> **Goal:** ทำให้ทีม dev ไม่ติด · stakeholder approve เร็ว · hardware/vendor พร้อม
>
> **Time-box:** ตามสัญญา · **Output:** Built system + walkthrough sign-off + site readiness

### Sub-components (3)

| # | Component | Output |
|---|---|---|
| 3.1 | Parallel Dev Workflow | Branch strategy · daily standup cadence · WIP limit · async unblock channel |
| 3.2 | Walkthrough Approval | Time-boxed black-box demo per module · sign-off in single room |
| 3.3 | Hardware/Site Audit | Pre-install survey · power/network/safety check · acceptance form |

### Top 3 actions in Phase 3

1. **Walkthrough cadence** — ไม่ใช่ทีละ feature · เป็นทีละ module + ใช้ `Walkthrough Approval` method
2. **Block detection daily** — 15-min standup เน้น "ใครติด ใครรอใคร" ไม่ใช่ "ใครทำอะไร"
3. **Vendor/site lead-time** — สั่ง hardware/permit ก่อน Phase 2 จบเสมอ (ไม่งั้นเลื่อน)

### Phase 3 exit checklist (ย่อ)

- [ ] All module walkthroughs signed-off (single-room rule)
- [ ] Site audit passed for every install location
- [ ] Test data prepared สำหรับ UAT
- [ ] Defect log open · severity-tagged

→ Full: `_shared/checklists/phase-3-exit.md` (commercial scope)

---

## Phase 4 · UAT · Go-Live

> **Goal:** Migration + Security sign-off + UAT pass + go-live without burning budget on penalty
>
> **Time-box:** 4–8 สัปดาห์ · **Output:** Production system + UAT acceptance + security cert

### Sub-components (3)

| # | Component | Output |
|---|---|---|
| 4.1 | Master Data Migration | Mapping spec · dry-run report · rollback plan · cutover runbook |
| 4.2 | Security PenTest Sign-off | OWASP top 10 · auth · session · audit log · cert from 3rd-party |
| 4.3 | UAT Script + RTM trace | UAT script per req · pass/fail log · RTM closure |

### Top 3 actions in Phase 4

1. **Migration dry-run ก่อน cutover ≥ 2 รอบ** — รอบแรกหา bug · รอบสองวัดเวลา · cutover คือรอบสาม
2. **PenTest cert ก่อน go-live** — DGA · พ.ร.บ.ไซเบอร์ ระบุไว้ · งบ ฿100k-300k · 2-3 wks · plan early
3. **UAT-RTM trace** — ทุก req ใน 1.2 ต้องมี UAT test passed · ไม่ผ่าน = ไม่ปิด phase

### Phase 4 exit checklist (ย่อ)

- [ ] All RTM req → UAT pass
- [ ] PenTest cert delivered
- [ ] Migration cutover runbook executed
- [ ] Production support handover (Hypercare team briefed)
- [ ] Customer formal acceptance signed

→ Full: `_shared/checklists/phase-4-exit.md` (commercial scope)

---

## Phase 5 · Closure & Hypercare

> **Goal:** Warranty period กิน margin น้อยที่สุด + เก็บ knowledge สำหรับ proj ถัดไป
>
> **Time-box:** 3 months hypercare + 1 wk closure · **Output:** Margin protected + Lessons KB

### Sub-components (2)

| # | Component | Output |
|---|---|---|
| 5.1 | Hypercare Gap Analysis | Contract gap scan · SLA tracking · margin burn report · cost-overrun trigger |
| 5.2 | Lessons Learned AI KB | F-/L-/I- log per engagement · pattern library update · framework patch (commercial) |

### Top 3 actions in Phase 5

1. **Day-1 Hypercare** — รัน `Hypercare Gap Analysis` method · หา gap ในสัญญาก่อนลูกค้าหา
2. **SLA dashboard weekly** — track response time + uptime · gap = revenue leak
3. **Closure retro** — F-/L-/I- capture ไม่เกิน 2 สัปดาห์หลัง warranty หมด (ไม่งั้นลืม)

### Phase 5 exit checklist (ย่อ)

- [ ] Warranty period done · no open SLA breach
- [ ] Margin actual vs plan calculated
- [ ] Lessons (F-/L-/I-) logged in `_findings.md`
- [ ] Framework patches proposed
- [ ] Customer handover to BAU support signed

→ Full: `_shared/checklists/phase-5-exit.md` (commercial scope)

---

## 🎯 Method Picker (10 Signature Methods)

> **Use when:** ไม่รู้จะ approach สถานการณ์ยังไง · ลองดู column "When to use"

| # | Method | Tagline | When to use | Phase |
|---|---|---|---|---|
| 1 | **50 Reports Method** | Data-driven req gathering — ขอ report เก่า 50 ฉบับ | Stakeholder บอก "อยาก dashboard" แต่ไม่รู้ต้องการอะไรจริง | 1, 2 |
| 2 | **Stealth Discovery** | Political-savvy req gathering | ก่อนเซ็น TOR · ต้องรู้ว่าใครต้องการอะไรจริงในใจ | 1 (pre-TOR) |
| 3 | **Undercover Audit** | อย่าเชื่อ paper — ไปดูเอง | ลูกค้าบอก "ใช้ระบบเดิมอยู่" แต่สงสัย | 1, 3 |
| 4 | **Visitor Pattern** | Same PM · different visitor pass | ต้อง switch posture ระหว่าง stakeholder layers | All |
| 5 | **Black-Box Initiative** | Bottleneck คือการรอคน | ติด single-owner approval chain | 3 |
| 6 | **Time-Box Method** | Fixed duration · variable scope | Stakeholder ขอเพิ่ม scope แต่ deadline ไม่ขยับ | 3, 4 |
| 7 | **Walkthrough Approval** | Time-boxed black-box demo | Module review · ลูกค้า drag sign-off | 3 |
| 8 | **Committee De-risking** | Wrap acceptance in regulatory armor | คกก. ตรวจรับลังเลที่จะเซ็น | 4 |
| 9 | **Hypercare Gap Analysis** | Margin loss prevention | Day-1 Hypercare · ก่อนลูกค้าหา gap | 5 |

→ Each method has full doc in `_methods/{Name}.md` (Open Core · Apache 2.0)

---

## 🧠 Decision Tree: ติดอะไร → ใช้ method ไหน

```
"req ไม่ชัด"
   ├── Pre-TOR · politically sensitive → Stealth Discovery
   ├── Has paper/dashboard request → 50 Reports Method
   └── Suspicious customer claim → Undercover Audit

"stakeholder ไม่ approve"
   ├── Single-owner blocking → Black-Box Initiative
   ├── Module demo drag → Walkthrough Approval
   └── Committee uncertain → Committee De-risking

"scope/timeline shift"
   ├── Deadline fixed · scope growing → Time-Box Method
   └── Need to adapt posture per stakeholder → Visitor Pattern

"warranty/closure phase"
   └── Contract gap risk → Hypercare Gap Analysis
```

---

## 📚 Crosswalk to PMBOK · PRINCE2 · ISO · Law

Quick lookup เผื่อ defense ในห้องประชุม audit. Full crosswalk: [`Rosetta-Stone.md`](Rosetta-Stone.md)

| WWS Phase | PMBOK 7 Performance Domain | PRINCE2 Process | ISO 21502 Clause | Thai Law |
|---|---|---|---|---|
| Phase 1 (TOR Decode) | Planning · Stakeholder | Starting Up · Initiating | 4.3 Initiating | พ.ร.บ.จัดซื้อ 2560 ม.55–65 (TOR drafting) |
| Phase 2 (Master Plan) | Planning · Delivery | Initiating · Directing | 4.4 Planning | พ.ร.บ.จัดซื้อ 2560 ม.66–98 (contract) |
| Phase 3 (Execution) | Delivery · Team · Uncertainty | Controlling Stage · Managing Product Delivery | 4.5 Implementing | PDPA · พ.ร.บ.ไซเบอร์ |
| Phase 4 (UAT/Go-Live) | Delivery · Measurement | Managing Stage Boundary | 4.5 Implementing · 4.6 Controlling | พ.ร.บ.จัดซื้อ 2560 ม.99–109 (acceptance) |
| Phase 5 (Closure) | Measurement | Closing a Project | 4.7 Closing | สัญญา warranty + SLA |

---

## 📁 Where to find what (file map)

```
ThaiGov-Sector/
├── QUICK-REFERENCE.md           ← (this file · start here)
├── README.md                    ← framework overview
├── ONBOARDING.md                ← first-day for team
├── LICENSE.md                   ← dual-license router
├── Rosetta-Stone.md             ← WWS ↔ PMBOK ↔ PRINCE2 detail
├── GLOSSARY.md                  ← Thai gov term + acronym
│
├── Phase-1-Pre-Project-TOR-Decoding/  ✅ Apache 2.0
│   ├── 1.1-TOR-Ingestion/       ← 8 sub-tasks
│   ├── 1.2-RTM/                 ← 8 sub-tasks
│   ├── 1.3-Compliance-Checklist/ ← 8 sub-tasks
│   └── 1.4-Boundary-Matrix-Synthesis.md
│
├── Phase-2-Master-Planning/       ⚠️ Commercial
├── Phase-3-Execution-Unblocking/  ⚠️ Commercial
├── Phase-4-UAT-GoLive/            ⚠️ Commercial
├── Phase-5-Closure-Hypercare/     ⚠️ Commercial
│
├── _methods/                      ✅ Apache 2.0 — 10 signature methods
│
└── _shared/
    ├── checklists/                ✅ Apache 2.0 — phase-exit
    ├── diagrams/                  ✅ Apache 2.0 — swimlane .puml
    ├── scripts/                   ✅ Apache 2.0 — bash tooling
    ├── prompts/                   ⚠️ Commercial — 9 AI prompts (crown jewel)
    ├── templates/                 ⚠️ Commercial — RTM/MOM/RAID/etc tmpl
    └── eval/                      ⚠️ Commercial — LLM eval harness
```

---

## 🚦 Anti-Patterns — สิ่งที่อย่าทำ

1. **❌ Skip Phase 1.4 (Boundary Matrix)** — เริ่ม Phase 2 โดยไม่ปิด boundary = scope creep ใน UAT
2. **❌ "เดี๋ยวเพิ่ม req ทีหลัง" หลัง 1.2.8** — sign-off baseline แล้วเพิ่ม = re-baseline เท่านั้น
3. **❌ UAT โดยไม่ trace กลับ RTM** — = ไม่รู้ว่าครบไหม
4. **❌ Skip walkthrough cadence ใน Phase 3** — = surprise rejection ตอน UAT
5. **❌ ใส่ TOR/customer data ใน cloud LLM ที่ไม่ acknowledge** — = PDPA + DGA breach (ดู Data Residency Disclaimer ใน LICENSE-COMMERCIAL.md §12)
6. **❌ Day-1 Hypercare ไม่ทำ Gap Analysis** — = ลูกค้าหา gap ก่อน · margin หาย

---

## 🎓 ถ้าจะอ่านลึกขึ้น (recommended order)

1. **You are here:** `QUICK-REFERENCE.md` (you are reading) — 30 min
2. `ONBOARDING.md` — first-day for team — 2 hr
3. `_methods/README.md` + 1-2 method ที่เกี่ยวกับสถานการณ์ของคุณ — 1 hr
4. Phase folder ที่กำลังทำงาน · README + sub-task docs — 2-4 hr
5. `Rosetta-Stone.md` — เผื่อ audit/cross-walk — 30 min
6. `_findings.md` ของ engagement ปัจจุบัน — รายวัน 5 min

---

## 📞 Support

| Need | Action |
|---|---|
| Open Core question / bug | GitHub issue · PR (see `CONTRIBUTING.md`) |
| Commercial license inquiry | `witchwasin@gmail.com` (subject: "WWS Framework Commercial License") |
| Adapt for your engagement | See `HOW-TO-CLONE.md` (when published) |

---

**END · 1 page == enough to start · for depth, go to source files.**

*WWS Framework © 2026 Witchwasin · Apache 2.0 (Open Core) · See `VERSION` for current version*
