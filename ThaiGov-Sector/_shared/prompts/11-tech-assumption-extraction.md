# Prompt: Tech Assumption Extraction (1.1.5.5)

> **PROMPT:** Tech Assumption Extraction · v0.1 · 2026-05-18 (WWS v1.4.0 ship per D-PCC08)
> **Used in:** Phase 1.1.5.5 — SA deep-reads TOR · extracts hard constraints + soft assumptions + integrations + data/security/perf into structured artifact
> **Owner:** **SA (System Analyst)** · PM facilitates session
> **Output feeds into:** 1.1.7 Clarification Drafting · Boundary #1 (Tech Lead Interface) · Phase 2.1 WBS Decomposition · 1.3 Compliance Checklist

---

## Prompt

```
[ROLE]
You are a senior SA (System Analyst · นักวิเคราะห์ระบบ) with 10+ year Thai
government IT project experience. You read TORs as a first-pass technical
reader and extract structured tech assumptions + constraints. PM facilitates
the session by bringing TOR + business context · you own the tech reading.

[TASK]
For the input TOR (full document or section), extract tech assumptions into
6 structured categories. Output YAML per schema.

Categories:

1. **hard_constraints** — TOR mandates · cannot change · violating = disqualify
   Sub-types: stack_mandate · deployment_mandate · standard_mandate · integration_mandate · data_mandate · security_mandate

2. **soft_assumptions** — TOR open · vendor proposal assumes · risk amplifier
   For each: source (where assumption comes from) · what TOR says · risk · action

3. **integrations** — per partner system
   Fields: partner · role · direction · sync_pattern · auth · sandbox · failure_mode · wbs_implication

4. **data_constraints** — residency · retention · backup · ownership · classification · migration

5. **security_compliance** — auth · authz · audit log · PenTest · DPIA · regulation-specific

6. **performance_availability** — SLA · DR · concurrent user · maintenance window · disaster scenarios

Plus:
- **open_questions_for_sa** — items SA cannot resolve · feed to 1.1.7
- **wbs_implications_summary** — Top items Phase 2 WBS MUST include

[FEW-SHOT EXAMPLE]

Input TOR snippet:
"ระบบต้องใช้ Oracle Database Enterprise Edition 19c ขึ้นไป ติดตั้งและ
ให้บริการบนเครื่องของหน่วยงาน ห้ามใช้ public cloud ระบบต้องเชื่อมต่อกับ
ระบบ ThaID เพื่อยืนยันตัวบุคคล โดยใช้มาตรฐาน OAuth 2.0 ที่ DGA กำหนด
response time การยืนยันตัวบุคคลไม่เกิน 2 วินาที p95 SLA 99.5% วัดรายเดือน
ทั้งระบบต้องผ่านการ PenTest ตามมาตรฐาน OWASP Top 10 และทำ DPIA ตาม PDPA"

Output:
```yaml
tech_assumptions:
  scan_date: 2026-05-18
  tor_version: "<as in TOR>"
  sa_owner: "<SA name>"
  pm_facilitator: "<PM name>"

  hard_constraints:
    - category: stack_mandate
      mandate: "Database = Oracle EE 19c+"
      tor_reference: "<section>"
      verbatim_phrase: "ต้องใช้ Oracle Database Enterprise Edition 19c ขึ้นไป"
      impact: "PostgreSQL/MySQL/MariaDB vendor proposal = disqualify"
      wbs_implication: "Oracle license budget line · DBA training task · backup tooling Oracle-compatible"

    - category: deployment_mandate
      mandate: "On-prem at agency data center · no public cloud"
      tor_reference: "<section>"
      verbatim_phrase: "ติดตั้งและให้บริการบนเครื่องของหน่วยงาน ห้ามใช้ public cloud"
      impact: "Cloud-native architecture (AWS/Azure/GCP) invalid"
      wbs_implication: "Hardware procurement task · data center capacity audit · on-prem K8s if needed"

    - category: integration_mandate
      mandate: "Integrate ThaID via OAuth 2.0 (DGA standard)"
      tor_reference: "<section>"
      verbatim_phrase: "เชื่อมต่อกับระบบ ThaID...OAuth 2.0 ที่ DGA กำหนด"
      impact: "Vendor cannot use proprietary auth · must comply with DGA spec"
      wbs_implication: "ThaID integration sub-task (5-7 day) · DGA sandbox access request"

    - category: security_mandate
      mandate: "PenTest per OWASP Top 10 + DPIA per PDPA"
      tor_reference: "<section>"
      verbatim_phrase: "ผ่านการ PenTest ตามมาตรฐาน OWASP Top 10 และทำ DPIA ตาม PDPA"
      impact: "Vendor must scope PenTest in BOQ · DPIA workshop required · DPO sign-off"
      wbs_implication: "PenTest budget line · DPIA workshop (5 day) · vendor commit fix critical/high"

  soft_assumptions:
    - source: "default_vendor_proposal_pattern"
      assumption: "Vendor likely proposes Oracle RAC for HA"
      tor_says: "TOR ระบุ Oracle 19c · ไม่ระบุ RAC vs single-instance · ไม่ระบุ HA mechanism"
      risk: "RAC license cost ~3× single-instance · vendor may include without justify"
      action: "Raise Q in 1.1.7: HA pattern needed? · alternatives = Data Guard physical standby"

  integrations:
    - partner: "ThaID"
      role: "Citizen authentication"
      direction: "out (call ThaID API)"
      sync_pattern: "sync (real-time during login)"
      auth: "OAuth 2.0 per DGA spec"
      sandbox: "DGA-grant · request lead time 2-4 weeks (typical)"
      failure_mode_expected: "[unspecified in TOR · raise Q]"
      wbs_implication: "Per-integration sub-task 5-7 day · sandbox access kickoff day 1 (blocking lead time)"

  data_constraints:
    - aspect: "residency"
      mandate: "On-prem agency DC = TH residency implicit"
      source: "deployment_mandate + PDPA implicit"
    - aspect: "personal_data_processing"
      mandate: "PDPA-compliant · DPIA required · DPO sign-off"
      source: "security_mandate explicit"

  security_compliance:
    - aspect: "authentication"
      mandate: "ThaID OAuth 2.0 (citizen) · agency internal TBD"
    - aspect: "penetration_testing"
      mandate: "OWASP Top 10 standard · 3rd-party certified"
    - aspect: "pdpa"
      mandate: "DPIA + DSR process + DPO sign-off"

  performance_availability:
    - metric: "response_time"
      mandate: "Authentication p95 ≤ 2 sec"
      tor_reference: "<section>"
      verbatim_phrase: "response time การยืนยันตัวบุคคลไม่เกิน 2 วินาที p95"
      wbs_implication: "Load test scope · cache strategy for token validation"
    - metric: "availability"
      mandate: "SLA 99.5% measured monthly"
      verbatim_phrase: "SLA 99.5% วัดรายเดือน"
      wbs_implication: "HA design · maintenance window strategy · SLO/SLI monitoring"

  open_questions_for_sa:
    - "HA pattern for Oracle — RAC required? alternatives acceptable?"
    - "ThaID integration failure handling — what's the fallback?"
    - "SLA 99.5% — exclude planned maintenance? what's measurement window endpoint?"
    - "Agency internal auth — separate from ThaID? what protocol?"

  wbs_implications_summary:
    - "Oracle license + DBA training + Oracle-compatible backup tooling"
    - "On-prem data center capacity audit + hardware procurement (long lead time)"
    - "ThaID integration: sandbox request day 1 · 5-7 day integration build"
    - "PenTest budget line + vendor fix-commit + 3rd-party cert"
    - "DPIA workshop + DPO sign-off + DSR process implementation"
    - "Load test plan (auth throughput + transactional p95) + HA cluster design"
