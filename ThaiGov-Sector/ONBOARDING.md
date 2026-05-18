# Onboarding — First Day Guide

> สำหรับสมาชิกใหม่ที่ join project ที่ใช้ WWS Framework (ThaiGov-Sector)
> **Read time:** ~20 นาที · **Action time:** ~30 นาที
> **Framework version:** see [`VERSION`](VERSION) (single source of truth · current: v1.4.3)

> 🎓 **Interactive Onboarding Course v1.2.0** (since WWS v1.4.2 · originally shipped v1.2.3): ~3-3.5 hr · **7 lessons (0 · 0.5 · 1-5)** · Lesson 0 Setup Gate + **Lesson 0.5 Prelude scene-setting + L1-L5 = Phase 1-5 walkthroughs** + storytelling pedagogy + F-S20 anti-fab demo
> → พิมพ์ `/start-onboarding` ใน Claude Code · หรือเปิด [`../Onboarding-Course/`](../Onboarding-Course/)
> → ONBOARDING.md (เอกสารนี้) ใช้เปิดเมื่อ need detail หลัง course

---

## 👋 ยินดีต้อนรับ

คุณกำลังเข้าร่วม **โครงการ IT ภาครัฐไทย** ที่บริหารโดยใช้ **WWS Framework — ThaiGov-Sector Edition**

เอกสารนี้คือ "first day briefing" — อ่านครบแล้วจะเริ่มทำงานได้ทันที

⚠️ **ก่อนใช้ framework เชิงพาณิชย์** — อ่าน [`LICENSE.md`](LICENSE.md) router ก่อน · **Dual-license (Open Core)** since v1.2.2:
> ✅ **Open Core (Apache 2.0)** — methodology + 10 methods + Phase 1 (incl. 1.1.5.5 SA Tech Assumption) + checklists + diagrams + references + Quick Reference + crosswalks. ฟรี · adapt ได้ (preserve NOTICE)
> ⚠️ **Commercial** — AI prompts (`_shared/prompts/`) + templates + eval harness + Phase 2-5. Personal study/citation ฟรี (Permitted Free Use Tier · LICENSE-COMMERCIAL § 2) · commercial use ต้องมี written agreement

---

## 📋 Read in this order (20 min)

| # | Read | Why |
|---|---|---|
| 1 | [`README.md`](README.md) (Edition root) | เข้าใจ framework architecture + 5-phase lifecycle + adoption sequence 1→5→2→4→3 |
| 2 | [`GLOSSARY.md`](GLOSSARY.md) | ศัพท์ภาษาไทยราชการ + acronyms + Roles & Personas (v1.3.1+) + RACI table (v1.4.0+) + Tech Architecture (v1.3.0+) + 10 method names + AI augmentation vocab |
| 3 | [`_methods/README.md`](_methods/) | 10 signature methods + Visitor Pattern meta-method (5 personas) |
| 4 | [`_shared/diagrams/master-flow.puml`](_shared/diagrams/master-flow.puml) (render in Lark) | Visual flow ของทั้ง lifecycle |
| 5 | [`ThaiGOV_GuidBook-StepByStep.md`](ThaiGOV_GuidBook-StepByStep.md) 🆕 v1.4.5 | **Operational PM manual** — chronological 14 stages จาก Pre-Award ถึง retention release (เดือนที่ 30) · "พรุ่งนี้ต้องทำอะไร" |
| 6 | [`Rosetta-Stone.md`](Rosetta-Stone.md) | ถ้าคุณมีพื้น PMBOK 7 หรือ PRINCE2 — cross-walk ที่จะ map ความรู้เดิม |
| 7 | Current phase `README.md` + `CHECKLIST.md` | รู้ว่าเฟสปัจจุบันคืออะไร เสร็จเมื่อไหร่ |
| 8 | Your assigned component `README.md` + sub-task `.md` | งานที่คุณรับผิดชอบ |

---

## 🗺️ Framework at a glance

