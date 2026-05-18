# Phase 1 Exit Checklist

> **CHECKLIST:** Phase 1 Exit · v1.0 · 2026-05-16
> **Used in:** End of Phase 1 — before proceeding to Phase 2 (or alternative per intake_mode)
> **Owner:** PM · **Signoff:** PM + Customer counterpart (live mode) / PM only (historical mode)

---

## Mode-aware exit (v0.2.2)

ตรวจ exit criteria ตาม **declared mode** ใน `inventory.yaml` top-level (Phase 1 README matrix).

---

## Mode: Live + Bid (default)

### Mandatory
- [ ] **1.1.1** Inventory.yaml complete · SHA-256 logged · archive read-only · all docs classified
- [ ] **1.1.2** Sections.yaml complete · cross-refs resolved or flagged · per-section MD generated
- [ ] **1.1.2.5** Deliverable reconciliation done (if post-award docs present) · source-of-truth declared
- [ ] **1.1.3** RTM v0.1 — every section's requirements tokenized
- [ ] **1.1.4** Ambiguity log — all REQs reviewed · blocker-level queued for 1.1.7
- [ ] **1.1.5** Glossary complete · cross-engagement glossary updated
- [ ] **1.1.6** Stakeholder map — formal + informal + (if applicable) funding-tier
- [ ] **1.1.7** Clarification queue — sent / answered before bid deadline
- [ ] **1.1.8** Briefing pack — distributed to bid team
- [ ] **1.2.x** RTM v1.0 baselined — every REQ has owner + test + MoSCoW
- [ ] **1.3.x** Compliance matrix complete · gaps logged + remediation planned

### Bid Decision (mandatory)
- [ ] **Decision logged in `decision-log.md`:** bid / decline / negotiate scope change
- [ ] **Rationale documented** (per CB-04 evidence-based)
- [ ] **Approval:** PM + Sponsor signoff

### Handoff to Phase 2
- [ ] `inventory.yaml`, `sections.yaml`, `RTM.yaml`, `compliance-matrix.yaml` versioned + handoff letter to Phase 2 owner

---

## Mode: Live + Audit / Historical + Audit

### Mandatory
- [ ] **1.1.1** Inventory complete (all archive docs)
- [ ] **1.1.2** Sections extraction done
- [ ] **1.1.2.5** Deliverable reconciliation — TOR-promise vs delivery evidence diff
- [ ] **1.1.3-1.1.5** Selective — focus on REQs that affect audit findings
- [ ] **1.1.6** Stakeholder map — include audit committee
- [ ] **1.3.x** Compliance retrospective — gap log + remediation

### Audit Decision (mandatory)
- [ ] **Decision logged:** accept-takeover / remediation-required / decline
- [ ] **Gap matrix** signed off

---

## Mode: Historical + Learning

### Mandatory
- [ ] Inventory + section map of all archive docs
- [ ] `_findings.md` — 3-layer log (Friction / Learning / Improvement)
- [ ] Framework upgrade backlog (improvements categorized v0.X.Y)
- [ ] Phase-1-EXIT-SUMMARY.md drafted

### Stop here
- [ ] Phase 2-5 explicitly skipped per `phase_2_5_strategy: skip`
- [ ] Improvement backlog handoff to framework maintainer

---

## Verification (all modes)

- [ ] No `TBD` / `<placeholder>` remaining in critical artifacts
- [ ] All file paths in cross-references resolve (no broken links)
- [ ] AGENTS.md compliance: CB-04 (evidence) · CB-09 (traceability) · CB-16 (privacy)
- [ ] Memory updated: project_* memory entry per engagement
- [ ] Exit summary written + signed

---

## Cross-References
- Each sub-task's `Exit Criteria` section
- Phase 1 README — mode matrix
- `templates/decision-log.md.tmpl` — for bid/audit decision
