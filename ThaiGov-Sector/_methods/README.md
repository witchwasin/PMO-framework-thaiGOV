# Signature Methods Library

> Cross-phase methodology procedures — codify จาก field experience
> ใช้ cross-phase — ไม่ผูกกับ phase ใด phase หนึ่ง
> **Status:** v1.2.0 (2026-05-18) — **10 methods** · scope-boundary compliant · 10th method "Tech Lead Interface" added in WWS v1.3.2 per D-PCC08

---

## 📚 The Methods (10 active)

### Meta-method (cross-phase posture)
| Method | Used in | Pattern |
|---|---|---|
| [`Visitor-Pattern.md`](Visitor-Pattern.md) | **All 5 phases** (meta-pattern) | Persona / posture rotation per phase |

### Operating cadence (process spine)
| Method | Used in | Pattern |
|---|---|---|
| [`Walkthrough-Approval.md`](Walkthrough-Approval.md) | Phase 3 (execution), Phase 4 (sign-off) | Formal approval cadence (uses Facilitator posture) |
| [`Time-Box-Method.md`](Time-Box-Method.md) | All phases (meeting / ceremony enforcement) | Fixed duration · variable scope |
| [`Black-Box-Initiative.md`](Black-Box-Initiative.md) | All phases (operating culture) | Eliminate single-owner bottleneck · sync-only sessions |

### Tactical methods (phase-specific)
| Method | Used in | Pattern |
|---|---|---|
| [`Stealth-Discovery.md`](Stealth-Discovery.md) | Phase 1 (pre-project intel) | Political-savvy investigation (uses Curious Learner persona) |
| [`Undercover-Audit.md`](Undercover-Audit.md) | Phase 1 (req), Phase 3 (audit), Phase 4 (UAT readiness) | Hands-on integrity check (uses QA Sampling Visitor persona) |
| [`50-Reports-Method.md`](50-Reports-Method.md) | Phase 1 (data-driven req), Phase 2 (sizing) | Data-driven volume pattern |
| [`Hypercare-Gap-Analysis.md`](Hypercare-Gap-Analysis.md) | Phase 1 (contract review), Phase 5 (warranty period) | Coverage gap detection (5-dim template) |
| [`Committee-De-risking.md`](Committee-De-risking.md) 🆕 v1.1.0 | Phase 4 (acceptance), Phase 5 (close-out) | Wrap acceptance in regulatory armor · Thai gov พรบ.จัดซื้อ 2560 specific |
| [`Tech-Lead-Interface.md`](Tech-Lead-Interface.md) 🆕 v1.3.2 | Phase 1.1 → 2.1 → 2.2 → 3.1 boundaries | Structured PM↔SA/Tech Lead handoff with sign-off form · 4 boundary meetings |

> **Visitor Pattern** = meta-method ครอบ tactics ทั้งหมด · กำหนด posture
> **Walkthrough + Time Box + Black Box** = 3 cadence methods ที่เสริมกัน · Walkthrough = event · Time Box = enforcement · Black Box = operating culture
> **Committee De-risking** = Thai gov-specific · pair กับ Walkthrough Approval (event) + Stealth Discovery (intel) สำหรับ acceptance ratification
> **Tech Lead Interface** = non-tech PM handoff discipline · pairs with v1.3.0 Tech Glossary + v1.4.0 SA sub-tasks (1.1.5.5 · 2.1.4 · 2.2.6 · 3.1.2)

---

## 🎯 ทำไมต้องมี Methods Library แยกจาก Phase

1. **Reuse cross-phase** — Undercover Audit ใช้ได้ทั้ง Phase 1, 3, 4
2. **Identity carrier** — methods = framework IP differentiator · travel ข้าม engagement
3. **Method evolves separately from process** — process structure อาจเปลี่ยน · method core ยังคงอยู่
4. **Onboarding pivot** — new team member อ่าน methods ก่อน → เข้าใจ "วิธีคิด" ของ framework

---

## 📝 Method Document Structure (standard)

แต่ละ method file มีโครงสร้างเหมือนกัน:

1. **Method Name** + 1-line tagline
2. **เมื่อไหร่ใช้** — trigger conditions
3. **Why it works** — underlying principle
4. **How to execute** — step-by-step procedure
5. **Anti-patterns** — เมื่อไหร่ห้ามใช้ / ใช้แล้วจะพัง
6. **Outcome signal** — generalized result indicators (no engagement names)
7. **Cross-references** — phases / components ที่เรียกใช้
8. **Evidence ref** — pointer to owner workspace case-study (private)

---

## 🛡️ Scope-Boundary Compliance (v0.3.3 restoration rules)

Method files **ห้ามมี**:
- ❌ Customer / engagement names (specific company or agency names from past projects)
- ❌ Vendor / partner brand names
- ❌ Internal codenames ของ customer system
- ❌ Stakeholder ชื่อจริง / role title ที่ identifying

Method files **เก็บได้**:
- ✅ Methodology procedure (step-by-step)
- ✅ Anti-patterns + ethical guardrails
- ✅ Generalized outcome numbers (ลด X mandays, ลด cycle Y%) — abstracted from engagement
- ✅ Engagement **archetype** (B2B manufacturing ERP, national EV fleet, etc.) — generic descriptor only
- ✅ "Evidence ref" pointer → owner workspace `01-Portfolio/Case-Studies/` (private)

→ ตาม `02-WWSFramework/CLAUDE.md` scope-boundary lock · v0.3.1 cleanup intent

---

## 📜 History

| Version | Date | Change |
|---|---|---|
| v0.1 Skeleton | 2026-05-16 | 4 method scaffolds (placeholder content) |
| v0.2.0 | 2026-05-16 | Real Examples populated from Personal Memoir (engagement-named) |
| **deleted** | 2026-05-16 | Folder removed in v0.3.0 over-correction during scope-boundary cleanup |
| **v0.3.3** | 2026-05-16 | **Restored** — 4 methods rewritten generic + scope-boundary compliant · 5th method (Visitor Pattern · meta-method) authored fresh |
| **v0.3.4** | 2026-05-17 | **Bonus methods** — Time Box (Scrum theory + practitioner pattern) · Hypercare Gap Analysis (lifted from Phase 5.1 to cross-phase) · Black Box Initiative (operating culture · pair with Walkthrough) |
| **v1.1.0** | 2026-05-17 | **Committee De-risking** added (Method #9) — Thai gov acceptance committee fear/liability framework · pairs with `wws-compliance-check` skill · post-v1.0.1 critique fix |
| **v1.2.0** | 2026-05-18 | **Tech Lead Interface** added (Method #10) — non-tech PM handoff discipline · 4 phase-boundary structured Q+A meetings + sign-off form · ships with WWS v1.3.2 · advisor-suggested at v1.3.0 design · per D-PCC08 |

### Roadmap

- **v0.4.0** — Visualization layer · 6 swimlanes ที่ reference method touchpoints per phase
- **v0.4.1** — Productization base · JSON schemas + eval harness + Rosetta Stone (PMBOK/PRINCE2 cross-walk)
- **v1.0.0** — Field-tested with 3+ TORs (v0.3.4 Field Test #2 reslot here)

> Owner workspace case-studies live in `01-Portfolio/Case-Studies/` (private — not part of framework distribution).
