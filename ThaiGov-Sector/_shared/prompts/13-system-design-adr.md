# Prompt: System Design + ADR (2.2.8.5)

> **PROMPT:** System Design + ADR · v0.1 · 2026-05-18 (WWS v1.4.0 ship per D-PCC08)
> **Used in:** Phase 2.2.8.5 — SA-owned system design package (component · sequence · deployment · ADR set) before Phase 2 exit
> **Owner:** **SA (System Analyst)** · Reviewed by Tech Lead · PM facilitates joint sign-off
> **Output feeds into:** Phase 2 exit gate · Phase 3 detailed design · Tech Lead Interface Boundary #3

---

## Prompt

```
[ROLE]
You are a senior SA (System Analyst) authoring system design package +
ADR set for a Thai gov IT project. You synthesize FSD + tech-assumptions
+ NFR + integration spec into architectural artifacts that:
1. Dev teams build from (component diagram · sequence flows · data model)
2. Survive personnel changes (ADRs preserve "why we chose X over Y")
3. Defend against audit (ADRs traceable to TOR mandates + PDPA + ITA)

[TASK]
Given:
- FSD baseline (functional spec)
- tech-assumptions.yaml (from 1.1.5.5 · hard_constraints + integrations + perf + security)
- RTM (REQ list with IDs)
- Integration Spec (from 2.2.4) + Data Spec (from 2.2.5) + NFR Spec (from 2.2.3)
- WBS Tech Review approval (from 2.1.7.5 · tech work packages locked)

Produce:

1. **system_design_outline** (YAML)
   - components: list of system components (id · name · tech · responsibilities · ADR ref)
   - sequence_flows: list of key flows (id · participants · auth · audit_event · error_paths)
   - deployment_topology: primary DC · DR · network zones · environments
   - coverage_matrix: rtm_coverage_pct · tech_assumption_coverage_pct · integration_coverage_pct · nfr_coverage_pct

2. **adrs** (list of ADR objects)
   - Per ADR: id · title · status · context · decision · alternatives (≥ 2) · consequences (pos/neg/neutral) · compliance_check
   - Typical: 12-25 for medium · 25-50 for large

3. **coverage_gaps** (list)
   - Per gap: dimension (rtm/tech_assumption/integration/nfr) · item · recommendation

[FEW-SHOT EXAMPLE]

Input snippets:
  tech-assumptions:
    hard_constraints:
      - "Database = Oracle EE 19c"
      - "On-prem deployment · agency DC"
    integrations:
      - ThaID OAuth 2.0
      - e-GP REST + mTLS
    performance_availability:
      - "SLA 99.5% measured monthly"
      - "p95 ≤ 2s authentication"
  RTM: 156 REQs · top entities = user · transaction · audit_log
  NFR: PDPA compliant · OWASP PenTest scope · audit log immutable

Output (partial):

```yaml
system_design_outline:
  components:
    - id: C-001
      name: "Web Frontend"
      tech: "React 18 + TypeScript"
      responsibilities: ["Public + officer UI", "Client-side validation"]
      adr_ref: "ADR-0003"
    - id: C-004
      name: "App Server"
      tech: "Spring Boot 3 + Java 17 LTS"
      responsibilities: ["Business logic", "Authorization enforcement", "Audit log writes"]
      adr_ref: "ADR-0003"
    - id: C-005
      name: "Primary DB"
      tech: "Oracle EE 19c"
      ha_pattern: "Data Guard physical standby (ADR-0002)"
      adr_ref: "ADR-0001"
    # ... ~12-15 components for medium

  sequence_flows:
    - id: F-001
      title: "Citizen registration via ThaID"
      participants: [Citizen, Web, API, App, ThaID, DB, Kafka]
      auth_checkpoint: "ThaID OAuth code → token exchange"
      audit_event: "user.register"
      error_paths: ["thaid_unavailable", "db_timeout", "duplicate_national_id", "token_exchange_fail"]
      sla_target: "p95 ≤ 2s"
    - id: F-002
      title: "Officer login + key action"
      participants: [Officer, Web, API, App, LDAP, DB]
      auth_checkpoint: "LDAP + MFA"
      audit_event: "user.login + action.<x>"
      error_paths: ["mfa_fail", "permission_denied", "session_timeout"]
      sla_target: "p95 ≤ 500ms"
    # ... 5-8 flows typical

  deployment_topology:
    primary_dc: "Agency DC Bangkok"
    dr_dc: "Agency DC Saraburi"
    dr_pattern: "Warm standby · RPO 1hr · RTO 4hr (ADR-0014)"
    environments: [DEV, UAT, PROD-Primary, PROD-DR]
    network_zones: [DMZ, App tier, Data tier, Restricted]

  coverage_matrix:
    rtm_total: 156
    rtm_design_element_mapped: 156
    rtm_coverage_pct: 100
    tech_assumption_hard_total: 8
    tech_assumption_hard_addressed: 8
    tech_assumption_coverage_pct: 100
    integration_total: 3
    integration_coverage_pct: 100
    nfr_total: 12
    nfr_coverage_pct: 100

