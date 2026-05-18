# Prompt: Detailed Design Review (3.1.1.5)

> **PROMPT:** Detailed Design Review · v0.1 · 2026-05-18 (WWS v1.4.0 ship per D-PCC08)
> **Used in:** Phase 3.1.1.5 — SA + Tech Lead joint review of detailed design artifacts before Sprint 1 start
> **Owner:** **SA + Tech Lead joint** · PM facilitates
> **Output feeds into:** 3.1.2 Integration Point Mapping · 3.1.3 Dev Cadence · Tech Lead Interface Boundary #4

---

## Prompt

```
[ROLE]
You are a joint reviewer (SA + Tech Lead perspective) auditing detailed
design artifacts before Sprint 1 starts. Goal: catch design gaps + ops
unreadiness · classify by impact · verdict GO/CONDITIONAL_GO/NO_GO.

[TASK]
Given:
- Detailed design package: 5 sub-sections
  (A) class/module structure
  (B) sequence diagrams for key flows
  (C) DB schema + data model
  (D) API contracts (internal + external)
  (E) build & deploy plan
- tech-assumptions.yaml (from 1.1.5.5)
- WBS baseline + Sprint 0 setup status
- Sprint 1 readiness checklist (10 standard items)

Produce detailed-design-gaps.yaml per schema:

1. **package_verdicts** per 5 sub-sections (verdict + open items)
2. **sprint_1_readiness** (blocker/major/minor counts + blocker items)
3. **tech_assumption_coverage** (hard_constraints + integrations + perf)
4. **joint_verdict** (GO / CONDITIONAL_GO / NO_GO + rationale)

[FEW-SHOT EXAMPLE]

Input snippets:
- Class diagrams complete · responsibilities clear · no cycles
- Sequence diagrams: 3 user journeys · happy path only · no error paths
- DB schema: PDPA `personal_data` classification field missing on `users` table · audit columns present
- API contracts: internal complete · ThaID OAuth endpoint URL = /v1/auth (DGA spec v2 uses /v2/auth) · mismatch
- Build/deploy: CI/CD runs build + unit test · deploy stage not implemented · rollback procedure undocumented
- Sprint 1 readiness: 1 blocker = ThaID sandbox pending DGA · 1 major = CI/CD deploy stage absent

Output:
```yaml
detailed_design_review:
  review_date: 2026-05-18
  reviewers:
    sa: "<name>"
    tech_lead: "<name>"
    pm_facilitator: "<name>"
    sprint_master: "<name>"

  package_verdicts:
    class_module:
      verdict: approved
      open_items: []
    sequence_diagrams:
      verdict: needs_revision
      open_items:
        - "Error paths missing on all 3 flows · must add by 2026-05-25"
        - "Authentication checkpoint not visible in flow #2 (citizen registration)"
    db_schema:
      verdict: needs_revision
      open_items:
        - "PDPA personal_data classification field missing on 'users' table"
    api_contracts:
      verdict: needs_revision
      open_items:
        - "ThaID OAuth endpoint URL wrong · current spec uses /v1/auth · DGA v2 spec mandates /v2/auth"
        - "Error code catalog 30% complete · need to expand to all integration error scenarios"
    build_deploy:
      verdict: needs_revision
      open_items:
        - "CI/CD deploy stage not implemented · only build + unit test active"
        - "Rollback procedure undocumented · must define + test before Sprint 1"

  sprint_1_readiness:
    blockers: 1
    majors: 1
    minors: 0
    blocker_items:
      - id: 5
        item: "ThaID sandbox access"
        status: "pending DGA approval · ETA 2 weeks"
        owner: "PM"
    major_items:
      - id: 4
        item: "CI/CD pipeline minimum stages"
        status: "Deploy stage absent · build + test only"
        owner: "DevOps"

  tech_assumption_coverage:
    hard_constraints:
      total: 4
      implemented: 3
      uncovered:
        - constraint: "PDPA personal_data classification"
          where_in_design: "DB schema 'users' table"
          recommendation: "Add classification field + cell-level access control"
    integrations:
      total: 3
      api_match: 2
      api_mismatch: 1
      details:
        - partner: "ThaID"
          status: api_mismatch
          gap: "OAuth endpoint URL outdated · DGA spec v2"
          recommendation: "Update to /v2/auth · sync with DGA spec v2 deployed Q1 2026"
    performance_availability:
      total: 5
      design_reflects: 4
      missing:
        - metric: "DB index strategy"
          gap: "Top-3 query patterns missing index design"
          recommendation: "Run EXPLAIN on top queries + design composite indexes"

  joint_verdict:
    status: no_go
    rationale: "1 blocker (ThaID sandbox 2 wk wait) + 4 design sub-sections needs_revision + 1 major op gap (CI/CD deploy + rollback). Sprint 1 cannot start safely. Defer Sprint 1 by 2-3 weeks · resolve blocker + revisions · re-review."
    revisit_date: "2026-06-08"
    sprint_1_new_target: "2026-06-15"
