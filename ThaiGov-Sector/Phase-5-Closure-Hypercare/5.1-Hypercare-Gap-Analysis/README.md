# 5.1 Hypercare Gap Analysis

> **Mission:** Stabilize ระบบหลัง go-live + analyze gap ระหว่าง warranty/SLA promise กับ reality
> **R05 finding:** "Warranty gap analysis" ไม่มี standard template — เป็น opportunity ที่ framework เติม

---

## 🎯 What & When

- **Trigger:** Post go-live (day 1 onwards)
- **Owner:** PM + Support Lead
- **Duration:** Typical 30/60/90 day hypercare window

## 📥 Inputs

- Incident log (real-time)
- SLA + warranty terms (จาก contract)
- Support tier definition (L1/L2/L3)
- Production monitoring dashboard

## 📤 Outputs

- `hypercare-tracker.xlsx` — daily incident + resolution
- `sla-vs-actual.md` — gap analysis
- `warranty-gap-report.md` — coverage gap + recommendation
- `daily-issue-summary.md` (per day during hypercare)
- `handover-to-ops.md` — final knowledge transfer

## ✅ Sub-tasks (detailed)

1. **5.1.1 Hypercare Plan** — duration + team + escalation path
2. **5.1.1 Daily War Room** — incidents, response, decision (first week)
3. **5.1.3 Incident Pattern Analysis** — recurring vs one-off
4. **5.1.4 SLA Compliance Monitoring** — actual vs. committed
5. **5.1.5 Warranty Gap Analysis** — what's covered vs. what user expects
6. **5.1.6 Knowledge Transfer to Ops** — handover when vendor exits
7. **5.1.7 Hypercare Exit Decision** — when to declare stable
8. **5.1.8 Post-Hypercare Report** — summary + recommendations

## 🎯 Exit Criteria

- Incident rate stabilized (within SLA)
- Ops team can handle Tier 1/2 alone
- All Sev-1/2 incidents resolved + root cause documented
- Hypercare exit signed off

## ⚠️ Anti-patterns

- ❌ Treat hypercare as overtime (no formal closure)
- ❌ Skip pattern analysis — repeat same firefighting
- ❌ Knowledge stay with vendor (or PM) — ops team can't sustain

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
