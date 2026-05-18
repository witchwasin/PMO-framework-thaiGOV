---
name: wws-decision-log
description: Lightweight ADR-NNNN per engagement — capture architectural / scope / methodology decisions พร้อม context + alternatives + consequences. แก้ปัญหา "หลายเดือนผ่านไปจำไม่ได้ว่าทำไมเลือก approach นั้น". Trigger keywords - "บันทึก decision", "ADR", "decision log", "why เลือก X", "เปลี่ยน approach", "log this decision", "ADR-Thai", "บันทึกการตัดสินใจ"
origin: WWS Framework (inspired by everything-claude-code `architecture-decision-records` · adapted for ThaiGov engagement context)
version: 0.1.0
triggers:
  - "บันทึก decision"
  - "ADR"
  - "decision log"
  - "why เลือก"
  - "เปลี่ยน approach"
  - "log this decision"
  - "ADR-NNNN"
  - "เราตัดสินใจว่า"
  - "ตัดสินใจไปแล้วว่า"
related_skills:
  - wws-findings
  - wws-phase-exit
  - wws-tor-decode
  - wws-method-pick
---

# WWS Decision Log Skill (ADR-Thai)

> **Domain:** Architectural / scope / methodology decision capture · per-engagement append-only log
> **Inspired by:** `architecture-decision-records` (ECC) — Michael Nygard's lightweight ADR adapted for AI-assisted Thai gov / commercial PMO
> **Source of Truth:** `<engagement>/_decisions/ADR-NNNN-<slug>.md` + `_decisions/README.md` index

---

## 🎯 When to use

- เลือก option ระหว่าง alternatives ที่มีน้ำหนัก (framework / vendor / methodology / architecture / scope cut)
- ผู้ใช้พูด "เราจะ X แทน Y เพราะ..." / "ตัดสินใจแล้วว่า..." / "เปลี่ยนแผนเป็น..."
- ตอบคำถาม "ทำไมเลือก X?" → อ่าน ADR เดิมก่อน (read mode)
- หลัง Walkthrough Approval (method) ที่มี decision recorded
- หลัง phase-exit gate ที่ต้อง decide go / no-go / pivot
- หลัง finding-driven scope change (จาก `wws-findings`)

## 🚫 Do NOT use for

- Trivial / reversible changes (เปลี่ยนสีปุ่ม, rename variable) — too noisy
- Pure status update (ใส่ใน status report แทน)
- Open issue / RAID item ที่ยังไม่ decide (ใส่ RAID log แทน — promote เป็น ADR เมื่อ decide แล้ว)
- F-/L-/I- findings (ใช้ `wws-findings` แทน)

---

## 📐 ADR Format (Thai-adapted)

```markdown
# ADR-NNNN: <Decision Title>

**Date:** YYYY-MM-DD
**Status:** proposed | accepted | deprecated | superseded by ADR-NNNN
**Engagement:** <code> (e.g., 2026-XYZ-Gov)
**Phase:** Phase 1 / 2 / 3 / 4 / 5 / cross-phase
**Sub-task ref (ถ้ามี):** 1.1.2 / 2.1.3 / ...
**Deciders:** <role only — PM / Sponsor / Architect / Sponsor-rep> (no PII per CB-16)
**Reversibility:** [easy | moderate | hard | irreversible]

## Context

ทำไมต้องมี decision นี้ · constraint / force / trigger event อะไร
(2-5 ประโยค — สั้นๆ ตรงประเด็น)

## Decision

ตัดสินใจอะไร (1-3 ประโยค)

## Alternatives Considered

### Alternative 1: <name>
- **Pros:** ...
- **Cons:** ...
- **Why rejected:** specific reason

### Alternative 2: <name>
- **Pros:** ...
- **Cons:** ...
- **Why rejected:** specific reason

## Consequences

### Positive
- ...

### Negative / Trade-off
- ...

### Risks (+ Mitigation)
- Risk: ... → Mitigation: ...

## Evidence / Source

- MOM ref: `<path>` / link
- TOR section: S## · clause X.Y
- Stakeholder ask: <role> · <date>
- Research ref: R## / external link

## Links

- Findings: F-### · L-### · I-### (จาก `_findings.md`)
- Supersedes: ADR-NNNN (ถ้ามี)
- Related: ADR-NNNN (ถ้ามี)
```

---

## 📁 Folder Convention

```
<engagement>/
└── _decisions/
    ├── README.md              ← index table + status legend
    ├── template.md            ← copy-paste template
    ├── ADR-0001-<slug>.md
    ├── ADR-0002-<slug>.md
    └── ...
```

**Slug rule:** kebab-case · ≤ 50 chars · describe outcome (e.g., `adopt-pgvector-over-pinecone`, `descope-D087-gift-donation`, `freeze-scrum-team-size`)

---

## 🔄 Workflow

### Mode A — Capture new ADR

**Step 0 — Initialize folder** (first time only)
```
ถ้า <engagement>/_decisions/ ไม่มี:
  ถาม confirm จาก user ก่อน create
  สร้าง: README.md (index) + template.md (blank)
```

**Step 1 — Detect decision moment**
- AI parse conversation: ค้นคำว่า "ตัดสินใจ", "เลือก X แทน Y", "เปลี่ยนเป็น", "we decided", "let's go with"
- ถ้าเจอ + change is **non-trivial + non-reversible-easy** → propose ADR
- ถ้า user pushback ("ไม่ต้อง ADR เรื่องนี้") → skip · จดใน RAID แทน