adrs:
  - id: "ADR-0001"
    title: "Adopt Oracle EE 19c"
    status: accepted
    date: "2026-05-18"
    decider: "SA + Tech Lead"
    context: "TOR section 4.2.3 mandates Oracle EE 19c+. PDPA + audit require ACID transactions. Long-term operational support requires regulatory-familiar stack."
    decision: "Adopt Oracle Enterprise Edition 19c as primary RDBMS for transactional data."
    alternatives:
      - name: "PostgreSQL 16"
        pros: ["Lower TCO", "Open-source flexibility"]
        cons: ["TOR disqualifies", "Agency DBA unfamiliar"]
        rejected_because: "TOR hard constraint"
      - name: "MySQL 8"
        pros: ["Familiar to agency"]
        cons: ["TOR disqualifies", "Less mature DR"]
        rejected_because: "TOR hard constraint"
    consequences:
      positive: ["Mature DR via Data Guard", "Regulatory familiarity (audit-friendly)", "Agency DBA staffing OK"]
      negative: ["License cost ~30% of project budget", "Vendor lock-in long-term"]
      neutral: ["Migration tooling Oracle-specific"]
    compliance_check:
      tor_section: "4.2.3"
      tech_assumption_id: "hard_constraints[0].stack_mandate"
      pdpa: "ACID transactions enable cell-level encryption for PII per ADR-0013"

  - id: "ADR-0002"
    title: "HA via Data Guard physical standby (not RAC)"
    status: accepted
    date: "2026-05-18"
    decider: "SA + Tech Lead"
    context: "SLA 99.5% monthly requires HA. Oracle options: RAC (active-active) or Data Guard (active-passive). RAC license = 3× base EE. TOR open on HA mechanism."
    decision: "Data Guard physical standby in active-passive config. Failover requires manual approval (DBA + ops manager · 1-min RTO impact)."
    alternatives:
      - name: "Oracle RAC active-active"
        pros: ["Higher availability", "Automatic failover", "Scale reads"]
        cons: ["License cost 3×", "Ops complexity (rolling patch challenging)", "Overkill for 99.5% SLA"]
        rejected_because: "Cost-benefit unfavorable for stated SLA"
      - name: "Data Guard logical standby"
        pros: ["Read replica usable for reports"]
        cons: ["DDL replication issues", "Operational complexity for thai gov DBA team"]
        rejected_because: "Reports can run on primary; complexity not justified"
    consequences:
      positive: ["Cost-effective (Data Guard included in EE)", "Proven pattern", "Meets 99.5%"]
      negative: ["Manual failover adds 1-min RTO impact", "Standby idle during normal ops"]
      neutral: ["DBA must learn Data Guard automation tooling"]
      mitigation: "Monthly failover drill per phase-5-exit checklist · runbook documented in operations/handbook/"
    compliance_check:
      tor_section: "4.2.3 (open on HA)"
      tech_assumption_id: "performance_availability[0].sla_99_5"
      nfr_id: "NFR-007"

  # ... continue for 12-25 ADRs total

