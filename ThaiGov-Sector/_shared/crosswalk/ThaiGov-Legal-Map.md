<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# ThaiGov Legal Crosswalk — WWS Framework

> **Map WWS artifacts ↔ Thai Government procurement & digital law**
>
> ใช้สำหรับ **audit defense** + **deliverable traceability** + **compliance gap identification**
>
> **NOT** legal advice — เป็น working reference ที่ author จัดทำ · ตรวจสอบกับทนายก่อนใช้ในสัญญาจริง

**Version:** 1.0 (2026-05-17) · **License:** Apache 2.0 (Open Core)

---

## 🎯 Why this crosswalk

PM งานรัฐต้องตอบ 3 คำถามนี้ตลอด:

1. **"กฎหมายมาตราไหนกำกับ artifact นี้?"** — สำหรับ audit defense
2. **"WWS phase ไหนรับผิดชอบ legal compliance นี้?"** — สำหรับ traceability
3. **"DGA standard ใดที่ต้อง conform?"** — สำหรับ enterprise architecture review

→ Crosswalk นี้ตอบทั้ง 3 ในตารางเดียว

---

## 📚 Sources Mapped

| Source | Type | Issued | Authority |
|---|---|---|---|
| **พ.ร.บ.การจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560** | Primary law | 2017 | กรมบัญชีกลาง · กพภ. |
| **ระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้างฯ พ.ศ. 2560** | Supporting regulation | 2017 | กรมบัญชีกลาง |
| **พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 (PDPA)** | Privacy law | 2019 → 2022 enforcement | PDPC |
| **พ.ร.บ.การรักษาความมั่นคงปลอดภัยไซเบอร์ พ.ศ. 2562** | Cybersecurity law | 2019 | NCSA |
| **DGA Digital Government Development Plan 2023-2027** | National strategy | 2022 | DGA |
| **DGA Enterprise Architecture - Government Enterprise (EA-GE)** | Architecture std | Updated | DGA |
| **DGA Government Data Exchange (GDX) Standard** | Data std | Updated | DGA |
| **TDGA (Thailand Digital Government Academy)** | Workforce cert | Ongoing | DGA |
| **DGA Cloud First Policy** | Cloud strategy | 2020+ | DGA |

---

## Section 1 · พ.ร.บ.จัดซื้อจัดจ้าง 2560 → WWS Phase Map

### 1.1 Pre-procurement (TOR drafting + announcement)

| มาตรา | Subject | WWS Phase | WWS Artifact | Compliance role |
|---|---|---|---|---|
| **§ 4** | Definitions (พัสดุ · จัดซื้อ · ผู้มีส่วนได้เสีย) | Phase 1 | `1.1.1-RAW-Intake.md` · `GLOSSARY.md` | Reference |
| **§ 8** | Procurement principles (โปร่งใส · เป็นธรรม · คุ้มค่า · ตรวจสอบได้) | Phase 1-5 | All artifacts (audit trail requirement) | Foundational |
| **§ 9** | Public procurement portal (e-GP) | Phase 1-4 | `1.2 RTM` · `4.3 UAT-RTM` | Integration point — see Section 4 |
| **§ 11-19** | Procurement Committee structure | Phase 1 | `1.1.6-Stakeholder-Map.md` · Committee De-risking method | Critical for committee handling |
| **§ 28** | Procurement methods (e-bidding · selection · special) | Phase 1 | `1.1.2-Section-Extraction.md` (method ID extraction) | Identify method per project |
| **§ 55-58** | TOR drafting requirements + ห้ามเขียนล็อกสเปก | Phase 1 | `1.1.4-Ambiguity-Detection.md` (commercial) · `1.1.7-Clarification-QA.md` | Detect lock-in language |
| **§ 56** | TOR ต้อง specify ครบ + เป็นธรรม | Phase 1 | `1.4-Boundary-Matrix-Synthesis.md` | Identify gaps |
| **§ 60-65** | Bid announcement + bid period | Phase 1 (bidder side) · Phase 2 (post-win) | `1.3.8-Sign-off-Package.md` | Timeline anchor |

### 1.2 Contract formation