**Step 2 — Gather context (Socratic, one question at a time)**
```
1. Title decision (1 line)
2. Reversibility — undo ได้ง่ายไหม
3. Context — trigger คืออะไร
4. Alternatives — มี option อื่นที่เคยพิจารณาไหม
5. Why this over alternatives
6. Trade-off / risk ที่ยอมรับ
7. Evidence — MOM/TOR/stakeholder ref
```

**Step 3 — Number assignment**
```bash
ls <engagement>/_decisions/ADR-*.md 2>/dev/null | tail -1
# → next NNNN = current + 1, zero-padded to 4 digits
```

**Step 4 — Write ADR file + update index**
- File: `ADR-NNNN-<slug>.md` per template
- Index `_decisions/README.md`: append row to table

**Step 5 — Cross-link**
- ถ้า decision triggered by F-/L-/I- → cross-link ทั้ง 2 ทาง (ADR ↔ findings)
- ถ้า decision supersedes ADR เดิม → update status เก่าเป็น "superseded by ADR-NNNN"

### Mode B — Lookup (read-mode)

- User: "ทำไมเลือก pgvector?" → `grep -l "pgvector" <engagement>/_decisions/*.md`
- Surface decision context + alternatives → ตอบ user
- ถ้า context เปลี่ยน + ADR เดิม stale → propose new ADR supersede เก่า (ไม่ใช่แก้เก่า)

### Mode C — Audit (phase-exit / handover)

- รวบรวม ADR ทั้งหมดของ phase → ใส่ใน phase-exit summary
- Flag ADR ที่ status ยัง `proposed` ค้าง (ต้องการ formal sign-off)

---

## 📋 Index Table (auto-maintain ใน `_decisions/README.md`)

```markdown
# Decision Log — <engagement>

| # | Date | Title | Phase | Status | Reversibility | Source |
|---|---|---|---|---|---|---|
| ADR-0001 | 2026-05-XX | Adopt pgvector over Pinecone | Phase 3 | accepted | hard | TOR S06.3 + cost analysis |
| ADR-0002 | 2026-05-XX | Descope D087 Gift module | Phase 1 | accepted | easy | MOM 2026-05-07 (sponsor approve) |
| ADR-0003 | 2026-05-XX | ... | Phase 2 | proposed | moderate | pending Steerco |
```

**Status legend:**
- `proposed` — drafted, awaiting formal approval
- `accepted` — signed off, in effect
- `deprecated` — no longer in effect (context changed, not yet replaced)
- `superseded by ADR-NNNN` — replaced

---

## 🤖 AI Augmentation

- **Detect** — scan conversation transcript / MOM / Slack thread → propose "this sounds like ADR-worthy"
- **Draft** — fill in template skeleton + alternatives + risks (user verify ทุก field)
- **Cross-link** — match new ADR กับ findings + previous ADRs automatically
- **Audit** — list ADRs with status `proposed` > 7 days · flag for follow-up

---

## ⚠️ Anti-patterns

- ❌ ADR ทุก decision รวมถึง trivial → noise · ADR fatigue
- ❌ แก้ ADR เก่าหลัง accepted → break audit trail · supersede แทน
- ❌ ไม่ใส่ Alternatives Considered → "ใช่แล้วทำไม decide แค่นี้" ตอบไม่ได้
- ❌ Missing Reversibility tag → ไม่รู้ว่า revisit ได้ง่ายแค่ไหน
- ❌ Customer name / stakeholder PII ใน Deciders field → CB-16 violation (ใช้ role: "PM", "Sponsor-A")
- ❌ ADR เขียนทีหลังเป็นเดือน → context ลืม + rationalization risk

---

## ✅ Quality Gate

ก่อน save ADR · self-check:
- [ ] NNNN ไม่ซ้ำ
- [ ] Status set (proposed / accepted ขั้นต่ำ)
- [ ] Reversibility ใส่
- [ ] Alternatives Considered ≥ 1 (ถ้า 0 = ไม่ใช่ decision จริง · เป็น constraint)
- [ ] Evidence / Source ref ใส่ (MOM / TOR / research)
- [ ] No customer PII (CB-16)
- [ ] Cross-link findings ถ้า derive

---

## 🇹🇭 Thai-Sector Adaptations

- **ThaiGov:** Deciders มัก = "ประธานคณะกรรมการ / PM ฝั่งผู้ว่าจ้าง / Sponsor" — บันทึก role + ref MOM (ห้าม PII)
- **ThaiGov:** ADR ที่ scope change กระทบงวดงาน → ต้อง cross-ref กับ `_findings.md` I-### + ระเบียบกระทรวงการคลังว่าด้วยการเปลี่ยน scope
- **ThaiGeneral:** ADR ที่กระทบ Sprint capacity → cross-link sprint-plan + retro entry

---

## 🔗 Cross-References

- Source: `<engagement>/_decisions/ADR-NNNN-*.md`
- Index: `<engagement>/_decisions/README.md`
- Related skills:
  - [`wws-findings`](../wws-findings/SKILL.md) — F-/L-/I- → ADR promotion path
  - [`wws-phase-exit`](../wws-phase-exit/SKILL.md) — phase-exit audit
  - [`wws-method-pick`](../wws-method-pick/SKILL.md) — method choice = ADR-worthy
  - [`wws-tor-decode`](../wws-tor-decode/SKILL.md) — scope/descope = ADR-worthy
- Memory: `decisions.md` (workspace-level decisions ใช้ format เดียวกัน)
- Inspiration: ECC `architecture-decision-records` SKILL
- Pattern: Michael Nygard "Documenting Architecture Decisions" (2011)
