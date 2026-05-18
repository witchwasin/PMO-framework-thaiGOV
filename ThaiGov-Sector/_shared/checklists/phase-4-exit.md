# Phase 4 Exit Checklist — UAT & Go-Live

> **CHECKLIST:** Phase 4 Exit · v1.1 · 2026-05-17 (v0.6.0 mode-revisit step added per Field Test #1 F-009 + I-027)
> **Used in:** Final exit before declaring "Go-Live successful" + entering Phase 5 Hypercare
> **Owner:** PM + Customer acceptance committee · **Signoff:** Acceptance committee chair

---

## 🔄 PHASE 4 ENTRY — Mode-Strategy Revisit (v0.6.0 add per I-027)

**Before starting Phase 4 work · re-evaluate mode strategy:**

- [ ] Check current mode in `inventory.yaml` matches Phase 4 reality
- [ ] If audit/historical mode + Phase 4 is now LIVE (cutover happening) → upgrade to `live+execution`
- [ ] If `truncated` mode → confirm Phase 4 scope still truncated or expand to full
- [ ] Update mode + SNAPSHOT.md delta if changed

---

## 🚦 UAT entry hard requirement (v0.6.0 add per I-029)

**Cannot enter UAT execution without:**

- [ ] **Quantitative pass criteria defined** for every test type (Load Test, PenTest, Functional UAT)
  - Concurrent user threshold · Response time at percentile · Throughput target · Error rate ceiling
- [ ] **AMB-001-class blockers RESOLVED** (per 1.1.7 Step 0 escalation gate · per I-030)
- [ ] If pass criteria absent → STOP. Escalate to sponsor. Cannot proceed.

**Anti-pattern (v0.6.0 prohibition):** Entering UAT with `รายงาน Load Test` requirement but no thresholds was Field Test #1 UAT-001 finding. Result: vendor + agency cannot agree on "pass" · UAT exit becomes disputable.

---

## 4.1 Data Migration

- [ ] Source data quality assessed · cleansing rules approved
- [ ] Migration scripts tested in staging
- [ ] Dry-run migration done · timing benchmarked
- [ ] Rollback procedure tested
- [ ] Reconciliation report: source ↔ target row counts + checksums
- [ ] PII/personal data: PDPA-compliant handling (DPO sign-off)
- [ ] Cutover window defined · go/no-go criteria explicit

## 4.2 Security / PenTest

- [ ] PenTest scope agreed (per NIST SP 800-115 or OWASP Top 10 2021)
- [ ] PenTest executed · findings categorized (CVSS v3.1)
- [ ] Critical + High findings remediated · verified
- [ ] Medium findings: remediation plan with deadline
- [ ] Compliance attest: พรบ.ไซเบอร์ 2562 (CII reporting if applicable) · ITA
- [ ] InfoSec sign-off from agency หน่วยงานความปลอดภัย

## 4.3 UAT

- [ ] UAT plan approved · scenarios cover all REQs (RTM test_id mapping verified)
- [ ] UAT executed · every test case has pass/fail/blocked status
- [ ] Defect log: 0 blocker open · 0 critical open · approved deferrals listed
- [ ] User training delivered · attendance + completion logged
- [ ] UAT acceptance signed by user representative (not just PM)

---

## Go-Live Readiness

### Technical
- [ ] Production environment ready · resources provisioned
- [ ] Monitoring + alerting configured (uptime, performance, error)
- [ ] Backup + DR tested · RTO/RPO met
- [ ] Runbook published · on-call rotation defined

### Operational
- [ ] Cutover plan signed · go/no-go meeting scheduled
- [ ] Support helpdesk ready · escalation matrix communicated
- [ ] Communication plan: customer end-users notified
- [ ] Rollback decision criteria explicit

### Compliance
- [ ] PDPA: privacy notice live · consent mechanism active
- [ ] พรบ.คอม: log retention 90+ days verified
- [ ] ITA: transparency requirements met (if public-facing)
- [ ] Funding-tier (v0.2.2): final milestone progress report submitted to fund secretariat

---

## Bidder Commitments Final Audit (v0.2.2)

- [ ] Every commitment in `bidder_commitments_extracted` verified:
  - [ ] **Delivered** — evidence attached
  - [ ] **Modified** — change request approved by customer
  - [ ] **Not delivered** — flagged in Phase 5 Lessons Learned + may affect final acceptance

---

## Acceptance

- [ ] Acceptance committee meeting held
- [ ] รายงานการตรวจรับฉบับสมบูรณ์ signed
- [ ] Final payment trigger evidence packaged
- [ ] Phase 4 EXIT-SUMMARY signed by PM + Customer counterpart

---

## Cross-References
- Sub-tasks: `Phase-4-UAT-GoLive/` (4.1-4.3)
- Bidder commitments: from 1.1.2 Step 2.5 (v0.2.2)
- Methods: `Walkthrough-Approval.md` (for acceptance meeting structure)
