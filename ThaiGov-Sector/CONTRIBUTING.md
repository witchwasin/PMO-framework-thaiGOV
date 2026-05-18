# Contributing to WWS Framework — ThaiGov-Sector Edition

> Thank you for your interest in contributing to WWS Framework · This edition serves **Thai Government IT projects** — high compliance burden + customer-audit defensibility = the bar for change is high.

> 🎯 **Scope:** This document applies to the **Open Core scope** only (Apache 2.0 — see [`LICENSE.md`](LICENSE.md) Section 1.1). Contributions to the Commercial scope (`_shared/prompts/`, `_shared/templates/`, `_shared/eval/`, Phase 2–5) are not accepted via public contribution — those areas are maintained solely by the Owner under [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md).

**License model:** Dual-license — [`LICENSE.md`](LICENSE.md) router · [`LICENSE-OPEN.md`](LICENSE-OPEN.md) (Apache 2.0) · [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md)
**Governance:** [`GOVERNANCE.md`](GOVERNANCE.md)
**CLA:** [`CLA.md`](CLA.md) — DCO sign-off required · dual-license CLA grants Owner the right to redistribute Your contribution under both licenses
**Code of Conduct:** [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)
**Sibling edition:** [ThaiGeneral-Sector](../ThaiGeneral-Sector/CONTRIBUTING.md)

---

## 🚦 Quick Start (TL;DR)

1. **Open an issue first** — describe the problem (Friction · Learning · Improvement) before code
2. **Discuss approach** — wait for maintainer (อาร์ม) acknowledgement
3. **Make change in fork or branch** — follow style + scope-boundary rules
4. **Sign your commit** — `git commit -s` (DCO sign-off mandatory)
5. **PR with template fully filled**
6. **Address review feedback** — maintainer may iterate
7. **Wait for merge** — squash + cherry-pick at maintainer discretion

---

## 📋 What kind of contribution is welcome?

### ✅ High-priority

| Type | Examples | Path |
|---|---|---|
| **Field-test findings** | F-/L-/I- entries from engagement runs (anonymized) | `_findings.md` companion |
| **Method refinement** | Bug fix, anti-pattern addition, evidence ref update | `_methods/*.md` |
| **Prompt accuracy** | Improve precision, reduce hallucination, add few-shot | `_shared/prompts/*.md` + schema |
| **Schema correctness** | Fix loose schema, tighten output contract | `_shared/prompts/schemas/*.schema.json` |
| **Checklist additions** | New audit / compliance item discovered in field | `_shared/checklists/*.md` |
| **Documentation fixes** | Typo, broken link, outdated reference | any `.md` |
| **Compliance hardening** | New regulatory tie-in, gap closure (PDPA / DGA / ITA) | various |
| **Sample fixtures** | New synthetic fixtures for eval coverage | `_shared/eval/fixtures/*` |
| **Rosetta refinement** | Better PMBOK / PRINCE2 mapping | `Rosetta-Stone.md` |

### ⚠️ Discuss first (issue → ADR before PR)

- New phase / new component / new sub-task → architectural change
- New method (`_methods/`) → impacts framework identity
- Breaking schema change → impacts all downstream eval + adopters
- LICENSE / GOVERNANCE / CLA modification
- Tool / language stack change in eval harness

### ❌ Out of scope (will be closed)

- Customer-specific content (names, screenshots, real TOR) — **CB-16 violation**
- Engagement-specific business logic — keep at adopter clone level
- Personal preference styling without rationale
- Non-Thai-government context features → contribute to [ThaiGeneral-Sector](../ThaiGeneral-Sector/) instead
- Auto-formatting / mass rename PRs without prior discussion

---

## 🔁 Contribution Workflow

### Step 1 — Open Issue (mandatory for non-trivial changes)

**Issue types** (template will guide):

