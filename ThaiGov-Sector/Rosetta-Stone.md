# Rosetta Stone — WWS Framework ↔ PMBOK 7 ↔ PRINCE2

> Cross-walk ระหว่าง WWS Framework (ThaiGov-Sector edition) กับ international PMO standards
> **Status:** v0.4.1 (2026-05-17) — initial release
> **Purpose:** ให้ใช้กับ Thai gov ที่ลูกค้าอ้าง standard ต่างกัน + พิสูจน์ว่า WWS not-ad-hoc

---

## 🎯 Why this mapping matters

1. **กรรมการตรวจรับ / สตง.** บางครั้งถาม "framework ที่ใช้คือ PMBOK / PRINCE2 ใช่มั้ย" → ตอบ "WWS ที่ map กับ PMBOK 7 / PRINCE2"
2. **Onboarding ทีมใหม่** ที่มี PMBOK / PRINCE2 background → เข้าใจ WWS ผ่าน parallel
3. **Pitch ลูกค้า international** — แสดงว่า framework not arbitrary · grounded ใน proven standards
4. **Audit defense** — wherever ลูกค้าอ้าง international standard → มี cross-walk ตอบได้

---

## 📊 Phase-level Cross-walk

| WWS Phase | PMBOK 7 Performance Domain | PMBOK 7 Process Group | PRINCE2 Stage | PRINCE2 Theme |
|---|---|---|---|---|
| **Phase 1** Pre-Project & TOR Decoding | Stakeholders · Planning · Uncertainty | Initiating + Planning (early) | Starting up a Project (SU) + Initiating a Project (IP) | Organization · Plans · Risk · Business Case |
| **Phase 2** Master Planning | Planning · Team · Delivery (prep) | Planning | Initiating a Project (IP, plan portion) | Plans · Quality · Change |
| **Phase 3** Execution & Unblocking | Delivery · Team · Measurement | Executing + Monitoring & Controlling | Controlling a Stage (CS) + Managing Product Delivery (MP) | Progress · Quality · Change · Risk |
| **Phase 4** UAT & Go-Live Readiness | Delivery · Measurement · Uncertainty | Executing + Monitoring & Controlling | Controlling a Stage (CS) + Managing Stage Boundaries (SB) | Quality · Change · Progress |
| **Phase 5** Closure & Hypercare | Measurement · Project Work · Stakeholders | Closing | Closing a Project (CP) | Business Case · Organization |

**Adoption sequence (WWS-specific):** Phase 1 → 5 (KB seed) → 2 → 4 → 3 — derived from R04 research · ไม่มี exact mapping ใน PMBOK/PRINCE2 (เพราะเป็น Thai-gov pragmatic ordering)

---

## 🔍 Component-level Cross-walk (13 components)

### Phase 1 Components

| WWS Component | PMBOK 7 Process | PRINCE2 Activity |
|---|---|---|
| 1.1 TOR Ingestion (7 sub-tasks + 1.1.2.5) | Collect Requirements · Define Scope | SU: Prepare Project Brief · IP: Define and Analyze Products |
| 1.2 RTM | Define Scope · Validate Scope | IP: Create Product Description |
| 1.3 Compliance Checklist | Plan Risk Management · Plan Stakeholder Engagement | IP: Risk Management Strategy + Quality Management Strategy |

### Phase 2 Components

| WWS Component | PMBOK 7 Process | PRINCE2 Activity |
|---|---|---|
| 2.1 Master Schedule CPM (7 sub-tasks) | Develop Schedule · Sequence Activities · Estimate Activity Durations | IP: Plan the Project + Refine the Business Case |
| 2.2 FSD and SOW Templates | Define Scope · Plan Procurement Management | IP: Set up the Project Controls |
| 2.3 Resource Plan | Estimate Activity Resources · Plan Resource Management | IP: Plan the Project (resource portion) |

### Phase 3 Components

| WWS Component | PMBOK 7 Process | PRINCE2 Activity |
|---|---|---|
| 3.1 Parallel Dev Workflow | Direct and Manage Project Work · Manage Quality | CS: Authorize a Work Package + Review Work Package Status · MP: Accept a Work Package + Execute a Work Package |
| 3.2 Walkthrough Approval | Validate Scope · Control Quality · Manage Stakeholder Engagement | CS: Take Corrective Action · SB: Plan the Next Stage |
| 3.3 Hardware and Site Audit | Manage Quality · Monitor Risks | CS: Review Stage Status (audit-style) |