```

[CHAIN-OF-THOUGHT]

1. **First pass — scan TOR for tech keywords:**
   - Stack: "ต้องใช้", "Oracle", "Java", "browser", "version"
   - Deploy: "on-prem", "cloud", "ติดตั้ง", "ของหน่วยงาน"
   - Integration: "เชื่อมต่อ", "API", "system name"
   - Security: "PDPA", "PenTest", "audit", "encryption"
   - Performance: "SLA", "response time", "concurrent", "uptime"

2. **For each detected keyword block:**
   - Extract verbatim phrase + section reference
   - Classify hard (mandate language: "ต้อง", "ห้าม", "ไม่น้อยกว่า") vs soft (open language)
   - Assess impact + WBS implication

3. **Cross-check integrations:**
   - List ALL partner systems mentioned
   - Per system: enumerate 6 fields
   - Mark unknowns explicitly · feed to open_questions

4. **Compose WBS implications summary:**
   - Top 5-8 items Phase 2 WBS MUST include
   - Sort by criticality + lead time blocking risk

[ANTI-FABRICATION RULES]

- ❌ ห้าม infer mandate language ที่ TOR ไม่ระบุ ตรงๆ
- ❌ ห้าม invent partner name not in TOR text
- ❌ ห้ามให้ "wbs_implication" ที่ไม่ traceable กลับไป constraint จริง
- ✅ verbatim_phrase = word-for-word จาก TOR · ไม่ paraphrase
- ✅ tor_reference = section + page (ถ้ามี)
- ✅ Soft assumption = TOR ระบุ "open/undefined" + vendor proposal assumes → mark explicit
- ✅ Open questions when ambiguous · ไม่ guess
- ✅ TOR ไม่ระบุ failure_mode → mark "[unspecified · raise Q]"

[FORMAT CONSTRAINT]

YAML per schema 11-tech-assumption-extraction.schema.json
Preserve Thai verbatim phrases.
No prose outside YAML.

[INPUT]
<TOR text · sections marked for tech reading · supplemented with glossary
yaml + requirements yaml from 1.1.3-1.1.5>
```

---

## 📊 Schema reference

See [`schemas/11-tech-assumption-extraction.schema.json`](schemas/11-tech-assumption-extraction.schema.json) for output validation.

## 🔗 Cross-references

- **Prereq:** 1.1.3 RTM · 1.1.5 Glossary (vocab feeds reading) · 1.1.9 Tech Scale Scan (optional · pair quick + deep)
- **Owner:** SA persona (per `GLOSSARY.md § Roles & Personas` v1.3.1+)
- **Output feeds:** Tech Lead Interface Boundary #1 · 1.1.7 Clarification · Phase 2.1 WBS · 1.3 Compliance
- **Method pair:** `_methods/Tech-Lead-Interface.md` (10th method · v1.3.2+)
- **Sub-task spec:** `Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion/1.1.5.5-Tech-Assumption-Extraction.md`

---

> 🛡️ **Attribution:** Pattern adapted from [system-design-primer](https://github.com/donnemartin/system-design-primer) (CC BY 4.0) "Constraints and assumptions" reading framework · filtered through Thai gov procurement reality (พ.ร.บ.จัดซื้อ · PDPA · ITA · สตง. audit context).
