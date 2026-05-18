---
name: wws-findings
description: Capture findings ในรูปแบบ F-/L-/I- (Friction/Learning/Improvement) — append-only log สำหรับ continuous learning loop ของ WWS Framework. ตอบโจทย์ "framework's IP moat = adaptation". Trigger keywords - "findings", "F-/L-/I-", "capture learning", "framework feedback", "_findings.md", "continuous learning", "Friction Learning Improvement", "เจอ pain", "เจอ pattern"
origin: WWS Framework (inspired by ECC `continuous-learning-v2`)
version: 0.2.0
triggers:
  - "findings"
  - "F-/L-/I-"
  - "capture learning"
  - "framework feedback"
  - "_findings.md"
  - "continuous learning"
  - "Friction Learning Improvement"
  - "เจอ pain"
  - "เจอ pattern"
related_skills:
  - wws-decision-log
  - wws-phase-exit
  - wws-pre-handoff-review
  - wws-tor-decode
  - wws-method-pick
---

# WWS Findings Skill

> **Domain:** 3-layer findings capture (Friction · Learning · Improvement)
> **Inspired by:** `continuous-learning-v2` (ECC) — atomic instincts + confidence scoring
> **Per Memory:** `feedback_framework-continuous-learning.md` — framework adapts, not just templates
> **Source of Truth:** `<engagement>/_findings.md`

---

## 🎯 When to use

- เจอ pain point ระหว่าง execute framework → **F-###**
- เจอ pattern ที่ framework ไม่คาดคิด → **L-###**
- มี idea ปรับ framework → **I-###**
- หลังจบ sub-task ทุกครั้ง (post-task ritual)
- ก่อน phase exit (summary update)

## 📐 The 3-Layer Model

### Friction (F-###) — pain / blocker
```markdown
### F-### · YYYY-MM-DD HH:MM · <Sub-task ID> · <Title>
**Type:** [Template gap / Prompt accuracy / Tooling missing / Instruction clarity / Time overrun]
**Severity:** [Blocker / Major / Minor / Suggestion]
**What happened:** ...
**Workaround:** ...
**Links:** L-### · I-### (ถ้า derive)
```

### Learning (L-###) — pattern / insight
```markdown
### L-### · YYYY-MM-DD HH:MM · <Sub-task ID> · <Pattern title>
**Observation:** สิ่งที่ framework ไม่คาดคิด
**Generalizable?:** Yes (น่าจะเกิดซ้ำ) / No (one-off)
**Implication:** สอนอะไรกับ framework / future projects
```

### Improvement (I-###) — concrete upgrade
```markdown
### I-### · YYYY-MM-DD HH:MM · <Sub-task ID> · <Improvement title>
**Source:** F-### / L-### / both
**File to update:** `path/to/file.md`
**Change:** เปลี่ยนอะไร · ทำไม
**Priority:** [v0.X.X target version]
**Effort:** [trivial / 1h / day]
```

## ⚡ Two Modes — Quick vs Full

> **Pattern adopted from ECC `skill-stocktake`** — match cadence ของ engagement state

### Mode A — Quick (during active engagement · daily/weekly)

- **When:** sub-task เพิ่งจบ · เจอ friction กลางทาง · daily/weekly review
- **Effort:** ≤ 5 นาที per entry
- **Scope:** 1 finding at a time (F- OR L- OR I-)
- **Required fields:** layer · timestamp · sub-task ID · severity · title · 2-3 lines body
- **Skip OK:** cross-link · roadmap promotion · cross-engagement aggregation
- **Trigger:** "เจอ pain", "F-XXX", "บันทึก finding"

### Mode B — Full (phase-exit · cross-engagement distill · quarterly)

- **When:** ก่อน phase-exit · cross-engagement retro · quarterly framework health check
- **Effort:** 30 นาที-2 ชม per session
- **Scope:** full sweep + clustering + roadmap promotion
- **Required:**
  - Full templates filled (F + L + I cross-linked)
  - Cluster L-### → identify pattern theme
  - Promote I-### → CHANGELOG Unreleased section
  - Cross-engagement aggregation: L- ที่ `Generalizable: Yes` × 2+ engagements → framework upgrade candidate
