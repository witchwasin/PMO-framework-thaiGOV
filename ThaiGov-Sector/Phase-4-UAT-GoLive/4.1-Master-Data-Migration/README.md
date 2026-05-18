# 4.1 Master Data Migration Kit

> **Mission:** Migrate data จาก legacy → new system โดยไม่หาย ไม่เพี้ยน ไม่ถูก audit จับ

---

## 🎯 What & When

- **Trigger:** New system stable + Phase 3 complete
- **Owner:** Tech Lead + Data Steward
- **Effort:** 1-4 สัปดาห์ + dry-run + final migration

## 📥 Inputs

- Source data inventory
- Target data model (FSD)
- Mapping spec (source → target)
- Data quality rules
- PDPA + gov retention requirements

## 📤 Outputs

- `migration-plan.xlsx`
- `data-mapping-spec.xlsx`
- `dry-run-results.md`
- `migration-runbook.md`
- `rollback-plan.md`
- `data-quality-report.md` (pre + post)

## ✅ Sub-tasks (detailed)

1. **4.1.1 Data Inventory** — source systems + tables + volume
2. **4.1.1 Mapping Spec** — source → target with transformation rules
3. **4.1.3 Data Quality Pre-Assessment** — completeness, accuracy, duplicates, PII handling
4. **4.1.4 Migration Tooling** — ETL / script / manual / hybrid
5. **4.1.5 Dry-Run Iterations** — N rounds with sampling + full
6. **4.1.6 Cutover Migration Window** — final migration with downtime
7. **4.1.7 Post-Migration Validation** — counts, sampling, business rule check
8. **4.1.8 Sign-off** — Data Steward + Business Owner

## 🎯 Exit Criteria

- 100% records migrated (or accounted for)
- Data quality target met
- Validation by business
- Rollback tested + ready

## ⚠️ Anti-patterns

- ❌ Skip dry-run — เจอ issue ตอนของจริง = disaster
- ❌ No data quality baseline — ไม่รู้ว่า migration ทำให้แย่ลงหรือไม่
- ❌ PII handling โดยไม่ระวัง PDPA — fine + criminal exposure

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
