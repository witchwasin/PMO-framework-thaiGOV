---
name: wws-fix
description: Auto-apply Tier 1/2 fixes ที่ wws-doctor flag — broken link repair, missing newline, .gitignore entry add, stub file flagging, schema field auto-add. Safe-by-default with dry-run + Tier 3 escalation. Trigger - "wws fix", "auto-fix", "apply fix", "fix tier 1", "fix tier 2", "ซ่อม framework", "fix doctor findings"
---

# WWS Fix Skill

> **Domain:** Auto-fix companion ของ `wws-doctor` agent
> **Source:** อ่าน latest health report → apply approved fixes
> **Inspiration:** ecc `skill-comply` · omc `self-improve` · linter --fix patterns

---

## 🎯 When to use

- หลัง `wws-doctor` flag findings → ต้องการแก้
- Routine cleanup (weekly retro)
- Pre-commit / pre-publish quick-fix
- Schema parity restoration (เพิ่ม schema/expected ที่ขาด)

## 📋 Pre-flight Checklist

- [ ] Health report ล่าสุดมีอยู่ (`02-WWSFramework/health-reports/YYYY-MM-DD_*.md`)
- [ ] อ่าน report — เห็น findings ทั้งหมด
- [ ] Classify Tier (1/2/3) ของแต่ละ finding
- [ ] Confirm scope: ต้องการ fix แค่ Tier 1, Tier 1+2, หรือ all (with escalation)
- [ ] Git working tree clean หรือ stash ก่อน (safety)

## 🛠️ Fix Catalog (by Tier)

### Tier 1 — Safe auto-fix (no confirm needed)

| Finding type | Fix action |
|---|---|
| Trailing whitespace | Strip |
| Missing final newline | Append `\n` |
| Dead link to **moved** file (single candidate found) | Update link |
| `.gitignore` missing standard entry (`_input/`, `*.tmp`, `.DS_Store`) | Append |
| Inconsistent code-fence (` ``` ` vs ` ~~~ `) | Normalize to ` ``` ` |
| YAML frontmatter missing trailing `---` | Append |
| Schema file pretty-print (json indent inconsistency) | Reformat with 2-space |

### Tier 2 — Suggest + confirm

| Finding type | Fix action | Why confirm |
|---|---|---|
| Dead link with **multiple** candidates | Show user · pick | Wrong target = worse than dead |
| Missing schema for new prompt | Generate from prompt body | AI guess — verify |
| Missing expected output for new schema | Generate placeholder | Need real example data |
| Sub-task file <50 lines (stub) | Flag for content fill (no auto-fill) | Content = human work |
| Method file missing section (e.g., "Anti-patterns") | Add empty section heading | Don't fabricate content |
| Frontmatter field missing (`description`) | Generate from filename | AI guess |
| Section reorder per template | Move sections | Disrupts diff history |

### Tier 3 — Escalate to อาร์ม (never auto)

| Finding type | Why escalate |
|---|---|
| Privacy leak (customer name/code) | Need decision: redact / remove / keep as historical |
| Breaking schema change | Affects existing fixtures · need migration plan |
| Cross-edition diverge (intentional?) | Scope question |
| Major coverage gap (Phase X missing) | Scope/roadmap question |
| CHANGELOG inconsistency | Need version decision |

---

## 🔧 Workflow

### Step 1 — Load latest health report
```bash
REPORT=$(ls -t 02-WWSFramework/health-reports/*.md | head -1)
echo "Using report: $REPORT"
```

### Step 2 — Parse findings
```
Extract:
- ❌ Fail items → likely Tier 2/3
- ⚠️ Warn items → likely Tier 1/2
- Categorize per Fix Catalog
```

### Step 3 — Dry-run preview
```
For each finding:
  - Show: file path · current state · proposed change · Tier
  - Group output by Tier
  - Print summary: "Tier 1: N · Tier 2: M · Tier 3: K (escalate)"
```

### Step 4 — Confirm scope
```
Ask user (AskUserQuestion):
  - Apply Tier 1 only? (safe)
  - Apply Tier 1 + 2? (with per-item confirm)
  - Just escalate Tier 3? (no fixes today)
```

### Step 5 — Apply
```bash
# Tier 1: batch apply
for fix in tier1_fixes:
  apply $fix
  log "$REPORT.applied.log"

# Tier 2: per-item confirm + apply
for fix in tier2_fixes:
  show $fix
  ask "Apply? (y/n/skip)"
  if y: apply + log

# Tier 3: print + open issue/decision log entry
for issue in tier3:
  append to "decisions.md" as pending D-PCC-#
```

### Step 6 — Re-run doctor + diff
```bash
bash 02-WWSFramework/scripts/health-check.sh
bash 02-WWSFramework/scripts/health-diff.sh
# → verify fixes improved score
```

### Step 7 — Capture in findings
```markdown
### I-### · YYYY-MM-DD · framework health · Auto-fix sweep
**Source:** wws-doctor report YYYY-MM-DD
**Tier 1 applied:** N (list)
**Tier 2 applied:** M (list)
**Tier 3 escalated:** K (list → decisions.md)
**Score change:** before X → after Y
```

---

## 🤖 AI-Augmented Patterns

### Pattern A — Dead link resolution
```
Input: dead link `[xxx](./foo.md)` in file `path/A.md`
AI scan:
  - Search for similar names: foo.md, foo-v2.md, ../foo.md
  - Rank by edit distance + recency
  - If 1 candidate (similarity > 0.9) → Tier 1 auto-fix
  - If multiple → Tier 2 confirm
  - If none → Tier 2 mark stale link (comment out)
```

### Pattern B — Schema generation from prompt
```
Input: prompt file `10-new-task.md` · no schema
AI:
  - Parse prompt OUTPUT section
  - Generate JSON Schema Draft 2020-12 skeleton
  - Save to schemas/10-new-task.schema.json
  - Mark TODO comments where AI guessed
  - Tier 2 confirm before commit
```

### Pattern C — Privacy redaction (Tier 3)
```
Input: "real customer name" found in CHANGELOG
AI proposes options:
  1. Redact: "real customer name" → "[REDACTED-engagement-A]"
  2. Remove entire bullet (lose historical context)
  3. Keep (if explicit "removed mentions of X" intent)
→ ALWAYS ask อาร์ม · never auto
```

---

## ⚠️ Anti-patterns

- ❌ Auto-fix Tier 3 → trust breach + irreversible
- ❌ Fix in dirty working tree → mix with user's WIP
- ❌ Apply Tier 2 without per-item confirm → bulk error
- ❌ Skip re-run doctor after fix → no verify
- ❌ Fix without latest report → operate on stale state
- ❌ Auto-generate content for stub files → "AI slop" cleanup later

## ✅ Quality Gate

- [ ] Latest report loaded · not stale
- [ ] Git working tree clean หรือ stashed
- [ ] Dry-run shown to user
- [ ] Tier 1: applied + logged
- [ ] Tier 2: per-item confirmed + applied
- [ ] Tier 3: escalated to decisions.md
- [ ] Doctor re-run · score improved
- [ ] Diff report generated
- [ ] Findings captured (I-###)

## 🔗 Cross-References

- Doctor: [`wws-doctor`](../../agents/wws-doctor.md)
- Findings: [`wws-findings`](../wws-findings/SKILL.md)
- Diff tool: `02-WWSFramework/scripts/health-diff.sh`
- Decisions log: `04-Memory/memory/decisions.md`
- Inspiration: ecc `skill-comply` · omc `self-improve`
