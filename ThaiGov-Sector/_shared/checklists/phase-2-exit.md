# Phase 2 Exit Checklist — Master Planning

> **CHECKLIST:** Phase 2 Exit · v1.1 · 2026-05-17 (v0.6.0 mode-revisit step added per Field Test #1 F-009 + I-027)
> **Used in:** End of Phase 2 — before kicking off Phase 3 Execution
> **Owner:** PM + Tech Lead · **Signoff:** Sponsor + Customer counterpart

---

## 🔄 PHASE 2 ENTRY — Mode-Strategy Revisit (v0.6.0 add per I-027)

**Before starting Phase 2 work · re-evaluate mode strategy declared at Phase 1 entry:**

- [ ] Open `inventory.yaml` mode block (`intake_mode`, `execution_mode`, `phase_2_5_strategy`)
- [ ] Check if NEW post-award evidence arrived since Phase 1 entry (signed contract · addendum · acceptance plan)
- [ ] If yes → revisit `phase_2_5_strategy`:
  - `historical+learning + Phase 1 only` → may upgrade to `historical+audit + truncated` if contract/AP now available
  - `live+bid` → may upgrade to `live+execution` if contract just signed
  - `truncated` → reaffirm scope · update SNAPSHOT delta log
- [ ] If mode revised → update `inventory.yaml` mode block + SNAPSHOT.md delta entry
- [ ] If mode unchanged → confirm with explicit note in this checklist ("Phase 2 entry confirmed mode unchanged from Phase 1: `<mode>`")

**Rationale (per F-009 + L-027):** Mode strategy is NOT immutable from Phase 1. New evidence at phase boundaries can — and should — trigger re-evaluation. Locking mode at Phase 1 entry only was the original v0.2.2 behavior; field test surfaced this as a friction.

---

## Mandatory

### 2.1 Master Schedule (CPM)
- [ ] WBS complete (every REQ → work package · MoSCoW respected)
- [ ] CPM diagram drawn · critical path identified
- [ ] Activity duration: 3-point estimate (PERT) where uncertainty high
- [ ] Resource leveling done · no over-allocation
- [ ] Milestones aligned with TOR §S05 deliverable / acceptance plan (per source-of-truth declared in 1.1.2.5)
- [ ] Buffer added (typically 10-15% schedule contingency)
- [ ] Payment trigger events mapped to milestones

### 2.2 FSD / SOW
- [ ] FSD covers all functional REQs in RTM
- [ ] SOW signed by both parties (live mode)
- [ ] Non-functional REQs cross-referenced to architecture decisions
- [ ] Integration specs detailed (3rd-party APIs, legacy adapters)
- [ ] Acceptance criteria embedded per deliverable

### 2.3 Resource Plan
- [ ] Team composition: every role from TOR §S08 criteria filled
- [ ] Skill matrix: gap analysis done · training plan for gaps
- [ ] Vendor management plan (subcontractors, cloud providers)
- [ ] Cost baseline approved
- [ ] Procurement plan (HW, license, services)

---

## Quality Gates

- [ ] CPM peer-reviewed by Tech Lead
- [ ] FSD peer-reviewed by Customer architect (live mode)
- [ ] Schedule slack reviewed: critical path activities ≤ 60% of total duration (rule of thumb)
- [ ] RAID log updated with planning-phase risks

---

## Compliance Hooks

- [ ] Schedule respects payment regulations (กระทรวงการคลัง — งวดเงิน with deliverable)
- [ ] Resource plan respects PDPA (if processing personal data — DPO appointed)
- [ ] Funding-tier (v0.2.2): quarterly progress reporting plan declared if กองทุนพิเศษ involved

---

## Handoff to Phase 3

- [ ] All Phase 2 artifacts versioned + handoff letter
- [ ] Kickoff meeting scheduled · Phase 3 owner briefed
- [ ] Status reporting cadence established (weekly to PM, monthly to Steerco, quarterly to fund tier)

---

## Cross-References
- Sub-task READMEs: `Phase-2-Master-Planning/` (2.1-2.3)
- Templates: `RTM.yaml.tmpl` · `status-report.md.tmpl`
- Decision: `decision-log.md` — major planning decisions logged
