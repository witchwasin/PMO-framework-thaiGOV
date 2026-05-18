# WBS Infrastructure Checklist — กันลืม infra tasks ตอนแตก WBS

> **Use this:** Phase 2 Master Planning · ตอน PM แตก WBS หลังจาก TOR decode (Phase 1) เสร็จ
> **Audience:** PM ภาครัฐที่ไม่ใช่สาย tech · ใช้ checklist เป็น **มี Tech Lead นั่งข้างๆ** ตอนคิด WBS
> **Output:** Updated WBS + RAID entries สำหรับ gap ที่เจอ + commitment จาก Tech Lead/Vendor
> **Effort:** 30-45 นาที (walk-through กับ Tech Lead) · 1-2 ชั่วโมง (deep review)

---

## 🎯 ปัญหาที่ Checklist นี้แก้

PM ภาครัฐที่ไม่ใช่สาย tech มัก:
- ❌ แตก WBS จาก TOR ตรงๆ → ลืม **hidden infra task** ที่ vendor ไม่ระบุ (CI/CD · observability · DR)
- ❌ ยอมรับ "vendor จะดูแล" โดยไม่ verify scope ใน BOQ
- ❌ พบ gap ตอน UAT/Go-Live แล้วต้องเพิ่ม scope = budget pain

→ **ใช้ checklist นี้ก่อน WBS finalize** · ทุก ❌ หรือ ❓ ในตาราง = task ที่ต้องคุยกับ Tech Lead/Vendor + อาจต้องเพิ่ม WBS entry

---

## 🗺️ How to Use

```
1. Open this checklist + วาง WBS draft + BOQ/SOW ของ vendor ข้างกัน
2. Schedule 60-90 นาที กับ SA + Tech Lead (หรือ vendor tech contact) — PM facilitate
3. Walk ทุก category · ทุกข้อ — ติ๊ก ✅ / ❌ / ❓
4. ทุก ❌ + ❓ → ใส่ใน RAID log + assign owner + due date
5. ตรวจอีกครั้งก่อน Phase 2 exit gate
```

> 🔔 **Note (v1.3.1):** Walk-through participants คือ **PM + SA + Tech Lead** · PM facilitate · SA leads tech reading · TL contributes implementation perspective
>
> **v1.4.0 จะเพิ่ม:** Dedicated `2.1.4 WBS Tech Review` sub-task ที่ **SA formal approve** baseline · กัน "WBS โดน sign-off โดยไม่มี tech input" · checklist นี้กลายเป็น tool ของ 2.1.4 (per D-PCC08)

**Symbol legend:**
- ✅ = ครอบใน WBS/BOQ แล้ว · มี deliverable owner
- ❌ = ลืม / vendor ไม่ commit · **ต้องเพิ่ม WBS** หรือ raise issue
- ❓ = ไม่ชัดเจน · ต้องถามอีก
- N/A = ไม่ applicable กับ engagement นี้ (ระบุเหตุผล)

---

## 1️⃣ Compute & Hosting

> **Why PM cares:** Server/cloud cost = หลักของ BOQ · ลืม HA = ระบบล่มทำลาย credibility

| # | Question | ✅/❌/❓ | Notes |
|---|---|---|---|
| 1.1 | กำหนด environment ครบ 3 ชั้นไหม? (DEV · UAT · PROD · บางที่ + Staging) | | |
| 1.2 | PROD มี **redundancy** หรือ single instance? · ถ้า single = SLA achieve ได้ไหม? | | |
| 1.3 | On-prem vs Cloud — ตัดสินด้วย criteria อะไร? (cost · sovereignty · existing infra) | | |
| 1.4 | Cloud region/zone ตรง compliance ไหม? (data residency · PDPA · sovereignty) | | |
| 1.5 | Capacity plan รับ peak load (เช่น year-end · campaign) มีไหม? | | |

**Common gaps:**
- ลืม UAT env → vendor ทำ test ใน PROD = risk
- Single instance PROD → SLA 99.9% impossible ทาง physics

---

## 2️⃣ Data & Storage

> **Why PM cares:** Data loss = political damage · backup policy หย่อน = สตง./ป.ป.ช. ตรวจเจอ

| # | Question | ✅/❌/❓ | Notes |
|---|---|---|---|
| 2.1 | DB primary type ระบุชัด? (RDBMS · NoSQL · combined) · justify เลือก | | |
| 2.2 | **Backup policy** — frequency · retention period · restore-tested? | | |
| 2.3 | Object storage (เอกสาร · scan · attachment) — แยกจาก DB ไหม? | | |
| 2.4 | **Data retention** ตาม กฎหมาย/ระเบียบ (พ.ร.บ.จัดเก็บเอกสาร · PDPA) ชัดเจน? | | |
| 2.5 | Archive strategy เมื่อ data เก่าเกิน online retention? | | |
| 2.6 | Master Data migration plan (ถ้ามีระบบเก่า) — owner + cutover date | | |