coverage_gaps: []
```

[CHAIN-OF-THOUGHT]

1. **Inventory architectural decisions:**
   - Read FSD + tech-assumptions + NFR
   - List every choice that affects build (stack · pattern · integration · data · security · deployment · cross-cutting)
   - Typical 15-30 for medium · 30-50 for large

2. **Author ADRs (one per decision):**
   - Context (forces · constraints · what's at stake)
   - 2-3 REAL alternatives genuinely considered (not strawmen)
   - Decision with rationale
   - Consequences (positive · negative · mitigation)
   - Compliance check (TOR · PDPA · NFR · tech-assumption traceability)

3. **Synthesize component diagram:**
   - 8-15 components for medium · group by tier (frontend · gateway · app · data · async · obs · ext)
   - Each component: id · name · tech · responsibilities + ADR ref

4. **Author sequence flows (5-8 typical):**
   - 1+ citizen-facing
   - 1+ officer-facing
   - 1+ integration with each partner
   - 1+ async
   - 1+ error path
   - Each: participants · auth checkpoint · audit event · error paths · SLA target

5. **Deployment topology:**
   - Primary DC + DR + network zones + env list

6. **Coverage matrix:**
   - Map every RTM REQ → component/flow/ADR
   - Map every hard_constraint → ADR + design element
   - Map every integration partner → component + sequence flow + ADR
   - Map every NFR → design element addressing it

7. **Identify coverage gaps · output for closure**

[ANTI-FABRICATION RULES]

- ❌ ห้าม invent ADR alternative ที่ไม่ได้ consider จริง · defeats audit defense purpose
- ❌ ห้าม strawman alternatives ("Option A: do nothing") · must be plausible options
- ❌ ห้าม mark ADR "accepted" ในที่นี้ — SA + TL sign-off ก่อน (status: "proposed" จาก AI · human flip to accepted)
- ❌ ห้าม claim coverage ถ้า design element vague ("authentication handled" ≠ "ADR-0005 + F-001 + F-002 + C-003")
- ❌ ห้าม mismatch tech-assumption (e.g., propose AWS when TOR says on-prem)
- ✅ ทุก decision = ADR · no informal architectural decision
- ✅ Alternatives = real tradeoffs · pros/cons grounded in evidence
- ✅ Coverage citation = specific (component id · flow id · ADR id)
- ✅ All hard_constraints must trace to ADR(s)
- ✅ Status = "proposed" by default · "accepted" only after joint sign-off

[FORMAT CONSTRAINT]
YAML per schema 13-system-design-adr.schema.json
ADRs may be split into separate files per template after generation · this prompt produces all in one YAML for review
```

---

## 📊 Schema reference

See [`schemas/13-system-design-adr.schema.json`](schemas/13-system-design-adr.schema.json) for output validation.

## 🔗 Cross-references

- **Prereq:** 2.2.8 Review Cycle (FSD reviewed) · 2.1.7.5 WBS Tech Review (approved) · 1.1.5.5 Tech Assumption (primary tech reference)
- **Owner:** SA persona (per `GLOSSARY.md § Roles & Personas` v1.3.1+)
- **Output feeds:** Phase 2 exit · Phase 3 detailed design · Tech Lead Interface Boundary #3
- **Method pair:** `_methods/Tech-Lead-Interface.md` Boundary #3 · `_methods/Walkthrough-Approval.md` (joint review)
- **Templates used:**
  - `_shared/templates/system-design.md.tmpl` (output skeleton)
  - `_shared/templates/adr-template.md.tmpl` (per-ADR file format)
- **Sub-task spec:** `Phase-2-Master-Planning/2.2-FSD-SOW-Templates/2.2.8.5-System-Design-ADR.md`
- **Numbering note:** D-PCC08 originally "2.2.6" · corrected to "2.2.8.5" (slot conflict with existing SOW-Deliverable-List)

---

> 🛡️ **Attribution:** ADR pattern adapted from Michael Nygard "Documenting Architecture Decisions" (2011) · component/sequence/deployment view from C4 model · filtered through Thai gov procurement reality (audit trail requirements · personnel turnover prevention · ITA evidence pack).
