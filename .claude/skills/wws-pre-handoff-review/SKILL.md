---
name: wws-pre-handoff-review
description: Adversarial pre-handoff review — simulate 3 personas (stakeholder + auditor + skeptic) attack deliverable ก่อน phase-exit/sign-off เพื่อปิด blind-spot. เสริม wws-phase-exit (= checklist) ด้วย critical thinking ฝั่งตรงข้าม. สำคัญสำหรับ ThaiGov bid documents + customer-facing deliverable. Trigger keywords - "review ก่อนส่ง", "tough review", "ตรวจ deliverable", "ก่อน phase-exit", "adversarial review", "peer review", "red team", "ตีก่อนส่ง"
origin: WWS Framework (inspired by feynman `peer-review` · adapted for PMO deliverable critique with Thai-context personas)
version: 0.1.0
triggers:
  - "review ก่อนส่ง"
  - "tough review"
  - "ตรวจ deliverable"
  - "ก่อน phase-exit"
  - "adversarial review"
  - "peer review"
  - "red team"
  - "ตีก่อนส่ง"
  - "critique deliverable"
  - "ก่อน sign-off"
related_skills:
  - wws-phase-exit
  - wws-findings
  - wws-decision-log
  - wws-method-pick
---

# WWS Pre-Handoff Review Skill

> **Domain:** Adversarial deliverable review — find weaknesses BEFORE stakeholder/auditor/competitor finds them
> **Inspired by:** `peer-review` (Feynman) — tough but constructive review pattern · adapted for PMO with Thai-context personas
> **Position:** **Pairs with `wws-phase-exit`** — phase-exit = checklist gate (compliance) · this = adversarial gate (quality/risk)

---

## 🎯 When to use

- ก่อน Phase-Exit gate (ทุก phase ที่ deliverable จะส่ง stakeholder)
- ก่อน bid submission / TOR response / proposal sign-off
- ก่อน Walkthrough Approval meeting (preview ด้วย skeptic mindset)
- ก่อน external audit / ITA review / committee meeting
- หลัง finding-driven re-work — verify ว่าแก้แล้วไม่มี regression
- Pre-stakeholder presentation (anticipate questions)

## 🚫 Do NOT use for

- Internal drafts ที่ยังไม่จะ ship → too early · waste cycles
- Routine status updates → use weekly-retro แทน
- Skill / framework dev itself → use `simplify` หรือ `critic` agent แทน
- Code review (technical) → use `security-review` หรือ `review`

---

## 👥 3 Adversarial Personas

แต่ละ persona อ่าน deliverable เดียวกัน แต่ stance ต่างกัน · ให้ Claude สวม persona ทีละตัว

### 🎭 Persona 1: Skeptical Stakeholder (ฝั่งผู้ว่าจ้าง)
**Stance:** "ทำไมต้องเชื่อ?" — challenge claim · ask for evidence
**Mindset:** ระแวง vendor พูดเกินจริง · ต้องการ proof
**Questions ที่ถาม:**
- "อ้างว่า X ทำได้ — มี evidence อะไร? Demo? Spec? Past project?"
- "Cost ตัวเลขนี้มาจากไหน? Breakdown ?"
- "Timeline X เดือนเชื่อได้อย่างไร — มี buffer ไหม? CPM ละเอียดมั้ย?"
- "Vendor นี้เคยทำ engagement scale นี้แล้วหรอ?"
- "ถ้าทำไม่ได้ตามสัญญา — penalty / liability ระบุไว้ที่ไหน?"

### 🔍 Persona 2: External Auditor (ITA / สตง. / ระเบียบจัดซื้อ)
**Stance:** "ตามระเบียบไหม? Documentation ครบไหม?"
**Mindset:** Compliance-first · audit trail · regulatory exposure
**Questions ที่ถาม:**
- "TOR section ทั้งหมด trace ใน RTM ไหม? Coverage 100% หรือมี gap?"
- "ระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้าง 2560 ระบุ X — เรา comply ตรงไหน?"
- "PDPA: ข้อมูลส่วนบุคคล process ที่ไหน · DPA สัญญา?"
- "ITA: transparency criteria ครบ?"
- "Document version control ครบ? Sign-off chain ตรวจสอบได้?"
- "Procurement timeline ทำตาม e-GP timeline ไหม?"

### 🔬 Persona 3: Hard Skeptic / Internal Critic (Red Team)
**Stance:** "Worst case คืออะไร? Assumption ไหนเปราะ?"
**Mindset:** Pre-mortem · adversarial · stress test
**Questions ที่ถาม:**
- "Assumption ไหนที่ถ้าผิดจะพัง project? Risk register cover ไหม?"
- "Single point of failure อยู่ตรงไหน? Bus factor?"
- "Worst case timeline (ทุก risk เกิด) จะส่งทันไหม?"
- "Migration plan: ถ้า rollback ต้องทำอะไร? Tested?"
- "Hidden dependency ที่ vendor / 3rd-party / ระเบียบ?"
- "Acceptance criteria — measurable หรือ subjective ที่ buyer อาจ refuse?"

---

## 🔄 Workflow

### Step 1 — Preflight check
```
- Identify deliverable: file path / artifact list
- Identify next handoff: phase-exit / bid submission / steerco / committee
- Identify timeline pressure: hours / days / weeks until ship
```