| มาตรา | Subject | WWS Phase | WWS Artifact | Compliance role |
|---|---|---|---|---|
| **§ 66-78** | Bid evaluation criteria | Phase 1 (bidder analyzing TOR) | `1.3.1-Regulatory-Inventory.md` · `1.3.2-Requirement-Regulation-Matrix.md` | Identify evaluation rubric |
| **§ 79-83** | Contract execution | Phase 2 | `2.2-FSD-SOW-Templates/` (commercial) | Align FSD ↔ TOR ↔ contract |
| **§ 84** | Contract content requirements (parties · scope · price · timeline · penalty · acceptance) | Phase 2 | FSD/SOW templates | Validate completeness |
| **§ 85-87** | Security deposit (หลักประกันสัญญา 5%) | Phase 2 | `Business-Case.md.tmpl` Section 3.2 (cost) | Budget line |
| **§ 88-89** | Contract amendment (เปลี่ยนแปลงสัญญา) | Phase 3-4 | Decision Log · `2.3 Resource-Plan` | Change control |
| **§ 90-94** | Subcontracting + assignment | Phase 2-3 | `2.3 Resource-Plan` · vendor risk | RAID Risk Register entry |

### 1.3 Contract execution & acceptance

| มาตรา | Subject | WWS Phase | WWS Artifact | Compliance role |
|---|---|---|---|---|
| **§ 95-98** | Payment milestones | Phase 2-5 | `2.1 Master-Schedule-CPM` (milestones) | Cash flow planning |
| **§ 99-102** | คณะกรรมการตรวจรับ (Acceptance Committee) | Phase 3-4 | Committee De-risking method · `4.3 UAT-Script-RTM` (commercial) | Walkthrough Approval method |
| **§ 103-106** | ค่าปรับ + ค่าเสียหาย (penalty + damages) | Phase 1 (analyze) · Phase 3-4 (track) | `1.3.3-Penalty-Analysis.md` · `Risk-Register.md.tmpl` (FIN category) | Margin protection |
| **§ 107-109** | Contract termination | Phase 3-4 | Hypercare Gap Analysis · Risk Register | Worst-case planning |
| **§ 110-119** | Warranty + post-acceptance | Phase 5 | `5.1-Hypercare-Gap-Analysis/` | Post-go-live |
| **§ 113** | รับประกันความชำรุดบกพร่อง (defect warranty) | Phase 5 | Hypercare SLA tracking | Margin loss prevention |

### 1.4 Disclosure & audit

| มาตรา | Subject | WWS Phase | WWS Artifact | Compliance role |
|---|---|---|---|---|
| **§ 5-7** | Public access to procurement information | All | All audit-trail artifacts | Documentation discipline |
| **§ 120-128** | Penalty for breach by contractor / official | All | Decision Log · audit trail | Liability defense |
| **§ 129-135** | Procurement office oversight | All | All sign-off artifacts | Audit-ready |

---

## Section 2 · PDPA + Cybersecurity Act → WWS Map

### 2.1 PDPA 2562 — Data Protection

| มาตรา | Subject | WWS Phase | WWS Artifact | Compliance role |
|---|---|---|---|---|
| **§ 6** | Definitions (data subject · controller · processor) | Phase 1 | `1.3.4-PDPA-Data-Mapping.md` · `DPIA.md.tmpl` | Identify roles |
| **§ 19** | Consent (explicit · informed · withdrawable) | Phase 1-4 | DPIA Section 3 + Section 5 | UI/consent flow |
| **§ 21-22** | Purpose limitation + data minimization | Phase 1 | DPIA Section 4 (necessity test) | Scope discipline |
| **§ 24** | Lawful basis (general data) | Phase 1 | DPIA Section 3 | Document basis per dataset |
| **§ 26** | Sensitive data — lawful basis stricter | Phase 1 | DPIA trigger checklist | Triggers mandatory DPIA |
| **§ 28-29** | Cross-border transfer | Phase 1 | DPIA Section 6 · LICENSE-COMMERCIAL § 12 | Cloud LLM provider gate |
| **§ 30-37** | Data subject rights (access · rectify · erasure · port · object · withdraw) | Phase 2-4 | DPIA Section 5 · FSD requirements | Build SLA: 30 day max |
| **§ 37** | Breach notification (72-hr to PDPC) | Phase 4-5 | DPIA Section 9 · incident response | SOC playbook |
| **§ 39** | DPIA mandatory (high-risk processing) | Phase 1 | `DPIA.md.tmpl` (this) | Pre-design control |
| **§ 40** | Processor agreement | Phase 2 | FSD/SOW vendor clauses | Contract artifact |
| **§ 41** | DPO appointment (mandatory in some cases) | Phase 2 | Resource-Plan | Org chart |

