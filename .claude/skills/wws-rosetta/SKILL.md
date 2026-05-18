---
name: wws-rosetta
description: Quick lookup ระหว่าง WWS Framework ↔ PMBOK 7 ↔ PRINCE2 — ตอบ "WWS Phase 3 = PMBOK อะไร?", "PRINCE2 Quality Theme = WWS sub-task ไหน?". ใช้สำหรับ audit defense, international pitch, onboard PMBOK/PRINCE2-trained team. Trigger keywords - "rosetta", "PMBOK mapping", "PRINCE2 mapping", "cross-walk", "international standard", "audit defense", "เทียบ PMBOK", "WWS to PMBOK"
origin: WWS Framework
version: 0.2.0
triggers:
  - "rosetta"
  - "PMBOK mapping"
  - "PRINCE2 mapping"
  - "cross-walk"
  - "international standard"
  - "audit defense"
  - "เทียบ PMBOK"
  - "WWS to PMBOK"
related_skills:
  - wws-method-pick
  - wws-phase-exit
  - wws-decision-log
  - wws-pre-handoff-review
---

# WWS Rosetta Skill

> **Domain:** Bidirectional mapping WWS ↔ PMBOK 7 ↔ PRINCE2
> **Source of Truth:** `02-WWSFramework/ThaiGov-Sector/Rosetta-Stone.md`

---

## 🎯 When to use

- **Audit defense** — สตง./กรรมการตรวจรับถาม "framework ที่ใช้คือ PMBOK ใช่มั้ย"
- **Onboard ทีมใหม่** ที่มี PMBOK 7 / PRINCE2 background → explain WWS ผ่าน parallel
- **International pitch** — แสดงว่า WWS not arbitrary · grounded ใน proven standards
- **Translation in reports** — เขียน status report ใน vocab ที่ลูกค้าคุ้น
- **Cross-reference** — ระหว่างทำ Phase X · อยากดูว่า PMBOK / PRINCE2 ให้คำแนะนำอะไร

## 🔧 Lookup Patterns

### Pattern A — WWS → International
```
"WWS Phase 2 = อะไรใน PMBOK / PRINCE2 ?"

→ Open Rosetta-Stone.md
→ Section "Phase-level Cross-walk"
→ Row "Phase 2"
→ Return:
   - PMBOK 7 Domain: Planning · Team · Delivery (prep)
   - PMBOK 7 Process Group: Planning
   - PRINCE2 Stage: Initiating a Project (IP, plan portion)
   - PRINCE2 Theme: Plans · Quality · Change
```

### Pattern B — International → WWS
```
"PRINCE2 Quality Theme = WWS ที่ไหน ?"

→ Search Rosetta-Stone.md component-level
→ Find rows referencing "Quality"
→ Return:
   - Phase 2.1 (Quality Management Strategy)
   - Phase 3.2 Walkthrough Approval
   - Phase 4.3 UAT Script + RTM
   - Phase 5.1 Hypercare Gap Analysis
```

### Pattern C — Concept lookup
```
"Earned Value Management ใน WWS อยู่ไหน ?"

→ EVM ใน WWS = Phase 2.1 Master Schedule (CPM) + Phase 3 progress tracking
→ ไม่มี dedicated component (EVM ไม่ใช่ Thai gov standard practice)
→ Note: ใช้ %-complete + milestone-based reporting แทน
```

## 📐 Quick Reference Table (extract จาก Rosetta-Stone.md)

| WWS Phase | PMBOK 7 PG | PRINCE2 Stage |
|---|---|---|
| 1 Pre-Project · TOR Decoding | Initiating + Planning (early) | Starting Up (SU) + Initiating (IP) |
| 2 Master Planning | Planning | Initiating (IP plan portion) |
| 3 Execution · Unblocking | Executing + M&C | Controlling Stage (CS) + Managing Delivery (MP) |
| 4 UAT · Go-Live | Executing + M&C | Controlling Stage (CS) + Managing Boundaries (SB) |
| 5 Closure · Hypercare | Closing | Closing Project (CP) |

## 🎤 Audit/Pitch Talking Points

### "WWS ไม่ใช่ framework ตามใจ — มี standard backing"

```
✅ "WWS map ตรงกับ PMBOK 7 Performance Domains 8 domains ครบ"
✅ "Phase model ของ WWS = PRINCE2 stage structure + Thai gov-specific adaptation"
✅ "งาน Quality Management WWS อิง PMBOK Quality Domain + PRINCE2 Quality Theme"
✅ "Adoption sequence (Phase 1 → 5 → 2 → 4 → 3) = Thai gov pragmatic ordering ที่ไม่มีใน PMBOK/PRINCE2"
```

### "Why WWS not just use PMBOK directly?"

```
✅ "PMBOK = international generic · WWS = Thai gov-specific overlay"
✅ "WWS เพิ่ม layer: พ.ร.บ.จัดซื้อ 2560, e-GP, PDPA, NDID, walkthrough culture"
✅ "PMBOK ไม่มี: TOR ingestion procedure, RTM ที่ trace 100%, hypercare gap KB"
✅ "ใช้ PMBOK ตรงๆ ใน Thai gov = miss Thai-specific risk + compliance"
```

## ⚠️ Anti-patterns

- ❌ บอกว่า "WWS = PMBOK rebrand" → ไม่จริง · มี Thai-specific addition
- ❌ Skip Rosetta lookup ตอนคุยกับ stakeholder PMBOK-trained → ใช้ vocab สับสน
- ❌ Force mapping 100% → บางส่วน WWS เป็น original (4 unique methods)
- ❌ Ignore "ที่ WWS เพิ่ม PMBOK ไม่มี" → undersell IP

## 🤖 AI-Augmented Lookup

```
User: "Phase 3 Walkthrough Approval = ?"
AI: → Open Rosetta-Stone.md
    → Search "Walkthrough"
    → Found: Component 3.2 maps to:
       - PMBOK: Inspection (Quality domain) + Verify Scope process
       - PRINCE2: Quality Review Technique + Stage Boundary checkpoint
       - Difference: WWS adds time-boxed customer sign-off cadence (Thai gov-specific)
```

## ✅ Quality Gate

ก่อน claim cross-walk ในที่ formal:
- [ ] อ่าน Rosetta-Stone.md actual section
- [ ] Verify mapping ไม่ใช่ AI hallucinate
- [ ] Cite section + line
- [ ] Flag จุดที่ WWS เพิ่มเติม (ไม่ใช่ mapping 1-to-1)

## 🔗 Cross-References

- Source doc: `02-WWSFramework/ThaiGov-Sector/Rosetta-Stone.md`
- Used by: All phase work (audit defense layer)
- Complement: [`wws-method-pick`](../wws-method-pick/SKILL.md) — Thai-specific methods ที่ไม่มี mapping
- PMBOK ref: `Research/PMBOK-Overview.md` · `Research/WBS-Reference.md`
- PRINCE2 ref: (TBD — เพิ่ม Research/PRINCE2-Reference.md ใน v0.6)