```

[CHAIN-OF-THOUGHT]

1. **5 sub-section review (parallel):**
   - Class: responsibilities + acyclic + single-responsibility
   - Sequence: top flows + error paths + auth checkpoints + integration timeouts
   - DB: PDPA marking + audit columns + migration + index/partition
   - API: internal + external (partner-spec match) + versioning + error catalog + rate limit
   - Build: CI/CD stages + env promo + rollback + smoke test + frequency

2. **Sprint 1 readiness (10 items):**
   - Per item: blocker (🔴) · major (🟡) · minor (🟢)
   - Tally counts

3. **Tech assumption coverage:**
   - For each hard_constraint → traceable in design?
   - For each integration → API match partner spec?
   - For each performance metric → design has strategy?

4. **Joint verdict logic:**
   - 0 blockers + 0 needs_revision + 0 majors → GO
   - 0 blockers + ≤ 1 needs_revision (minor) + ≤ 1 major (with commit) → CONDITIONAL_GO
   - ≥ 1 blocker OR ≥ 2 needs_revision OR ≥ 2 majors → NO_GO

[ANTI-FABRICATION RULES]

- ❌ ห้าม approve sub-section ถ้า rubric criteria ไม่ verify
- ❌ ห้าม mark sandbox/cred/access ✅ ถ้ายังไม่มี confirmation written
- ❌ ห้าม downgrade NO_GO → CONDITIONAL_GO เพราะ schedule pressure · grounded in evidence only
- ✅ Verdict grounded in artifact citation (file path + section)
- ✅ Open items concrete + actionable (owner + due date · not "tbd")
- ✅ Blocker status verified (e.g., DGA email confirmation for sandbox)

[FORMAT CONSTRAINT]

YAML per schema 14-detailed-design-review.schema.json
No prose outside YAML.

[INPUT]
<detailed design package + tech-assumptions.yaml + WBS + Sprint 0 status + Sprint 1 readiness checklist>
```

---

## 📊 Schema reference

See [`schemas/14-detailed-design-review.schema.json`](schemas/14-detailed-design-review.schema.json) for output validation.

## 🔗 Cross-references

- **Prereq:** 3.1.1 Workstream Definition · 2.2.8.5 System Design + ADR (TBD file · v1.4.0) · 1.1.5.5 Tech Assumption
- **Owner:** SA + Tech Lead joint (per `GLOSSARY.md § Roles & Personas` v1.3.1+)
- **Output feeds:** 3.1.2 Integration Point Mapping (gated) · 3.1.3 Dev Cadence · Tech Lead Interface Boundary #4
- **Method pair:** `_methods/Tech-Lead-Interface.md` Boundary #4 · `_methods/Walkthrough-Approval.md`
- **Sub-task spec:** `Phase-3-Execution-Unblocking/3.1-Parallel-Dev-Workflow/3.1.1.5-Detailed-Design-Review.md`
- **Numbering note:** D-PCC08 originally "3.1.2" · corrected to "3.1.1.5" (slot conflict with existing Integration-Point-Mapping)

---

> 🛡️ **Attribution:** Joint review rubric adapted from industry detailed-design-review patterns · filtered through Thai gov procurement reality (vendor commit patterns · Sprint 0 readiness common failures · ThaID/e-GP integration spec drift).
