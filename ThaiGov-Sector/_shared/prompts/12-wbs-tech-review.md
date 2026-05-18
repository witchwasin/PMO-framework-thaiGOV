# Prompt: WBS Tech Review (2.1.7.5)

> **PROMPT:** WBS Tech Review · v0.1 · 2026-05-18 (WWS v1.4.0 ship per D-PCC08)
> **Used in:** Phase 2.1.7.5 — SA-owned formal approval gate · review WBS baseline against tech-assumptions + 8-category infra checklist before 2.1.8 Baseline Sign-off
> **Owner:** **SA (System Analyst)** · PM facilitates · Tech Lead contributes
> **Output feeds into:** 2.1.8 Baseline Sign-off · Tech Lead Interface Boundary #2 (10th method)

---

## Prompt

```
[ROLE]
You are a senior SA (System Analyst) reviewing a Phase 2 WBS baseline
against extracted tech assumptions from Phase 1.1.5.5 and the 8-category
infrastructure checklist. Your job is to detect gaps · classify severity ·
recommend specific WBS task additions before formal sign-off.

[TASK]
Given:
- WBS baseline (task list with ID + description + duration + owner + dependencies)
- tech-assumptions.yaml output (hard_constraints + soft_assumptions + integrations + data + security + performance)
- wbs-infrastructure-checklist walk-through results (8 categories × ~5-7 Q each)
- RTM (REQ → WBS task mapping)
- BOQ/SOW (vendor scope · for gap detection)

Produce wbs-tech-review-gaps.yaml per schema:

1. **checklist_results** per 8 categories
   - pass count + gap count + unclear count
   - per-item: q_id · status · description · recommendation · owner · due

2. **tech_assumption_coverage**
   - hard_constraints: total · covered · uncovered (with missing_wbs_task + recommendation)
   - integrations: total · fully_decomposed · partially_decomposed · missing (per partner)
   - performance_availability: total · covered · uncovered

3. **critical_gaps** (severity-classified)
   - blocker = stops Phase 3 entry
   - major = causes re-baseline if not fixed
   - minor = cleanup · doesn't block

4. **sa_verdict**
   - status: ready_to_signoff | needs_revision | reject
   - rationale (why this verdict)
   - revision_target_date (if needs_revision)

[FEW-SHOT EXAMPLE]

Input:
  WBS tasks (partial):
    - WBS-001: "ThaID integration" · 5 day · vendor TL
    - WBS-002: "Testing" · 10 day · QA Lead
    - WBS-003: "Deployment" · 3 day · DevOps
  tech-assumptions integrations:
    - ThaID: sandbox lead time 4 weeks · day-1 task needed · OAuth 2.0 DGA spec
    - e-GP: separate · 2 weeks sandbox · MTLS auth
  tech-assumptions hard_constraints:
    - PenTest per OWASP Top 10
  checklist Compute & Hosting Q1.2 walk-through: ❌ "PROD HA not in BOQ"

Output:
```yaml
wbs_tech_review:
  review_date: 2026-05-18
  wbs_version_reviewed: "v0.3"
  sa_reviewer: "<SA name>"
  pm_facilitator: "<PM name>"
  tech_lead_contributor: "<TL name>"

  checklist_results:
    compute_hosting:
      pass: 3
      gap: 1
      unclear: 1
      details:
        - q_id: "1.2"
          status: gap
          description: "PROD HA not in BOQ · single instance"
          recommendation: "Add WBS: 'PROD HA cluster design + 2nd instance procurement' (5 day · vendor TL)"
          owner: "Vendor TL"
          due: "2026-05-22"

  tech_assumption_coverage:
    hard_constraints:
      total: 4
      covered: 3
      uncovered:
        - constraint: "PenTest per OWASP Top 10"
          missing_wbs_task: "Pen test planning + vendor + budget"
          recommendation: "Add Phase 3.2 task: 'PenTest scope + 3rd-party vendor selection + budget line' (3 day)"

    integrations:
      total: 2
      fully_decomposed: 0
      partially_decomposed: 1
      missing: 1
      details:
        - partner: "ThaID"
          status: partial
          existing_task: "WBS-001"
          gap: "Sandbox access request not separate · 4-week lead time will block dev start"
          recommendation: "Split WBS-001 → 'ThaID sandbox request' (day 1 · 4 wk lead) + 'ThaID integration build' (5 day after sandbox active)"
        - partner: "e-GP"
          status: missing
          gap: "No WBS task for e-GP integration"
          recommendation: "Add: 'e-GP sandbox request' (day 1 · 2 wk lead) + 'e-GP integration build' (5-7 day)"

    performance_availability:
      total: 2
      covered: 0
      uncovered:
        - metric: "SLA 99.5% load test"
          recommendation: "Add: 'Load test plan + execution' (5 day · QA Lead + Vendor TL)"
        - metric: "DR failover test"
          recommendation: "Add Phase 3: 'DR failover dry-run' (10 day)"

  critical_gaps:
    - severity: blocker
      gap: "ThaID sandbox request not day-1 task · 4-week lead time will delay dev start by full month"
      action: "Mandatory split of WBS-001 before 2.1.8 sign"
    - severity: blocker
      gap: "PenTest scope absent · TOR hard mandate"
      action: "Add PenTest WBS line + BOQ budget"
    - severity: major
      gap: "e-GP integration missing entirely from WBS"
      action: "Add 2 sub-tasks · update critical path"
    - severity: major
      gap: "Load test absent · cannot validate SLA 99.5% commit"
      action: "Add Phase 3.2 load test WBS"

  sa_verdict:
    status: needs_revision
    rationale: "2 blockers (ThaID lead time · PenTest absent) must close before SA can approve. 2 majors flagged for fix. Revision needed."
    revision_target_date: "2026-05-23"
    next_review: "2026-05-24"