```
F-FINDING       Field-test friction discovered
L-LEARNING      Pattern / insight from engagement
I-IMPROVEMENT   Concrete upgrade proposal
BUG             Reproducible defect
DOC             Documentation fix
COMPLIANCE      Regulatory / PDPA / DGA / ITA gap
QUESTION        How-to / clarification
```

For improvements that affect **architecture / methods / licensing** → open as **ADR proposal** (see [`GOVERNANCE.md`](GOVERNANCE.md) § Decision-Making).

### Step 2 — Discussion + Approach Sign-off

Maintainer (or delegate reviewer) will:
- Confirm scope is in-scope
- Suggest target version (v0.X.Y)
- Pair the issue with related findings / ADRs
- Approve approach → unblock PR

### Step 3 — Implementation (branch / fork)

#### Branch naming
```
<type>/<issue-number>-<short-slug>

Examples:
  feat/47-add-2-tier-stakeholder-validator
  fix/82-prompt-04-fabrication-edge-case
  docs/91-clarify-mode-matrix
```

#### Commits — DCO sign-off mandatory
```bash
git commit -s -m "feat(prompts): add anti-fabrication clause to prompt 04 (#47)"
```
Sign-off adds `Signed-off-by: Name <email>` — confirming you have the right to submit the contribution under this project's license (see [DCO text in CLA.md](CLA.md#developer-certificate-of-origin-dco-11)).

#### Substantive contributions: also sign formal CLA
For contributions ≥ 50 LOC, methods/prompts/schema additions, or corporate contributions → sign individual or corporate CLA per [`CLA.md`](CLA.md).

### Step 4 — Style & Conventions

#### Markdown
- UTF-8 · LF line endings · no trailing whitespace
- ATX-style headings (`#`, `##`)
- Lists: `-` for unordered · `1.` for ordered
- Code fences with language tag (`bash`, `yaml`, `python`, `markdown`)
- Thai-English mixing OK — follow workspace convention (technical jargon in English, narrative in Thai · use "คุณ" prefix for stakeholders)

#### File naming
- Phase / component / sub-task: existing pattern (Title-Case, kebab inside)
- New AI-generated note: `YYYY-MM-DD_Short-Title.md`
- Templates: `<name>.<ext>.tmpl`
- Schemas: `NN-name.schema.json` matching prompt slot

#### YAML schemas
- JSON Schema Draft 2020-12
- `$schema` + `title` mandatory at top level
- `additionalProperties: true` for `_meta` slot · `false` for output contract leaves

#### Prompts
- Format per `_shared/prompts/01-classify-documents.md` reference
- Sections: Purpose · Input · Output schema · Few-shot · CoT (if needed) · Anti-fabrication · Verification checklist
- Anti-fabrication clause **mandatory**: `"If information is not present in the input, output <UNKNOWN> — do NOT fabricate."`

#### Scope-boundary (CB-16 / CB-17)
- **NO customer / engagement / vendor names** in committed files
- **NO real TOR text** — synthetic / sanitized / generic patterns only
- **NO stakeholder PII** (names, contact, role-with-identifier)
- Methods document: generalize · use archetype (e.g., "national EV fleet ERP", not actual customer)

### Step 5 — Test & Verify

Before PR:

```bash
cd 02-WWSFramework/ThaiGov-Sector/_shared/eval/

# Smoke test (no LLM)
python3 runner.py --smoke

# Validate expected outputs vs schemas (no LLM)
python3 runner.py --validate

# If you changed eval harness logic — run pre-flight matrix test (manual)
# If you added new prompt + fixture — confirm new fixture passes --validate
```

Field-test runs (real LLM) are **optional** (LLM costs · provider config required) — but encouraged for prompt-changes.

For framework-content changes:
```bash
cd 02-WWSFramework/
./scripts/health-check.sh ThaiGov-Sector
# (if wws-doctor agent runs) — must close all Tier 1 + Tier 2 findings before PR
```

### Step 6 — Submit PR

Use the PR template (auto-populated):

