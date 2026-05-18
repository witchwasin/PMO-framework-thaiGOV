# Project SLIS — Engagement Brief

> **⚠️ SYNTHETIC CASE STUDY** · ทุกชื่อ · ตัวเลข · stakeholder = สมมติทั้งหมด · ใช้สำหรับการเรียนรู้ใน Onboarding Course เท่านั้น
> ไม่อ้างอิงโครงการจริงใดๆ ทั้งภาครัฐและเอกชน

---

## 📋 Engagement at a Glance

| Field | Value |
|---|---|
| **Project Code** | SLIS-2569 |
| **Project Name** | Smart Library Information System |
| **Customer** | กระทรวง X (fictional) |
| **End Users** | ห้องสมุดประชาชน 220 แห่งทั่วประเทศ |
| **Budget** | 80,000,000 บาท (80 ลบ.) |
| **Duration** | 18 เดือน (2569-Q3 ถึง 2571-Q1) |
| **Vendor (winning bidder)** | Vendor Alpha (fictional consortium) |
| **WWS PM** | คุณอาร์ม (engagement owner) |
| **Mode declared** | `intake_mode: live` · `execution_mode: bid` · `phase_2_5_strategy: full` |

---

## 🎯 Business Goal

ปรับปรุงระบบบริหารห้องสมุดประชาชน 220 แห่ง ที่ปัจจุบันใช้ระบบ legacy (Web 1.0 ปี 2552) ให้เป็น modern cloud-based system ที่:

1. **Patron experience** — ค้นหา / ยืม / คืน / จองหนังสือผ่าน mobile app
2. **Librarian workflow** — catalog management · acquisition · circulation · reporting จาก dashboard เดียว
3. **Cross-library lending** — ยืม-คืน inter-library โดยไม่ต้องไปสาขาเดิม
4. **Open data integration** — เปิด API ให้ EdTech ผู้สนใจดึงข้อมูลหนังสือไป mash-up
5. **Analytics** — usage pattern · popular books · librarian KPI

---

## 🏛 Stakeholder Landscape (overview · detail ใน stakeholder-list.md)

```
┌─────────────────────────────────────────────────────────────────┐
│                      Tier 1 (Decision)                          │
│  ปลัดกระทรวง X · กรรมการ Steering Committee 5 ท่าน              │
└────────────────────┬────────────────────────────────────────────┘
                     │
       ┌─────────────┴──────────────┬─────────────────────────────┐
       ▼                            ▼                             ▼
┌──────────────┐         ┌────────────────────┐         ┌───────────────┐
│ Tier 2       │         │ Tier 2 (เซ็นรับ)   │         │ Tier 3 (User) │
│ คณะกรรมการ   │         │ คณะกรรมการ         │         │ บรรณารักษ์    │
│ จัดทำ TOR    │         │ ตรวจรับพัสดุ 5 ท่าน│         │ 220 สาขา      │
└──────────────┘         └────────────────────┘         │ + ประชาชน     │
                                                        └───────────────┘
```

**⚠️ Critical (สำหรับ Lesson 4):** Acceptance Committee = 5 ท่าน · ทุกท่านมี personal liability ตาม พรบ.จัดซื้อ 2560 มาตรา 120

---

## 📅 Timeline & Milestones

```
2569-Q3                                                              2571-Q1
   │                                                                    │
   ▼                                                                    ▼
   ├─[Phase 1: Pre-Project · เดือน 1-3]──TOR Decoded · Compliance · RTM v1.0
   │
   ├─[Phase 2: Master Planning · เดือน 4-5]──CPM baselined · FSD signed (M1)
   │
   ├─[Phase 3: Execution · เดือน 6-16]──Build · Walkthrough · HW Audit
   │           ├─Sprint 1-5: Catalog + Patron module (M2 · เดือน 10)
   │           ├─Sprint 6-10: Circulation + Cross-library (M3 · เดือน 14)
   │           └─Sprint 11-14: Analytics + Open API
   │
   ├─[Phase 4: UAT & Go-Live · เดือน 17-18]──UAT (M4 · เดือน 17) · GO-LIVE (M5 · เดือน 18)
   │
   └─[Phase 5: Closure & Hypercare · เดือน 18+ · 12 เดือน warranty → M6 retention เดือน 30]
              └─Acceptance · Lessons KB · Hypercare
```

