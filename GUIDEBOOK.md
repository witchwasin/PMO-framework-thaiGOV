# WWS Framework — Guidebook

> **One-source document** · อ่านไฟล์นี้แล้วเข้าใจ framework ทั้งระบบ
> **Audience:** ทีมงานใหม่ · ผู้สนใจ adopt · commercial license inquirer · pitch audience
> **Version:** 1.4.3 (2026-05-18 · aligned with ThaiGov-Sector v1.4.3 + ThaiGeneral-Sector v0.5.1 · **Smoke Test #5 Junior PM blocker fixes** — 3 line-level fixes (v1.2.4 → v1.4.2+ version sync · L0 next-step Lesson 1 → Lesson 0.5 · L3 "9 Methods" → "10 Methods") · Course v1.2.0 storytelling preserved · 14 frictions queued for v1.2.1+ patches)
> **Reading time:** ~25-30 นาที (full) · ~5 นาที (skim · headers only)

---

## 📑 Table of Contents

**Part I — เกริ่นนำ (Why)**
1. [WWS Framework คืออะไร](#1-wws-framework-คืออะไร)
2. [ที่ไปที่มา · Origin Story](#2-ที่ไปที่มา--origin-story)
3. [Framework นี้ต่างจาก PMBOK / PRINCE2 / Agile ยังไง](#3-framework-นี้ต่างจาก-pmbok--prince2--agile-ยังไง)

**Part II — ปัญหาที่เจอ (What we encountered)**
4. [7 ปัญหาที่ผมเจอซ้ำๆ ในงาน Thai Gov IT](#4-7-ปัญหาที่ผมเจอซ้ำๆ-ในงาน-thai-gov-it)
5. [ปัญหาที่ดูเล็กแต่ทำพังโครงการ](#5-ปัญหาที่ดูเล็กแต่ทำพังโครงการ)

**Part III — วิธีแก้ (How we solve)**
6. [5-Phase Lifecycle Architecture](#6-5-phase-lifecycle-architecture)
7. [10 Signature Methods](#7-10-signature-methods)
8. [Continuous Learning Loop (F-/L-/I-)](#8-continuous-learning-loop-f-l-i-)
9. [AI Augmentation Strategy](#9-ai-augmentation-strategy)
10. [Mode Matrix · 4 ways to run framework](#10-mode-matrix--4-ways-to-run-framework)

**Part IV — How to Use (Guidelines)**
11. [Reading Order for New Team Member](#11-reading-order-for-new-team-member)
12. [Day-by-day Engagement Playbook](#12-day-by-day-engagement-playbook)
13. [When Stuck · Decision Trees](#13-when-stuck--decision-trees)
14. [Quality Gates · Phase Exit Criteria](#14-quality-gates--phase-exit-criteria)
15. [Anti-patterns to Avoid](#15-anti-patterns-to-avoid)

**Part V — Reference**
16. [Framework Maturity & Roadmap](#16-framework-maturity--roadmap)
17. [License & Commercial Use](#17-license--commercial-use)
18. [Where to Find Things](#18-where-to-find-things)

---

# Part I — เกริ่นนำ

## 1. WWS Framework คืออะไร

**WWS Framework** (Witchwasin's PMO Framework) คือ **personal PMO methodology** ที่ codify วิธีบริหารโครงการ IT ของคุณอาร์ม · เน้น Thai context (gov + general) · ออกแบบให้:

- ✅ **Team-onboardable** — clone repo + อ่าน ONBOARDING.md = ทำงานเป็นภายใน 1 วัน
- ✅ **AI-augmented** — มี prompt + schema + eval harness ทุก phase
- ✅ **Multi-project capable** — รัน 3-5 engagement พร้อมกันได้
- ✅ **Continuously learning** — ทุก engagement ผลิต Findings ที่ feed กลับเข้า framework

**2 Editions:**

| Edition | Target Customer | Methodology | Status |
|---|---|---|---|
| **ThaiGov-Sector** | ราชการ · รัฐวิสาหกิจ · องค์การมหาชน | Waterfall + Agile Hybrid | 🎉 **v1.4.3 PRODUCTION** (Dual-license Open Core · scorecard 74/100 honest · **SA Structural Track COMPLETE** [4 SA sub-tasks + 10th method + RACI + ADR/SD templates] · **Onboarding Course v1.2.0 storytelling** (7 lessons 0 · 0.5 · 1-5 · Phase 1-5 walkthroughs · 5 smoke tests) · 10 methods · 13 templates · ISO 21502 + Thai law crosswalks · CI eval + hallucination guardrails · awaiting U1 PM trial) |
| **ThaiGeneral-Sector** | Commercial · Startup · B2B · Corporate | Agile-first | 🟢 v0.5.1 (structural + eval harness + Rosetta · awaiting field test trigger · SA Track port deferred) |

**Scope:**
- 5 Phases × 13 Components × ~115 sub-tasks (per edition)
- 10 Signature Methods (cross-phase methodology library · Tech Lead Interface added v1.3.2)
- 9 AI Prompts + 9 JSON Schemas (Draft 2020-12)
- 6 Swimlane Diagrams (Visitor Pattern personas)
- 27 Eval Fixtures (3 LLM providers · Ollama default for L3-L4)

---

### ⚡ 5-Phase Executive Summary (30-second skim)

> **For Global PM / new reader:** ตารางนี้คือ scope ของ framework ทั้งระบบในหน้าเดียว · ไม่ต้องมุดเข้าไฟล์อื่น

| # | Phase | Mission | Sub-tasks | AI | Signature Method (primary) |
|---|---|---|---|---|---|
| **1** | **Pre-Project & TOR Decoding** | ก่อนเซ็น · ถอด TOR ทะลุ · ระบุ compliance gap · stakeholder map | **25** | 🤖🤖🤖 | Stealth Discovery |
| **2** | **Master Planning & Doc Prep** | CPM baseline · FSD/SOW · Resource Plan · vendor commitments | **24** | 🤖🤖 | Time Box · 50 Reports |
| **3** | **Execution & Unblocking** | Parallel build · Walkthrough sign-off · ground-truth audit | **24** | 👤 | Walkthrough Approval · Undercover Audit · Black Box |
| **4** | **UAT & Go-Live Readiness** | Migration · PenTest · UAT acceptance · go/no-go | **24** | 🔀 | Visitor Pattern (User Proxy) · **Committee De-risking** |
| **5** | **Closure & Hypercare** | Hypercare gap · Lessons KB · contract close · retention release | **18** | 🤖🤖🤖 | Hypercare Gap Analysis |

> **Total:** ~117 sub-tasks · 10 signature methods · 5-phase lifecycle (Waterfall + Agile Hybrid for ThaiGov · Agile-first for ThaiGeneral)
> **Adoption sequence (R04-validated):** **Phase 1 → 5 → 2 → 4 → 3** (easiest-value-first · do NOT adopt 1→2→3→4→5)
> **Mode matrix:** 4 ways to run (live/historical × bid/audit/learning) — declare in `inventory.yaml` at Phase 1 entry

---

## 2. ที่ไปที่มา · Origin Story

### The decade-long question

คุณอาร์มทำ PM Thai gov IT มาเกิน 10 ปี · หลายโปรเจค หลาย agency · หลายระดับความสำเร็จ-ล้มเหลว · คำถามที่ค้างใจ:

> **"ทำไมทุกโปรเจคเริ่มต้นเหมือนเริ่มใหม่ทุกครั้ง? Knowledge หายไปไหน?"**

PMBOK 7 · PRINCE2 · Agile — ทุก framework ที่เรียนมามีคุณค่า · แต่ไม่มีตัวไหนที่ **fit ทั้ง:**
- Thai government procurement specifics (TOR · พรบ. · ระเบียบ · acceptance committee dynamics)
- Multi-project context (ไม่ใช่เน้น single-project เหมือน PRINCE2)
- AI augmentation native (frameworks ใหญ่เขียนก่อนยุค LLM)
- Personal toolkit ที่ติดตัวข้ามบริษัท

### Why "personal" framework

WWS เป็น **personal IP** (own IP · own copyright · travels with คุณอาร์ม across employers) — ไม่ใช่ company asset · ไม่ใช่ open framework

**เหตุผล:**
1. **Career portability** — methodology ที่ผมสร้างเอง · ผมพาไปทุกที่ที่ไป
2. **Quality control** — ไม่มี committee ลด IP value
3. **Commercial path** — productize ได้ในอนาคต (license · pitch · consulting practice)
4. **Continuous refinement** — ผมเป็น sole decision-maker · iterate เร็ว

### From private notes to v1.0.0 (timeline)

- **2015-2024** — Field experience · 10+ Thai gov projects · personal notes · ไม่มี framework
- **2026-05-11** — Personal Command Center workspace setup (CLAUDE.md + 04-Memory) เป็น infrastructure
- **2026-05-15** — Decide to formalize · split into ThaiGov-Sector vs ThaiGeneral-Sector (different methodologies needed)
- **2026-05-16** — Sprint: v0.1 → v0.3.3 (5 phases · 13 components · methods restored)
- **2026-05-17** — Sprint cont.: v0.3.4 → **v1.0.0 PRODUCTION RELEASE** · 3 archetype field tests · 47 framework patches · 100% conversion rate
- **2026-05-17 (later)** — v1.0.1 LICENSE scope-boundary correction · HOW-TO-CLONE + Guidebook authored
- **2026-05-17 (final)** — v1.1.0 Global-PM Robustness Sprint · Method #9 Committee De-risking · skill #11 wws-compliance-check · AI-Output Human-Verification checklist
- **2026-05-17 (epilogue)** — v1.2.0 Interactive Onboarding Course (5 lessons · ~2 hr · ltd-ai-101 pedagogy · synthetic SLIS case study)

**Total focused work to v1.0.0:** ~25-30 hours across 3 days (AI-assisted) · would've been ~6-9 months solo without AI

---

## 3. Framework นี้ต่างจาก PMBOK / PRINCE2 / Agile ยังไง

| Dimension | PMBOK 7 | PRINCE2 | Agile/Scrum | **WWS Framework** |
|---|---|---|---|---|
| **Scope** | Universal | Universal | Software-centric | **Thai context-specific** (gov + general) |
| **Lifecycle** | 5 Process Groups | 7 Processes | Iterative sprints | **5 Phases** (Thai-gov-mapped) |
| **AI integration** | None (pre-LLM) | None | Tooling only | **Native** (14 prompts · schemas · eval harness) |
| **Methodology IP** | Best practices | Themes + Principles | Manifesto + ceremonies | **10 signature methods** (Visitor Pattern · Stealth Discovery · Committee De-risking · Tech Lead Interface · etc.) |
| **Learning capture** | Lessons learned doc | End-of-project review | Sprint retro | **F-/L-/I- continuous** (mid-engagement + cross-engagement) |
| **Context-switching** | Single-project focus | Single-project focus | Multi-team possible | **Multi-engagement clone-per-project** |
| **Audit defense** | Process compliance | Process compliance | n/a | **Triangulation** (AI + Stealth Discovery + Documentation) |
| **Mode flexibility** | One mode | One mode | One mode | **4 modes** (live/historical × bid/audit/learning) |

**Cross-walk:** ดู [`ThaiGov-Sector/Rosetta-Stone.md`](ThaiGov-Sector/Rosetta-Stone.md) — WWS phase ↔ PMBOK process ↔ PRINCE2 stage mapping (สำหรับ audit defense + international pitch)

---

# Part II — ปัญหาที่เจอ

## 4. 7 ปัญหาที่ผมเจอซ้ำๆ ในงาน Thai Gov IT

> ทุกปัญหานี้คือ **observed across multiple engagements** · generic enough to share publicly · framework solution mapped ในแต่ละข้อ

### Problem 1 · TOR Ambiguity & Late Discovery
**Pattern:** TOR ระบุ requirement กว้างๆ · ความหมายแท้จริงปรากฏหลังเซ็น contract · scope creep blame ทีม
**Cost:** Average +30-50% effort · contractual penalty risk
**Framework fix:** Phase 1.1 — 9-step TOR ingestion + AI Parser (RAG) + Ambiguity detection prompt + Glossary extraction + **stealth discovery** ก่อนเซ็น

### Problem 2 · Stakeholder Political Dynamics
**Pattern:** Acceptance committee มี member ที่ agenda ขัดกัน · บางคนสนับสนุน บางคนต่อต้าน · ไม่ map ก่อน = approval drift
**Cost:** Walkthrough rejection · delayed sign-off · rework
**Framework fix:** 2-tier stakeholder mapping (Phase 1.1.7) + **Visitor Pattern** persona rotation + **Walkthrough Approval** cadence rules

### Problem 3 · Compliance Gap Surfaces Late
**Pattern:** พรบ. คุ้มครองข้อมูลส่วนบุคคล · ระเบียบจัดซื้อจัดจ้าง · มาตรฐาน ICT ภาครัฐ — gap เปิดเผยตอน audit
**Cost:** Re-design · contract amendment · penalty
**Framework fix:** Phase 1.3 — Compliance Checklist (8 sub-tasks) + AI regulation cross-check prompt + **gap log baselined** before signature

### Problem 4 · Single-owner Bottleneck
**Pattern:** Critical decision รอ 1 คน (PM · architect · client lead) · ทีม block · timeline slip silently
**Cost:** Average 1-3 weeks slip per bottleneck event
**Framework fix:** **Black Box Initiative** method — anti-bottleneck culture · sync-only sessions · multi-owner authority

### Problem 5 · Verification Gap (Vendor Claim vs Ground Truth)
**Pattern:** Vendor / sub-contractor รายงาน "เสร็จแล้ว" · ตรวจจริงพบ partial / mock / wrong env
**Cost:** Discovered at UAT · last-mile blowup
**Framework fix:** **Undercover Audit** method (Phase 3.3) + **50 Reports** triangulation (Phase 1-2) + Hardware/Site Audit 8 sub-tasks

### Problem 6 · Knowledge Loss Between Projects
**Pattern:** จบโปรเจค · ทีมแยกย้าย · lessons learned doc filed away · โปรเจคหน้าเจอปัญหาเดิมซ้ำ
**Cost:** Same mistake costs same money repeatedly · org learning = zero
**Framework fix:** Phase 5.2 — Lessons Learned & **AI Knowledge Base** (RAG architecture) · feeds Phase 1 of next engagement (continuous learning loop)

### Problem 7 · Multi-project Context Switching Cost
**Pattern:** PM รัน 3-5 โปรเจคพร้อม · brain swap cost ~30 min per switch · quality drops · errors compound
**Cost:** Personal burnout · degraded decision quality · missed risks
**Framework fix:** Clone-per-engagement structure + **per-engagement IO-REFERENCE** + AI agents that load context per engagement · ลด swap cost จาก 30 min → 5 min

---

## 5. ปัญหาที่ดูเล็กแต่ทำพังโครงการ

### 5.1 Bid-response document layer confusion
TOR ของลูกค้า · Bid response ของ vendor · Contract ที่เซ็น — **3 documents · 3 truth states** · ทีมจะอ้างไม่ตรงกัน
→ Framework: Phase 1.1.2.5 (deliverable reconciliation) + Bid-Response 3-layer split

### 5.2 Acceptance committee silent veto
Member 1 คน "เงียบๆ ไม่เห็นด้วย" · ไม่พูดในที่ประชุม · ออกมาบล็อกตอน final sign-off
→ Framework: **Stealth Discovery** method · 1-on-1 informal touchpoints · early surface

### 5.3 Test environment ≠ production environment
UAT ผ่าน · Go-live พัง · เพราะ env config ต่าง (DB version · network policy · cert · timezone)
→ Framework: Phase 4 PenTest + UAT 8-sub-task verification + environment diff checklist

### 5.4 Hypercare amputation
จบ UAT · contract ปิด · ลูกค้าเจอปัญหาเดือนหน้า · ไม่มีใครรับผิดชอบ · brand damage
→ Framework: **Hypercare Gap Analysis** method (Phase 5.1) — 5-dim coverage (warranty · SLA · spare parts · training · escalation)

### 5.5 Internal stakeholder ≠ end user
PM cosy กับ procurement / IT lead · ไม่เคยคุย end user · UAT พบ "ใช้งานจริงไม่ได้"
→ Framework: **Visitor Pattern** Curious Learner persona (Phase 1) + User Proxy persona (Phase 4) · explicit role rotation

---

# Part III — วิธีแก้

## 6. 5-Phase Lifecycle Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        WWS Framework — 5 Phases                          │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Phase 1                Phase 2          Phase 3        Phase 4   Phase 5│
│  ┌─────────┐         ┌──────────┐    ┌──────────┐   ┌──────┐  ┌────────┐ │
│  │Pre-Proj │────────►│ Master   │───►│Execution │──►│ UAT  │─►│Closure │ │
│  │  & TOR  │         │ Planning │    │ Unblock  │   │GoLive│  │Hyper-  │ │
│  │ Decoding│         │          │    │          │   │      │  │ care   │ │
│  └────┬────┘         └──────────┘    └──────────┘   └──────┘  └───┬────┘ │
│       │ TOR · RTM · Compliance         Build · Verify    UAT     │     │
│       │ ▲                                                          │     │
│       │ └──────────────── Lessons fed back ─────────────────────┘     │
│       │           (continuous learning loop · F-/L-/I-)               │
│       │                                                                │
│       └─────► 25 sub-tasks · 8 sub-tasks · 24 sub-tasks · 24 · 18  ────┘
│                            (Phase 1 + 2 + 3 + 4 + 5 = ~99-115)           │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

| Phase | Mission | AI Augmentation | Sub-tasks |
|---|---|---|---|
| **1. Pre-Project & TOR Decoding** | ก่อนเซ็น · ถอด TOR ทะลุ · ระบุ compliance gap | 🤖🤖🤖 Highest (RAG · TOR Parser) | 25 |
| **2. Master Planning & Doc Prep** | CPM + FSD + Resource Plan baselined | 🤖🤖 High (CPM scheduler) | 24 |
| **3. Execution & Unblocking** | Build · Walkthrough · Audit (method-driven) | 👤 Human-led (signature methods) | 24 |
| **4. UAT & Go-Live Readiness** | Migration · PenTest · UAT · acceptance | 🔀 Mixed | 24 |
| **5. Closure & Hypercare** | Hypercare + Lessons Learned KB | 🤖🤖🤖 High (RAG KB) | 18 |

### Adoption Sequence (สำคัญ!)

จากงานวิจัย R04 (AI-PMO Gov Traditional) — **อย่า adopt ทีละ phase ตามลำดับ 1→2→3→4→5** เพราะจะติด Phase 2-3 (heaviest content) ก่อนเห็น value

**Adopt ตามลำดับนี้แทน:**
```
Phase 1 (easiest · highest value · AI-heavy)
  ↓
Phase 5 (knowledge capture · low-friction)
  ↓
Phase 2 (planning · foundation for 3-4)
  ↓
Phase 4 (UAT · acceptance discipline)
  ↓
Phase 3 (signature methods · last because most experiential)
```

---

## 7. 10 Signature Methods

WWS Framework แยก **methodology** (cross-phase · how-to) ออกจาก **sub-tasks** (per-phase · what-to-do) — methods คือ **IP differentiator**

### 7.1 Meta-method

**Visitor Pattern** — Persona rotation per phase (5 personas)

| Phase | Persona | Mindset |
|---|---|---|
| 1 | Curious Learner | ถามทุกอย่าง · ไม่ assume |
| 2 | Co-Designer | Plan + negotiate · own + share |
| 3 | QA Sampling Visitor | ตรวจสุ่ม · ไม่บอกล่วงหน้า · evidence-based |
| 4 | User Proxy | คิดแทน end user · ใช้งานจริง |
| 5 | Coach | Mentor · knowledge transfer · gap close |

### 7.2 Operating Cadence Methods (3)

| Method | Purpose | When |
|---|---|---|
| **Walkthrough Approval** | Formal approval ceremony · session-by-session sign-off | Every milestone (Phase 2-4) |
| **Time Box** | Force-decision via fixed-duration constraint | Meeting · review cycle · sprint |
| **Black Box Initiative** | Eliminate single-owner bottleneck · sync-only sessions | Anti-bottleneck culture (all phases) |

### 7.3 Tactical Methods (5)

| Method | Phase | Tagline |
|---|---|---|
| **Stealth Discovery** | 1 | Quiet 1-on-1 to surface political/silent veto early |
| **Undercover Audit** | 1/3/4 | Verify ground truth without alerting target |
| **50 Reports** | 1-2 | Triangulate via 50 small data points (anti-narrative bias) |
| **Hypercare Gap Analysis** | 1/5 | 5-dim coverage (warranty · SLA · spare parts · training · escalation) |
| **Committee De-risking** 🆕 v1.1.0 | 4/5 | Wrap acceptance in regulatory armor — Thai gov พรบ.จัดซื้อ 2560 specific |

**Method docs:** [`ThaiGov-Sector/_methods/`](ThaiGov-Sector/_methods/) (each method = tagline · when-to-use · why-it-works · how-to-execute · anti-patterns · outcome signal)

---

## 8. Continuous Learning Loop (F-/L-/I-)

**The framework's IP moat = adaptation rate · not template library.**

Every engagement must produce 3 types of findings:

| Tag | Meaning | Captured during | Use |
|---|---|---|---|
| **F-** | **Friction** — สิ่งที่ขัดข้องระหว่าง execute | Continuously | Surface to PM · maybe escalate |
| **L-** | **Learning** — สิ่งใหม่ที่ค้นพบ · pattern เกิดซ้ำ | Continuously | Add to glossary · ADR · knowledge base |
| **I-** | **Improvement** — proposal เพื่อปรับ framework | Continuously | Feed back to v1.0.x patch |

**Capture location:** `_engagement/_findings/_findings.md` per engagement (gitignored if customer-sensitive)

**Cycle visualization:**
```
ENGAGEMENT N             FRAMEWORK             ENGAGEMENT N+1
──────────              ─────────               ──────────────
                                                
  Phase 1-5  ──── F-/L-/I- ────►  Patch       Better Phase 1-5
              (during execute)    (between)    (next engagement)
              
  ▲                                                  │
  └────── KB / lessons ◄─── RAG Knowledge Base ◄──── ┘
                            (Phase 5.2 ingestion)
```

**Evidence from v1.0.0:**
- FT#1 OMS: 68 findings · 4.7 per sub-task
- FT#2 Smart Traffic IoT: 21 findings · 1.9 per sub-task
- FT#3 Cybersec Licensing: ~12 findings · 1.5 per sub-task

**Diminishing-returns curve = framework maturity** (not "tests not good enough")

---

## 9. AI Augmentation Strategy

WWS เป็น framework แรกที่ออกแบบให้ **AI-native ตั้งแต่ day 1** · ไม่ใช่ retrofit

### 9.1 Output Contract (Anti-fabrication)

ทุก AI prompt มี:
1. **Markdown prompt** (.md) — instruction + role + output format spec
2. **JSON Schema** (.schema.json · Draft 2020-12) — strict validation
3. **Fixture inputs** (anonymized · 3 tiers: happy · edge · adversarial)
4. **Expected outputs** (golden output for diff)
5. **Eval runner** (validates output vs schema + semantic diff vs expected)

→ **AI cannot fabricate** — output ไม่ผ่าน schema = ทิ้ง · retry กับ different prompt

### 9.2 Data Residency Tiers (L1-L4)

| Tier | Data classification | LLM provider allowed |
|---|---|---|
| **L1** Public | TOR ที่ประกาศ procurement ตามกฎหมาย | Cloud OK (Anthropic · OpenAI) |
| **L2** Internal | Stakeholder list · contract terms (non-sensitive) | Cloud OK with redaction |
| **L3** Confidential | PII · financial detail · architecture | **Ollama local-only** (default) |
| **L4** Restricted | National security · sealed bids | **Ollama local-only** + air-gap recommend |

**Config:** `_shared/eval/config.yaml` · default = `ollama` · cloud requires explicit `acknowledge_cross_border_risk: true`

### 9.3 AI Provider Adapter (Pluggable)

```
_shared/eval/providers/
├── anthropic.py       (Claude · cloud)
├── openai.py          (GPT · cloud)
└── ollama.py          (local · default · L3-L4 safe)
```

→ Switch provider โดยไม่แตะ prompt / schema / fixture · framework portable

---

## 10. Mode Matrix · 4 ways to run framework

**MUST declare ทุก engagement entry** ใน `_engagement/_input/inventory.yaml`

| Run Profile | Intake Mode | Execution Mode | Phase 2-5 Scope | When to Use |
|---|---|---|---|---|
| **Live + Bid** | `live` | `bid` | Full 13 components → Phase 5 | งานใหม่ · pre-bid · live |
| **Live + Audit** | `live` | `audit` | Phase 4-5 reduced (verify-only) | รับช่วงจากเจ้าอื่น · current-state audit |
| **Historical + Audit** | `historical` | `audit` | Phase 4 truncated · Phase 5 lessons-only | Post-mortem · M&A DD |
| **Historical + Learning** | `historical` | `learning` | **Phase 1 only** + findings synthesis | Framework validation · onboarding training |

**Why this matters:**
Historical/archive intake **cannot produce valid Phase 2-5 deliverables** (no live team for walkthrough · no live telemetry for hypercare). รัน Phase 2-5 บน archive = produce **synthetic deliverables** · ไม่ใช่ valid framework run

---

# Part IV — How to Use (Guidelines)

## 11. Reading Order for New Team Member

### Day 1 (2 hours total)

| Order | File | Time | Purpose |
|---|---|---|---|
| 1 | `GUIDEBOOK.md` (this file) | 25 min | Big picture · why + how |
| 2 | `ThaiGov-Sector/ONBOARDING.md` (หรือ ThaiGeneral) | 20 min | Operational onboarding |
| 3 | `ThaiGov-Sector/IO-REFERENCE.md` | 5 min skim | Master flow + sub-task IO |
| 4 | `ThaiGov-Sector/_methods/README.md` | 15 min | 10 methods overview |
| 5 | `ThaiGov-Sector/Rosetta-Stone.md` | 5 min skim | PMBOK / PRINCE2 cross-walk |
| 6 | `ThaiGov-Sector/GLOSSARY.md` | 10 min skim | Thai gov terms + acronyms |
| 7 | `HOW-TO-CLONE.md` | 10 min | Engagement bootstrap procedure |
| 8 | `ThaiGov-Sector/LICENSE.md` | 5 min | Know what you can/can't do |

### Day 2-3 (per-engagement deep-dive)

- Phase READMEs (`Phase-{N}-*/README.md`) per current phase
- Sub-task READMEs ที่ assigned
- Run `_shared/eval/runner.py --smoke` ให้ผ่าน (verify env)

---

## 12. Day-by-day Engagement Playbook

> 💡 **สำหรับ chronological view ที่ละเอียดกว่านี้** — เปิด [`ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md`](ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md) (🆕 v1.4.5) · เน้น operational steps ทุก stage จาก Pre-Award ถึง retention release (เดือนที่ 30) พร้อม sign-off ที่ต้องเก็บ + Progress Report cadence + meeting agenda template

### Day 1 · Setup
1. Clone framework per `HOW-TO-CLONE.md` (15-20 min)
2. Fill `_engagement/ENGAGEMENT.md` (stakeholder · sponsor · contact)
3. Drop TOR / contracts → `_engagement/_input/` (verify `.gitignore` first)
4. **Declare mode** in `inventory.yaml` (live/historical × bid/audit/learning)
5. Configure LLM provider in `_shared/eval/config.yaml`
6. Run smoke test

### Day 2-5 · Phase 1.1 TOR Ingestion
1. **1.1.1 RAW Intake** — classify documents · build inventory
2. **1.1.2 Section Extraction** — every TOR section parsed
3. **1.1.2.5 Deliverable Reconciliation** — TOR ↔ bid response ↔ contract
4. **1.1.3 Bid-Response Layer Detection** — 3 layer split
5. **1.1.4 Requirement Tokenization** — every requirement gets ID
6. **1.1.5 Ambiguity Detection** — AI flag · human verify
7. **1.1.6 Glossary Extraction** — Thai gov terms · acronyms
8. **1.1.7 Stakeholder Discovery** — 2-tier mapping
9. **1.1.8 Clarification Drafting** — questions to send pre-bid

### Day 6-10 · Phase 1.2-1.3 + Phase 2 entry
- 1.2 RTM (Requirement Traceability Matrix) baselined
- 1.3 Compliance Checklist + gap log
- Phase 1 EXIT GATE — run `/wws phase-exit` skill
- Phase 2.0 entry — CPM + FSD start

### Continuous (every day)
- Capture **F-/L-/I-** to `_engagement/_findings/_findings.md`
- Daily standup (when ม engagement) — 5 min · "yesterday · today · blocker"
- Update RAID log (Risks · Actions · Issues · Decisions)

---

## 13. When Stuck · Decision Trees

### "TOR ambiguous · ไม่รู้จะถามอะไร"
→ Use **Stealth Discovery** method · 1-on-1 informal touchpoints
→ Or: `/wws stakeholder-discovery` skill (Socratic interview)

### "Walkthrough rejected · stakeholder disagreement"
→ Check **Walkthrough Approval** method (`_methods/Walkthrough-Approval.md`)
→ Re-run 2-tier stakeholder map · find silent veto

### "Vendor claim doesn't match reality"
→ Use **Undercover Audit** method · unannounced verification
→ Or: **50 Reports** triangulation (50 small data points beat 1 big claim)

### "Can't decide which method"
→ Run `/wws method` skill (8-method picker)
→ Or: read `_methods/README.md` decision matrix

### "Phase exit gate failing"
→ Run `/wws phase-exit` skill (mode-aware checklist)
→ Or: `wws-doctor` agent (health audit)

### "Need to defend framework choice to senior stakeholder"
→ Use `Rosetta-Stone.md` (PMBOK / PRINCE2 cross-walk)
→ Or: `/wws rosetta` skill

---

## 14. Quality Gates · Phase Exit Criteria

### Phase 1 Exit (Live + Bid)
- ✅ TOR analysis complete · ทุก section parsed
- ✅ RTM v1.0 baselined · ทุก requirement → test → owner
- ✅ Compliance gap log + remediation plan
- ✅ Decision: **bid / decline / negotiate scope change**

### Phase 2 Exit
- ✅ CPM baselined · critical path identified
- ✅ FSD signed-off
- ✅ Resource Plan locked · vendor commitments captured

### Phase 3 Exit
- ✅ Build deliverables complete (per WBS)
- ✅ Internal test passed (unit · integration · SIT)
- ✅ Severity-1/2 defects = 0 ค้าง
- ✅ Walkthrough sign-offs collected

### Phase 4 Exit
- ✅ Migration validated (production data parity)
- ✅ PenTest passed (or risk-accepted)
- ✅ UAT acceptance signed
- ✅ Go-live decision: **GO / NO-GO / DELAY**

### Phase 5 Exit
- ✅ Hypercare period ended (incidents converged)
- ✅ Contract closed + final payment
- ✅ Lessons Learned captured + indexed in AI KB
- ✅ PIR (Post-Implementation Review) delivered

---

## 15. Anti-patterns to Avoid

### ❌ Skip Phase 1 because "deadline tight"
→ ทุกครั้งจะคืนหนี้ตอน Phase 4 UAT · cost 10× more
→ **Always run Phase 1** · scope cut elsewhere if time-constrained

### ❌ Don't declare mode
→ Framework ทำงานผิด · Phase 2-5 ผลิต synthetic deliverables
→ **Declare mode in inventory.yaml** · refuse Phase 1 exit without mode

### ❌ Skip F-/L-/I- capture
→ Engagement ไม่ feed กลับ framework · lose continuous learning
→ **Capture continuously** · weekly review minimum

### ❌ Customer data in framework body
→ Privacy violation · scope-boundary leak
→ **Use `_engagement/_input/` (gitignored)** · framework body = generic only

### ❌ Cloud LLM for L3-L4 without acknowledgment
→ Data residency violation
→ **Default ollama** · cloud requires explicit `acknowledge_cross_border_risk: true`

### ❌ Single method dogmatism
→ "ทุกเคสใช้ Stealth Discovery" = method becomes hammer
→ **10 methods · pick per situation** · use `/wws method` skill

### ❌ Phase exit by checklist tick (no critical thought)
→ Tick boxes but real readiness ไม่มี
→ **`wws-doctor` agent** = adversarial health audit before exit

### ❌ Knowledge stays in PM's head
→ Bus factor = 1 · framework value lost when PM leaves
→ **Every decision in ADR · every finding in `_findings.md`**

---

# Part V — Reference

## 16. Framework Maturity & Roadmap

### Current state (2026-05-17)

| Edition | Version | Maturity |
|---|---|---|
| ThaiGov-Sector | v1.4.3 | 🎉 PRODUCTION · scorecard 74/100 · SA Structural Track COMPLETE · 10 methods · Onboarding Course v1.2.0 storytelling (7 lessons · Phase 1-5 walkthroughs · 5 smoke tests) · awaiting U1 external PM trial |
| ThaiGeneral-Sector | v0.5.1 | 🟢 Structural + eval harness + Rosetta · awaiting field test trigger · SA Track port deferred to v0.6+ |

### Confidence levels

| Layer | Confidence | Why |
|---|---|---|
| 5-Phase architecture | 🟢 High | Validated across 3 archetypes (B2B · IoT · Subscription) |
| 10 methods | 🟢 High | Battle-tested across 10+ Thai gov engagements (pre-framework era) · Committee De-risking added v1.1.0 · Tech Lead Interface added v1.3.2 |
| 9 prompts + schemas | 🟡 Medium | Schema-validated · ไม่ยัง live LLM run in production engagement |
| Eval harness | 🟡 Medium | 27 fixtures pass · ยังไม่มี cross-engagement benchmark |
| Continuous learning loop | 🟡 Medium | Mechanism designed · ยังไม่ stress-tested at scale |
| Cross-engagement scaling | ⚪ Low | 0 live engagement · all 3 field tests = synthetic |

### Roadmap (post-v1.0.x)

| Version | Scope | Trigger |
|---|---|---|
| v1.0.x patches | Live-engagement feedback fixes | First real engagement |
| v1.1.0 | Process improvements from L-/I- patterns observed | After 2-3 live engagements |
| v2.0.0 | AI deliverable generator (Project Plan · SRS · FSD auto-gen) | Deferred from current sprint |
| v3.0.0 (vision) | English i18n + International edition (US/EU gov) | After Thai market validation |

---

## 17. License & Commercial Use

**License:**
- **ThaiGov-Sector v1.2.2+ — Dual-license (Open Core)** · [`ThaiGov-Sector/LICENSE.md`](ThaiGov-Sector/LICENSE.md) router · [`LICENSE-OPEN.md`](ThaiGov-Sector/LICENSE-OPEN.md) Apache 2.0 covers methodology + 10 methods + Phase 1 (incl. 1.1.5.5 SA Tech Assumption v1.4.0+) + checklists + diagrams + references + crosswalks + Quick Reference · [`LICENSE-COMMERCIAL.md`](ThaiGov-Sector/LICENSE-COMMERCIAL.md) covers AI prompts + templates (incl. ADR + System Design v1.4.0+) + eval harness + Phase 2-5
- **ThaiGeneral-Sector** — Custom Commercial Source-Available · [`ThaiGeneral-Sector/LICENSE.md`](ThaiGeneral-Sector/LICENSE.md)

**Key terms:**
- ✅ **Read** + study + reference — free for educational + evaluation use
- ✅ **Internal use** — single organization · own engagements
- ❌ **Redistribute** without permission
- ❌ **Modify-and-rebrand** as your own framework
- ❌ **Commercial license sale** without explicit grant from Witchwasin

**Governing law:** Thai law · arbitration via TAI (Thai Arbitration Institute)

**Data residency:** Section 12 — L1-L4 disclaimer · ollama default

**Commercial license inquiry:**
- Email: witchwasin@gmail.com
- Subject: "WWS Framework Commercial License"
- Terms negotiable per engagement scale + sector

**Why custom license (not MIT/Apache):**
Framework เป็น personal IP · ค้ำคอ value proposition คือ "วิธีของคุณอาร์ม" · MIT/Apache = anyone can rebrand · ลด pitch value · ลด commercial path

---

## 18. Where to Find Things

### Root level (this folder · `02-WWSFramework/`)
| File | Purpose |
|---|---|
| `GUIDEBOOK.md` | **This file** · one-source narrative + how-to |
| `HOW-TO-CLONE.md` | Engagement bootstrap procedure (3 scenarios) |
| `README.md` | Folder index + status table |
| `Research/` | Shared knowledge base (R01-R19) |
| `My_project/` | Test bed (synthetic engagements) |

### Edition root (`ThaiGov-Sector/` หรือ `ThaiGeneral-Sector/`)
| File | Purpose |
|---|---|
| `VERSION` | Single source of truth (semver string) |
| `README.md` | Edition overview + structure |
| `CHANGELOG.md` | Released version history |
| `ONBOARDING.md` | First-day for new team member |
| `IO-REFERENCE.md` | Master flow + 115 sub-task IO table + Gantt |
| `GLOSSARY.md` | Thai gov terms + acronyms |
| `LICENSE.md` | Dual-license router (ThaiGov-Sector v1.2.2+) · single-license (ThaiGeneral-Sector) |
| `LICENSE-OPEN.md` | Apache 2.0 full text (ThaiGov-Sector Open Core scope) |
| `LICENSE-COMMERCIAL.md` | Custom Commercial Source-Available (ThaiGov-Sector Commercial scope) |
| `NOTICE.md` | Apache 2.0 NOTICE — attribution for derivatives |
| `QUICK-REFERENCE.md` | "WWS in 30 minutes" short-form entry (ThaiGov-Sector) |
| `ThaiGOV_GuidBook-StepByStep.md` 🆕 v1.4.5 | **Operational PM manual** — chronological 14 stages (Pre-Award → retention release) · input/action/output/sign-off per stage · 7 appendices |
| `Rosetta-Stone.md` | WWS ↔ PMBOK ↔ PRINCE2 cross-walk |
| `_shared/crosswalk/` | ISO 21502:2020 + Thai law (พ.ร.บ.จัดซื้อ · PDPA · DGA) maps |
| `CONTRIBUTING.md` | How to contribute (DCO sign-off · Open Core scope) |
| `GOVERNANCE.md` | BDFL · decision tiers · succession (Open Core scope) |
| `CLA.md` | Contributor License Agreement (dual-license redistribution grant) |
| `CODE_OF_CONDUCT.md` | Contributor Covenant 2.1 |

### Edition internals
| Folder | Contents |
|---|---|
| `_methods/` | 10 signature methods (cross-phase methodology) |
| `_shared/prompts/` | 14 AI prompts (.md) |
| `_shared/prompts/schemas/` | 14 JSON schemas (Draft 2020-12) |
| `_shared/templates/` | 8-9 templates (RAID · MOM · Status · etc.) |
| `_shared/checklists/` | 6 phase-exit checklists |
| `_shared/diagrams/` | 6 swimlane .puml + master flow + README |
| `_shared/eval/` | Eval harness (runner.py · fixtures · expected · providers) |
| `Phase-{1-5}-*/` | Per-phase deep-dive (READMEs · sub-task folders) |

### Skills + Agents (lives in workspace `.claude/`)
| Type | Available |
|---|---|
| **Skills** (10) | wws-init · wws-tor-decode · wws-findings · wws-phase-exit · wws-method-pick · wws-rosetta · wws-fix · wws-stakeholder-discovery · wws-decision-log · wws-pre-handoff-review |
| **Agents** (2) | wws-pm-coach (orchestrator) · wws-doctor (health auditor) |
| **Commands** (1) | `/wws <subcommand>` router |

---

## 📜 Guidebook Version History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-05-17 | Initial release · aligned with ThaiGov v1.0.1 + ThaiGeneral v0.4.6 |
| 1.1.0 | 2026-05-17 | Global-PM Robustness Sprint — 5-Phase Executive Summary table (Gap 1) · Method #9 Committee De-risking added (Section 7.3) · 8 → 9 methods · status line updated to ThaiGov v1.1.0 |
| 1.2.0 | 2026-05-17 | Status line + version banner updated to ThaiGov v1.2.0 · Interactive Onboarding Course note · Origin timeline epilogue added |

---

> **For Updates:** This Guidebook is the framework's "north star" doc · revise when:
> - New phase added (unlikely · 5 phases = locked)
> - New signature method added to `_methods/`
> - Adoption sequence revised based on field evidence
> - Major mode added to mode matrix
>
> Minor patches (v1.x.y) typically don't need Guidebook update unless they change the **what / why** narrative.

---

**Author:** คุณอาร์ม (Witchwasin) · Personal IP · © 2026 All Rights Reserved

**Contact:**
- Email: witchwasin@gmail.com
- Workspace: `~/Documents/GitHub/witchwasin/02-WWSFramework/`
- Commercial license inquiry: subject "WWS Framework Commercial License"

---

*"Framework's IP moat is adaptation, not templates."*
— Continuous Learning Loop principle (`feedback_framework-continuous-learning`)