### 2.2 Cybersecurity Act 2562

| มาตรา | Subject | WWS Phase | WWS Artifact | Compliance role |
|---|---|---|---|---|
| **§ 6-10** | NCSA authority + scope | All | Reference | Awareness |
| **§ 49-50** | Critical Information Infrastructure (CII) classification | Phase 1 | `1.3.1-Regulatory-Inventory.md` | If CII → higher bar |
| **§ 56-57** | Incident reporting (urgent threats) | Phase 4-5 | DPIA breach plan + SOC | SLA integration |
| **§ 60-65** | Audit + assessment requirements | Phase 4 | `4.2-Security-PenTest-SignOff/` (commercial) | PenTest mandate |
| **§ 70-78** | Penalty (administrative · criminal) | Phase 1 (analyze risk) | Risk Register (REG category) | Worst-case fine ≤5M THB |

---

## Section 3 · DGA Standards → WWS Map

### 3.1 DGA Digital Government Development Plan 2023-2027

The Plan has **4 strategies × 12 initiatives**. WWS contribution:

| DGA Strategy | DGA Initiative | WWS Contribution | Phase |
|---|---|---|---|
| **S1: Smart Citizen Experience** | I1.1 Citizen-centric service redesign | Phase 1 Stakeholder Map + Visitor Pattern method | 1 |
| | I1.2 Single Sign-On (ThaID) | Reference architecture pointer | 2 |
| | I1.3 Digital ID adoption | UAT script must cover ThaID flow | 4 |
| **S2: Smart Government Operation** | I2.1 Data-driven decision making | RTM + 50 Reports Method | 1, 2 |
| | I2.2 Government Data Exchange (GDX) | Integration spec in FSD | 2, 3 |
| | I2.3 e-Service standardization | Boundary Matrix + Compliance Checklist | 1 |
| **S3: Smart Infrastructure** | I3.1 Government cloud (GDCC) | LICENSE-COMMERCIAL § 12 Data Residency | 2, 4 |
| | I3.2 Cybersecurity baseline | PenTest 4.2 + DPIA | 4 |
| | I3.3 Standard architecture (EA-GE) | Architecture review checkpoint | 2 |
| **S4: Smart Enabler** | I4.1 Digital workforce (TDGA) | Onboarding course + skill matrix | All |
| | I4.2 Regulatory adaptation | This crosswalk · compliance checklist | 1 |
| | I4.3 Technology adoption (AI · data) | AI Output Human Verification checklist | 1-5 |

### 3.2 DGA EA-GE (Enterprise Architecture - Government Enterprise)

| EA-GE Domain | WWS Artifact | Phase | Compliance role |
|---|---|---|---|
| **Business Architecture** | Stakeholder Map · RTM · Business Case | 1, 2 | Process mapping |
| **Information Architecture** | PDPA data mapping (1.3.4) · DPIA · ROPA | 1 | Data classification |
| **Application Architecture** | FSD · SOW · Boundary Matrix | 1, 2 | App boundary |
| **Technology Architecture** | Resource Plan · Hardware Audit (3.3) | 2, 3 | Tech stack alignment |
| **Security Architecture** | PenTest (4.2) · DPIA · Compliance Checklist | 1, 4 | Security overlay |

### 3.3 DGA Government Data Exchange (GDX)