```markdown
## Summary
<1-3 bullets — what changed + why>

## Linked Issue
Closes #<issue-number> · References F-/L-/I-/ADR-NNNN

## Type
- [ ] feat (new capability)
- [ ] fix (bug)
- [ ] docs (documentation)
- [ ] refactor (no behavior change)
- [ ] perf (performance)
- [ ] test (test addition)
- [ ] chore (housekeeping)
- [ ] compliance (regulatory)

## Scope-Boundary Self-Check (CB-16)
- [ ] No customer / engagement / vendor names
- [ ] No real TOR text (synthetic / generic only)
- [ ] No stakeholder PII

## Test Plan
- [ ] `runner.py --smoke` PASS
- [ ] `runner.py --validate` PASS
- [ ] Manual / matrix test (describe)

## CLA / DCO
- [ ] All commits have `Signed-off-by:` (DCO)
- [ ] Substantive contribution → formal CLA signed (link)

## Reviewer Notes
<anything reviewer should know>
```

### Step 7 — Review + Iterate

Maintainer review focus areas:
1. **Scope boundary** (CB-16/17) — privacy + cross-workspace integrity
2. **Test coverage** — smoke + validate + (if prompt) sample fixture
3. **Schema backward-compatibility** — break only with major version bump
4. **Style consistency** — Thai-English mixing, terminology, file naming
5. **Documentation** — README / CHANGELOG / cross-references updated

Maintainer may:
- Request changes (iterate)
- Suggest splitting into smaller PRs
- Merge as-is (squash)
- Cherry-pick parts + close PR

### Step 8 — Post-Merge

After merge:
- Maintainer updates `CHANGELOG.md` under `[Unreleased]` (or release-day batch)
- Contributor gets credit in commit Co-Authored-By + (optional) `CONTRIBUTORS.md` (future)
- Findings derived from your contribution feed back into `feedback_framework-continuous-learning.md` memory

---

## 🏛️ ThaiGov-Sector-Specific Standards

### Regulatory awareness mandatory

Any contribution touching prompts / methods / checklists / phase content **must** consider:

| Regulation | Relevance | Source |
|---|---|---|
| **พ.ร.บ.การจัดซื้อจัดจ้าง 2560** | Procurement process integrity | Research/ |
| **PDPA 2562** § 28-29 § 41 | Personal data + cross-border | Research/ R04 |
| **ITA (สำนักงาน ป.ป.ช.)** | Transparency / integrity | Research/ |
| **ระเบียบกระทรวงการคลัง** | Government accounting + procurement | Research/ |
| **DGA Cloud First** | Data classification (Tier 1-3) | Research/ R12 |
| **พ.ร.บ.มั่นคงไซเบอร์ 2562** | Critical info infrastructure | Research/ R15 |
| **พ.ร.บ.การรักษาความมั่นคงปลอดภัยฯ (มติ ครม.)** | Government info security | Research/ |

PRs that **could** affect compliance → tag `compliance-review` label + cite relevant regulation in PR body.

### Cross-border data warnings

If contribution touches `_shared/eval/` or any LLM-pipe component:
- Default safe: in-country (Ollama)
- Cloud opt-in must include warning + acknowledge mechanism
- See v0.6.0 L1-L4 reference implementation

### Audit-defense priority

Contributions are valued in proportion to **audit defensibility**:
- Evidence-based prompt change > opinion-based wording
- Generalized method pattern (with anti-patterns) > specific recipe
- Cross-referenced (R##, ADR, finding) > standalone

---

## 🤝 Recognition

- Every merged PR → commit `Co-Authored-By:` line (per request)
- Substantive contributions (5+ merged PRs · or major method/prompt authoring) → invited as **trusted reviewer** (see [`GOVERNANCE.md`](GOVERNANCE.md))
- Field-test contributions → cited in `_findings.md` + (future) `CONTRIBUTORS.md`

---

## ❓ Questions

Open a `QUESTION` issue or contact maintainer: witchwasin@gmail.com (subject: "WWS Framework Contribution")

Thank you for helping evolve the framework 🙏
