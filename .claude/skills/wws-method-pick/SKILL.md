---
name: wws-method-pick
description: Recommend signature method (จาก 10 methods ใน _methods/) สำหรับสถานการณ์ปัจจุบัน — Stealth Discovery, Visitor Pattern, Undercover Audit, Walkthrough Approval, 50 Reports, Black-Box Initiative, Time-Box, Hypercare Gap Analysis, Committee De-risking, Tech Lead Interface. Trigger keywords - "method pick", "เลือก method", "ใช้ method ไหน", "Stealth", "Undercover", "Walkthrough", "50 Reports", "Black-Box", "Time-Box", "Hypercare gap", "Committee De-risking", "Tech Lead Interface", "SA handoff"
origin: WWS Framework
version: 0.4.0
triggers:
  - "method pick"
  - "เลือก method"
  - "ใช้ method ไหน"
  - "Stealth"
  - "Undercover"
  - "Walkthrough"
  - "50 Reports"
  - "Black-Box"
  - "Time-Box"
  - "Hypercare gap"
  - "Committee De-risking"
  - "committee fear"
  - "acceptance committee"
  - "Tech Lead Interface"
  - "SA handoff"
  - "PM tech handoff"
  - "phase boundary handoff"
related_skills:
  - wws-decision-log
  - wws-findings
  - wws-tor-decode
  - wws-stakeholder-discovery
  - wws-phase-exit
---

# WWS Method Pick Skill

> **Domain:** Method recommender — situation → method match
> **Source of Truth:** `02-WWSFramework/ThaiGov-Sector/_methods/`
> **Catalog:** 10 named methods (signature IP ของ WWS Framework · Committee De-risking added v1.1.0 · Tech Lead Interface added v1.3.2 per D-PCC08)

---

## 🎯 When to use

- ก่อนเริ่ม sub-task — ต้องเลือก method ที่เหมาะ
- เจอสถานการณ์ใหม่ที่ template ไม่ครอบ
- Method review ระหว่าง weekly retro
- Onboard ทีมใหม่ → "method ของเราคืออะไรบ้าง"

## 📚 Method Catalog (10)

| Method | Tagline | Primary use case | File |
|---|---|---|---|
| **Stealth Discovery** | Pre-RFP intelligence ก่อนเสนอราคา | Phase 1 · bid-response prep | `Stealth-Discovery.md` |
| **Visitor Pattern** | สังเกตการณ์เปิดเผย vs ปกปิด | Phase 1, 3 · stakeholder mapping | `Visitor-Pattern.md` |
| **Undercover Audit** | ไปดู site แบบไม่ให้รู้ตัว | Phase 1, 3, 4 · ground-truth verify | `Undercover-Audit.md` |
| **Walkthrough Approval** | Time-boxed black-box sign-off | Phase 3, 4 · approval cadence | `Walkthrough-Approval.md` |
| **50 Reports Method** | Reverse-engineer real usage จาก log | Phase 1, 5 · req prioritization | `50-Reports-Method.md` |
| **Black-Box Initiative** | Capture project intent ก่อน detail | Phase 1 · vision protection | `Black-Box-Initiative.md` |
| **Time-Box Method** | Hard cutoff สำหรับ open-scope task | Cross-phase · scope creep guard | `Time-Box-Method.md` |
| **Hypercare Gap Analysis** | Post-launch gap → improvement KB | Phase 5 · lessons learned seed | `Hypercare-Gap-Analysis.md` |
| **Committee De-risking** 🆕 v1.1.0 | Wrap acceptance in regulatory armor | Phase 4 · Thai gov committee sign-off | `Committee-De-risking.md` |
| **Tech Lead Interface** 🆕 v1.3.2 | Structured PM↔SA/TL handoff at 4 boundaries | Phase 1.1 → 2.1 → 2.2 → 3.1 · non-tech PM handoff discipline | `Tech-Lead-Interface.md` |

## 🔧 Recommendation Decision Tree

```
สถานการณ์: คุณกำลัง...

├── เตรียม bid · ก่อนเซ็นสัญญา
│   ├── ต้องการ informal intel → Stealth Discovery
│   ├── ระบบเก่ามี usage data → 50 Reports Method
│   └── scope ยังไม่ชัด → Black-Box Initiative

├── Verify scope · ระหว่าง execution
│   ├── ลูกค้าบอกแบบไม่ตรงกับ field → Undercover Audit
│   ├── stakeholder mapping → Visitor Pattern
│   └── scope creep → Time-Box Method

├── Approval cycle · sign-off cadence
│   └── customer feedback หลายรอบ → Walkthrough Approval

├── Phase exit · post-launch
│   ├── lessons learned → Hypercare Gap Analysis
│   └── feature ตัด → 50 Reports Method (usage-driven)

├── Acceptance committee · Thai gov sign-off
│   └── committee ลังเลเซ็น → Committee De-risking

├── Non-tech PM ↔ Tech handoff
│   ├── ก่อน WBS sign-off → Tech Lead Interface Boundary #2
│   ├── ก่อน FSD baseline → Tech Lead Interface Boundary #3
│   ├── ก่อน Sprint 1 → Tech Lead Interface Boundary #4
│   └── หลัง TOR decode → Tech Lead Interface Boundary #1

└── General · scope guard
    └── Time-Box Method
```

## 📐 Multi-Method Pattern

หลาย method ใช้ร่วมกันได้ · เช่น:
- **Bid prep:** Stealth Discovery + 50 Reports + Black-Box (parallel)
- **UAT readiness:** Undercover Audit + Walkthrough Approval (sequential)
- **Hypercare:** Hypercare Gap + 50 Reports (post-launch review)

## 🤖 AI-Augmented Recommendation

ใช้ Claude ช่วย:
1. **Describe situation** (1-2 ประโยค)
2. AI ดู decision tree + suggest top 1-2 methods
3. AI link ไป `_methods/<name>.md` สำหรับ execution detail
4. AI flag ถ้า situation = anti-pattern ของ method นั้น

## ⚠️ Anti-patterns

ดู `_methods/<name>.md` ส่วน "Anti-patterns" ของแต่ละ method เสมอ · ตัวอย่าง:
- ❌ Stealth Discovery กับ stakeholder ที่ trust แล้ว → เสียความสัมพันธ์
- ❌ Walkthrough Approval ที่ไม่ time-box → meeting ยืดเยื้อ
- ❌ Undercover Audit ใน scope ที่ไม่ politically sensitive → overkill
- ❌ 50 Reports กับระบบใหม่ไม่มี history → no data
- ❌ Time-Box กับ legal/compliance task → cut corner risk

## 📊 Method Effectiveness Tracking

หลังใช้ method แล้ว · capture ใน `_findings.md`:
```markdown
### L-### · <date> · <phase> · Method: <name> effectiveness
**Used for:** <situation>
**Worked because:** ...
**Could improve:** ...
```

## ✅ Quality Gate

ก่อน execute method · check:
- [ ] อ่าน `_methods/<name>.md` ครบ (Why it works · How · Anti-patterns)
- [ ] Situation match `When to use` ของ method
- [ ] ไม่ติด anti-pattern
- [ ] Multi-method ที่จำเป็น loaded ครบ

## 🔗 Cross-References

- Method files: `02-WWSFramework/ThaiGov-Sector/_methods/`
- README catalog: `02-WWSFramework/ThaiGov-Sector/_methods/README.md`
- Used by: [`wws-tor-decode`](../wws-tor-decode/SKILL.md) · [`wws-phase-exit`](../wws-phase-exit/SKILL.md)
- Effectiveness log: [`wws-findings`](../wws-findings/SKILL.md)