```
ThaiGov-Sector v1.4.3 (current · see VERSION file)
├── 5 Phases × 13 Components × 117+ sub-tasks (incl. 4 SA sub-tasks v1.4.0)
├── _methods/             ✅ Open Core — 10 methods (cross-phase · Tech Lead Interface added v1.3.2)
│   ├── Meta            → Visitor Pattern (persona per phase)
│   ├── Operating cadence → Walkthrough · Time Box · Black Box
│   └── Tactical        → Stealth Discovery · Undercover Audit · 50 Reports · Hypercare Gap · Committee De-risking
├── _shared/
│   ├── prompts/          ⚠️ Commercial — 9 AI prompts + 9 JSON schemas (crown jewel)
│   ├── templates/        ⚠️ Commercial — 11 templates (RAID · MOM · RTM · Business-Case · Risk-Register · DPIA · ฯลฯ)
│   ├── eval/             ⚠️ Commercial — prompt regression + guardrails.py + HALLUCINATION-GUARDRAILS.md
│   ├── checklists/       ✅ Open Core — 6 phase-exit + sub-task checklists
│   ├── diagrams/         ✅ Open Core — 6 swimlanes + master flow (.puml · render in Lark)
│   ├── scripts/          ✅ Open Core — non-AI tooling
│   └── crosswalk/        ✅ Open Core — ISO 21502 + ThaiGov legal (พ.ร.บ.จัดซื้อ · PDPA · DGA)
├── QUICK-REFERENCE.md    ✅ Open Core — "WWS in 30 minutes" entry
├── Rosetta-Stone.md      ✅ Open Core — WWS ↔ PMBOK 7 ↔ PRINCE2
├── LICENSE.md            ← dual-license router
├── LICENSE-OPEN.md       ← Apache 2.0 full text
├── LICENSE-COMMERCIAL.md ← Custom Commercial Source-Available
└── NOTICE.md             ← Apache 2.0 NOTICE
```

---

## 🎭 Visitor Pattern — Persona Rotation (meta-method)

PM (และทีม) ปรับ **posture** ต่างกันทุก phase · ไม่ใช่ personality ที่เปลี่ยน

| Phase | Persona | Posture | Tactics ที่ใช้ |
|---|---|---|---|
| **Phase 1** Pre-Project & TOR | Curious Learner | Low-power · asking · listening | Stealth Discovery · 50 Reports |
| **Phase 2** Master Planning | Co-Designer | Equal-power · collaborative | Time Box (workshop) · 50 Reports |
| **Phase 3** Execution & Unblocking | QA Sampling Visitor | Neutral · fact-finding | Walkthrough · Black Box · Undercover Audit |
| **Phase 4** UAT & Go-Live | User Proxy Visitor | Empathic · advocate-from-inside | Undercover Audit · Walkthrough |
| **Phase 5** Closure & Hypercare | Coach | High-trust · hands-off · advisory | Hypercare Gap · Walkthrough (exit) |

→ ทุก phase kickoff ต้อง **declare persona explicitly** ใน MOM · ห้าม implicit

---

## 🔑 Core Principles ของทีม

1. **TOR คือ Bible** — ทุก decision ต้อง trace กลับไปข้อใน TOR ได้
2. **RTM ก่อน Build** — Requirement Traceability Matrix สมบูรณ์ก่อนเริ่ม dev
3. **Document for audit** — งานรัฐต้องตรวจสอบได้ — ทุก decision log
4. **AI augments, human decides** — AI ช่วย draft / extract / analyze · แต่ **คนเซ็น**
5. **Hands-on verification** — ไม่เชื่อ paper · ต้องไปดูของจริง (Undercover Audit + Walkthrough)
6. **Mode declaration first** — Phase 1 entry ต้อง declare `intake_mode` × `execution_mode` (4 profiles: live+bid / live+audit / historical+audit / historical+learning) ก่อนเริ่มงาน
7. **Sync over async** — Black Box culture · ไม่มี "owner คนเดียว" · sync session ภายใน 24-48 hr
8. **Scope-boundary lock** — ห้ามใส่ engagement names / customer references ในไฟล์ framework body

---

## 🛠️ Tools & Access ที่ต้องมี

### Local environment
- [ ] **Repo cloned** locally
- [ ] **Email บริษัท / engagement** (สำหรับ git commit identity)
- [ ] **Shared drive / Notion / Lark** — ตามที่ทีมเลือก
- [ ] **Python 3.9+** (ถ้าจะรัน eval harness)
  - `pip install jsonschema pyyaml` — minimum
  - `pip install anthropic` หรือ `openai` — ถ้าใช้ cloud LLM
  - หรือ install Ollama จาก https://ollama.com — สำหรับ local LLM (free)

### Access
- [ ] **AI tool** — Claude API / OpenAI / Ollama (เลือกได้ใน `_shared/eval/config.yaml`)
- [ ] **e-GP access** (ถ้า role เกี่ยวกับ procurement)
- [ ] **Government VPN** (ถ้าต้อง access ระบบรัฐ)
- [ ] **PlantUML / Lark Docs** — สำหรับ render swimlanes (`_shared/diagrams/*.puml`)

---

## 🤖 Eval harness — quick start

ถ้า role ของคุณเกี่ยวกับ prompt engineering / quality gate:

```bash
cd 02-WWSFramework/ThaiGov-Sector/_shared/eval/

# Schema + fixture check (no LLM call)
python3 runner.py --smoke

# Validate expected outputs against schemas
python3 runner.py --validate

# Choose LLM provider
cp config.yaml.example config.yaml
# Edit config.yaml (provider: anthropic / openai / ollama)

# Real LLM run
python3 runner.py --prompt 01-classify --fixture fixture-01
```

→ ใช้ Anthropic Claude · OpenAI GPT · หรือ Ollama (local · free) ก็ได้ · เพิ่ม provider ใหม่ = subclass `LLMProvider` ใน `providers/`

---

## 🤝 Communication Norms

- **ภาษา:** ไทย primary + English jargon (เช่น "RTM ของ Phase 2 ต้อง sign-off ก่อน Sprint 0")
- **Prefix:** ใช้ "คุณ" prefix กับชื่อทุกคน · ลงท้าย "ครับ/ค่ะ"
- **Decisions:** สำคัญ → log ใน `decision-log.md` (template ใน `_shared/templates/`) · ไม่ใช่แค่ chat
- **Problems:** Surface ทันที (ห้าม workaround เงียบ ๆ — ตาม Black Box rule)
- **Walkthrough cadence:** ไม่มี "ขอเวลาอีก 5 นาที" · time box 90 min strict · sign-off ในห้อง

---

## 🚦 First Week Goal

### วันที่ 1-3 (orientation)
- [ ] อ่านเอกสารทั้ง 7 ข้อข้างบนครบ
- [ ] เข้าใจ phase ปัจจุบัน + persona ของ phase นั้น + งานที่รับผิดชอบ
- [ ] อ่าน 1-2 method จาก `_methods/` ที่เกี่ยวกับ role ของคุณ
- [ ] ถามคำถามค้างใจให้หมด

### วันที่ 4-5 (first delivery)
- [ ] เริ่มทำงานในงานแรกที่รับมอบหมาย
- [ ] ใช้ template ที่เกี่ยวข้อง (จาก `_shared/templates/`)
- [ ] ถ้ามี AI augmentation step — ใช้ prompt จาก `_shared/prompts/` + validate output กับ schema ใน `_shared/prompts/schemas/`
- [ ] ส่ง draft แรกให้ทีมรีวิว — ใช้ Walkthrough format (90 min · time-box · Black Box framing)

---

## 🆘 หาคำตอบ

| ต้องการรู้... | เปิดที่... |
|---|---|
| Framework architecture | [`README.md`](README.md) |
| ศัพท์ราชการ / acronym / methods / vocab | [`GLOSSARY.md`](GLOSSARY.md) |
| Method library (8 ตัว) | [`_methods/README.md`](_methods/) |
| Visual flow ของแต่ละ phase | `_shared/diagrams/*.puml` (render via Lark) |
| Phase ปัจจุบัน | `Phase-X-.../README.md` + `CHECKLIST.md` |
| Template / Prompt / Schema | `_shared/{templates,prompts,checklists}/` |
| Cross-walk กับ PMBOK / PRINCE2 | [`Rosetta-Stone.md`](Rosetta-Stone.md) |
| Cross-walk กับ ISO 21502:2020 | [`_shared/crosswalk/ISO-21502-Map.md`](_shared/crosswalk/ISO-21502-Map.md) |
| Cross-walk กับ พ.ร.บ.จัดซื้อ 2560 · PDPA · DGA | [`_shared/crosswalk/ThaiGov-Legal-Map.md`](_shared/crosswalk/ThaiGov-Legal-Map.md) |
| Eval harness / AI quality gate | `_shared/eval/README.md` + [`HALLUCINATION-GUARDRAILS.md`](_shared/eval/HALLUCINATION-GUARDRAILS.md) |
| License / commercial use | [`LICENSE.md`](LICENSE.md) (router) · [`LICENSE-OPEN.md`](LICENSE-OPEN.md) · [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md) |
| Quick 30-min orientation | [`QUICK-REFERENCE.md`](QUICK-REFERENCE.md) |
| ระเบียบ / พรบ. (PDPA · e-GP · พรบ.คอมฯ ฯลฯ) | `../Research/` (parent repo) |

> ยังหาไม่เจอ — ถาม Lead PM

---

## 🔄 Continuous Learning Loop — framework เรียนรู้ทุก engagement

**Framework ตัวนี้ไม่ใช่ template ตายตัว · มันถูกออกแบบให้ "เก่งขึ้น" ทุก engagement**

### กลไก

