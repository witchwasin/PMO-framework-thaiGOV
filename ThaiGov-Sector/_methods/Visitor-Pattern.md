# Method: Visitor Pattern (Stakeholder Rotation)

> **Tagline:** "Same PM, different visitor pass — adapt posture to phase, not personality"
> **Status:** v0.3.3 (2026-05-16) — generic methodology · scope-boundary compliant

---

## 🎯 เมื่อไหร่ใช้

- ทุกโครงการ — เป็น **meta-pattern** ที่ครอบทั้ง project lifecycle
- จำเป็นมากใน Thai gov + B2B enterprise ที่ power dynamic เปลี่ยนทุก phase
- เมื่อ PM คนเดิมต้องสวมหลายบทบาทตลอด engagement (Discovery → Execution → Closure)
- เมื่อ trust + access ของ stakeholder ต่อ PM **เปลี่ยน** ระหว่าง phase

## 💡 Why it works

- **One persona doesn't fit all phases** — Phase 1 ต้องการ "curious learner" เพื่อเก็บ ground truth · Phase 5 ต้องการ "coach" เพื่อ transfer ownership · ใช้ persona เดียวทั้ง lifecycle = stuck dynamic
- **Persona = posture, not personality** — PM คนเดียวกัน เก่งเหมือนเดิม · แต่ **stance** ที่แสดงต่อ stakeholder ต่างกัน
- **Persona เลือกตาม power dynamic ที่ต้องการ:**
  - Low-power posture (learner) → ได้ informal info, ป้องกัน defensive stakeholder
  - Equal-power posture (architect) → ทำงาน collaborative
  - High-trust posture (coach) → transfer responsibility
- **Anchor tactics ผูกกับ persona:** Stealth Discovery ใช้ Curious Learner · Undercover Audit ใช้ QA Sampling Visitor · Walkthrough Approval ใช้ Facilitator (ไม่ใช่ judge)

## 🔧 How to execute

### Persona × Phase Mapping

| Phase | Persona | Posture | Anchor tactics | Key signal |
|---|---|---|---|---|
| **Phase 1** Pre-Project / TOR Decoding | **Curious Learner** ("น้องใหม่ที่มาเรียนรู้") | Low-power, asking, listening | Stealth Discovery · story-based interview | ได้ informal flow + hidden agenda |
| **Phase 2** Master Planning | **Architect / Co-Designer** (paired with team) | Equal-power, collaborative | CPM workshop · FSD co-authoring | ทีมรู้สึก ownership ของ plan |
| **Phase 3** Execution & Unblocking | **QA Sampling Visitor** (verify claims) | Neutral observer, fact-finding | Undercover Audit · spot check | ground truth ที่ paper จับไม่ได้ |
| **Phase 4** UAT & Go-Live | **User Proxy Visitor** (sit beside end-user) | Empathic, advocate-from-inside | UAT walkthrough · user shadowing | empathy + edge case ที่ test script ไม่ครอบ |
| **Phase 5** Closure & Hypercare | **Consultant / Coach Visitor** (mentor, not doer) | High-trust, hands-off, advisory | Knowledge transfer · post-mortem facilitator | ทีมลูกค้า run เองได้ · PM step back |

### Step 1 — Declare current persona ทุก phase entry

- ใน Phase kickoff → tell team + stakeholders explicitly ว่า "ใน phase นี้ผมจะอยู่ในบทบาท X"
- ห้าม implicit · stakeholder ต้องรู้ว่า PM กำลังใส่หมวกใบไหน
- Persona declaration → ไปอยู่ใน MOM / kickoff deck

### Step 2 — Match tactic กับ persona

- ก่อนใช้ tactic ใด ๆ → check ว่า tactic นั้น fit กับ persona ปัจจุบันมั้ย
- ตัวอย่าง:
  - ✅ Stealth Discovery + Curious Learner (Phase 1) — natural
  - ❌ Stealth Discovery + Coach (Phase 5) — incongruent, จะดู manipulative
  - ✅ Undercover Audit + QA Sampling (Phase 3) — natural
  - ❌ Undercover Audit + Co-Designer (Phase 2) — เสีย trust, ทีมจะรู้สึกถูกสอดส่อง

