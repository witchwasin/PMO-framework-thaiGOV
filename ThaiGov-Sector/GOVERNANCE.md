# Governance — WWS Framework · ThaiGov-Sector Edition

**Version:** 2.0 (2026-05-17 · dual-license update)
**Sibling edition:** [ThaiGeneral-Sector GOVERNANCE](../ThaiGeneral-Sector/GOVERNANCE.md)
**License model:** Dual-license — [LICENSE.md](LICENSE.md) router · [LICENSE-OPEN.md](LICENSE-OPEN.md) (Apache 2.0) · [LICENSE-COMMERCIAL.md](LICENSE-COMMERCIAL.md)
**Companion docs:** [CONTRIBUTING.md](CONTRIBUTING.md) · [CLA.md](CLA.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

> 🎯 **Scope:** This governance document applies to the **Open Core scope** (Apache 2.0). The Commercial scope is governed solely by the Owner under [LICENSE-COMMERCIAL.md](LICENSE-COMMERCIAL.md) and is not subject to community governance.

---

## 🎯 Purpose

Establish **how decisions are made** in WWS Framework's ThaiGov-Sector edition · who decides · how to handle disagreement · succession plan (Risk #5 mitigation).

---

## 👤 Roles

### BDFL — Benevolent Dictator For Life (current)

| Role | Person | Scope |
|---|---|---|
| **Founder / BDFL** | คุณอาร์ม (Witchwasin) | Final say on all framework direction + license + governance changes |

The framework is currently a **single-author / single-maintainer** project (Bus factor = 1). This governance doc exists to (a) reduce risk if maintainer disappears, (b) onboard reviewer pool, (c) clarify decision process for adopters considering long-term commitment.

### Trusted Reviewers (planned · v0.7.0+)

After framework matures (post-Field-Test #2 OR 3+ external contributors active) → invite Trusted Reviewer pool:

| Role | Authority | How invited |
|---|---|---|
| **Trusted Reviewer** | Approve PRs (BDFL still merges) · advise on architecture | 5+ merged PRs · OR field-test partnership · OR domain expert (PMBOK / PRINCE2 / Thai e-GP) referral |
| **Edition Steward** | Authority over single edition `_methods/` + `_shared/prompts/` direction (with BDFL veto) | BDFL appointment after Trusted Reviewer 6+ months |
| **Compliance Officer** | Authority over PDPA / DGA / ITA / e-GP regulatory hooks | Thai-IT-procurement domain expert · BDFL appointment |

### Adopter (you)

| Role | Scope |
|---|---|
| **Adopter** | Clone framework for an engagement · `clone <repo> 2026-XYZ-Gov-Project` |
| **Field-test contributor** | Run framework + send back F-/L-/I- findings (anonymized) |
| **PR contributor** | Submit code/doc improvement (see [CONTRIBUTING.md](CONTRIBUTING.md)) |

---

## 🔄 Decision-Making Process

Decisions classified by **blast radius** + **reversibility** (per [`AGENTS.md` CB-04 Source of Truth First](../../AGENTS.md)).

### Tier 1 — Trivial (no formal process)

- Typo fix · broken link · comment
- New sample fixture (synthetic data only)
- New checklist item with clear rationale
- README clarification

→ **PR merge by BDFL** (or any future Trusted Reviewer) · merge same day

### Tier 2 — Minor (PR + 1 review)

- New prompt few-shot example
- Method anti-pattern addition
- Sub-task content refinement (no structure change)
- Compliance hook addition (clearly bounded)

→ **PR + 1 reviewer approve** · merge within 1 week

### Tier 3 — Major (issue → ADR → PR)

- New method (`_methods/`) — affects framework identity
- New phase / new component / new sub-task
- Breaking schema change
- Eval harness architecture change
- New compliance regime hook (e.g., new act)
- Cross-edition pattern (must be applied to both editions)

→ **Issue first** → discussion → **ADR drafted** (see [wws-decision-log](../../.claude/skills/wws-decision-log/SKILL.md)) → BDFL accept ADR → PR implementing ADR → review → merge

### Tier 4 — Constitutional (BDFL only · explicit announcement)

- LICENSE modification
- GOVERNANCE modification
- CLA modification
- BDFL succession
- Open-source path activation (see § Strategic Decisions)
- Edition split / merge / rename

→ **BDFL decides** · announce 30 days advance · solo veto authority

---

## 📐 Decision Recording

All Tier 3+ decisions → **ADR (Architecture Decision Record)** in framework's `_decisions/` (when adopted by engagement) OR in this repo's `_governance-decisions/` (framework-level).

Format: see [wws-decision-log skill](../../.claude/skills/wws-decision-log/SKILL.md)

---

## 🌐 Disagreement Resolution

Process when contributor + maintainer disagree:

1. **Discussion in issue / PR** (default · ~1 week)
2. **Async written response** from both parties (each ≤ 300 words · evidence-based)
3. **BDFL final call** with reasoning logged as ADR
4. **No-fault disagree-and-commit** — contributor can withdraw PR · no penalty

Contributor disagrees with BDFL final call:
- May **fork** under same license (Custom Commercial Source-Available) — patches still subject to LICENSE terms
- May **publicly propose alternative** in `feedback_framework-continuous-learning.md` analog OR future community channel
- Cannot **release competing brand** that uses `WWS Framework` name (trademark)

---

## 🧬 Succession Plan (Bus Factor Mitigation)

> **Risk #5 mitigation** — single-maintainer codebase risks abandonment

### If BDFL is unavailable (vacation / illness / brief absence < 90 days)

- No formal action · PRs queue
- Trusted Reviewers (once seated) can triage + label
- Critical bug → Trusted Reviewer can merge with `[emergency-merge]` tag · BDFL ratifies on return

### If BDFL is unable to continue (permanent · per BDFL announcement OR 180-day inactivity)

**Succession order:**

1. **BDFL designates successor** in `_governance-decisions/SUCCESSION.md` (signed + dated) OR named in advance directive
2. If no designation **AND** Trusted Reviewer pool exists:
   - Surviving Trusted Reviewers vote (simple majority) for interim BDFL
   - Interim BDFL serves 12 months · then formal vote OR new designation
3. If no designation **AND** no Trusted Reviewers:
   - Framework enters **frozen-archive** state · documented in repo root
   - Surviving adopters may continue using under existing LICENSE
   - Framework name / IP rights revert per LICENSE terms (consult legal — Custom Commercial license)

### Bus-factor reduction track

- v0.7.0 — Recruit 3+ Trusted Reviewers
- v0.8.0 — Document tribal knowledge into `01-Portfolio/Case-Studies/` (private) + sanitized portion → framework `_methods/`
- v1.0.0 — Open Source path decision (see § Strategic Decisions) — if YES, bus factor → community model

---

## 🚀 Strategic Decisions (BDFL-only · with adopter notice)

### Open-source path (post-v1.0.0)

Currently: **Custom Commercial Source-Available** (private-by-default with personal-use grant)

Possible transitions (BDFL discretion):
- Stay closed-commercial → maintain current trajectory
- Hybrid (core OSS + commercial extensions) → e.g., Elastic License 2.0 split
- Apache 2.0 / MIT — full OSS (likely paired with brand/trademark protection)

**Pre-conditions for Open Source consideration:**
- v1.0.0 reached (3+ engagement field test)
- 3+ Trusted Reviewers seated
- Legal counsel review on trademark + commercial exposure

### Sibling-edition split

If ThaiGov + ThaiGeneral diverge significantly (e.g., separate user base, different maintainer pool) → split repos. BDFL decides · 90-day notice.

### Trademark / brand transfer

`WWS Framework` name + logo → BDFL personal IP. Transfer requires BDFL written agreement.

---

## 📊 Version Cadence

- **Patch** (v0.X.Y) — bug fix · doc fix · minor adjustment · no breaking change · ad-hoc release
- **Minor** (v0.X.0) — new feature · new method · new sub-task · backward-compatible schema · ~bi-weekly to monthly when active
- **Major** (v1.0.0+) — field-test-validated · breaking schema change requires major bump

Currently in pre-1.0 phase · all minor versions may include breaking changes (Semver pre-1.0 allowance).

CHANGELOG.md maintained per [Keep a Changelog](https://keepachangelog.com/) format.

---

## 🛡️ Compliance Authority

Decisions about regulatory tie-ins (PDPA / DGA / ITA / พ.ร.บ. มั่นคงไซเบอร์ etc.):

- **BDFL** retains final authority (with disclaimer: not a licensed Thai attorney)
- **Compliance Officer role** (when seated) advises on legal interpretation · veto on regulatory misalignment
- **Adopter responsibility** absolute — framework provides guard rails, adopter accountable for engagement-level compliance (see [LICENSE.md § 12](LICENSE.md))

---

## 📞 Contact

| Purpose | Channel |
|---|---|
| Governance question | Open `QUESTION` issue with `governance` label |
| Succession concern | Direct email: witchwasin@gmail.com (subject: "WWS Governance — Succession") |
| Disagreement escalation | Same email (subject: "WWS Governance — Escalation") |

---

## 📜 Change Log

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-17 | Initial governance — BDFL model · Trusted Reviewer pool planned · succession + open-source path documented |