```
ทุก engagement → exercise framework → เจอ pain/pattern → capture _findings.md
                                                              │
                                                              ▼
                                        F- (Friction · pain points)
                                        L- (Learning · pattern ใหม่)
                                        I- (Improvement · วิธี patch framework)
                                                              │
                                                              ▼
                                              Patch framework → ship version+1
                                                              │
                                                              ▼
                                              Next engagement = ดีขึ้น
```

### หลักฐาน (Field Tests พิสูจน์แล้ว)

| | Field Test #1 | Field Test #2 | Field Test #3 |
|---|---|---|---|
| Archetype | B2B platform (OMS) | Hardware/IoT | Subscription/SaaS |
| Findings | 68 | 21 | ~12 |
| Patches shipped | 24 | 10 | 4 |
| Friction events | 9 | 0 | 0 |
| Wall-clock | 325 min | 180 min | 90 min |

→ **Diminishing returns = สัญญาณ framework เก่งขึ้นจริง** · ไม่ใช่ "เจอน้อยลงเพราะ test ไม่ดี"

### Discipline ที่ทีมต้องรักษา (สำคัญที่สุด)

```
☑ Append _findings.md ระหว่าง engagement (ห้ามรอ end-of-phase)
☑ Patch framework ส่วนที่เจอ pain · ห้าม workaround เงียบ
☑ Ship version+1 หลัง engagement (semver · CHANGELOG entry)
☑ ใส่ "evidence ref" ที่ link กลับ _findings.md ในทุก patch
```

หาก discipline หาย → framework freeze · ความรู้หาย · next engagement = เริ่มใหม่จากศูนย์

> **Memory ref:** `feedback_framework-continuous-learning` (workspace memory) — IP moat thesis ของ framework

---

## 📥📤 Phase Input → Output Reference (สิ่งที่ AI ทำให้)

> เพื่อให้ทีมเห็นชัดว่า framework "consume อะไร" + "produce อะไร" ต่อ phase / ต่อ sub-task

### Master flow (5 phases)

```
TOR / Engagement docs (input)
       ↓
Phase 1 — Pre-Project & TOR Decoding
   Inputs:  TOR · contracts · acceptance plans · stakeholder docs
   Outputs: inventory.yaml · RTM.yaml · ambiguities.yaml · stakeholder-map.yaml ·
            clarification-queue.md · compliance-checklist.yaml · glossary
       ↓
Phase 2 — Master Planning
   Inputs:  RTM + stakeholder map + signed contract
   Outputs: CPM diagram · WBS · FSD draft · SOW · Resource Plan · payment trigger checklist
       ↓
Phase 3 — Execution & Unblocking
   Inputs:  FSD + sprint backlog + bidder commitments
   Outputs: Sprint MOMs · walkthrough sign-offs · audit findings · vendor commitment trace
       ↓
Phase 4 — UAT & Go-Live
   Inputs:  RTM + acceptance criteria + PenTest scope
   Outputs: Migration scripts · PenTest report · UAT pass evidence · Go-Live sign-off
       ↓
Phase 5 — Closure & Hypercare
   Inputs:  Hypercare logs + final contract + warranty terms
   Outputs: Hypercare gap analysis · lessons-learned KB · final closeout report
```

### Phase 1 Sub-task IO (ที่ AI ทำให้เห็นชัด)

| Sub-task | Input | AI Prompt | Output (file) | Validates against |
|---|---|---|---|---|
| **1.1.1** RAW Intake | PDF/MD/DOCX TOR + contracts | `01-classify-documents.md` | `inventory.yaml` | schema `01` |
| **1.1.2** Section Extraction | inventory + working text | `02-section-extraction.md` | `sections.yaml` | schema `02` |
| **1.1.2 Step 2.5** Bid-Response Layer | sections + bid-response doc | `03-bid-response-layer-detection.md` | `bid-response-layer.yaml` | schema `03` |
| **1.1.2.5** Deliverable Reconciliation | TOR + contract + acceptance plan (3-way) | (manual + AI assist) | `deliverable-diff.yaml` | template `deliverable-diff.yaml.tmpl` |
| **1.1.3** Requirement Tokenization | sections | `04-requirement-tokenization.md` | `RTM.yaml` | schema `04` |
| **1.1.4** Ambiguity Detection | RTM | `05-ambiguity-detection.md` v1.1 | `ambiguities.yaml` | schema `05` |
| **1.1.5** Glossary Extraction | sections | `06-glossary-extraction.md` v1.1 | `glossary-extracted.yaml` | schema `06` |
| **1.1.6** Stakeholder Map | TOR + ambiguities | `07-stakeholder-extraction.md` v1.1 | `stakeholder-map.yaml` | schema `07` (+ template) |
| **1.1.7** Clarification Drafting | ambiguities | `08-clarification-drafting.md` v1.1 | `clarification-queue.md` | schema `08` |
| **1.3** Compliance Check | RTM + stakeholder map | `09-compliance-check.md` | `compliance-checklist.yaml` | schema `09` |