| GDX Element | WWS Touchpoint | Phase |
|---|---|---|
| Data classification | PDPA data mapping (1.3.4) | 1 |
| API standards (REST · OAuth · etc.) | FSD integration section | 2 |
| Consent management | DPIA Section 5 + Section 3 | 1, 4 |
| Audit logging | All sign-off + RTM + Decision Log | All |

### 3.4 DGA Cloud First Policy

| Cloud Tier | Allowed data class | WWS Compliance check |
|---|---|---|
| **Tier 1 (Gov Cloud · in-Thailand)** | All (incl. CII · sensitive) | Default safe |
| **Tier 2 (Domestic private)** | Non-CII · with controls | Verify in DPIA + PenTest |
| **Tier 3 (Offshore)** | Restricted · explicit consent | LICENSE-COMMERCIAL § 12 acknowledgment |

### 3.5 TDGA (Thailand Digital Government Academy)

TDGA offers **6 competency areas** for digital government workforce. WWS team should map skills:

| TDGA Area | WWS Role | Cert recommended |
|---|---|---|
| Digital Leadership | PM · Account Owner | Yes |
| Data Strategy | Data lead | If applicable |
| Service Design | UX/Designer | If applicable |
| Cybersecurity | InfoSec lead | Yes |
| Digital Technology | Tech lead | Yes |
| Regulatory & Ethics | DPO · Compliance | Yes |

---

## Section 4 · e-GP (gprocurement.go.th) Integration

WWS is **not** an e-GP client — it's a methodology layer **above** e-GP. PM must execute the e-GP touchpoints manually but trace artifacts:

| e-GP Touchpoint | When | WWS Artifact to attach |
|---|---|---|
| TOR review + announcement | Pre-bid | `1.4-Boundary-Matrix-Synthesis.md` (internal) · TOR final (e-GP system) |
| Bid submission | Bid window | Bid response doc (commercial scope · NOT framework) |
| Evaluation result | Post-bid | Decision Log entry |
| Contract registration | Post-award | `2.2-FSD-SOW` + contract |
| Acceptance milestones | Phase 3-4 | `4.3 UAT-Script-RTM` + sign-off |
| Final payment | Phase 5 | Hypercare gap analysis + final acceptance |

> **Future enhancement:** integrate WWS RTM ↔ e-GP API for automated traceability (out of v1.x scope · roadmap item).

---

## Section 5 · Phase Compliance Summary

Quick reference per phase — "what laws does this phase implicate?"

### Phase 1 · Pre-Project TOR Decoding
- **Primary:** พ.ร.บ.จัดซื้อ § 55-65 (TOR), § 11-19 (committee), § 9 (e-GP)
- **Secondary:** PDPA § 39 (DPIA trigger), Cybersec § 49 (CII screening)
- **DGA:** Initiative I4.2 (regulatory adaptation)
- **Key artifacts:** RTM · Compliance Checklist · Ambiguity Detection · Boundary Matrix · DPIA initial

### Phase 2 · Master Planning
- **Primary:** พ.ร.บ.จัดซื้อ § 79-94 (contract · subcontract · amendment)
- **Secondary:** PDPA § 40 (processor agreement)
- **DGA:** EA-GE all domains · Cloud First policy
- **Key artifacts:** CPM · FSD/SOW · Resource Plan · Risk Register · Business Case finalized

### Phase 3 · Execution Unblocking
- **Primary:** พ.ร.บ.จัดซื้อ § 88-89 (amendment), § 99-102 (acceptance committee)
- **Secondary:** none directly
- **DGA:** EA-GE Technology · Application alignment check
- **Key artifacts:** Walkthrough sign-offs · Site Audit · RAID weekly

### Phase 4 · UAT · Go-Live
- **Primary:** พ.ร.บ.จัดซื้อ § 95-106 (acceptance · penalty)
- **Secondary:** PDPA § 30-37 (data subject rights operational), Cybersec § 60-65 (audit)
- **DGA:** PenTest mandate · DGA cybersec baseline
- **Key artifacts:** UAT-RTM · Migration runbook · PenTest cert · DPIA pre-go-live update

