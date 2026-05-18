# IO Reference + Maturity Gantt — WWS Framework ThaiGov-Sector

> **Version:** v1.1.0 (2026-05-17 · Global-PM hardened) · **Source of truth:** [`VERSION`](VERSION)
> **Purpose:** Single-page reference for what every sub-task **consumes** + **produces** · plus maturity status (Gantt-style) so team knows where framework is battle-tested vs documented-only

---

## 🎯 How to use this document

| You want to... | Look at... |
|---|---|
| Understand overall framework flow | Master Phase Flow (below) |
| Know what AI prompts produce | Phase 1 sub-task table (most AI-heavy) |
| Plan work in an engagement | Per-Phase Gantt (component progress) |
| Find framework gaps | "Maturity" column = 🚧 or ⏳ |
| See synthetic example artifacts | [`../Onboarding-Course/_case-study/`](../Onboarding-Course/_case-study/) (Project SLIS · safe to read · committed) |

---

## 🗺️ Master Phase Flow

```
┌──────────────────────────────────────────────────────────────────────────────┐
│   INPUT       (TOR · Contracts · Acceptance Plan · Stakeholder docs)         │
└─────────────────────────────────────┬────────────────────────────────────────┘
                                      ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│ PHASE 1  Pre-Project & TOR Decoding                            🤖🤖🤖 Highest │
│ ├─ 1.1  TOR Ingestion (9 sub-tasks · incl. 1.1.2.5)                          │
│ ├─ 1.2  RTM (8 sub-tasks)                                                    │
│ └─ 1.3  Compliance (8 sub-tasks)                                             │
│   ►  inventory · sections · bid-response layers · RTM · ambiguities ·        │
│      glossary · stakeholder map · clarification queue · compliance log       │
└─────────────────────────────────────┬────────────────────────────────────────┘
                                      ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│ PHASE 2  Master Planning                                       🤖🤖 High      │
│ ├─ 2.1  CPM (8 sub-tasks)                                                    │
│ ├─ 2.2  FSD/SOW (8 sub-tasks)                                                │
│ └─ 2.3  Resource Plan (8 sub-tasks)                                          │
│   ►  WBS · CPM diagram · FSD draft · SOW · resource plan · payment trigger   │
└─────────────────────────────────────┬────────────────────────────────────────┘
                                      ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│ PHASE 3  Execution & Unblocking                                👤 Human-led   │
│ ├─ 3.1  Parallel Dev (8 sub-tasks)                                           │
│ ├─ 3.2  Walkthrough Approval (8 sub-tasks)                                   │
│ └─ 3.3  Hardware/Site Audit (8 sub-tasks)                                    │
│   ►  Sprint MOMs · walkthrough sign-offs · vendor commitment trace · audit   │
└─────────────────────────────────────┬────────────────────────────────────────┘
                                      ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│ PHASE 4  UAT & Go-Live                                         🔀 Mixed       │
│ ├─ 4.1  Data Migration (8 sub-tasks)                                         │
│ ├─ 4.2  Security & PenTest (8 sub-tasks)                                     │
│ └─ 4.3  UAT Script & RTM (8 sub-tasks)                                       │
│   ►  Migration scripts · PenTest report · UAT pass · Go-Live sign-off        │
└─────────────────────────────────────┬────────────────────────────────────────┘
                                      ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│ PHASE 5  Closure & Hypercare                                   🤖🤖 High      │
│ ├─ 5.1  Hypercare Gap (9 sub-tasks · incl. v0.7.1 5.1.9)                     │
│ └─ 5.2  Lessons Learned & AI KB (9 sub-tasks · incl. v0.7.1 5.2.7+5.2.9)     │
│   ►  Hypercare analysis · lessons KB · retention release · AMC handoff       │
└─────────────────────────────────────┬────────────────────────────────────────┘
                                      ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│   OUTPUT     (Project closeout · audit-ready evidence · KB seeded)           │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Adoption Sequence (per R04 Research)

> ลำดับที่ effort-effective: **Phase 1 → 5 → 2 → 4 → 3**
> (Phase 5 first to seed KB · then planning · then UAT prep · then execution last)

---

## 📊 Maturity Legend

| Symbol | Meaning |
|---|---|
| ✅ | Battle-tested · validated through 1+ Field Test on real/realistic data |
| 📝 | Documented · full step-by-step procedure exists · ready to exercise |
| 🚧 | Skeleton · template exists but needs deep-dive |
| ⏳ | Gap · framework incomplete · backlog |
| 🆕 | Added v0.7.1+ · gov-closure pain points |

---

## 🟢 Phase 1 — Pre-Project & TOR Decoding (25 sub-tasks)

> AI augmentation: 🤖🤖🤖 Highest · 9 AI prompts run here · most framework value concentrated

### 1.1 TOR Ingestion (9 sub-tasks)

| ID | Sub-task | Input | AI Prompt | Output (file) | Schema | Status |
|---|---|---|---|---|---|---|
| 1.1.1 | RAW Intake | PDF/DOCX TOR + contracts + acceptance plan | `01-classify-documents.md` | `inventory.yaml` | schema 01 | ✅ |
| 1.1.2 | Section Extraction | inventory + working text | `02-section-extraction.md` | `sections.yaml` | schema 02 | ✅ |
| 1.1.2 Step 2.5 | Bid-Response Layer Detection | sections + bid-response doc | `03-bid-response-layer-detection.md` | `bid-response-layer.yaml` | schema 03 | ✅ |
| 1.1.2.5 | Deliverable Reconciliation (3-way) | TOR + Contract + Acceptance Plan | (manual + AI assist) | `deliverable-diff.yaml` | template | ✅ |
| 1.1.3 | Requirement Tokenization | sections | `04-requirement-tokenization.md` | `RTM.yaml` (partial) | schema 04 | ✅ |
| 1.1.4 | Ambiguity Detection | RTM | `05-ambiguity-detection.md` v1.1 | `ambiguities.yaml` | schema 05 | ✅ |
| 1.1.5 | Glossary Extraction | sections | `06-glossary-extraction.md` v1.1 | `glossary-extracted.yaml` | schema 06 | ✅ |
| 1.1.6 | Stakeholder Map | TOR + ambiguities | `07-stakeholder-extraction.md` v1.1 | `stakeholder-map.yaml` | schema 07 | ✅ |
| 1.1.7 | Clarification Drafting | ambiguities | `08-clarification-drafting.md` v1.1 | `clarification-queue.md` | schema 08 | ✅ |
| 1.1.8 | Briefing Pack | all 1.1.x outputs | (manual) | briefing-pack.pdf | — | 📝 |

### 1.2 RTM (8 sub-tasks)

| ID | Sub-task | Input | Output | Status |
|---|---|---|---|---|
| 1.2.1 | Requirement Inventory | 1.1.3 RTM (partial) | `RTM.yaml` (full) | 📝 |
| 1.2.2 | Requirement Normalization | RTM | RTM v2 | 📝 |
| 1.2.3 | Mapping to Deliverable | RTM + 1.1.2.5 diff | RTM linked | 📝 |
| 1.2.4 | Mapping to Test/Acceptance | RTM | test_plan.yaml | 📝 |
| 1.2.5 | Owner Assignment | RTM + stakeholder map | RTM with owners | 📝 |
| 1.2.6 | Priority MoSCoW | RTM | RTM prioritized | 📝 |
| 1.2.7 | Conflict Resolution | RTM + clarification answers | RTM resolved | 📝 |
| 1.2.8 | Baseline Sign-off | RTM final | RTM-baseline.yaml | 📝 |

### 1.3 Compliance Checklist (8 sub-tasks)

| ID | Sub-task | Input | AI Prompt | Output | Status |
|---|---|---|---|---|---|
| 1.3.1 | Regulatory Inventory | TOR + jurisdiction | `09-compliance-check.md` | regulation list | 📝 |
| 1.3.2 | Requirement-Regulation Matrix | RTM + regulations | matrix.yaml | 📝 |
| 1.3.3 | Penalty Analysis | TOR §6 + matrix | penalty-log.yaml | 📝 |
| 1.3.4 | PDPA Data Mapping | RTM | dpia-mapping.yaml | 📝 |
| 1.3.5 | ITA Requirements | TOR + ป.ป.ช. framework | ita-checklist.yaml | 📝 |
| 1.3.6 | Audit Trail Design | RTM + audit reqs | audit-design.md | 📝 |
| 1.3.7 | Compliance Gap Log | all 1.3.x outputs | `09-compliance-check.md` | `compliance-checklist.yaml` | ✅ |
| 1.3.8 | Sign-off Package | gap log + remediations | sign-off-pkg.pdf | 📝 |

**Phase 1 maturity:** 10/25 ✅ battle-tested · 15/25 📝 documented · **0 gaps**

---

## 🟡 Phase 2 — Master Planning (24 sub-tasks)

> AI augmentation: 🤖🤖 High · CPM scheduler · FSD drafter · resource estimator

### 2.1 Master Schedule CPM (8 sub-tasks)

| ID | Sub-task | Input | Output | Status |
|---|---|---|---|---|
| 2.1.1 | WBS Decomposition | RTM | wbs.yaml | 📝 |
| 2.1.2 | Activity Definition | WBS | activities.yaml | 📝 |
| 2.1.3 | Dependency Mapping | activities | dependency-graph.yaml | 📝 |
| 2.1.4 | Duration Estimation | activities | duration-estimate.yaml | 📝 |
| 2.1.5 | Resource Loading | activities + resources | loaded.yaml | 📝 |
| 2.1.6 | Critical Path Analysis | dependencies + duration | cpm-diagram.md | 📝 |
| 2.1.7 | Milestone Linkage (3-source · 2-milestone · 6-งวด variants) | TOR + Contract + Acceptance Plan | milestone-linkage.yaml | ✅ |
| 2.1.8 | Baseline Sign-off | CPM final | cpm-baseline.yaml | 📝 |

### 2.2 FSD/SOW Templates (8 sub-tasks)

| ID | Sub-task | Input | Output | Status |
|---|---|---|---|---|
| 2.2.1 | FSD Outline | RTM | fsd-outline.md | 📝 |
| 2.2.2 | Functional Section Drafting | RTM (functional) | fsd-functional.docx | 📝 |
| 2.2.3 | Non-Functional Spec | RTM (NFR) | fsd-nfr.docx | 📝 |
| 2.2.4 | Integration Spec | RTM (integration) | fsd-integration.docx | 📝 |
| 2.2.5 | Data Spec | RTM (data) | fsd-data.docx | 📝 |
| 2.2.6 | SOW Deliverable List | RTM + งวด structure | sow-deliverables.md | 📝 |
| 2.2.7 | Acceptance Criteria | RTM + test plan | acceptance-criteria.yaml | 📝 |
| 2.2.8 | Review Cycle | FSD draft | review-comments.md | 📝 |

### 2.3 Resource Plan (8 sub-tasks)

| ID | Sub-task | Input | Output | Status |
|---|---|---|---|---|
| 2.3.1 | Skill Inventory | team + WBS | skill-matrix.yaml | 📝 |
| 2.3.2 | Effort Estimation | WBS + skill matrix | effort-estimate.yaml | 📝 |
| 2.3.3 | Assignment | effort + people | assignment.yaml | 📝 |
| 2.3.4 | Capacity Balancing | assignment | balanced-plan.yaml | 📝 |
| 2.3.5 | Skill Gap Plan | gap analysis | training-plan.md | 📝 |
| 2.3.6 | Vendor Coordination | external vendor list | vendor-plan.md | 📝 |
| 2.3.7 | Onboarding Plan | team plan | onboarding.md | 📝 |
| 2.3.8 | Continuity Plan | risk register | continuity.md | 📝 |

**Phase 2 maturity:** 1/24 ✅ · 23/24 📝 · 0 gaps · **needs first live-mode field test to validate**

---

## 🔵 Phase 3 — Execution & Unblocking (24 sub-tasks)

> AI augmentation: 👤 Human-led · methods dominate (Walkthrough · Undercover Audit · Black Box · Time Box)

### 3.1 Parallel Dev Workflow (8 sub-tasks · 📝 all)
3.1.1 Workstream Definition · 3.1.2 Integration Point Mapping · 3.1.3 Dev Cadence · 3.1.4 Code/Config Review · 3.1.5 Integration Testing · 3.1.6 Defect Triage · 3.1.7 Mid-Build Review · 3.1.8 Build Stabilization

### 3.2 Walkthrough Approval (8 sub-tasks · 📝 all)
3.2.1 Walkthrough Calendar · 3.2.2 Pre-walk Prep · 3.2.3 Run the Walk · 3.2.4 Feedback Categorization · 3.2.5 On-the-spot Decision · 3.2.6 Sign-off Capture · 3.2.7 Action Tracking · 3.2.8 Post-walk Comms

### 3.3 Hardware/Site Audit (8 sub-tasks)
| ID | Sub-task | Status |
|---|---|---|
| 3.3.1 | Audit Plan (with v0.7.0 site sampling generator) | ✅ |
| 3.3.2-3.3.8 | Pre-visit · Execution · Inventory · Infra · Discrepancy · Resolution · Sign-off | 📝 |

**Phase 3 maturity:** 1/24 ✅ · 23/24 📝 · 0 gaps

---

## 🟣 Phase 4 — UAT & Go-Live (24 sub-tasks)

> AI augmentation: 🔀 Mixed · UAT generation (AI) + readiness audit (Human + AI)

### 4.1 Master Data Migration (8 sub-tasks)
| ID | Sub-task | Status |
|---|---|---|
| 4.1.1 | Data Inventory (+ v0.7.0 Greenfield mode) | ✅ |
| 4.1.2-4.1.8 | Mapping · Quality Assess · Tooling · Dry-run · Cutover · Validation · Sign-off | 📝 |

### 4.2 Security & PenTest Sign-off (8 sub-tasks)
| ID | Sub-task | Status |
|---|---|---|
| 4.2.1 | Threat Modeling | 📝 |
| 4.2.2 | PenTest Scoping (+ v0.5.2 vendor commitment Step 2.5) | ✅ |
| 4.2.3-4.2.7 | Execution · Triage · Remediation · Re-test · Risk Acceptance | 📝 |
| 4.2.8 | Final Sign-off (+ v0.7.0 multi-clearance gate) | ✅ |

### 4.3 UAT Script & RTM (8 sub-tasks · 📝 all)
4.3.1 UAT Plan · 4.3.2 Script Generation · 4.3.3 Test Data Prep · 4.3.4 Tester Onboarding · 4.3.5 Test Execution · 4.3.6 Defect Cycle · 4.3.7 UAT Walkthrough · 4.3.8 Sign-off

**Phase 4 maturity:** 3/24 ✅ · 21/24 📝 · 0 gaps

---

## 🟠 Phase 5 — Closure & Hypercare (18 sub-tasks)

> AI augmentation: 🤖🤖 High · RAG-based Lessons KB · pattern synthesis

### 5.1 Hypercare Gap Analysis (9 sub-tasks · v0.7.1 expanded)
| ID | Sub-task | Status |
|---|---|---|
| 5.1.1-5.1.4 | Hypercare Plan · War Room · Incident Pattern · SLA Monitoring | 📝 |
| 5.1.5 | Warranty Gap Analysis (5-dim · with v0.7.0 hardware variant · v0.8.0 subscription variant) | ✅ |
| 5.1.6-5.1.8 | Knowledge Transfer · Hypercare Exit · Post-Hypercare Report | 📝 |
| 5.1.9 🆕 | Penalty Negotiation (พ.ร.บ.จัดซื้อ §102) | 📝 (v0.7.1 new) |

### 5.2 Lessons Learned & AI KB (9 sub-tasks · v0.7.1 expanded)
| ID | Sub-task | Status |
|---|---|---|
| 5.2.1-5.2.6 | Lessons Session · Data Collection · Pattern ID · PIR Drafting · Improvement Logging · AI KB Ingestion | 📝 |
| 5.2.7 🆕 | Retention Release Tracking (เงินประกัน 5-10%) | 📝 (v0.7.1 new) |
| 5.2.8 | Knowledge Distribution | 📝 |
| 5.2.9 🆕 | Annual Maintenance Handoff (warranty → AMC) | 📝 (v0.7.1 new) |

**Phase 5 maturity:** 1/18 ✅ · 17/18 📝 · 0 gaps

---

## 📈 Overall Framework Gantt (maturity-by-Phase)

```
Phase 1 Pre-Project & TOR Decoding   ████████████░░░░░░░░░░░░░░░░░░░  10/25 ✅
Phase 2 Master Planning              █░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   1/24 ✅
Phase 3 Execution & Unblocking       █░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   1/24 ✅
Phase 4 UAT & Go-Live                ███░░░░░░░░░░░░░░░░░░░░░░░░░░░░   3/24 ✅
Phase 5 Closure & Hypercare          █░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   1/18 ✅
─────────────────────────────────────────────────────────────────────────────
                                              TOTAL:  16/115 ✅ battle-tested
                                                     99/115 📝 documented
                                                       0/115 ⏳ gaps