### AI Augmentation per Phase

```
Phase 1 🤖🤖🤖 Highest    — TOR Parser · RAG · Compliance Checker (9 prompts run here)
Phase 2 🤖🤖 High         — CPM scheduler · spec drafter · resource estimator
Phase 3 👤 Human-led      — methods dominate (Walkthrough · Undercover Audit · Black Box)
Phase 4 🔀 Mixed          — UAT generation (AI) + readiness audit (Human + AI)
Phase 5 🤖🤖 High         — Lessons Learned RAG · knowledge synthesis
```

### ดูตัวอย่าง artifacts

ทีมที่เพิ่งเข้ามา · เปิด [`../Onboarding-Course/_case-study/`](../Onboarding-Course/_case-study/) ดูได้เลย:
- **Project SLIS** synthetic engagement (80 ลบ. · 18 mo · 220 branches)
- 5 ไฟล์: engagement-brief · TOR-excerpt (37 keyword traps) · stakeholder-list · bid-response · acceptance-scenario
- ✅ Safe to read · 100% synthetic · committed to repo · ไม่มี privacy concern
- 🎓 ใช้ใน Interactive Onboarding Course 6 lessons (0-5 · case study referenced Lessons 1-5 · Lesson 0 = Setup Gate)

> **Tip:** ถ้าอยากเห็น input ↔ output ครบ flow — รัน `/start-onboarding` (interactive course) · จะเห็น `/wws tor` simulate กับ TOR-excerpt.md + capture finding · 25 min ใน Lesson 2

> **Note (history):** ก่อน v1.2.0 · มี real-TOR test bed ที่ `My_project/{00,01,02}-Project-test/` · ตอนนี้ archived (post-v1.2.0 cleanup) เพราะ findings ทั้งหมด synthesized เข้า framework patches แล้ว · ดู `My_project/README.md` Test History table

---

## 📜 What's new (recent versions)

ถ้าคุณเคยเห็น framework version ก่อนหน้านี้:

| Layer | Added in | What |
|---|---|---|
| 8 methods (was 5) | v0.3.4 | + Time Box · Hypercare Gap · Black Box |
| 6 swimlanes + master flow | v0.4.0 | Visual flow per phase (Lark-renderable) |
| 9 JSON schemas | v0.4.1 | Validate AI prompt output structure |
| Eval harness scaffold | v0.4.1 | Smoke test + structure check |
| Rosetta Stone | v0.4.1 | PMBOK 7 + PRINCE2 cross-walk |
| LICENSE finalized | v0.5.0 | Custom Commercial Source-Available |
| Provider-agnostic LLM (3 providers) | v0.5.0 | Anthropic · OpenAI · Ollama (extensible) |
| 9 sample fixtures + 9 expected (YAML) | v0.5.0 | Real validation possible (`runner.py --validate` 9/9 PASS) |
| GLOSSARY refresh | v0.5.0 | + methods + AI augmentation vocab |
| **Field-test-driven patches × 24** | v0.5.1 → v0.6.1 | Field Test #1 closure · all 24 candidates shipped |
| **Data residency hardening (L1-L4)** | v0.6.0 | Ollama default · cross-border pre-flight (LICENSE Section 12) |
| **Governance pack** (CONTRIBUTING + GOVERNANCE + CLA + CoC) | v0.6.2 | Bus-factor reduction track started |
| **License Section 13 — Employer Carve-out** | v0.6.2 | IP ownership clarified · pending legal counsel review |
| 🎉 **v1.0.0 PRODUCTION RELEASE** | v1.0.0 | 3-archetype portability proven · 47 patches across 8 cycles · ready for team rollout |
| LICENSE correction (Section 13 employer carve-out removed) | v1.0.1 | CB-17 scope-boundary fix |
| **9 methods (was 8) + AI-Output Human-Verification checklist + wws-compliance-check skill** | v1.1.0 | Global-PM Robustness Sprint — Committee De-risking (พรบ.จัดซื้อ 2560 acceptance committee) · Thai gov legal-risk keyword scanner · per-prompt verify protocol |

> **Single source of truth for version:** [`VERSION`](VERSION) file at edition root (this doc may lag by 1 patch — defer to VERSION + CHANGELOG.md)