### Phase 4 Components

| WWS Component | PMBOK 7 Process | PRINCE2 Activity |
|---|---|---|
| 4.1 Master Data Migration | Direct and Manage Project Work · Manage Quality | MP: Execute a Work Package (cutover) |
| 4.2 Security and PenTest | Plan Risk Management · Implement Risk Responses | CS: Review Stage Status · SB: Plan the Next Stage (Go-Live) |
| 4.3 UAT Script and RTM | Validate Scope · Control Quality | SB: Authorize a Stage Boundary (Go/No-Go) |

### Phase 5 Components

| WWS Component | PMBOK 7 Process | PRINCE2 Activity |
|---|---|---|
| 5.1 Hypercare Gap Analysis (8 sub-tasks) | Close Project or Phase · Monitor Communications | CP: Prepare Planned Closure + Hand over Products |
| 5.2 Lessons Learned AI KB | Close Project or Phase · Manage Communications | CP: Evaluate the Project + Recommend Project Closure |

---

## 🧰 Methods (8) — Cross-walk to PMBOK Tools and Techniques

| WWS Method | Closest PMBOK 7 Tool / Technique | Closest PRINCE2 Theme |
|---|---|---|
| **Visitor Pattern** (meta) | Stakeholder Engagement Plan (adapted per phase) | Organization (project roles evolve) |
| **Walkthrough Approval** | Inspection · Approved Change Requests · Demonstrations | Quality (Quality Review technique) |
| **Time Box** | Time Management · Sprint planning · Iteration timebox (Agile) | Plans (Stage Plan timeboxes) |
| **Black Box Initiative** | Decision-Making · Facilitation Techniques | Progress (timeboxed reviews) |
| **Stealth Discovery** | Stakeholder Analysis · Elicitation Techniques (Interview + Observation) | Organization (informal stakeholder map) |
| **Undercover Audit** | Quality Audit · Inspection | Quality (Quality Audit, but covert variant) |
| **50 Reports Method** | Analytical Techniques · Data Analysis · Trend Analysis | Business Case (data-driven scope) |
| **Hypercare Gap Analysis** | Procurement Audit · Variance Analysis | Business Case · Risk (post-delivery loss prevention) |

---

## 📋 Where WWS adds value beyond PMBOK / PRINCE2

WWS เพิ่มสิ่งเหล่านี้ที่ PMBOK / PRINCE2 ไม่มี:

1. **Thai gov regulatory grounding** — พรบ.การจัดซื้อจัดจ้าง 2560 · e-GP · PDPA 2562 · ITA · ป.ป.ช. · พรบ.คอมฯ 2550 · ระเบียบ กองทุน — มาตรฐานสากลไม่ครอบ
2. **AI augmentation per phase** — 9 prompts + JSON schemas + eval harness ที่ใช้ AI ในส่วนที่ AI ทำได้ดี
3. **Field-tested method library** — 10 methods ที่ codify จาก practitioner experience ใน Thai gov B2B context (incl. Committee De-risking specific to พรบ.จัดซื้อ 2560 acceptance committee liability · Tech Lead Interface specific to non-tech PM↔SA/TL handoff)
4. **2-tier governance** — funding tier (กองทุน) + operational tier · Thai-specific contract structure
5. **Bid-response 3-layer detection** — patterns ของ e-bidding document ที่ international standards ไม่มี
6. **Adoption sequence 1→5→2→4→3** — pragmatic ordering ที่ลด risk เร็วสุด · proven ผ่าน R04 research

---

## 🔗 References

- PMBOK 7 mapping basis: `../Research/PMBOK-Overview.md` · `../Research/2026-05-16_GovTech-PMO-Repo-5Phase-Structure-Research.md`
- PRINCE2 reference: AXELOS PRINCE2® 7th Edition (2023)
- Adoption sequence rationale: `../Research/R04-Thai-Gov-Lifecycle-Mapping.md`
- WWS Framework methodology: this folder · `_methods/` · `_shared/`

---

## 📜 Version

- **v0.4.1 (2026-05-17)** — initial release · phase + component + method cross-walks
- **v0.5+** (planned) — add CMMI · ISO 21500 · COBIT mapping when triggered by engagement need