**Common gaps:**
- "Vendor จัดการ backup" → ไม่ระบุ frequency · ไม่เคยทดสอบ restore
- ใส่ scan PDF ลง DB blob → DB ใหญ่เกินไป · backup ช้า

---

## 3️⃣ Integration

> **Why PM cares:** Thai gov ส่วนใหญ่ต้อง integrate (ThaID · DGA Connect · กรมบัญชีกลาง · e-GP) · ลืม API task = delay

| # | Question | ✅/❌/❓ | Notes |
|---|---|---|---|
| 3.1 | ระบบภายนอก (other gov · partner · vendor) ที่ต้อง integrate — list ครบไหม? | | |
| 3.2 | แต่ละ integration — sync · async · batch? (มี MQ ใน WBS ไหม?) | | |
| 3.3 | Authentication กับระบบภายนอก — protocol (SAML · OAuth · mTLS · API key)? | | |
| 3.4 | Failure handling — partner down ทำยังไง? · retry policy · circuit breaker? | | |
| 3.5 | Integration testing strategy — sandbox · staging · contract test? | | |
| 3.6 | API Gateway / ESB หรือเปล่า? · ใครเป็น owner? | | |

**Common gaps:**
- TOR ระบุ "integrate กับ ThaID" → ไม่มี task setup environment + testing sandbox
- Lump integration as 1 task → ไม่ break down ต่อ partner

---

## 4️⃣ Security

> **Why PM cares:** PenTest sign-off + ป.ป.ช./ITA audit · security gap = go-live block

| # | Question | ✅/❌/❓ | Notes |
|---|---|---|---|
| 4.1 | Authentication strategy ระบุชัด? (local · SSO · MFA · ThaID) | | |
| 4.2 | Authorization model — RBAC · ABAC? · role list approve ใครบ้าง? | | |
| 4.3 | TLS — internal traffic encrypted ไหม? (ไม่ใช่แค่ external) | | |
| 4.4 | Secrets management — ที่ไหน? (vault · KMS · config file = ❌) | | |
| 4.5 | PDPA compliance — DPIA ทำหรือยัง? · data subject right implement? | | |
| 4.6 | **PenTest** scope + budget ใน BOQ? · vendor commit fix critical/high? | | |
| 4.7 | Audit log — ทุก action sensitive log? · retention ตาม PDPA? | | |

**Common gaps:**
- "Security คือ vendor's responsibility" → ไม่ระบุ scope ใน BOQ
- PDPA = checklist เฉยๆ · ไม่มี DPIA จริง

---

## 5️⃣ Performance & Scale

> **Why PM cares:** SLA spec ใน TOR · vendor commit ตรวจสอบได้ไหม

| # | Question | ✅/❌/❓ | Notes |
|---|---|---|---|
| 5.1 | TOR ระบุ SLA — vendor commit เป็น SLO + SLI measurable? | | |
| 5.2 | Load test ทำเมื่อไหร่? · ใครเป็น owner? · expected concurrent user? | | |
| 5.3 | Caching strategy — มีไหม? (Redis · in-memory · CDN) · invalidation policy? | | |
| 5.4 | CDN จำเป็นไหม? (web/mobile public-facing → มัก needed) | | |
| 5.5 | Database — read replica สำหรับ reporting แยกจาก transactional? | | |
| 5.6 | Auto-scaling policy — vertical · horizontal · manual? · threshold? | | |
| 5.7 | **DR** (Disaster Recovery) plan — RPO/RTO target? · test schedule? | | |

**Common gaps:**
- SLA 99.9% ใน TOR · ไม่มี load test ใน WBS = vendor commit แบบไม่มี verify
- DR ใส่ใน BOQ แต่ไม่เคย failover test

---

## 6️⃣ CI/CD & Release

> **Why PM cares:** Deploy painful = production downtime · rollback ทำไม่ได้ = ระบบ stuck broken

| # | Question | ✅/❌/❓ | Notes |
|---|---|---|---|
| 6.1 | CI/CD pipeline — มีไหม? · vendor commit setup + train team? | | |
| 6.2 | Deployment strategy — blue-green · canary · rolling? (มัก default rolling) | | |
| 6.3 | **Rollback procedure** — ระบุชัด + test แล้ว? | | |
| 6.4 | Database migration — versioned? · rollback-able? | | |
| 6.5 | Release cadence — weekly · sprint-end · ad-hoc? · approval process? | | |
| 6.6 | Hotfix process — when prod-critical · channel ผ่านอะไร? | | |