### Step 2 — Run 3 personas SEQUENTIALLY (one at a time, never batch)

**For each persona:**
1. **Sweep** — อ่าน deliverable ทั้งฉบับด้วย stance ของ persona
2. **Generate questions** — list 5-10 questions ที่ persona นั้นจะถาม
3. **Score findings** — แต่ละ finding score:
   - Severity: [Showstopper / Major / Minor]
   - Effort to fix: [hours / days / weeks]
   - Confidence: [certain / likely / possible]

### Step 3 — Synthesis matrix

```markdown
## Pre-Handoff Review Summary

**Deliverable:** <name + path>
**Handoff target:** <phase-exit / bid / steerco>
**Review date:** YYYY-MM-DD

### Findings (by severity)

| # | Persona | Severity | Finding | Effort | Action |
|---|---|---|---|---|---|
| 1 | Auditor | Showstopper | RTM coverage gap S07/S12 | 2h | Add RTM rows + retest |
| 2 | Stakeholder | Major | Cost breakdown vague | 1d | Itemize per BoQ |
| 3 | Skeptic | Major | Rollback plan untested | 3d | Run rollback drill |
| 4 | Auditor | Minor | PDPA DPA missing for vendor B | 4h | Draft + circulate |

### Decision

- [ ] Ship as-is (no Showstopper)
- [ ] Patch + ship (Major fixable in time)
- [ ] Delay handoff (Showstopper + cannot fix in time)

### Promote to findings / ADRs

- F-### · L-### · I-### → save to `_findings.md`
- ADR-NNNN → save to `_decisions/` (ถ้า decision arise จาก review)
```

### Step 4 — Auto-create work items

- Showstopper → blocker task, must fix
- Major → task with deadline before handoff
- Minor → optional fix or backlog item

### Step 5 — Re-review (delta only)

- หลัง patch → re-run เฉพาะ persona ที่เจอ Showstopper/Major (not all 3 จากต้น)
- Confirm fix effective → green-light handoff

---

## 🤖 AI Augmentation

- **Persona embodiment** — Claude สวม persona ที่ explicit prompt ("ผมเป็น auditor จาก สตง. ที่อ่าน deliverable นี้...")
- **Question generation** — bank คำถามต่อ persona (สามารถ extend ใน `_shared/checklists/`)
- **Severity ranking** — เปรียบเทียบกับ similar past findings (จาก `_findings.md` cross-engagement)
- **Patch suggestion** — propose fix + effort estimate

---

## ⚠️ Anti-patterns

- ❌ Batch 3 personas ใน sweep เดียว → mindset bleed · finding ตื้น
- ❌ Skip Skeptic persona (ทำ Stakeholder + Auditor only) → miss hidden risk
- ❌ Run review หลังส่ง deliverable แล้ว → "I told you so" + no value · ทำก่อนส่งเสมอ
- ❌ Personal attack tone (ไม่ใช่ adversarial = rude) → constructive แต่ harsh OK
- ❌ Findings ไม่มี Action → review = noise, ไม่ใช่ leverage
- ❌ ใช้ความเห็นเดียวจาก persona เดียวเป็น final → ต้อง synthesis 3 มุม
- ❌ Customer / engagement specific name ใน finding text — abstract แทน (CB-16)

---

## ✅ Quality Gate (review-of-the-review)

ก่อน close review session · self-check:
- [ ] 3 personas executed (Stakeholder · Auditor · Skeptic) — ไม่ skip ตัวไหน
- [ ] ทุก finding มี Severity + Effort + Action
- [ ] Findings ที่ derive จาก review → save F-/L-/I- ใน `_findings.md`
- [ ] Decision (ship / patch / delay) ระบุชัด
- [ ] Re-review scheduled ถ้ามี patch
- [ ] No customer PII ใน review notes

---

## 🇹🇭 Thai-Sector Adaptations

### ThaiGov Persona pack (ใช้ทั้ง 3 ตัว default)
- **Stakeholder**: ประธานคณะกรรมการตรวจรับ / Project Director ฝั่งผู้ว่าจ้าง
- **Auditor**: สตง. / ITA assessor / ระเบียบจัดซื้อ enforcer
- **Skeptic**: senior PM ใน team / past project lesson-learned

### ThaiGeneral Persona pack
- **Stakeholder**: Sponsor / Product Owner / CEO ฝั่ง customer
- **Auditor**: SOC 2 auditor / Legal counsel (PDPA + contract)
- **Skeptic**: Senior engineer / past incident reviewer / lead PM

---

## 🔗 Cross-References

- Source: `<engagement>/_reviews/YYYY-MM-DD_pre-handoff_<deliverable>.md` (recommended path)
- Related skills:
  - [`wws-phase-exit`](../wws-phase-exit/SKILL.md) — checklist gate (compliance) · pair with adversarial gate (this)
  - [`wws-findings`](../wws-findings/SKILL.md) — promote review findings to F-/L-/I-
  - [`wws-decision-log`](../wws-decision-log/SKILL.md) — decisions arising from review → ADR
  - [`wws-method-pick`](../wws-method-pick/SKILL.md) — pre-handoff review pair with Walkthrough Approval method
- Templates: `_shared/checklists/sub-task-verification.md` (general) + per-persona checklist (future v0.2)
- Inspiration: Feynman `peer-review` SKILL · "pre-mortem" by Gary Klein
