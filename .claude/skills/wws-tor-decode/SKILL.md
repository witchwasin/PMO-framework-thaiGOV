---
name: wws-tor-decode
description: Guided Phase 1.1 TOR Ingestion — รัน 9 sub-tasks (1.1.1 → 1.1.8) + optional 1.1.9 Tech Scale Scan (SA-owned since v1.3.1) ด้วย AI prompts + schema validation + auto-capture findings. Trigger keywords - "tor decode", "ถอด TOR", "TOR ingestion", "Phase 1.1", "RAW intake", "section extraction", "RTM bootstrap", "tech scale scan", "SA tech scan"
origin: WWS Framework
version: 0.3.1
triggers:
  - "tor decode"
  - "ถอด TOR"
  - "TOR ingestion"
  - "Phase 1.1"
  - "RAW intake"
  - "section extraction"
  - "RTM bootstrap"
  - "tech scale scan"
  - "scale signal"
related_skills:
  - wws-stakeholder-discovery
  - wws-init
  - wws-findings
  - wws-decision-log
  - wws-pre-handoff-review
  - wws-method-pick
---

# WWS TOR Decode Skill

> **Domain:** Phase 1.1 Pre-Project TOR Ingestion (guided workflow)
> **Prerequisites:** `wws-init` done · engagement folder exists · TOR PDF/DOCX ใน `_input/`
> **Source of Truth:** `02-WWSFramework/ThaiGov-Sector/Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion/`

---

## 🎯 When to use

- ได้ TOR แล้ว · พร้อม decode
- Re-run Phase 1.1 หลัง TOR update (clarification reply)
- Smoke test framework กับ TOR ใหม่ (field test mode)

## 📋 9 Sub-tasks Pipeline (+ 1 optional)

```
1.1.1 RAW Intake               → prompt 01-classify-documents
1.1.2 Section Extraction       → prompt 02-section-extraction
1.1.2.5 Deliverable Reconcile  → prompt 03-bid-response-layer-detection
1.1.3 Requirement Tokenization → prompt 04-requirement-tokenization
1.1.4 Ambiguity Detection      → prompt 05-ambiguity-detection
1.1.5 Glossary Extraction      → prompt 06-glossary-extraction
1.1.6 Stakeholder Map          → prompt 07-stakeholder-extraction
1.1.7 Clarification Drafting   → prompt 08-clarification-drafting
1.1.8 Briefing Pack            → synthesize from 1.1.1-1.1.7
1.1.9 Tech Scale Scan (opt) ⚙️ → prompt 10-tech-scale-scan (v1.3.0+)
```

### 🔧 1.1.9 Tech Scale Scan — Optional Sub-task (v1.3.0+ · owner corrected v1.3.1)

> **When to run:** TOR signal scale ใหญ่ (concurrent user · nationwide · multi-integration · public-facing) · ก่อน Phase 2 WBS finalization
> **Owner (since v1.3.1):** **SA (System Analyst) — with PM facilitating session** · was "PM" in v1.3.0 (corrected per D-PCC08 SA persona disambiguation)
> **Why optional:** TOR เล็กๆ (departmental tool · single-tenant) ไม่จำเป็น · ระบบขนาด medium+ ขึ้นไป strongly recommended
> **Skip ถ้า:** Engagement archetype = "internal tool" · TOR ทั้งหมด ≤ 1 chapter · เห็นชัดว่า scale = small
> **v1.4.0 expands:** 1.1.5.5 Tech Assumption Extraction (full SA reading) + 2.1.4 WBS Tech Review (formal SA approval gate) · per D-PCC08

**Output:** `tech-scale-scan.yaml` → feeds Phase 2 WBS Infrastructure Checklist walk-through

## 🔧 How it works (per sub-task pattern)

For each 1.1.X:

### Step A — Load prompt + schema (1 นาที)
```bash
PROMPT=02-WWSFramework/ThaiGov-Sector/_shared/prompts/<XX>-<name>.md
SCHEMA=02-WWSFramework/ThaiGov-Sector/_shared/prompts/schemas/<XX>-<name>.schema.json
```