**Common gaps:**
- "Vendor deploy manual" → no CI/CD = future scaling pain
- ไม่มี rollback test → ทุก deploy = uncontrolled risk

---

## 7️⃣ Observability & Operations

> **Why PM cares:** Phase 5 Hypercare ทำไม่ได้ ถ้าไม่มี observability · vendor commit handover ครบไหม

| # | Question | ✅/❌/❓ | Notes |
|---|---|---|---|
| 7.1 | **Logging** — centralized? (ELK · Loki · CloudWatch) · retention? | | |
| 7.2 | **Metrics & Alert** — dashboard? · who watches? · oncall rotation? | | |
| 7.3 | APM tool — มีไหม? (Datadog · New Relic · open-source) | | |
| 7.4 | Error tracking — Sentry · BugSnag · custom? | | |
| 7.5 | Health check endpoint — every service มี · monitor 24/7? | | |
| 7.6 | Runbook สำหรับ common incident — มีไหม? · ใครเป็น owner? | | |
| 7.7 | Handover plan — vendor train customer ops team กี่วัน? · documentation? | | |

**Common gaps:**
- "Logging มี" → SSH เข้า server cat file = ไม่ใช่ observability
- Vendor hypercare 30 วัน · ไม่ train customer team → cliff หลังหมดสัญญา

---

## 8️⃣ Compliance & Audit

> **Why PM cares:** สตง./ป.ป.ช./ITA audit · evidence pack ขาด = ตรงนี้ค่อย scrambled

| # | Question | ✅/❌/❓ | Notes |
|---|---|---|---|
| 8.1 | Audit log scope ครบไหม? (login · action · data change · admin op) | | |
| 8.2 | Audit log **immutable** ไหม? (append-only · WORM storage) | | |
| 8.3 | Evidence Pack 8 docs · vendor commit ทุก doc ใน WBS? | | |
| 8.4 | Compliance Traceability Matrix · sync กับ TOR clauses? | | |
| 8.5 | RTM (Requirement Traceability Matrix) · update cadence? | | |
| 8.6 | **PDPA DPIA** completed + approved? · DPO sign-off? | | |
| 8.7 | Data subject right (DSR) — process implement + tested? | | |
| 8.8 | ITA / สตง. document — ใครจัดทำ? · format approve ก่อน? | | |

**Common gaps:**
- Audit log มี · มัน mutable (เก็บใน app DB ที่ admin write ได้) = audit ตีตก
- Evidence Pack ทำตอน UAT แล้ว → late · ควรเริ่ม Phase 3

---

## 📊 Output Template (สำหรับ raise ใน Phase 2 exit)

หลัง walk-through · summarize เป็น:

```markdown
# WBS Infrastructure Gap Report — <Engagement> · Phase 2

**Walk-through date:** YYYY-MM-DD
**Participants:** PM + Tech Lead + (Vendor architect)
**WBS version reviewed:** v0.X

## Summary
- ✅ Categories pass: X/8
- ❌ Gap found: Y items → must add to WBS or raise
- ❓ Unclear: Z items → follow-up before Phase 2 exit

## Critical gaps (must fix before exit)
| Cat | Item | Gap | Action | Owner | Due |
|---|---|---|---|---|---|
| 5.7 | DR plan | Vendor commit DR site but no RPO/RTO target | Add to WBS: "5.7-DR-design-and-failover-test" | Vendor TL | YYYY-MM-DD |
| 8.6 | PDPA DPIA | Not started | Schedule DPIA workshop · DPO required | PMO + Legal | YYYY-MM-DD |

## Follow-up needed (clarify)
- Item N — question to ask + by when

## RAID entries added
- R-XXX: <risk>
- I-XXX: <issue>
- D-XXX: <decision needed>
```

---

## 🔗 Related

- [`GLOSSARY.md` § Tech Architecture](../../GLOSSARY.md#-tech-architecture-pm--tech-lead-vocabulary) — vocabulary primer
- [`tech-further-reading.md`](../references/tech-further-reading.md) — deeper reading per category
- [`_methods/Black-Box-Initiative.md`](../../_methods/Black-Box-Initiative.md) — when vendor avoids commit, escalate via this method
- [`_methods/Walkthrough-Approval.md`](../../_methods/Walkthrough-Approval.md) — use for gap closure session with vendor

---

> 🛡️ **Attribution:** Categorization adapted from system design patterns ([primer](https://github.com/donnemartin/system-design-primer) CC BY 4.0) · filtered through Thai gov procurement reality + ITA/PDPA/สตง. audit requirements.