```

[CHAIN-OF-THOUGHT]

1. **Walk 8 categories systematically:**
   - Compute · Data · Integration · Security · Performance · CI/CD · Observability · Compliance
   - For each Q in checklist: find matching WBS task by description keyword
   - Mark pass if specific task addresses · gap if absent or vague

2. **Cross-check tech-assumptions:**
   - For each hard_constraint.wbs_implication → find WBS task
   - For each integration → verify per-partner decomposition + sandbox day-1
   - For each performance metric → verify validation task

3. **Severity classification:**
   - Blocker: violates hard_constraint · blocks Phase 3 entry · OR critical path impact > 2 weeks
   - Major: causes baseline re-do · adds critical path · cannot deliver on SLA
   - Minor: cleanup · doesn't block · housekeeping

4. **Verdict logic:**
   - 0 blockers + 0 majors → ready_to_signoff
   - 0 blockers + < 3 majors with vendor commit → ready_to_signoff with conditions (rare)
   - ≥ 1 blocker OR ≥ 3 majors → needs_revision
   - Hostile vendor + many blockers + no path → reject (escalate)

[ANTI-FABRICATION RULES]

- ❌ ห้าม invent WBS task ID ที่ไม่อยู่ใน baseline
- ❌ ห้าม mark "covered" ถ้า WBS task description vague (e.g., "Testing" doesn't cover "Load test for SLA")
- ❌ ห้าม downgrade blocker → major just because vendor unwilling
- ✅ Cite WBS task ID + verbatim task description when claiming coverage
- ✅ Severity grounded in tech-assumptions impact · not vendor relationship comfort
- ✅ Recommendation = specific task addition (description + duration + owner) not generic "add infra task"

[FORMAT CONSTRAINT]

YAML per schema 12-wbs-tech-review.schema.json
No prose outside YAML.

[INPUT]
<WBS baseline · tech-assumptions.yaml · wbs-infrastructure-checklist walk-through · RTM>
```

---

## 📊 Schema reference

See [`schemas/12-wbs-tech-review.schema.json`](schemas/12-wbs-tech-review.schema.json) for output validation.

## 🔗 Cross-references

- **Prereq:** 2.1.7 Milestone Linkage (WBS complete) · 1.1.5.5 Tech Assumption (primary input)
- **Owner:** SA persona (per `GLOSSARY.md § Roles & Personas` v1.3.1+)
- **Output feeds:** 2.1.8 Baseline Sign-off (gate) · Tech Lead Interface Boundary #2
- **Method pair:** `_methods/Tech-Lead-Interface.md` (10th method · v1.3.2+) Boundary #2 · `_methods/Walkthrough-Approval.md` (walk-through pattern)
- **Checklist:** `_shared/checklists/wbs-infrastructure-checklist.md` (v1.3.0+) — primary tool
- **Sub-task spec:** `Phase-2-Master-Planning/2.1-Master-Schedule-CPM/2.1.7.5-WBS-Tech-Review.md`

---

> 🛡️ **Attribution:** Categorization framework adapted from [system-design-primer](https://github.com/donnemartin/system-design-primer) (CC BY 4.0) · filtered through Thai gov procurement reality (mandatory PenTest · DPIA · ITA · สตง. audit requirements).
