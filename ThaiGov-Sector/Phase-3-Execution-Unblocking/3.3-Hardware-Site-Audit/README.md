# 3.3 Hardware & Site Audit

> **Mission:** Verify ground truth — อย่าเชื่อ vendor report, ไปดูเอง
> **R05 finding:** "Visitor Undercover" hardware audit = niche method ที่ Western framework ไม่ค่อยพูดถึง

---

## 🎯 What & When

- **Trigger:** มี HW component / site installation / on-premise system / data center
- **Owner:** PM + Tech Lead + (optional) external auditor
- **Effort:** 1-3 site visits + post-visit synthesis

## 📥 Inputs

- HW BOQ / install plan
- Site readiness report จาก vendor
- Network / power / cooling spec
- Past audit findings (ถ้ามี)

## 📤 Outputs

- `site-audit-report.md` — per visit
- `hardware-inventory-verified.xlsx` — actual vs. claimed
- `discrepancy-log.md` — gap + resolution plan
- `photo-evidence/` — site photos (if allowed)

## 🧬 Method Used

- Visitor Undercover Audit (primary)

## ✅ Sub-tasks (detailed)

1. **3.3.1 Audit Plan** — what to verify (HW serial, count, location, network, power)
2. **3.3.1 Pre-Visit Prep** — checklist + cover story (if undercover variant)
3. **3.3.3 Site Visit Execution** — observe → verify → photograph (where allowed)
4. **3.3.4 Hardware Inventory Verification** — serial number match + condition
5. **3.3.5 Infrastructure Check** — network spec, power redundancy, cooling, security
6. **3.3.6 Discrepancy Logging** — gap between claim + reality
7. **3.3.7 Resolution Tracking** — vendor fixes + re-verification
8. **3.3.8 Final Audit Sign-off** — site ready for production

## 🎯 Exit Criteria

- All HW physically verified
- Site readiness signed off (network, power, cooling, security, access)
- No critical discrepancy outstanding
- Photo / document evidence archived

## ⚠️ Anti-patterns

- ❌ Trust vendor checklist verbatim
- ❌ Visit only once (pre-install) — post-install audit ก็ต้องมี
- ❌ Skip undercover variant when politically sensitive

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