### Step 3 — Transition signals

Persona switch ต้องเกิดที่ **milestone boundary**, ไม่ใช่ระหว่าง phase:

| From → To | Trigger | Communication |
|---|---|---|
| Curious Learner → Co-Designer | TOR sign-off · FSD start | Kickoff Phase 2 deck: "Discovery จบ · ตอนนี้เรา design ด้วยกัน" |
| Co-Designer → QA Sampling | FSD sign-off · Dev start | Sprint 1 kickoff: "ผมจะ sample audit · ไม่ใช่ทุก task" |
| QA Sampling → User Proxy | Dev exit · UAT entry | UAT kickoff: "ผมนั่งข้างผู้ใช้ · ไม่ใช่ฝั่ง dev" |
| User Proxy → Coach | Go-Live · Hypercare start | Hypercare kickoff: "ทีมรันเอง · ผมเป็นที่ปรึกษา" |

### Step 4 — Anti-incongruence check ก่อน high-stake meeting

ก่อนเข้า meeting ใหญ่ ๆ → ถามตัวเอง:
1. ตอนนี้ phase อะไร · persona ควรเป็นอะไร
2. ที่ผมจะพูด/ทำใน meeting นี้ match persona นั้นมั้ย
3. ถ้าไม่ match → ปรับ posture (ไม่ใช่ปรับ message)

## ⚠️ Anti-patterns

- ❌ **ใช้ persona เดียวทั้ง lifecycle** — เช่น remain "Curious Learner" ใน Phase 4 = signal weakness · stakeholder จะหมด confidence
- ❌ **ไม่ communicate persona switch** — ทีมงงว่า PM เปลี่ยนไป
- ❌ **ใช้ Coach posture ตอนยังต้อง execute** (Phase 2-3) — abdication
- ❌ **ใช้ Curious Learner หลัง trust สูง** — condescending · ดูเป็นการเล่นบท
- ❌ **Mix persona ใน meeting เดียว** — สลับ posture กลางทาง · stakeholder สับสน
- ❌ **Persona ที่ไม่ตรง phase** = tactic ที่ใช้ก็จะ fail (ดู Step 2)
- ❌ **เลียนเสียง / สวมบท** เกินจริง — persona คือ posture ไม่ใช่ acting · ห้าม fake personality

## ✅ Ethical guardrails

- Persona shift = **posture เปลี่ยน · person ไม่เปลี่ยน** — same integrity, same accountability
- ห้ามใช้ persona เพื่อปกปิด material risk / financial loss / compliance issue
- ห้ามใช้ Curious Learner หลอกเก็บข้อมูลที่ stakeholder รู้แล้วว่าไม่ต้องการให้รู้
- Persona transition ต้อง explicit + communicated · ไม่ stealth switch

## 📊 Outcome signal (จาก field application)

- Discovery cycle เก็บ informal flow ได้ครบ + lower friction กับ operational user (Phase 1)
- Vendor/internal team accept QA sampling ไม่ defensive (Phase 3) — เพราะ posture "verify the claim" ไม่ใช่ "catch the liar"
- Hypercare phase ทีมลูกค้าเข้าระบบเอง · PM step back successfully (Phase 5)
- 1 engagement archetype (B2B manufacturing ERP turnaround, 2022-2023): PM ใช้ persona rotation ตลอด 14-month lifecycle · stakeholder trust preserved across all 6 milestone sign-offs

## 🔗 Cross-References

- **Wraps these tactics:**
  - Phase 1 — `_methods/Stealth-Discovery.md` (uses Curious Learner persona)
  - Phase 3 — `_methods/Undercover-Audit.md` (uses QA Sampling Visitor persona)
  - Phase 3-4 — `_methods/Walkthrough-Approval.md` (uses Facilitator posture)
- **Phase touchpoints:**
  - All 5 Phase READMEs — declare persona at kickoff
  - `_shared/templates/MOM.md.tmpl` — persona declaration field at top

> **Evidence ref:** Synthesized from observed posture rotation across multiple engagement archetypes (B2B manufacturing ERP turnaround 2022-2023 · national EV fleet rollout 2021 · others). Owner workspace `01-Portfolio/Case-Studies/` retains full narrative per engagement (private).