> **Phase durations:** Phase 1 = 3 mo · Phase 2 = 2 mo · Phase 3 = 11 mo · Phase 4 = 2 mo · Phase 5 = 1 mo concurrent with start of warranty (warranty 12 mo → ends month 30 = M6 retention release) · **Total active delivery: 18 months** · aligned with `TOR-excerpt.md` §3.2 milestone table

**Key milestone payments:**
- 20% on contract signing
- 30% on FSD acceptance (end Phase 2)
- 30% on UAT acceptance (Phase 4 — **เป็น focus ของ Lesson 4**)
- 15% on go-live + 1-month stabilization
- 5% retention release at end of warranty

---

## 🚨 Known Risks (from Pre-bid Stealth Discovery)

| Risk | Likelihood | Impact | Owner |
|---|---|---|---|
| R-001 · Multi-site rollout coordination (220 branches) | High | High | PM |
| R-002 · Librarian resistance to new workflow | Medium | High | Change Mgr |
| R-003 · Cross-library data migration · legacy schema heterogeneous | High | Medium | Tech Lead |
| R-004 · กรรมการตรวจรับ 5 ท่าน · มี 2 ท่าน gov-veteran · ระมัดระวังเป็นพิเศษ | Medium | High | PM |
| R-005 · TOR มี keyword traps หลายจุด (เทียบเท่า · ไม่น้อยกว่า) | High | High | PM |

> **Note for learners:** ลอง pick method/skill สำหรับแต่ละ risk เอง · Lesson 3 จะ check answers ใน checkpoint · ใน Lesson 4 จะลงลึก method ของ R-004

---

## 🤖 AI Augmentation Plan

ตาม WWS Framework `data classification`:

| Data | Tier | LLM provider | Rationale |
|---|---|---|---|
| TOR (procurement-published) | L1 Public | Cloud OK | Already public per e-GP |
| Bid response (Vendor Alpha) | L2 Internal | Cloud OK with redaction | Awarded · published |
| Patron PII (ชื่อ-ที่อยู่ผู้ยืม) | L3 Confidential | **Ollama local-only** | PDPA 2562 |
| Inter-ministry communication | L3 Confidential | Ollama | Internal gov memo |

---

## 📚 Why this engagement matters for the course

| Lesson | Uses this engagement to teach |
|---|---|
| **Lesson 1** | Mental model: ดู scope · timeline · stakeholders ของ engagement จริงๆ ก่อนเข้า theory |
| **Lesson 2** | Decode TOR (จาก `TOR-excerpt.md`) · identify ambiguities |
| **Lesson 3** | Match scenarios กับ method · เช่น R-002 ใช้ method ไหน? |
| **Lesson 4** | Build Evidence Pack สำหรับ Phase 4 acceptance · cope กับ R-004 (5-committee fear) |
| **Lesson 5** | Capture F-/L-/I- จากการทำ engagement · feed AI KB |

---

## 🛡 Confidentiality Note

ทั้งหมดในเอกสารนี้ = **synthetic** · สร้างขึ้นเพื่อการเรียนรู้
- "Project SLIS" ไม่มีอยู่จริง
- "Ministry X" · "Vendor Alpha" · "Committee Chair K." = fictional
- งบ 80 ลบ. · 220 สาขา · 18 เดือน = round number ที่สมมติให้สมจริง

→ ใช้ปฏิบัติแทน engagement จริงได้ตามต้องการ · ไม่มีข้อจำกัด privacy

---

**Next:** อ่าน [`TOR-excerpt.md`](TOR-excerpt.md) เพื่อเห็น TOR ที่จะ decode ใน Lesson 2