### Step B — Run via eval harness OR inline (5-30 นาที)
```bash
# Option 1: Production via eval harness
cd 02-WWSFramework/ThaiGov-Sector/_shared/eval
python runner.py --prompt 01-classify-documents --fixture <engagement-input>

# Option 2: Inline (Claude Code direct)
- Load PROMPT + INPUT (TOR PDF/text)
- Generate output as per SCHEMA
- Save to <engagement>/Phase-1-outputs/<step>/<artifact>.yaml
```

### Step C — Schema validate (1 นาที)
```bash
python runner.py --validate --prompt <XX> --fixture <engagement-output>
# → must pass before proceeding to next sub-task
```

### Step D — Capture findings (1 นาที)
ใช้ `wws-findings` skill:
- F-### ถ้าเจอ pain
- L-### ถ้าเจอ pattern ที่ framework ไม่คาดคิด
- I-### ถ้ามี improvement idea

### Step E — Move to next sub-task

## ⚡ Quick-run mode (smoke test, ~50 นาที)

ถ้าไม่ต้องการ full depth (เช่น field test #2):
- Run 1.1.1 + 1.1.2 only
- Capture findings
- Exit early (per L-008 historical-mode pattern)
- Document pivot reason ใน `_findings.md`

## 📤 Outputs (per sub-task)

| Sub-task | Output file | Schema |
|---|---|---|
| 1.1.1 | `inventory.yaml` | `01-classify-documents.schema.json` |
| 1.1.2 | `sections.yaml` + `sections/<id>-extract.txt` | `02-section-extraction.schema.json` |
| 1.1.2.5 | `bid-response-layers.yaml` | `03-bid-response-layer-detection.schema.json` |
| 1.1.3 | `RTM.yaml` (v0.1) | `04-requirement-tokenization.schema.json` |
| 1.1.4 | `ambiguity-queue.yaml` | `05-ambiguity-detection.schema.json` |
| 1.1.5 | `glossary.yaml` | `06-glossary-extraction.schema.json` |
| 1.1.6 | `stakeholders.yaml` | `07-stakeholder-extraction.schema.json` |
| 1.1.7 | `clarification-questions.md` | `08-clarification-drafting.schema.json` |
| 1.1.8 | `briefing-pack.md` | (markdown synthesis) |
| 1.1.9 (opt) | `tech-scale-scan.yaml` | `10-tech-scale-scan.schema.json` |

## 🤖 AI Prompt Loading Pattern

```
ROLE: คุณคือ PM ที่ specialize Thai gov IT
TASK: <จาก prompt file>
INPUT: <TOR text สำหรับ sub-task นี้>
SCHEMA: <JSON Schema เพื่อ validate output>
EXAMPLE: <expected output จาก _shared/eval/expected/>
```

## ⚠️ Anti-patterns

- ❌ Skip schema validation → silent format drift
- ❌ Run sub-task ไม่ตามลำดับ (1.1.3 ก่อน 1.1.2) → dependency break
- ❌ Save output ใน framework folder (ไม่ใช่ engagement) → cross-contamination
- ❌ Trust AI output 100% → CB-16 (Thai gov nuance ที่ AI พลาดต้อง human verify)

## ✅ Exit Criteria (Phase 1.1)

- ✅ 8-9 sub-tasks completed (หรือ early-exit ที่ document แล้ว)
- ✅ ทุก output pass schema validate
- ✅ Findings logged (`_findings.md`)
- ✅ Mode-aware Phase 1 exit checklist (`_shared/checklists/phase-1-exit.md`) ผ่าน
- ✅ Ready for 1.2 RTM consolidation หรือ Phase 1 exit

## 🔗 Cross-References

- Prereq: [`wws-init`](../wws-init/SKILL.md)
- Next: `wws-rtm` (TBD — Phase 1.2)
- Findings: [`wws-findings`](../wws-findings/SKILL.md)
- Method: [`wws-method-pick`](../wws-method-pick/SKILL.md) — แนะนำ Stealth Discovery
- Phase exit: [`wws-phase-exit`](../wws-phase-exit/SKILL.md)
