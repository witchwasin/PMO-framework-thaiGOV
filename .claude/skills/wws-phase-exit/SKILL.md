---
name: wws-phase-exit
description: Phase exit gate runner — load mode-aware checklist (live+bid / live+audit / historical+audit / historical+learning) + verify exit criteria + summarize findings + decide go/no-go to next phase. Trigger keywords - "phase exit", "phase 1 exit", "exit gate", "phase gate", "checklist exit", "ปิด phase", "phase done", "next phase"
origin: WWS Framework (inspired by PRINCE2 Stage Boundary + OMC `verify`)
version: 0.2.0
triggers:
  - "phase exit"
  - "phase 1 exit"
  - "exit gate"
  - "phase gate"
  - "checklist exit"
  - "ปิด phase"
  - "phase done"
  - "next phase"
related_skills:
  - wws-pre-handoff-review
  - wws-findings
  - wws-decision-log
  - wws-method-pick
  - wws-tor-decode
---

# WWS Phase Exit Skill

> **Domain:** Phase boundary verification (Phase 1 → 2, 2 → 3, ...)
> **Inspired by:** PRINCE2 Stage Boundary (SB) · oh-my-claudecode `verify` skill
> **Source of Truth:** `02-WWSFramework/ThaiGov-Sector/_shared/checklists/phase-{1-5}-exit.md`

---

## 🎯 When to use

- จบ Phase X · พร้อม move to Phase X+1
- Mid-phase pivot decision (historical-mode early exit)
- Audit response — "framework บอกว่า Phase 1 เสร็จยัง?"
- Pre-Steering Committee report

## 📋 Mode Matrix (Phase 1 example)

| Intake | Engagement | Checklist file |
|---|---|---|
| Live | Bid-response | `phase-1-exit.md` § Mode A: live+bid |
| Live | Audit | `phase-1-exit.md` § Mode B: live+audit |
| Historical | Audit | `phase-1-exit.md` § Mode C: historical+audit |
| Historical | Learning | `phase-1-exit.md` § Mode D: historical+learning |

→ Mode มาจาก `engagement.yaml` ที่ `wws-init` ตั้ง

## 🔧 How it works

### Step 1 — Load engagement metadata (10 วินาที)
```bash
cat <engagement>/engagement.yaml
# → extract: phase_current, intake_mode, archetype
```

### Step 2 — Load checklist for current phase + mode (10 วินาที)
```bash
CHECKLIST=02-WWSFramework/ThaiGov-Sector/_shared/checklists/phase-${PHASE}-exit.md
# → find section matching (intake_mode, archetype)
```

### Step 3 — Iterate exit items (interactive, ~15-30 นาที)
สำหรับแต่ละ item ใน checklist:
- [ ] item statement
  - Evidence: <file path / line>
  - Status: ✅ Pass / ⚠️ Partial / ❌ Fail
  - Note: (ถ้า partial/fail) เหตุผล + plan

### Step 4 — Sub-task verification (universal)
ใช้ `_shared/checklists/sub-task-verification.md` (4-gate):
1. Output exists + schema-valid
2. Findings captured (ถ้าเจอ pain/insight)
3. Cross-references intact
4. Privacy gate (no customer name leak)

### Step 5 — Summary report
```markdown
## Phase ${PHASE} Exit Report — ${ENGAGEMENT_ID}

**Date:** ${YYYY-MM-DD}
**Mode:** ${INTAKE_MODE} + ${ARCHETYPE}
**Result:** ✅ Pass / ⚠️ Conditional Pass / ❌ Fail

### Pass items: X/Y
### Partial/Fail items:
- Item Z — reason + remediation plan

### Findings during phase:
- F-: X (Y resolved)
- L-: X
- I-: X (Z promoted to v0.next)

### Decision:
- [ ] Proceed to Phase ${PHASE+1}
- [ ] Conditional proceed (with mitigation)
- [ ] Halt + remediate
- [ ] Early exit (historical-mode reached natural exit)
```

### Step 6 — Update engagement.yaml
```yaml
phases:
  phase_1:
    exit_date: 2026-05-17
    result: pass
    report: logs/phase-1-exit-report.md
  phase_current: 2
```

## 🚦 Decision Rules

| Pass rate | Action |
|---|---|
| 100% pass | ✅ Proceed |
| ≥80% pass · no blocker | ⚠️ Conditional proceed (document mitigation) |
| <80% OR has blocker | ❌ Halt + remediate |
| Mode = historical+learning, hit natural exit | ✅ Early exit (per L-008 pattern) |

## ⚠️ Anti-patterns

- ❌ Skip mode selection → ใช้ generic checklist ที่ irrelevant
- ❌ Mark "Pass" โดยไม่มี evidence → audit ตามไม่ได้
- ❌ Ignore F-### Blocker เพื่อรีบ proceed → tech debt explosion
- ❌ Phase exit report ไม่ commit → ไม่มี traceability
- ❌ Customer name ใน report → leak risk

## 🤖 AI Augmentation

- **Auto-fill evidence** — AI scan output files + suggest evidence ref
- **Severity classification** — AI ดู F-### · suggest blocker / major / minor
- **Decision recommendation** — AI summarize state + recommend pass/conditional/halt
- ⚠️ Final sign-off = human (CB-18)

## ✅ Exit Criteria (for the exit skill itself)

- ✅ Checklist mode-correct
- ✅ ทุก item มี status + evidence
- ✅ Findings summary appended
- ✅ Decision logged + `engagement.yaml` updated
- ✅ Report committed (if eligible repo)

## 🔗 Cross-References

- Checklists: `02-WWSFramework/ThaiGov-Sector/_shared/checklists/`
- Mode source: `engagement.yaml` (set by [`wws-init`](../wws-init/SKILL.md))
- Findings: [`wws-findings`](../wws-findings/SKILL.md)
- TOR decode: [`wws-tor-decode`](../wws-tor-decode/SKILL.md)
- Method context: [`wws-method-pick`](../wws-method-pick/SKILL.md)
