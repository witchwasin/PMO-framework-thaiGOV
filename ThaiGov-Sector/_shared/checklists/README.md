# Shared Checklists Library

> Phase-agnostic checklists — Quality gates, compliance, hand-off

---

## 📂 Active Checklists (v1.1.0+ · 7 files)

| Checklist | Purpose | Frequency |
|---|---|---|
| [`phase-1-exit.md`](phase-1-exit.md) | End of Pre-Project & TOR Decoding · before Master Planning | Once per engagement |
| [`phase-2-exit.md`](phase-2-exit.md) | End of Master Planning · before Execution | Once per engagement |
| [`phase-3-exit.md`](phase-3-exit.md) | End of Execution · before UAT/Go-Live | Once per engagement |
| [`phase-4-exit.md`](phase-4-exit.md) | UAT & Go-Live readiness · production cutover gate | Once per engagement |
| [`phase-5-exit.md`](phase-5-exit.md) | Closure & Hypercare exit · acceptance + lessons-learned | Once per engagement |
| [`sub-task-verification.md`](sub-task-verification.md) | Universal verification template (every sub-task) | Per sub-task |
| [`AI-Output-Human-Verification.md`](AI-Output-Human-Verification.md) 🆕 v1.1.0 | Human-verify checklist หลัง AI prompt 01-09 (Top-10 Never-Miss fields · per-prompt field-level checks) | Per AI prompt batch |

---

## 📝 Checklist File Format (standard)

```markdown
# Checklist: <name>

**Owner role:** PM / Lead / Architect / Tester
**Use:** when / before / after [event]
**Pass criteria:** all ✅ OR explicit waiver with reason

---

## Items

- [ ] Item 1 — short description
  - Evidence required: ...
  - Failure handling: ...
- [ ] Item 2 — ...

---

## Waiver Process

If item cannot be completed:
1. Document reason
2. Get approval from <role>
3. Add to RAID log
4. Set re-check date
```

---

## 🚧 Status

**v1.1.0 (2026-05-17)** · 7 checklists (5 phase-exit + 1 universal sub-task verification + AI-Output Human-Verification post-v1.0.1 critique fix)
**v0.3.0 (2026-05-16) — Fully populated** · 6 checklists in place
