# WWS Framework — ThaiGov-Sector Edition

> **คุณอาร์ม's Personal PMO Framework for Thai Government IT Projects**
> Travels with คุณอาร์ม across companies · Team-onboardable · Clone-per-engagement · Productizable IP

**Brand:** WWS Framework (Witchwasin's PMO Framework)
**Edition:** ThaiGov-Sector (Thai Government — formerly "Public-Sector")
**Sibling Edition:** ThaiGeneral-Sector (Commercial) — separate, sibling folder
**Owner:** Witchwasin — Author / BDFL
**License model:** Dual-license (Open Core) — Apache 2.0 for methodology · Custom Commercial Source-Available for AI prompts + templates + Phase 2–5 · Copyright © 2026 Witchwasin · see [`LICENSE.md`](LICENSE.md) router

---

## 🎯 Purpose

Framework สำหรับรับงาน **IT ภาครัฐไทย** จบครบทั้ง lifecycle ตั้งแต่ pre-RFP จนถึง closure — codify วิธีการเฉพาะตัวของคุณอาร์ม + AI augmentation ทุก phase

**Designed for:**
- ทีมในอนาคตที่คุณอาร์มจะรวบรวม
- Clone-per-engagement workflow (clone repo → invite team → execute)
- Multi-project orchestration (รับ 2-3 โปรเจคพร้อมกันยังคุมได้)

**Long-term vision:**
- Productize เป็น IP / framework สำหรับ pitch gov agency โดยตรง
- Open-source / commercialize ในวันหนึ่ง

---

## 🏗️ Architecture

```
ThaiGov-Sector/
├── README.md              ← (this file)
├── CHANGELOG.md           ← semver version log
├── LICENSE.md             ← dual-license router (Open Core + Commercial)
├── LICENSE-OPEN.md        ← Apache 2.0 (open core scope · methodology)
├── LICENSE-COMMERCIAL.md  ← Commercial scope (prompts · templates · Phase 2-5)
├── NOTICE.md              ← Apache 2.0 NOTICE file (attribution for derivatives)
├── ONBOARDING.md          ← "first-day" for new team members
├── ThaiGOV_GuidBook-StepByStep.md  🆕 ← Operational PM manual · 14 stages chronological (v1.4.5)
├── GLOSSARY.md            ← Thai gov terms + acronyms
│
├── CONTRIBUTING.md        ← how to contribute (DCO sign-off · PR template)
├── GOVERNANCE.md          ← BDFL · decision tiers · succession plan
├── CLA.md                 ← Contributor License Agreement (DCO + Individual + Corporate)
├── CODE_OF_CONDUCT.md     ← Contributor Covenant 2.1
│
├── Rosetta-Stone.md       ← WWS ↔ PMBOK 7 ↔ PRINCE2 cross-walk
│
├── _shared/               ← reusable assets across phases
│   ├── prompts/           ← AI prompt library (9 prompts)
│   │   └── schemas/       ← JSON Schema (Draft 2020-12) per prompt (9 schemas)
│   ├── templates/         ← templates (RAID, Status, MOM, ฯลฯ — 8 templates)
│   ├── checklists/        ← phase-exit + sub-task verification (6 checklists)
│   ├── scripts/
│   ├── diagrams/          ← 6 swimlanes + master flow (.puml) + README
│   └── eval/              ← prompt eval harness (provider-agnostic LLM · 3 providers · 9 fixtures + expected)
│       └── providers/     ← Anthropic + OpenAI + Ollama adapters (pluggable)
│
├── _methods/              ← signature methodology library (10 methods · cross-phase)
│   ├── Visitor-Pattern.md         ← meta-method (persona rotation per phase)
│   ├── Walkthrough-Approval.md    ← operating cadence (formal approval)
│   ├── Time-Box-Method.md         ← operating cadence (fixed-duration enforcement)
│   ├── Black-Box-Initiative.md    ← operating cadence (anti-bottleneck culture)
│   ├── Stealth-Discovery.md       ← tactical (Phase 1)
│   ├── Undercover-Audit.md        ← tactical (Phase 1/3/4)
│   ├── 50-Reports-Method.md       ← tactical (Phase 1-2)
│   └── Hypercare-Gap-Analysis.md  ← tactical (Phase 1/5)
│
├── Phase-1-Pre-Project-TOR-Decoding/    (3 components)
├── Phase-2-Master-Planning/             (3 components)
├── Phase-3-Execution-Unblocking/        (3 components)
├── Phase-4-UAT-GoLive/                  (3 components)
└── Phase-5-Closure-Hypercare/           (2 components)
```

**Total: 13 components × 5-8 sub-tasks ≈ 80 actionable artifacts** (deep-dive ตามมา)

---

## 🔄 5-Phase Lifecycle

| Phase | Focus | AI Augmentation Priority |
|---|---|---|
| **Phase 1** Pre-Project & TOR Decoding | ถอด TOR + RTM + Compliance check | 🤖 **Highest** — TOR Parser, RAG |
| **Phase 2** Master Planning & Doc Prep | CPM + FSD/SOW + Resource Plan | 🤖 High — CPM scheduler |
| **Phase 3** Execution & Unblocking | Parallel Dev + Walkthrough + Audit | 👤 Human-led |
| **Phase 4** UAT & Go-Live Readiness | Migration + PenTest + UAT | 🔀 Mixed |
| **Phase 5** Closure & Hypercare | Hypercare + Lessons Learned KB | 🤖 High — RAG Knowledge Base |

> Adoption sequence (ง่าย→คุ้มค่า, จาก R04 research): **Phase 1 → 5 → 2 → 4 → 3**

---

## 🚀 How to Use This Framework

### When คุณอาร์มได้งาน Thai gov ใหม่:

```bash
# 1. Clone the framework as a new project repo
git clone <this-repo-url> 2026-XYZ-Gov-Project
cd 2026-XYZ-Gov-Project

# 2. Reconfigure remote + email (per current company)
git remote set-url origin <new-engagement-repo>
git config user.email "<company-email>"

# 3. Invite team members

# 4. Start Phase 1
cd Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion
# → follow README, fill template, run AI prompt
```

### When new team member joins:
1. Read [`../GUIDEBOOK.md`](../GUIDEBOOK.md) — narrative (Why + Problems + Solutions · 25-30 min)
2. Read `ONBOARDING.md` — operational onboarding (20 min)
3. Read `GLOSSARY.md`
4. Read `IO-REFERENCE.md` — Phase IO + sub-task Gantt
5. **Read `ThaiGOV_GuidBook-StepByStep.md`** 🆕 v1.4.5 — chronological 14 stages · "พรุ่งนี้ต้องทำอะไร" (30-40 min)
6. Read current phase README
7. Read assigned component README + checklist
8. Execute

---

## 📚 Foundation

Framework นี้ build บน research ใน `../Research/`:

| Reference | Use |
|---|---|
| R01 PM-Capability-Catalog | Capability checklist (20 PM artifacts) |
| R02 PMBOK-Overview | Governance backbone (12 principles, 8 domains, 5 PG) |
| R03 Thai-Gov-IT-Project-Lifecycle | Operational 17-phase view (mapped to 5-phase here) |
| R04 AI-PMO-Gov-Traditional | AI augmentation patterns + Thai law landscape |
| R05 GovTech-PMO-Repo-5-Phase | Source of 5-phase structure (validated 2026 evidence) |
| R06-R09 PMBOK Deep Dives | Per-KA techniques (WBS, EVM, Quality/Risk, Agile) |
| R10 ChatGPT-Prompt-List | Prompt building blocks (subset → `_shared/prompts/`) |


---

## 🔗 Sibling Framework

- ThaiGeneral-Sector / commercial work → [`../ThaiGeneral-Sector/`](../ThaiGeneral-Sector/)
- Test bed (real TOR validation) → [`../My_project/`](../My_project/)

---

## 📜 Status

- ✅ v0.1.0 — Skeleton complete (13 components scaffolded)
- ✅ v0.2.0 — All 5 phases deep-dived (~27,600 lines)
- ✅ v0.2.2 — Field-test driven upgrade (mode matrix · OCR fallback · bid-response 3-layer split · extended taxonomy S01-S20 · 2-tier stakeholder · 1.1.2.5 deliverable reconciliation)
- ✅ v0.2.3 — `_shared/templates/` (8 templates) + scripts (`generate-section-md.sh`)
- ✅ v0.3.0 — `_shared/` fully populated (9 prompts + 6 checklists on top of v0.2.3 templates)
- ✅ v0.3.1 — Clean-pass: scope boundary locked (engagement names stripped · framework self-contained within `02-WWSFramework/`)
- ✅ v0.3.2 — Folder rename (Public-Sector → ThaiGov-Sector · clearer Thai scope)
- ✅ v0.3.3 — `_methods/` restored (5 methods + README · scope-boundary compliant · Visitor Pattern meta-method authored fresh)
- ✅ v0.3.4 — Bonus methods (Time Box · Hypercare Gap · Black Box — `_methods/` library 5 → 8)
- ✅ v0.4.0 — Visualization layer (6 swimlanes + master flow · 11-rule swimlane compliance · pointers embedded in 5 Phase READMEs)
- ✅ v0.4.1 — Productization base (9 JSON schemas + eval harness scaffold + Rosetta Stone PMBOK7/PRINCE2 cross-walk) — feature-complete
- ✅ v0.5.0 — Polish-complete (LICENSE finalized · LLM integration provider-agnostic 3 providers · 9 sample fixtures + 9 expected outputs · GLOSSARY refreshed)
- ✅ v0.5.1 — Field-test-driven patches (4 high-yield improvements from Field Test #1)
- ✅ v0.5.2 — Cleanup batch (5 remaining improvements · Field Test #1 v0.5.x cycle complete)
- ✅ v0.6.0 — Audit-push patches (6 framework: I-028 CRITICAL 3-way diff · I-030 HIGH escalation gate · I-027 mode revisit · I-024 CPM 3-source · I-029 UAT hard · I-031+I-032 Hypercare 2-tier+SaaS) + L1-L4 data residency
- ✅ v0.6.1 — Field Test #1 FINAL cleanup (4 patches · cycle CLOSED)
- ✅ v0.7.0 — Field Test #2 patches (10 patches · portability across 2 archetypes)
- ✅ v0.7.1 — Phase 5 gov-closure sub-tasks (penalty negotiation · retention release · AMC handoff)
- ✅ v0.8.0 — Field Test #3 patches (4 patches · subscription archetype)
- 🎉 **v1.0.0 — PRODUCTION RELEASE** (3-archetype portability proven · VERSION file = single source of truth · ready for team rollout / commercial license / pitch)
- ✅ v1.0.1 — LICENSE correction (Section 13 employer carve-out removed · CB-17 scope-boundary fix)
- ✅ **v1.1.0 — Global-PM Robustness Sprint** (Method #9 `Committee-De-risking` · skill #11 `wws-compliance-check` · checklist `AI-Output-Human-Verification` · GUIDEBOOK Executive Summary — post-v1.0.1 critique 80%→92% pass for Global PM)

---

## 🤝 Contributing

Framework is **single-author / single-maintainer** at v0.6.x (Bus factor = 1 · Risk #5 in field-test critic findings). Governance docs in place to mitigate:

| Doc | Purpose |
|---|---|
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to propose change · DCO sign-off · PR template |
| [`GOVERNANCE.md`](GOVERNANCE.md) | BDFL model · 4-tier decision process · Trusted Reviewer pool · succession plan |
| [`CLA.md`](CLA.md) | DCO 1.1 + Individual / Corporate CLA templates |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | Contributor Covenant 2.1 + framework-specific privacy clauses |

Roadmap: v0.7.0 = recruit 3+ Trusted Reviewers · v1.0.0 = Open Source path decision (see [`GOVERNANCE.md` § Strategic Decisions](GOVERNANCE.md#-strategic-decisions-bdfl-only--with-adopter-notice))