```

**Interpretation:**
- 100% sub-task coverage (no gaps · ⏳ = 0)
- 14% battle-tested · mostly Phase 1 (most exercised in field tests)
- 86% documented but not field-tested · expect to convert during live engagement adoption
- **Each live engagement = opportunity to upgrade 📝 → ✅** via F-/L-/I- capture

---

## 🎯 Engagement Progress Tracker (template per-TOR)

Copy this to `<engagement>/PROGRESS.md` when starting new engagement:

```markdown
# Engagement Progress — <engagement-name>

## Phase 1 (24-30 sub-tasks)
- [ ] 1.1.1 RAW Intake
- [ ] 1.1.2 Section Extraction
- [ ] 1.1.2 Step 2.5 Bid-Response Layer (if bid-response doc)
- [ ] 1.1.2.5 Deliverable Reconciliation (if contract or AP)
- [ ] 1.1.3 Requirement Tokenization
- [ ] 1.1.4 Ambiguity Detection
- [ ] 1.1.5 Glossary Extraction
- [ ] 1.1.6 Stakeholder Map
- [ ] 1.1.7 Clarification Drafting
- [ ] 1.1.8 Briefing Pack (skip if historical)
- [ ] 1.2.1-1.2.8 RTM full
- [ ] 1.3.1-1.3.8 Compliance Checklist