### Phase 5 · Closure & Hypercare
- **Primary:** พ.ร.บ.จัดซื้อ § 107-119 (warranty · termination)
- **Secondary:** PDPA § 37 (breach if any), Cybersec § 56-57 (incident reporting)
- **DGA:** Lessons learned · workforce competency (TDGA)
- **Key artifacts:** Hypercare Gap Analysis · Lessons Learned · Margin reconciliation

---

## Section 6 · Audit Defense Patterns

3 patterns ที่ใช้ defense ในที่ประชุม audit:

### 6.1 "WWS conforms to PMBOK 7 + PRINCE2 + ISO 21502"
→ ใช้ [`Rosetta-Stone.md`](../../Rosetta-Stone.md) (open core)

### 6.2 "WWS handles พ.ร.บ.จัดซื้อ compliance via these artifacts"
→ ใช้ Section 1 ของไฟล์นี้

### 6.3 "WWS handles PDPA + Cybersec compliance via these artifacts"
→ ใช้ Section 2 ของไฟล์นี้ + `DPIA.md.tmpl`

> All 3 patterns together = comprehensive audit-defense package · ใช้ใน committee, ITA review, ผู้ตรวจการแผ่นดิน, สตง.

---

## Section 7 · Gap Disclosure (Honest)

ที่ยัง **ไม่ได้** map ใน v1.0 (future work):

- ❌ ระเบียบกระทรวงการคลังว่าด้วยฯ (regulation supporting พ.ร.บ.) — sub-clause level
- ❌ ระเบียบ ครม. ว่าด้วยการรักษาความมั่นคงปลอดภัยฯ — detailed control mapping
- ❌ ETDA standards (Electronic Transactions Development Agency) — e-signature, e-tax
- ❌ DGA EA-GE detailed reference architecture (currently high-level only)
- ❌ Sector-specific regulations (banking · healthcare · transport · ฯลฯ)
- ❌ Local government (อปท.) procurement specifics

> Contributions welcome via CONTRIBUTING.md · this crosswalk is Apache 2.0.

---

## Section 8 · How to Use

### For PM
1. Identify your engagement's regulatory inventory (`1.3.1-Regulatory-Inventory.md`)
2. Match against Section 1-3 of this crosswalk
3. Verify each required artifact exists in your RTM
4. Use Section 5 (Phase Compliance Summary) as exit checklist supplement
5. Use Section 6 (Audit Defense Patterns) for committee meetings

### For Auditor
- Open Section 1-3 to verify legal-artifact mapping
- Cross-check with engagement's actual RTM rows
- Confirm DPIA exists if PDPA § 39 trigger applies
- Confirm PenTest cert exists per Cybersec § 60-65

### For Bidder
- Use Section 5 to estimate effort per phase by regulation
- Use Section 6 to write bid response "compliance approach" section

---

## Section 9 · Disclaimer

This crosswalk is a **working reference** prepared by the framework author based on publicly available law text and DGA documentation. It is:

- ✅ Useful for orientation, training, and audit preparation
- ✅ Apache 2.0 — adapt freely for your engagement
- ❌ **NOT** legal advice
- ❌ **NOT** a substitute for review by qualified Thai counsel
- ❌ **NOT** guaranteed comprehensive (see Section 7 gaps)

Always verify against:
- Latest version of the actual law (สำนักงานคณะกรรมการกฤษฎีกา)
- Current DGA guidance (www.dga.or.th)
- Engagement-specific legal review

---

## Section 10 · References

| Source | URL / Citation |
|---|---|
| พ.ร.บ.การจัดซื้อจัดจ้างฯ 2560 | http://www.ratchakitcha.soc.go.th/ |
| PDPA 2562 | https://www.pdpc.or.th/ |
| Cybersecurity Act 2562 | https://www.ncsa.or.th/ |
| DGA | https://www.dga.or.th/ |
| TDGA | https://tdga.dga.or.th/ |
| e-GP | https://www.gprocurement.go.th/ |
| Office of Council of State (กฤษฎีกา) | http://web.krisdika.go.th/ |

---

## Change Log

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-17 | Initial map — พ.ร.บ.จัดซื้อ 2560 · PDPA · Cybersec · DGA · e-GP |

---

**END** · Apache 2.0 · Contributions welcome under CLA.