- **Trigger:** "phase exit findings", "cross-engagement distill", "quarterly retro", "framework health"

### Mode selection rule
```
ถ้า session goal = "บันทึกแค่อันเดียว" → Quick
ถ้า session goal = "summary + promote + cluster" → Full
ถ้า ambiguous → ถาม user
```

---

## 🔧 Workflow

### Step 1 — Determine layer (10 วินาที)
```
ถ้า "ติดขัด" → F-
ถ้า "เพิ่งรู้" → L-
ถ้า "ควรแก้" → I-
หนึ่ง event อาจมีหลาย layer (F-001 → L-001 → I-001-003)
```

### Step 2 — Open `_findings.md` + find next number
```bash
grep -E "^### F-[0-9]+" <engagement>/_findings.md | tail -1
# → next = current + 1
```

### Step 3 — Append entry (newest at top of "Entries" section)
```
ใช้ template ข้างบน · fill in ทุก field · save
```

### Step 4 — Update Summary Counters (ที่หัวไฟล์)
```
ตาราง Phase 1 | Phase 2 | ... → +1 ใน column ที่ถูก
```

### Step 5 — Cross-link (ถ้า derive)
- F-001 ทำให้รู้ L-002 → ใส่ `Links: L-002` ใน F-001
- L-002 → I-005 → ใส่ `Source: L-002` ใน I-005

### Step 6 — Roadmap promotion (weekly)
- Review I-### ที่เป็น `Priority: v-next`
- Promote เข้า CHANGELOG.md Unreleased section
- Mark "promoted" ใน findings

## 📊 Reporting

### Phase exit summary
```markdown
## Phase 1 Findings Summary

| Metric | Count |
|---|---|
| Sub-tasks exercised | X/Y |
| F- Blocker | 0 |
| F- Major | 3 |
| F- Minor | 4 |
| L- Patterns | 8 |
| I- Improvements proposed | 14 |
| I- Promoted to v0.X.X | 8 |
```

### Cross-engagement insight (post-multi-projects)
- Aggregate L-### across engagements
- L- ที่ `Generalizable: Yes` × 2+ engagements = candidate for framework upgrade

## 🤖 AI Augmentation

ใช้ Claude ช่วย:
- **Classify** — ผมพูด situation · AI แนะนำว่า F-/L-/I-
- **Cluster** — เอา L-### หลายตัวมา cluster เป็น pattern theme
- **Promote** — review I-### ที่ priority match version target · auto-draft CHANGELOG entry

## ⚠️ Anti-patterns

- ❌ Captures ทีหลัง (end-of-week) → ลืม detail
- ❌ Mix F-/L-/I- ใน entry เดียว → searchability ตก
- ❌ ไม่ใส่ Severity → triage ไม่ได้
- ❌ I-### ไม่ระบุ `File to update` → actionable ไม่ชัด
- ❌ Customer name ใน findings → CB-16 violation (anonymize)

## ✅ Quality Gate

ก่อน append entry · self-check:
- [ ] Number unique (ไม่ซ้ำ)
- [ ] Timestamp ใส่
- [ ] Sub-task ID อ้างถูก
- [ ] Severity / Generalizable / Priority ใส่ครบ
- [ ] No customer name / PII
- [ ] Cross-link (ถ้า derived)

## 🔗 Cross-References

- Framework source: `<engagement>/_findings.md`
- Related skill: [`wws-tor-decode`](../wws-tor-decode/SKILL.md) (ใส่ findings ระหว่าง decode)
- Memory: `feedback_framework-continuous-learning.md`
- Inspiration: [continuous-learning-v2 SKILL](https://github.com/everything-claude-code/tree/main/skills/continuous-learning-v2)
- Phase exit: [`wws-phase-exit`](../wws-phase-exit/SKILL.md)