## Phase 2 (24 sub-tasks)
...
## Phase 3 (24 sub-tasks)
...
## Phase 4 (24 sub-tasks)
...
## Phase 5 (18 sub-tasks)
...

## Mode declaration
intake_mode: <live|historical|retrospective>
execution_mode: <bid|audit|learning>
phase_2_5_strategy: <full|truncated|skip>

## Status legend
- [ ] Not started
- [~] In progress
- [x] Done
- [-] Skipped (mode-appropriate)
```

---

## 🔗 See also

- [`ONBOARDING.md`](ONBOARDING.md) — First-day team brief (incl. Learning Loop section)
- [`README.md`](README.md) — Framework architecture
- [`Rosetta-Stone.md`](Rosetta-Stone.md) — PMBOK 7 + PRINCE2 cross-walk
- [`_methods/`](_methods/) — 10 signature methods (Committee De-risking added v1.1.0 · Tech Lead Interface added v1.3.2)
- [`_shared/`](_shared/) — prompts · schemas · templates · checklists · diagrams · eval
- [`../Onboarding-Course/_case-study/`](../Onboarding-Course/_case-study/) — Synthetic SLIS engagement (safe to read · learning artifact)
- [`../My_project/`](../My_project/) — Test bed slot (clean state · ready for next field test)
