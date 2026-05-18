<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Mock Evidence Pack · for Onboarding Course L4 ACTION 2 reference -->

# Mock Evidence Pack Checklist · SLIS Acceptance

> **Source engagement:** Project SLIS (synthetic)
> **For:** Phase 4 Committee Acceptance Meeting · 5 กรรมการ
> **Reference for:** Lesson 4 ACTION 2 (design Evidence Pack 8 docs)
> **Critical insight:** ทุก doc มาจาก Phase 1-3 · ไม่ใช่สร้างใหม่ตอน UAT

---

## Committee Fear Profile (จาก acceptance-scenario.md)

| # | กรรมการ | Role | Fear primary | Fear secondary |
|---|---|---|---|---|
| F. | ท่าน F. (Chair) | ประธาน · 25 yr civil service | สตง. flag (เคยถูก 8 yr ago) | ม.157 ป.อาญา |
| #2 | กรรมการ #2 | IT Director | Technical merit · ระบบทำงานจริงไหม | Architectural decisions defensible |
| #3 | กรรมการ #3 | Finance | Payment + vendor commit + scope | ระเบียบฯ ข้อ 175 ทำตามจริงไหม |
| #4 | กรรมการ #4 | Legal | Citation ระเบียบ/พรบ. ชัดไหม | ม.121 protection valid |
| #5 | กรรมการ #5 | User rep (librarian) | UAT pass · user เข้าใจ system จริง | Training adequate |

---

## Evidence Pack · 8 Core Documents

### Doc #1 · Compliance Traceability Matrix

- **Origin:** Phase 1.3 (1.3.1 Regulatory Inventory + 1.3.2 Compliance Traceability Matrix)
- **File:** `_engagement/01-Pre-Project/1.3-Compliance/compliance-checklist.yaml`
- **Content:** กฎหมาย 9 sources → REQ → evidence mapping · ~94 ข้อ
- **Addresses fear of:** F. (Chair · audit trail) + #4 (Legal · citation)
- **Walkthrough cue:** "ทุก REQ trace กลับไปกฎหมายไทยที่ apply ได้"

### Doc #2 · PenTest Results (3rd-party certified)

- **Origin:** Phase 4.2 (4.2.5 Remediation + 4.2.8 Final Sign-off)
- **File:** `_engagement/04-UAT-GoLive/4.2-PenTest/pentest-report.pdf` + cert
- **Content:** OWASP Top 10 + Thai-gov specific (ITA, PDPA) · all critical/high closed
- **Addresses fear of:** F. (Chair · external verify) + #4 (Legal · 3rd-party defensible)
- **Walkthrough cue:** "Independent vendor cert · ไม่ใช่ self-attestation"

### Doc #3 · UAT Sign-off

- **Origin:** Phase 4.3.2 UAT Execution
- **File:** `_engagement/04-UAT-GoLive/4.3-UAT/uat-execution-results.xlsx` + librarian sign-off
- **Content:** UAT scripts pass · librarian rep + patron rep signed · defect closure log
- **Addresses fear of:** #5 (User rep · ของจริง works) + F. (Chair · user accept)
- **Walkthrough cue:** "User actual · ไม่ใช่ vendor self-test"

### Doc #4 · Architecture Decision Records (ADRs)

- **Origin:** Phase 2.2.8.5 System Design + ADR (SA-owned)
- **File:** `_engagement/02-Planning/adr/ADR-{0001..0020}-*.md`
- **Content:** ~20 ADRs · Michael Nygard pattern · context/decision/alternatives/consequences
- **Addresses fear of:** #2 (IT Director · technical why) + #4 (Legal · TOR equivalence defense)
- **Walkthrough cue:** "ทุก architectural decision อธิบายได้ · ทำไมเลือก X ไม่ใช่ Y"

### Doc #5 · Risk Register + Mitigation Log

- **Origin:** Phase 1.3.3 Risk Register seed + ongoing through Phase 2-4
- **File:** `_engagement/_findings/risk-register.xlsx`
- **Content:** R-001 ถึง R-NNN · severity · mitigation · status · evidence link
- **Addresses fear of:** F. (Chair · active risk mgmt) + ทุกท่าน
- **Walkthrough cue:** "Risk identified แต่ต้นโครงการ · mitigated · ไม่ใช่ surprise ตอน UAT"

### Doc #6 · Vendor Commitment Letter (ถ้ามี gap)

- **Origin:** Phase 4 acceptance prep · response to ข้อสังเกต
- **File:** `_engagement/04-UAT-GoLive/4.3-UAT/vendor-commitment-letter.pdf`
- **Content:** ระบุ remediation action ของแต่ละข้อสังเกต · timeline · consequence ถ้าไม่ทำตาม (retention/penalty)
- **Addresses fear of:** #3 (Finance · payment + timeline) + F. (Chair · accountable)
- **Walkthrough cue:** "Vendor commit เป็นลายลักษณ์อักษร · ไม่ใช่ verbal"

### Doc #7 · Bid-Response Delta

- **Origin:** Phase 1.1.2.5 Deliverable Reconciliation
- **File:** `_engagement/01-Pre-Project/1.1.2.5-bid-response-layers.yaml`
- **Content:** 156 clauses · 23 deltas (vendor commit เกิน/ต่ำกว่า TOR)
- **Addresses fear of:** #3 (Finance · vendor commit clear) + #4 (Legal · scope defensible)
- **Walkthrough cue:** "Vendor commit ของจริง · trace กลับ TOR ได้ทุกข้อ"

### Doc #8 · Pre-acceptance Walkthrough MOM

- **Origin:** Phase 3.1.7 Mid-Build Review + Phase 3.2 Walkthrough Approval (ทุกรอบ)
- **File:** `_engagement/03-Execution/walkthrough-approval-MOM-{date}.md` (multiple)
- **Content:** ทุก milestone walkthrough · customer + PM + TL signed · feedback captured
- **Addresses fear of:** F. (Chair · evidence trail ต่อเนื่อง) + ทุกท่าน
- **Walkthrough cue:** "Acceptance ไม่ใช่ event ครั้งเดียว · มี trail 5+ walkthroughs ตลอดโครงการ"

---

## 🎯 Key Insight สำหรับ Lesson 4

**ทุก doc accumulate มาตั้งแต่ Phase 1-3** · Phase 4 ไม่ได้สร้างใหม่ตอน UAT · ครึ่งทาง mastery คือเข้าใจว่า:

- Phase 1.1.2.5 + 1.3 + 2.2.8.5 = **backbone ของ Evidence Pack ทั้งชุด**
- ถ้า Phase 1-2 ทำหลวม · Phase 4 acceptance จะ stress mode
- ถ้า Phase 1-2 ทำแน่น · Phase 4 acceptance flow ราบรื่น (committee เซ็นได้แม้ junior PM facilitate)

---

*Mock Evidence Pack for Course v1.3.0 · DO NOT redistribute as competing case study*
