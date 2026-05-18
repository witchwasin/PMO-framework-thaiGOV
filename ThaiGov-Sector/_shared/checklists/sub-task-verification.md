# Universal Sub-Task Verification Checklist

> **CHECKLIST:** Sub-task Verification · v1.0 · 2026-05-16
> **Used in:** End of every sub-task — universal quality gate before declaring "done"
> **Owner:** sub-task executor (PM / AI / team member)

---

## Standard 4-Gate Verification

### Gate 1 — Spec Compliance
- [ ] All `Inputs` listed in sub-task .md available
- [ ] All `Outputs` produced (no missing artifacts)
- [ ] Every step in `Step-by-Step Procedure` executed (or explicitly skipped with reason)
- [ ] Time spent vs `Effort` estimate logged (if delta > 50%, log as friction)

### Gate 2 — Quality
- [ ] Output passes sub-task's own `Verification Checklist` items
- [ ] No `TBD` / `<placeholder>` in final output
- [ ] Cross-references resolve (no broken links)
- [ ] Schema-conformant if YAML output (validate against template in `_shared/templates/`)

### Gate 3 — Anti-pattern Check
- [ ] Reviewed sub-task's `Anti-patterns` section · none triggered
- [ ] AI output (if any) spot-checked by human per anti-pattern guidance

### Gate 4 — Handoff
- [ ] Next sub-task can consume output (Inputs of next = Outputs of this)
- [ ] Cross-references updated in `Cross-References` section if new dependencies found
- [ ] Findings logged in `_findings.md` (if test-mode) — 3-layer F/L/I per `feedback_framework-continuous-learning.md`

---

## AI-Augmentation Specific (if AI prompt used)

- [ ] Prompt copied from `_shared/prompts/<NN>-<name>.md`
- [ ] Input format matches prompt's `[INPUT]` section
- [ ] Output format conforms to prompt's `[FORMAT CONSTRAINT]`
- [ ] Human review: anti-pattern guidance from prompt's "Verification" section applied
- [ ] Confidence threshold met (typically ≥85 for non-critical, 100% spot-check for §S08 criteria + §S09 penalty)

---

## Privacy + Compliance (always)

- [ ] No customer-identifiable info in shared outputs (CB-16)
- [ ] Personal data (PDPA) flagged + protected if processed
- [ ] Workspace boundary respected (CB-17 — no cross-workspace writes)

---

## Common Skips (when OK to deviate)

- Skip Gate 4 if sub-task is exit point (e.g., end of phase)
- Skip AI section if sub-task is human-only (no prompt template)
- Skip schema validation if output is free-form MD (not YAML)

---

## Cross-References
- Each sub-task: own `Verification Checklist` section
- Templates: `_shared/templates/`
- Prompts: `_shared/prompts/`
- Findings: per-engagement `_findings.md` (if applicable)
