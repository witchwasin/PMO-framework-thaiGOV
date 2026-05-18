# Phase 1 — Pre-Project & TOR Decoding

> **Mission:** ก่อนเซ็นสัญญา / รับงานจริง — ถอด TOR ให้ทะลุ, สร้าง RTM, และยืนยัน compliance
> **Mapped to R03 (Thai-Gov-IT-Project-Lifecycle):** Phases 1-6 (Initiation → Vendor Selection)
> **AI Augmentation:** 🤖🤖🤖 Highest priority — TOR Parser, RAG, Compliance Checker
> **📊 Visual flow:** [`../_shared/diagrams/phase-1-swimlane.puml`](../_shared/diagrams/phase-1-swimlane.puml) (Curious Learner persona · render via Lark Docs per `swimlane` skill)
> **📥📤 IO reference:** [`../IO-REFERENCE.md#-phase-1`](../IO-REFERENCE.md) (full sub-task table · maturity Gantt)

---

## 📥 Input → Output (quick)

```
INPUT:  TOR · Contracts · Acceptance Plan · Stakeholder docs
   │
   ├─ 1.1 (9 sub-tasks) ──► inventory · sections · bid-response · 1.1.2.5 · RTM · ambiguity · glossary · stakeholders · clarifications
   ├─ 1.2 (8 sub-tasks) ──► RTM full · with owners · with MoSCoW · baselined
   └─ 1.3 (8 sub-tasks) ──► compliance gap log · sign-off package
   │
OUTPUT: 25 artifacts → Phase 2 + Phase 4 ready
```

## 📊 Maturity Gantt (Phase 1 · 25 sub-tasks)

```
1.1 TOR Ingestion       ███████████░░  10/9 ✅  (incl. 1.1.2 Step 2.5 + 1.1.2.5)
1.2 RTM                 ░░░░░░░░░░░░░   0/8 📝
1.3 Compliance          █░░░░░░░░░░░░   1/8 ✅
─────────────────────────────────────────────────
                       10/25 ✅ battle-tested · 15/25 📝 documented · 0 gaps
```

---

## 🎯 Phase Goal

จบเฟสนี้ → ทีมต้อง **เข้าใจ TOR ระดับลึก** + รู้ requirement ทุกข้อ trace ได้ + ระบุ compliance gap หมดก่อนเซ็น

---

## 🚦 Intake Mode × Execution Mode Matrix (v0.2.2)

> **MUST declare at Phase 1 entry** — กำหนด mode → flow Phase 2-5 ตาม
> **Source:** WWS v0.2.1 field test L-008 (`My_project/00-Project-test/_findings.md`)

| Run profile | Intake mode | Execution mode | Phase 2-5 scope | When to use |
|---|---|---|---|---|
| **Live + Bid** (default) | `live` | `bid` | Full 13 components → Phase 5 | งานใหม่ pre-bid · live engagement |
| **Live + Audit** | `live` | `audit` | Phase 4-5 reduced (verify-only) | งานที่รับช่วงจากเจ้าอื่น · audit current state |
| **Historical + Audit** | `historical` | `audit` | Phase 4 truncated (TOR-promise vs delivery evidence diff) + Phase 5 lessons-learned only | Post-mortem review · M&A due diligence |
| **Historical + Learning** | `historical` | `learning` | **Phase 1 only** + `_findings.md` synthesis | Framework validation · onboarding new team · field test |

### Declaration (mandatory)

ใส่ใน `inventory.yaml` (1.1.1) top-level:

```yaml
intake_mode: live | historical | retrospective
execution_mode: bid | audit | learning
mode_rationale: "Why this mode — 1-2 sentences"
phase_2_5_strategy: full | truncated | skip
```

### Why this matters

Historical/archive intake **cannot produce valid Phase 2-5 deliverables** — CPM needs baseline + actual resource availability, walkthroughs need live team, hypercare needs live incident telemetry. รัน Phase 2-5 บน archive → produce **synthetic deliverables** (fabricated based on outputs), ไม่ใช่ framework validation.

---

## 📥 Phase Entry Criteria

- ได้รับ TOR / RFP / ข้อกำหนดการจ้าง (live) **OR** archive bundle (historical)
- มี approval อนุมัติให้เข้าร่วม / รับงาน (live mode only)
- มี contact ฝั่งผู้ว่าจ้าง (live mode only)
- **Mode declared** per matrix above

## 📤 Phase Exit Criteria

### Live + Bid (default)
- TOR analysis complete (ทุก section parse แล้ว)
- RTM v1.0 — ทุก requirement → test → owner
- Compliance gap log — ระบุ + แผน address
- Decision: **bid / decline / negotiate scope change**

### Live + Audit / Historical + Audit
- TOR + delivered-state inventory complete
- Gap matrix: TOR-promise vs delivery evidence
- Compliance retrospective log
- Decision: **accept-takeover / remediation-required / decline**

### Historical + Learning
- Inventory + section map of all archive documents
- Findings + improvement log (3-layer F/L/I per `_findings.md` template)
- Framework upgrade backlog
- Decision: **N/A** (no live decision — outputs feed framework iteration)

---

## 🧩 Components (3)

| # | Component | AI Augmentation | Method Used |
|---|---|---|---|
| 1.1 | [TOR Ingestion](1.1-TOR-Ingestion/) | 🤖🤖🤖 TOR Parser (RAG) | Stealth Discovery |
| 1.2 | [RTM](1.2-RTM/) | 🤖🤖 RTM auto-gen | (cross-check with Stealth Discovery) |
| 1.3 | [Compliance Checklist](1.3-Compliance-Checklist/) | 🤖🤖 Regulation cross-check | — |

---

## 🤖 AI Strategy ของ Phase นี้

- **RAG architecture** — ingest TOR + พรบ. + ระเบียบ → vector store
- **Output contract** — JSON schema สำหรับทุก AI output (verification-ready)
- **Triangulation** — AI + Stealth Discovery + Documentation review

---

## 🔗 Related

- [`../Research/2026-05-12_AI-PMO-Gov-Traditional-Research.md`](../../Research/2026-05-12_AI-PMO-Gov-Traditional-Research.md) — AI patterns
- [`../Research/Thai-Gov-IT-Project-Lifecycle.md`](../../Research/Thai-Gov-IT-Project-Lifecycle.md) — operational view

## 🚧 Status

**Framework: v0.5.0 (polish-complete · 2026-05-17)** · Phase content first detailed at v0.2.0 (3 components · 24 sub-tasks) · Mode matrix from v0.2.2 · Swimlane diagram v0.4.0 · Schema-backed prompts v0.4.1 · Eval fixtures v0.5.0
