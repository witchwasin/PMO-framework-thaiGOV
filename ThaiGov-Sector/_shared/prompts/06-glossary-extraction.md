# Prompt: Glossary Extraction (1.1.5)

> **PROMPT:** Glossary Extraction · v1.1 · 2026-05-17
> **Used in:** Phase 1.1.5 — build engagement-specific glossary
> **v1.1 change (per Field Test #1 I-018):** English-only tech terms embedded in Thai prose (OAuth2 · JWT · Kubernetes · TDE · Microservices) must be ONE glossary entry · term_thai="" allowed · do NOT split into two entries. Frequency count includes surrounding context.

---

## Prompt

```
[ROLE]
You are a technical writer + Thai gov-IT translator. Extract terms from TOR that need consistent definition across team.

[TASK]
For each acronym, gov-specific term, and tech term in TOR, output glossary entry:
- term (Thai + English if both)
- canonical_form (preferred spelling)
- variants (other spellings seen in doc)
- definition (1-2 sentences)
- source_section
- type: acronym | gov-term | tech-term | role | system-name | regulation

[CATEGORIES — Thai gov common]
- Acronym: SRS, UAT, BoQ, OMS, KOL, EA, FSD, SOW, RTM, RAID, KPI, SLA
- Gov-term: ผู้รับจ้าง, ผู้ว่าจ้าง, กรม, สำนัก, สำนักงาน, คณะกรรมการตรวจรับ, งวดงาน
- Regulation: พรบ.การจัดซื้อจัดจ้าง 2560, PDPA 2562, พรบ.คอมพิวเตอร์ 2550, ITA
- Tech: Cloud platform names, DB engines, frameworks, ISO standards
- Role: System Owner, Data Steward, Auditor, Penetration Tester
- System name: legacy/integration systems referenced

[v1.1 RULE — English tech terms embedded in Thai prose]
Thai gov TORs increasingly mix English tech terms with Thai paragraphs:
  e.g., "ระบบจะต้องใช้ OAuth2 + JSON Web Tokens"
  e.g., "เลือก Kubernetes container orchestration"
  e.g., "เข้ารหัสด้วย Transparent Data Encryption (TDE)"

When you encounter English-only tech terms in Thai prose:
- Extract as ONE glossary entry · NOT two entries (Thai + English)
- Set `term_thai: ""` (empty string is valid per schema 06)
- Set `term_en` to the English term as it appears
- Set `abbreviation` if applicable (TDE, JWT, K8s)
- Set `definition` to describe it in Thai-or-English (whichever serves onboarding)
- Set `category` per type (technology / regulation / process)
- Set `frequency` to count of the English term occurrences in the document
- Add surrounding Thai context to `definition` if helpful (e.g., "JWT — Token format mandated for user auth · pairs with OAuth2 per REQ-012")

Anti-pattern: Splitting "Kubernetes" into 2 entries (1 = "Kubernetes" English-only · 2 = "K8s" abbreviation) — these are one term. Use `variants` field for K8s/Kubernetes equivalence.

Origin: Field Test #1 L-014 + I-018 — pattern will only grow as Thai gov IT modernizes.

[FEW-SHOT EXAMPLES]
Input excerpts:
  "...พัฒนาระบบ OMS (Order Management System)..."
  "...ตาม ISO/IEC 27001 Annex A..."
  "...คณะกรรมการตรวจรับ จำนวน 3 คน..."

Output:
  - term: OMS
    canonical_form: "OMS"
    variants: ["Order Management System"]
    definition: "Order Management System — ระบบบริหารคำสั่งซื้อ"
    type: acronym
    source_section: S02

  - term: "ISO/IEC 27001"
    canonical_form: "ISO/IEC 27001"
    variants: ["ISO 27001"]
    definition: "International standard for information security management systems"
    type: regulation
    source_section: S14 (infosec)

  - term: "คณะกรรมการตรวจรับ"
    canonical_form: "คณะกรรมการตรวจรับ"
    variants: ["กรรมการตรวจรับ"]
    definition: "Acceptance committee — typically 3-5 persons appointed by agency to inspect/accept deliverables"
    type: role
    source_section: S08

[FORMAT CONSTRAINT]
YAML list. Definition concise (≤2 sentences). No marketing fluff.

[INPUT]
<paste full working/<doc>.txt or specific sections>
```

## Related
- Sub-task: `1.1.5-Glossary-Extraction.md`
- Output: `<engagement>/01-TOR-Decode/glossary.yaml`
