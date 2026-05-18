# Phase 3 Exit Checklist — Execution & Unblocking

> **CHECKLIST:** Phase 3 Exit · v1.0 · 2026-05-16
> **Used in:** Before Phase 4 UAT entry · NOT a single point — Phase 3 has rolling exits per งวด
> **Owner:** PM + Tech Lead

---

## Per-งวด (Milestone) Exit

Use this checklist at every งวดงาน sign-off, not just end of Phase 3.

- [ ] All in-scope work packages for this งวด done
  - [ ] 10-min status / 45-min deliverable demo / 20-min Q&A / 15-min decisions+actions
  - [ ] Same-day MOM distributed
  - [ ] Decisions logged in `decision-log.md`
- [ ] Acceptance criteria met (from FSD + RTM acceptance criteria)
- [ ] Defect log reviewed · severity-1 closed · severity-2 plan for next งวด
- [ ] Signed รายงานการตรวจรับ (formal acceptance report)
- [ ] Payment trigger evidence collected
- [ ] RAID log updated · escalations resolved or carried forward

---

## End-of-Phase-3 (Pre-UAT) Mandatory

- [ ] All งวดงาน prior to UAT signed off
- [ ] Code freeze declared (if waterfall-style) or feature freeze for current sprint (Agile-led)
- [ ] System Integration Test (SIT) passed — internal end-to-end
- [ ] Performance baseline captured (load test, response time)
- [ ] Security scan run (SAST + DAST) · findings triaged
- [ ] Documentation: API spec + admin manual + user manual draft ready
- [ ] Walkthrough audit: at least 1 unannounced site visit done (where applicable)
- [ ] Informal-discovery delta: any new gatekeeper / stakeholder change reflected in stakeholder map

---

## Bidder Commitments Verified (v0.2.2)

If primary doc was `bid-response-document`, verify commitments extracted by 1.1.2 Step 2.5:

- [ ] For each entry in `bidder_commitments_extracted`:
  - [ ] Commitment delivered as promised, OR
  - [ ] Deviation logged with customer-approved change request, OR
  - [ ] Flagged as audit finding

---

## Handoff to Phase 4

- [ ] UAT scenarios drafted (or finalized from 1.1.3 RTM test_id)
- [ ] UAT environment ready · representative data loaded
- [ ] UAT user training scheduled
- [ ] Rollback plan documented

---

## Cross-References
- Sub-tasks: `Phase-3-Execution-Unblocking/` (3.1-3.3)
- Audit trail: bidder commitments from 1.1.2 Step 2.5
