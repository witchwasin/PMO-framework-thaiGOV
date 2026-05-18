<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Mock ADR · for Onboarding Course L2 ACTION 1 reference -->

# ADR-0001 · Database Engine Selection · SLIS

> **Source engagement:** Project SLIS (synthetic)
> **Status:** Accepted
> **Date:** 2026-MM-DD (mock)
> **Phase:** 2.2.8.5 System Design + ADR (SA-owned)
> **Author:** SA (customer-side · facilitate by PM)
> **Reviewers:** Tech Lead · Vendor SA · PM

---

## Context

SLIS ต้องเก็บ catalog ของ 220 ห้องสมุดประชาชนทั่วประเทศ · ประมาณ 50K concurrent users peak · 99.5% uptime SLA · ต้อง integrate กับ ThaID + e-GP + กรมบัญชีกลาง

**Constraints จาก Phase 1 tech-assumptions:**

- TOR section 3.4 ระบุ "ฐานข้อมูล Oracle หรือเทียบเท่า" (equivalence_clause)
- หน่วยงานมี Oracle EE license อยู่แล้ว · used for legacy
- Budget hardware: 12M THB (server + storage 3 years)
- Compliance: PDPA + ITA + พรบ.จัดซื้อ 2560

**Forces:**

- Performance ที่ 50K concurrent ต้อง verify-able
- Operational cost (DBA · backup · patch) ต้องคุ้มภายใน 12-month warranty
- กรรมการตรวจรับ #2 (IT Director) จะ challenge ถ้า "เทียบเท่า" ไม่ defensible

---

## Decision

**เลือก PostgreSQL 16 + Patroni HA cluster (3-node) on RHEL 9** ในฐานะ Oracle "เทียบเท่า"

Reasoning chain:

1. TOR ใช้คำว่า "หรือเทียบเท่า" · เปิดให้ vendor argue equivalent · PostgreSQL ผ่าน TPC-C / TPC-H benchmark ที่ ~85% ของ Oracle EE สำหรับ workload SLIS
2. License cost saving ~6.2M THB over 3 yrs · เอาไปลง observability + DR
3. หน่วยงานมี DBA ที่ skill PostgreSQL อยู่แล้ว · risk ของ skill gap ต่ำกว่า Oracle ที่ต้อง pair กับ vendor DBA
4. Migration path ชัด · pg_dump from legacy + dual-write 4 weeks ก่อน cutover

---

## Alternatives Considered

### Alt 1 · Oracle EE 19c

- ✅ ตรงตาม TOR primary spec · ไม่ต้อง argue เทียบเท่า
- ✅ DBA pool ในประเทศกว้าง
- ❌ License cost ~6.5M THB over 3 yrs · กิน budget ที่ดึงไปทำ observability ไม่ได้
- ❌ Audit trail (ITA) ต้อง license Advanced Security เพิ่ม
- **Rejected because:** cost-benefit ไม่คุ้ม · "เทียบเท่า" ทาง legal ทำได้

### Alt 2 · MySQL 8 (with Group Replication)

- ✅ License ฟรี (Community)
- ❌ TPC-H benchmark ต่ำกว่า PostgreSQL ~30% สำหรับ analytical workload (catalog search)
- ❌ Foreign key / row-level security weaker · ไม่ตรง PDPA design requirement
- **Rejected because:** performance ของ analytical query ไม่ผ่าน NFR

### Alt 3 · SQL Server 2022 Standard

- ✅ Integration กับ Active Directory ของหน่วยงาน
- ❌ License ต่อ core (~5.5M over 3 yrs) · ต้องสร้างทักษะ DBA ใหม่
- **Rejected because:** skill gap + cost

---

## Consequences

**Positive:**

- ประหยัด ~6.2M THB license · re-invest กับ observability + DR
- DBA team ของหน่วยงานต่อ skill PostgreSQL ที่มีอยู่
- Audit-friendly (row-level security · WAL archiving · pg_audit extension free)

**Negative:**

- ต้อง draft "เทียบเท่า defense document" สำหรับกรรมการตรวจรับ #2 + #4 (Legal) · 2-3 หน้า + benchmark
- Skill gap ระหว่าง dev team กับ DBA · ต้อง pair programming Sprint 1-2
- DR failover ต้องผ่าน Patroni · ต้อง test scenario ทุก quarter

**Mitigation:**

- Schedule equivalence defense document ส่งกรรมการล่วงหน้า 2 wk ก่อน Phase 4 acceptance meeting
- Pair programming + DBA office hour weekly สำหรับ Sprint 1-2 (per Phase 2.3 resource plan)
- DR test schedule เขียนเข้า Phase 5.1 Hypercare plan

---

## Compliance Check

- ✅ **TOR section 3.4** "หรือเทียบเท่า" — apply equivalence_clause defense
- ✅ **PDPA** — row-level security + pg_audit + encryption at rest + key rotation ต่อ 90 วัน
- ✅ **ITA** — audit trail ทุก data access · 7-year retention
- ✅ **พรบ.จัดซื้อ 2560** — no vendor lock-in · open-source defensible

---

## Related Decisions

- ADR-0002 · Authentication strategy (ThaID OAuth 2.0)
- ADR-0003 · Backup + DR window (12h RPO · 4h RTO)
- ADR-0008 · Observability stack (Prometheus + Grafana + Loki)

---

## Links

- TOR section 3.4 (equivalence_clause)
- `_engagement/_input/01-RAW/tech-assumptions.yaml` line 23-45
- Phase 4 acceptance Evidence Pack doc #4 (this ADR is cited)

---

*Mock ADR for Course v1.3.0 · DO NOT use as real engagement template without sanitization*
